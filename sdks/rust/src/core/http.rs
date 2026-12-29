use std::{
    error::Error as StdError,
    fmt,
    time::{Duration, SystemTime},
};

use reqwest::{header, redirect, Method, StatusCode, Url};
use serde::{de::DeserializeOwned, Serialize};
use serde_json::Value;

use super::{ApiError, Error, Result};

/// Address of the UniFi cloud API.
pub const CLOUD_URL: &str = "https://api.ui.com";

const MAX_RETRY_AFTER: Duration = Duration::from_secs(60);

/// A binary response.
#[derive(Clone, Debug)]
#[non_exhaustive]
pub struct Download {
    pub content: Vec<u8>,
    pub content_type: Option<String>,
}

/// A file to send.
#[derive(Clone, Debug)]
pub struct Upload {
    pub content: Vec<u8>,
    pub filename: String,
    pub content_type: String,
}

/// How often reads are retried after transient failures. Writes are never retried.
#[derive(Clone, Copy, Debug)]
pub struct RetryPolicy {
    pub max_retries: u32,
    pub base_delay: Duration,
    pub max_delay: Duration,
}

impl Default for RetryPolicy {
    fn default() -> Self {
        Self {
            max_retries: 2,
            base_delay: Duration::from_millis(500),
            max_delay: Duration::from_secs(8),
        }
    }
}

/// How to connect. Only the API key is required.
#[derive(Clone)]
pub struct Options {
    api_key: String,
    base_url: Option<String>,
    timeout: Duration,
    retry: RetryPolicy,
    roots: Vec<reqwest::Certificate>,
    client: Option<reqwest::Client>,
}

impl Options {
    pub fn new(api_key: impl Into<String>) -> Self {
        Self {
            api_key: api_key.into(),
            base_url: None,
            timeout: Duration::from_secs(30),
            retry: RetryPolicy::default(),
            roots: Vec::new(),
            client: None,
        }
    }

    /// Replaces the service address, for tests or a proxy.
    pub fn base_url(mut self, value: impl Into<String>) -> Self {
        self.base_url = Some(value.into());
        self
    }

    /// Limits each attempt.
    pub fn timeout(mut self, value: Duration) -> Self {
        self.timeout = value;
        self
    }

    pub fn retry(mut self, value: RetryPolicy) -> Self {
        self.retry = value;
        self
    }

    /// Trusts a private certificate authority, such as the one that signed a console's certificate.
    pub fn root_certificate(mut self, value: reqwest::Certificate) -> Self {
        self.roots.push(value);
        self
    }

    /// Uses your own client. Configure it to verify certificates and not to follow redirects.
    pub fn http_client(mut self, value: reqwest::Client) -> Self {
        self.client = Some(value);
        self
    }
}

impl fmt::Debug for Options {
    fn fmt(&self, f: &mut fmt::Formatter<'_>) -> fmt::Result {
        f.debug_struct("Options")
            .field("api_key", &"***")
            .finish_non_exhaustive()
    }
}

#[derive(Clone)]
pub struct Transport {
    base: String,
    key: header::HeaderValue,
    timeout: Duration,
    pub(super) retry: RetryPolicy,
    client: reqwest::Client,
    streams: bool,
}

impl fmt::Debug for Transport {
    fn fmt(&self, f: &mut fmt::Formatter<'_>) -> fmt::Result {
        f.debug_struct("Transport")
            .field("base", &self.base)
            .field("key", &"***")
            .finish_non_exhaustive()
    }
}

fn configuration(text: &str) -> Error {
    Error::Configuration(text.into())
}

fn check_origin(address: &str) -> Result<String> {
    let url = Url::parse(address).map_err(|_| configuration("the base URL is not valid"))?;
    let extra = !url.username().is_empty()
        || url.password().is_some()
        || url.query().is_some()
        || url.fragment().is_some()
        || url.path() != "/";
    if extra {
        return Err(configuration(
            "the base URL must contain only a scheme, host and optional port",
        ));
    }
    let loopback = matches!(url.host_str(), Some("localhost" | "127.0.0.1" | "[::1]"));
    if url.scheme() != "https" && !(url.scheme() == "http" && loopback) {
        return Err(configuration(
            "the base URL must use https (http is allowed only for localhost)",
        ));
    }
    Ok(url.origin().ascii_serialization())
}

impl Transport {
    pub(crate) fn new(origin: &str, prefix: &str, options: Options) -> Result<Self> {
        let valid = !options.api_key.is_empty() && options.api_key.bytes().all(|b| b.is_ascii_graphic());
        let mut key = header::HeaderValue::from_str(&options.api_key)
            .ok()
            .filter(|_| valid)
            .ok_or_else(|| configuration("the API key is empty or contains invalid characters"))?;
        key.set_sensitive(true);
        let base = check_origin(options.base_url.as_deref().unwrap_or(origin))? + prefix;
        let client = match options.client {
            Some(client) => client,
            None => options
                .roots
                .into_iter()
                .fold(reqwest::Client::builder(), reqwest::ClientBuilder::add_root_certificate)
                .redirect(redirect::Policy::none())
                .build()
                .map_err(|error| configuration(&format!("the HTTP client could not be created: {}", cause(&error))))?,
        };
        Ok(Self {
            base,
            key,
            timeout: options.timeout,
            retry: options.retry,
            client,
            streams: false,
        })
    }

    pub(crate) fn local(base_url: &str, prefix: &str, mut options: Options) -> Result<Self> {
        options.base_url = None;
        let mut transport = Self::new(base_url, prefix, options)?;
        transport.streams = true;
        Ok(transport)
    }

    pub(crate) fn console(console_id: &str, prefix: &str, options: Options) -> Result<Self> {
        let valid = |byte: u8| byte.is_ascii_alphanumeric() || b":_-".contains(&byte);
        if console_id.is_empty() || !console_id.bytes().all(valid) {
            return Err(configuration(
                "the console ID is empty or contains unexpected characters",
            ));
        }
        Self::new(
            CLOUD_URL,
            &format!("/v1/connector/consoles/{console_id}{prefix}"),
            options,
        )
    }

    /// Sends the WebSocket handshake and returns the upgraded connection.
    #[cfg(feature = "protect")]
    pub(super) async fn upgrade(&self, request: &Request) -> Result<reqwest::Upgraded> {
        use tokio_tungstenite::tungstenite::handshake::{client::generate_key, derive_accept_key};
        if !self.streams {
            return Err(configuration(
                "event streams need a local connection; the cloud connector is not documented for them",
            ));
        }
        let key = generate_key();
        let response = self
            .request(request, self.url(request)?)
            .version(reqwest::Version::HTTP_11)
            .header(header::CONNECTION, "Upgrade")
            .header(header::UPGRADE, "websocket")
            .header(header::SEC_WEBSOCKET_VERSION, "13")
            .header(header::SEC_WEBSOCKET_KEY, &key)
            .send();
        let opening = async {
            let response = response.await.map_err(|error| failure(&error, request))?;
            if response.status() != StatusCode::SWITCHING_PROTOCOLS {
                return Err(self.read_error(response, request).await);
            }
            let accept = response.headers().get(header::SEC_WEBSOCKET_ACCEPT);
            if accept.map(header::HeaderValue::as_bytes) != Some(derive_accept_key(key.as_bytes()).as_bytes()) {
                return Err(Error::Transport(format!(
                    "{}: the WebSocket handshake is not valid",
                    request.name()
                )));
            }
            response.upgrade().await.map_err(|error| failure(&error, request))
        };
        tokio::time::timeout(self.timeout, opening)
            .await
            .unwrap_or_else(|_| Err(Error::Timeout(request.name())))
    }

    fn url(&self, request: &Request) -> Result<Url> {
        let mut url = Url::parse(&format!("{}{}", self.base, request.path))
            .map_err(|_| configuration("the request path is not valid"))?;
        if !request.query.is_empty() {
            url.query_pairs_mut().extend_pairs(&request.query);
        }
        Ok(url)
    }

    fn request(&self, request: &Request, url: Url) -> reqwest::RequestBuilder {
        self.client
            .request(request.method.clone(), url)
            .headers(request.headers.clone())
            .header(
                header::USER_AGENT,
                concat!("unifi-unofficial-sdk-rust/", env!("CARGO_PKG_VERSION")),
            )
            .header("X-API-Key", self.key.clone())
    }

    pub(crate) async fn fetch<T: DeserializeOwned>(&self, request: Request) -> Result<T> {
        let name = request.name();
        let response = self.send(request, "application/json").await?;
        serde_json::from_slice(&response.content).map_err(|error| {
            let page = response.content_type.is_some_and(|kind| kind.starts_with("text/html"));
            Error::Decode(if page {
                format!("{name}: the response is a web page, which a console sends if the application is not installed")
            } else {
                format!("{name}: {}", self.hide_key(&error.to_string()))
            })
        })
    }

    pub(crate) async fn download(&self, request: Request) -> Result<Download> {
        self.send(request, "*/*").await
    }

    pub(crate) async fn execute(&self, request: Request) -> Result<()> {
        self.send(request, "application/json").await.map(drop)
    }

    async fn send(&self, request: Request, accept: &'static str) -> Result<Download> {
        let url = self.url(&request)?;
        let reads = matches!(request.method, Method::GET | Method::HEAD);
        let retries = if reads { self.retry.max_retries } else { 0 };
        let mut attempt = 0;
        loop {
            let error = match self.attempt(&request, url.clone(), accept).await {
                Ok(response) => return Ok(response),
                Err(error) => error,
            };
            let mut delay = self.retry.delay(attempt);
            if let Error::Api(api) = &error {
                let wait = api.retry_after.unwrap_or_default();
                if !api.is_temporary() || wait > MAX_RETRY_AFTER {
                    return Err(error);
                }
                delay = delay.max(wait);
            }
            if attempt >= retries {
                return Err(error);
            }
            attempt += 1;
            tokio::time::sleep(delay).await;
        }
    }

    async fn attempt(&self, request: &Request, url: Url, accept: &'static str) -> Result<Download> {
        let mut builder = self
            .request(request, url)
            .timeout(self.timeout)
            .header(header::ACCEPT, accept);
        if let Some(upload) = &request.upload {
            let part = reqwest::multipart::Part::bytes(upload.content.clone())
                .file_name(upload.filename.clone())
                .mime_str(&upload.content_type)
                .map_err(|_| configuration("the upload's content type is not valid"))?;
            builder = builder.multipart(reqwest::multipart::Form::new().part("file", part));
        }
        if let Some((content, kind)) = &request.body {
            builder = builder.header(header::CONTENT_TYPE, *kind).body(content.clone());
        }
        let response = builder.send().await.map_err(|error| failure(&error, request))?;
        if !response.status().is_success() {
            return Err(self.read_error(response, request).await);
        }
        let content_type = header_text(&response, header::CONTENT_TYPE);
        let content = response.bytes().await.map_err(|error| failure(&error, request))?;
        Ok(Download {
            content: content.to_vec(),
            content_type,
        })
    }

    /// Removes the API key from what the server said, because programs log errors.
    pub(super) fn hide_key(&self, text: &str) -> String {
        let key = String::from_utf8_lossy(self.key.as_bytes());
        let (mut shown, mut rest) = (String::new(), text);
        while let Some(next) = rest.chars().next() {
            if let Some(after) = after_key(rest, &key) {
                shown.push_str("***");
                rest = after;
            } else {
                shown.push(next);
                rest = &rest[next.len_utf8()..];
            }
        }
        shown.replace(key.as_ref(), "***")
    }

    async fn read_error(&self, response: reqwest::Response, request: &Request) -> Error {
        let status = response.status();
        let retry_after = header_text(&response, header::RETRY_AFTER);
        match response.bytes().await {
            Ok(content) => {
                let content = self.hide_key(&String::from_utf8_lossy(&content));
                Error::Api(Box::new(api_error(status, retry_after, content.as_bytes())))
            }
            Err(error) => failure(&error, request),
        }
    }
}

impl RetryPolicy {
    pub(super) fn delay(&self, attempt: u32) -> Duration {
        self.base_delay
            .saturating_mul(2_u32.saturating_pow(attempt))
            .min(self.max_delay)
            .mul_f64(fastrand::f64())
    }
}

fn failure(error: &reqwest::Error, request: &Request) -> Error {
    if error.is_timeout() {
        Error::Timeout(request.name())
    } else {
        Error::Transport(format!("{}: {}", request.name(), cause(error)))
    }
}

/// The innermost error says what went wrong. The outermost one contains the whole address.
fn cause(error: &reqwest::Error) -> String {
    let mut inner = error.source();
    while let Some(next) = inner.and_then(StdError::source) {
        inner = Some(next);
    }
    inner.map_or_else(|| "the request could not be completed".into(), ToString::to_string)
}

/// The text behind the API key, if it starts with it. JSON can write each character in several ways.
fn after_key<'a>(text: &'a str, key: &str) -> Option<&'a str> {
    key.chars().try_fold(text, |rest, char| {
        let code = rest.strip_prefix("\\u").and_then(|rest| rest.split_at_checked(4));
        match code {
            Some((code, after)) if u32::from_str_radix(code, 16) == Ok(char.into()) => Some(after),
            _ => rest
                .strip_prefix('\\')
                .and_then(|rest| rest.strip_prefix(char))
                .or_else(|| rest.strip_prefix(char)),
        }
    })
}

fn header_text(response: &reqwest::Response, name: header::HeaderName) -> Option<String> {
    response.headers().get(name)?.to_str().ok().map(str::to_owned)
}

fn api_error(status: StatusCode, retry_after: Option<String>, content: &[u8]) -> ApiError {
    let data: Value = serde_json::from_slice(content).unwrap_or_default();
    let text = |name: &str| match data.get(name) {
        Some(Value::String(value)) if !value.is_empty() => Some(value.clone()),
        Some(Value::Number(value)) => Some(value.to_string()),
        _ => None,
    };
    ApiError {
        status: status.as_u16(),
        message: text("message")
            .or_else(|| text("error"))
            .or_else(|| status.canonical_reason().map(str::to_owned))
            .unwrap_or_else(|| "request failed".into()),
        code: text("code").or_else(|| text("name")),
        trace_id: text("traceId").or_else(|| text("requestId")),
        retry_after: retry_after.and_then(|value| parse_retry_after(&value)),
        body: String::from_utf8_lossy(&content[..content.len().min(4096)]).into_owned(),
    }
}

fn parse_retry_after(value: &str) -> Option<Duration> {
    if let Ok(seconds) = value.trim().parse::<u32>() {
        return Some(Duration::from_secs(seconds.into()));
    }
    let when = httpdate::parse_http_date(value).ok()?;
    Some(when.duration_since(SystemTime::now()).unwrap_or_default())
}

/// One call. Generated code fills it in.
pub(crate) struct Request {
    method: Method,
    path: String,
    query: Vec<(String, String)>,
    headers: header::HeaderMap,
    body: Option<(Vec<u8>, &'static str)>,
    upload: Option<Upload>,
}

#[allow(dead_code)] // Which methods are used depends on the operations in the current contracts.
impl Request {
    pub(crate) fn new(method: Method) -> Self {
        Self {
            method,
            path: String::new(),
            query: Vec::new(),
            headers: header::HeaderMap::new(),
            body: None,
            upload: None,
        }
    }

    fn name(&self) -> String {
        format!("{} {}", self.method, self.path)
    }

    pub(crate) fn literal(&mut self, text: &str) {
        self.path.push_str(text);
    }

    /// Adds one encoded path parameter. Values that would change the path are refused.
    pub(crate) fn segment(&mut self, value: impl fmt::Display) -> Result<()> {
        let text = value.to_string();
        if matches!(text.as_str(), "" | "." | "..") {
            return Err(Error::Configuration(format!("invalid path parameter: {text:?}")));
        }
        for byte in text.bytes() {
            match byte {
                b'a'..=b'z' | b'A'..=b'Z' | b'0'..=b'9' | b'-' | b'.' | b'_' | b'~' | b':' => {
                    self.path.push(byte.into());
                }
                _ => self.path.push_str(&format!("%{byte:02X}")),
            }
        }
        Ok(())
    }

    pub(crate) fn query(&mut self, name: &str, value: &impl Serialize) {
        self.query
            .extend(scalars(value).into_iter().map(|text| (name.to_owned(), text)));
    }

    pub(crate) fn header(&mut self, name: &'static str, value: &impl Serialize) {
        for text in scalars(value) {
            if let Ok(text) = header::HeaderValue::from_str(&text) {
                self.headers.append(header::HeaderName::from_static(name), text);
            }
        }
    }

    pub(crate) fn json(&mut self, value: &impl Serialize) -> Result<()> {
        let content = serde_json::to_vec(value).map_err(|error| Error::Configuration(error.to_string()))?;
        self.body = Some((content, "application/json"));
        Ok(())
    }

    pub(crate) fn upload(&mut self, upload: Upload) {
        self.upload = Some(upload);
    }

    pub(crate) fn bytes(&mut self, content: Vec<u8>) {
        self.body = Some((content, "application/octet-stream"));
    }
}

/// Parameter values as text. Missing values disappear and lists repeat the name.
fn scalars(value: &impl Serialize) -> Vec<String> {
    match serde_json::to_value(value) {
        Ok(Value::Array(items)) => items.iter().flat_map(scalars).collect(),
        Ok(Value::Null) | Err(_) => Vec::new(),
        Ok(Value::String(text)) => vec![text],
        Ok(other) => vec![other.to_string()],
    }
}

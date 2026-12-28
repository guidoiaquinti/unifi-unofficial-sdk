use std::{fmt, time::Duration};

pub type Result<T> = std::result::Result<T, Error>;

/// Every error returned by this SDK.
#[derive(Clone, Debug)]
#[non_exhaustive]
pub enum Error {
    /// The client was created or called with an invalid value. Nothing was sent.
    Configuration(String),
    /// The API returned an error response.
    Api(Box<ApiError>),
    /// The request took longer than its timeout.
    Timeout(String),
    /// No response was received.
    Transport(String),
    /// A successful response did not contain the documented JSON.
    Decode(String),
    /// The server repeated a page, so iteration stopped instead of looping forever.
    Pagination(String),
}

#[derive(Clone, Debug)]
#[non_exhaustive]
pub struct ApiError {
    pub status: u16,
    pub message: String,
    pub code: Option<String>,
    pub trace_id: Option<String>,
    /// Delay requested by the server, when it sent one.
    pub retry_after: Option<Duration>,
    pub body: String,
}

#[derive(Clone, Copy, Debug, Eq, PartialEq)]
#[non_exhaustive]
pub enum ApiErrorKind {
    Authentication,
    Permission,
    NotFound,
    RateLimit,
    Server,
    Other,
}

impl ApiError {
    pub(super) fn is_temporary(&self) -> bool {
        matches!(self.status, 408 | 429 | 502 | 503 | 504)
    }

    pub fn kind(&self) -> ApiErrorKind {
        match self.status {
            401 => ApiErrorKind::Authentication,
            403 => ApiErrorKind::Permission,
            404 => ApiErrorKind::NotFound,
            429 => ApiErrorKind::RateLimit,
            500.. => ApiErrorKind::Server,
            _ => ApiErrorKind::Other,
        }
    }
}

impl fmt::Display for Error {
    fn fmt(&self, f: &mut fmt::Formatter<'_>) -> fmt::Result {
        match self {
            Self::Configuration(text) => write!(f, "invalid configuration: {text}"),
            Self::Api(error) => {
                write!(f, "HTTP {}: {}", error.status, error.message)?;
                error.code.iter().try_for_each(|code| write!(f, " (code {code})"))
            }
            Self::Timeout(text) => write!(f, "{text}: no response in time"),
            Self::Transport(text) => write!(f, "{text}: the request could not be completed"),
            Self::Decode(text) => write!(f, "invalid response: {text}"),
            Self::Pagination(text) => f.write_str(text),
        }
    }
}

impl std::error::Error for Error {}

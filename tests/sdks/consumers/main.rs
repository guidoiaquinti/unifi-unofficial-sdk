use std::{collections::BTreeMap, time::Duration};

use futures_util::StreamExt;
use reqwest::Certificate;
use serde_json::{json, Value};
use unifi_unofficial_sdk::core::{ApiErrorKind, Error, Options, Result, RetryPolicy};
use unifi_unofficial_sdk::protect::Protect;
use unifi_unofficial_sdk::site_manager::{
    models::{IspMetricsQuery, IspMetricsQuerySite},
    DevicesListParams, HostsListParams, SiteManager,
};

fn describe(error: &Error) -> Value {
    let kind = match error {
        Error::Configuration(_) => "configuration",
        Error::Timeout(_) => "timeout",
        Error::Transport(_) => "transport",
        Error::Decode(_) => "decode",
        Error::Pagination(_) => "pagination",
        Error::Api(api) => match api.kind() {
            ApiErrorKind::Authentication => "authentication",
            ApiErrorKind::Permission => "permission",
            ApiErrorKind::NotFound => "not_found",
            ApiErrorKind::RateLimit => "rate_limit",
            ApiErrorKind::Server => "server",
            _ => "api",
        },
        _ => "other",
    };
    let mut result = json!({"kind": kind, "text": format!("{error} {error:?}")});
    if let Error::Api(api) = error {
        result["status"] = json!(api.status);
        result["code"] = json!(api.code);
        result["traceId"] = json!(api.trace_id);
        result["retryAfter"] = json!(api.retry_after.map(|wait| wait.as_secs_f64()));
        result["body"] = json!(api.body);
    }
    result
}

async fn execute(scenario: &Value, certificate: &Certificate, result: &mut Value) -> Result<()> {
    let text = |name: &str| scenario[name].as_str().unwrap_or_default();
    let options = Options::new(text("apiKey"))
        .base_url(text("baseUrl"))
        .root_certificate(certificate.clone())
        .timeout(Duration::from_millis(scenario["timeoutMs"].as_u64().unwrap_or_default()))
        .retry(match scenario["retries"].as_u64() {
            Some(count) => RetryPolicy {
                max_retries: count as u32,
                ..Default::default()
            },
            None => RetryPolicy {
                base_delay: Duration::from_millis(10),
                ..Default::default()
            },
        });
    result["debug"] = json!(format!("{options:?}"));
    if text("action").starts_with("stream") {
        let client = match text("action") {
            "stream-cloud" => Protect::cloud("AB12:34", options)?,
            _ => Protect::local(text("baseUrl"), options)?,
        };
        result["ids"] = json!([]);
        let mut events = client.subscribe().events();
        if text("action") == "stream-closed" {
            let opened = tokio::time::timeout(Duration::from_millis(200), events.next()).await;
            assert!(opened.is_err(), "the server answers later");
            return Ok(());
        }
        while let Some(event) = events.next().await {
            let event = json!(event?);
            result["ids"].as_array_mut().unwrap().push(event["type"].clone());
            if text("action") == "stream-flood" {
                tokio::time::sleep(Duration::from_secs(1)).await;
                break;
            }
        }
        return Ok(());
    }
    let client = SiteManager::cloud(options)?;
    result["debug"] = json!(format!("{} {client:?} {:?}", result["debug"], client.hosts()));
    match text("action") {
        "list" => {
            result["ids"] = json!([]);
            let mut hosts = client.hosts().list_all(HostsListParams::default().page_size("2"));
            while let Some(host) = hosts.next().await {
                let id = host?.id;
                result["ids"].as_array_mut().unwrap().push(json!(id));
            }
        }
        "devices" => {
            let params = DevicesListParams::default().host_ids(vec!["a".into(), "b&c".into()]);
            client.devices().list(params).await?;
        }
        "get" => result["json"] = json!(client.hosts().get(text("id")).await?),
        "query" => {
            let mut site = IspMetricsQuerySite::default();
            site.host_id = "h".into();
            site.site_id = "s".into();
            let mut query = IspMetricsQuery::default();
            query.sites = Some(vec![Some(site)]);
            client.isp_metrics().query("5m", Some(&query)).await?;
        }
        _ => {}
    }
    Ok(())
}

#[tokio::main(flavor = "current_thread")]
async fn main() -> std::result::Result<(), Box<dyn std::error::Error>> {
    let task: Value = serde_json::from_reader(std::io::stdin())?;
    let certificate = Certificate::from_pem(&std::fs::read(task["ca"].as_str().unwrap_or_default())?)?;
    let mut results = BTreeMap::new();
    for scenario in task["scenarios"].as_array().ok_or("no scenarios")? {
        let mut result = json!({});
        if let Err(error) = execute(scenario, &certificate, &mut result).await {
            result["error"] = describe(&error);
        }
        results.insert(scenario["name"].as_str().unwrap_or_default(), result);
    }
    println!("{}", serde_json::to_string(&results)?);
    Ok(())
}

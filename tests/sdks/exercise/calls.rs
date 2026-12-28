#![allow(dead_code)]

use futures_util::{Stream, StreamExt, TryStreamExt};
use serde::{de::DeserializeOwned, Serialize};
use serde_json::{json as value, Value};
use unifi_unofficial_sdk::core::{Download, Result, Upload};

pub const CONSOLE_ID: &str = "AB12:34";

pub fn arg<T: DeserializeOwned>(case: &Value, name: &str) -> T {
    serde_json::from_value(case["args"][name].clone())
        .unwrap_or_else(|error| panic!("{} {name}: {error}", case["operation"]))
}

pub fn upload() -> Upload {
    Upload {
        content: b"file data".to_vec(),
        filename: "a \"b\".png".into(),
        content_type: "image/png".into(),
    }
}

pub fn json(result: impl Serialize) -> Result<Value> {
    Ok(value!(result))
}

pub fn empty((): ()) -> Result<Value> {
    Ok(Value::Null)
}

pub fn download(file: Download) -> Result<Value> {
    Ok(value!({"length": file.content.len(), "contentType": file.content_type}))
}

pub async fn first<T>(mut events: impl Stream<Item = Result<T>> + Unpin) -> Result<T> {
    events.next().await.expect("the stream ended without an event")
}

pub async fn collect<T>(items: impl Stream<Item = Result<T>>) -> Result<Vec<T>> {
    items.try_collect().await
}

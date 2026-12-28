//! Connection, error and JSON handling shared by every service.

// Some helpers are used by only one service, so they are unused when that service is left out.
#![cfg_attr(
    not(all(
        feature = "innerspace",
        feature = "mobility",
        feature = "network",
        feature = "protect",
        feature = "site-manager"
    )),
    allow(dead_code, unused_imports, unused_macros)
)]

mod error;
mod http;
mod json;
mod pagination;
#[cfg(feature = "protect")]
mod stream;

pub use error::{ApiError, ApiErrorKind, Error, Result};
pub use http::{Download, Options, RetryPolicy, Upload, CLOUD_URL};

#[cfg(feature = "protect")]
pub(crate) use stream::open_stream;

pub(crate) use {
    http::{Request, Transport},
    json::{open_enum, or_default, present, tagged_union},
    pagination::{iterate_offset, iterate_token},
};

//! Client for the official UniFi InnerSpace API, which runs on a console.

#[rustfmt::skip]
mod generated;

pub use generated::api::*;
pub use generated::models;
pub use generated::models::API_VERSION;

use crate::core::{Options, Result, Transport};

const PREFIX: &str = "/proxy/innerspace/integration";

impl Innerspace {
    /// Connect to a console on your network, such as `https://unifi.local`, with an API key created on that console.
    pub fn local(base_url: &str, options: Options) -> Result<Self> {
        Ok(Self {
            transport: Transport::local(base_url, PREFIX, options)?,
        })
    }

    /// Connect to a console through the UniFi cloud, with a cloud API key.
    pub fn cloud(console_id: &str, options: Options) -> Result<Self> {
        Ok(Self {
            transport: Transport::console(console_id, PREFIX, options)?,
        })
    }
}

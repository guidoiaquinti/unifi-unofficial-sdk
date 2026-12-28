//! Client for the official UniFi Site Manager API, which runs in the UniFi cloud.

#[rustfmt::skip]
mod generated;

pub use generated::api::*;
pub use generated::models;
pub use generated::models::API_VERSION;

use crate::core::{Options, Result, Transport, CLOUD_URL};

impl SiteManager {
    /// Connect with a UniFi cloud API key.
    pub fn cloud(options: Options) -> Result<Self> {
        Ok(Self {
            transport: Transport::new(CLOUD_URL, "", options)?,
        })
    }
}

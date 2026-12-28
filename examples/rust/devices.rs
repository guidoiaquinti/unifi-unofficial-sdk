//! List every device of every site, on a console in your network or through the UniFi cloud.

use std::env::var;

use futures_util::StreamExt;
use unifi_unofficial_sdk::{
    core::{Options, Result},
    network::Network,
};

fn connect() -> Result<Network> {
    let key = |name| Options::new(var(name).unwrap_or_default());
    match var("UNIFI_CONSOLE_ID") {
        Ok(console) => {
            let cloud = var("UNIFI_CLOUD_URL").unwrap_or("https://api.ui.com".into()); // only tests change this
            Network::cloud(&console, key("UNIFI_CLOUD_KEY").base_url(&cloud))
        }
        Err(_) => Network::local(&var("UNIFI_CONSOLE_URL").unwrap_or_default(), key("UNIFI_LOCAL_KEY")),
    }
}

#[tokio::main(flavor = "current_thread")]
async fn main() -> Result<()> {
    let client = connect()?;
    let mut sites = client.sites().list_all(Default::default());
    while let Some(site) = sites.next().await {
        let site = site?;
        let mut devices = client.devices().list_all(&site.id, Default::default());
        while let Some(device) = devices.next().await {
            let device = device?;
            println!("{}: {} ({})", site.name, device.name, device.model);
        }
    }
    Ok(())
}

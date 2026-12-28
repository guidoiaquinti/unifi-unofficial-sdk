# UniFi SDK for Rust

Typed clients for the official UniFi APIs: Network, Protect, Mobility, InnerSpace and Site Manager.

This is an independent community project, not affiliated with, endorsed by or supported by Ubiquiti.

```sh
cargo add unifi-unofficial-sdk futures-util
cargo add tokio --features macros,rt
```

It needs Rust 1.88 or later. This program lists the devices of every site on a console:

```rust,no_run
use std::env::var;

use futures_util::StreamExt;
use unifi_unofficial_sdk::{core::Options, network::Network};

#[tokio::main(flavor = "current_thread")]
async fn main() -> Result<(), Box<dyn std::error::Error>> {
    let client = Network::local(&var("UNIFI_CONSOLE_URL")?, Options::new(var("UNIFI_LOCAL_KEY")?))?;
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
```

`UNIFI_CONSOLE_URL` is the address of the console, such as `https://unifi.local`.

- **Services.** Each service is a module with a Cargo feature: `network`, `protect`, `mobility`, `innerspace` and
  `site-manager`. All are on by default. To build only one, set `default-features = false` and name its feature.
- **Cloud.** `Network::cloud(console_id, options)` makes the same calls through `api.ui.com`. It needs a Site Manager
  API key, not the key from the console.
- **Certificates.** They are always verified, and a console usually makes its own. [Connect to a
  console](https://github.com/guidoiaquinti/unifi-unofficial-sdk/blob/main/docs/certificates.md) shows how to trust it
  with `Options::root_certificate`.
- **Errors.** Every call returns `unifi_unofficial_sdk::core::Error`. `Error::Api` carries the status, code, trace ID
  and body.
- **Retries.** Reads are repeated a few times after temporary failures. Writes are sent once.
- **Unknown data.** Fields and values that are newer than this SDK are kept, and never cause an error.
- **Older consoles.** `unifi_unofficial_sdk::network::API_VERSION` is the API version of this package. An operation that
  a console does not have yet returns an `Error::Api` of kind `ApiErrorKind::NotFound`.
- **Versions.** Before 1.0, a new minor version can break code.

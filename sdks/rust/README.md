# UniFi SDK for Rust

Typed clients for the official UniFi APIs: Network, Protect, Mobility, InnerSpace and Site Manager.

This is an independent community project. It is not affiliated with, endorsed by or supported by Ubiquiti.

```sh
cargo add unifi-unofficial-sdk futures-util
cargo add tokio --features macros,rt
```

It needs Rust 1.88 or later. This program lists every device of every site on a console in your network:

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

`UNIFI_CONSOLE_URL` is the address of the console, such as `https://unifi.local`. See **Certificates** below.

- **Services.** Each service is a module with a Cargo feature: `network`, `protect`, `mobility`, `innerspace` and `site-manager`.
  All are on by default. To build only one, use `default-features = false` and name its feature.
- **Cloud.** `Network::cloud(console_id, options)` sends the same calls through `api.ui.com`. It needs
  a Site Manager API key, which is not the key you create on the console.
- **Certificates.** They are always verified. A console usually has its own, valid for the name `unifi.local` but not for its
  address. [Connect to a console](https://github.com/guidoiaquinti/unifi-unofficial-sdk/blob/main/docs/certificates.md)
  shows how to trust it with `Options::root_certificate`.
- **Errors.** Every call returns `unifi_unofficial_sdk::core::Error`. `Error::Api` carries the status, code, trace ID and body.
- **Retries.** Reads are repeated a few times after temporary failures. Writes are sent once.
- **Unknown data.** Fields and values that are newer than this SDK never make a response fail, and are kept.
- **Older consoles.** `unifi_unofficial_sdk::network::API_VERSION` is the API version this package was built from. A console
  that does not have an operation yet answers with an `Error::Api` of kind `ApiErrorKind::NotFound`.
- **Versions.** This package follows Semantic Versioning. Before 1.0, a new minor version can break code.

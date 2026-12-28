# UniFi SDK for Python

Typed clients for the official UniFi APIs: Network, Protect, Mobility, InnerSpace and Site Manager.

This is an independent community project. It is not affiliated with, endorsed by or supported by Ubiquiti.

```sh
pip install unifi-unofficial-sdk
```

It needs Python 3.11 or later. This program lists every device of every site on a console in your network:

```python
import os

from unifi_unofficial_sdk.network import Network

with Network.local(
    base_url=os.environ["UNIFI_CONSOLE_URL"],
    api_key=os.environ["UNIFI_LOCAL_KEY"],
) as client:
    for site in client.sites.iter_all():
        for device in client.devices.iter_all(site_id=site.id):
            print(f"{site.name}: {device.name} ({device.model})")
```

`UNIFI_CONSOLE_URL` is the address of the console, such as `https://unifi.local`. See **Certificates** below.

- **Services.** Each service is its own module: `network`, `protect`, `mobility`, `innerspace` and `site_manager`. Importing one
  does not load the others.
- **Cloud.** `Network.cloud(console_id=..., api_key=...)` sends the same calls through `api.ui.com`. It needs
  a Site Manager API key, which is not the key you create on the console.
- **Certificates.** They are always verified. A console usually has its own, valid for the name `unifi.local` but not for its
  address. [Connect to a console](https://github.com/guidoiaquinti/unifi-unofficial-sdk/blob/main/docs/certificates.md)
  shows how to trust it with `ssl_context`.
- **Errors.** Every error is a `unifi_unofficial_sdk.core.UnifiError`. API errors carry the status, code, trace ID and body.
- **Retries.** Reads are repeated a few times after temporary failures. Writes are sent once.
- **Unknown data.** Fields and values that are newer than this SDK never make a response fail, and are kept.
- **Older consoles.** `unifi_unofficial_sdk.network.API_VERSION` is the API version this package was built from. A console
  that does not have an operation yet answers with `NotFoundError`.
- **Versions.** This package follows Semantic Versioning. Before 1.0, a new minor version can break code.

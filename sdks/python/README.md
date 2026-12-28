# UniFi SDK for Python

Typed clients for the official UniFi APIs: Network, Protect, Mobility, InnerSpace and Site Manager.

This is an independent community project, not affiliated with, endorsed by or supported by Ubiquiti.

```sh
pip install unifi-unofficial-sdk
```

It needs Python 3.11 or later. This program lists the devices of every site on a console:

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

`UNIFI_CONSOLE_URL` is the address of the console, such as `https://unifi.local`.

Every client has an asynchronous twin with the same operations, for programs that use `asyncio`:

```python
import asyncio
import os

from unifi_unofficial_sdk.network import AsyncNetwork


async def main() -> None:
    async with AsyncNetwork.local(
        base_url=os.environ["UNIFI_CONSOLE_URL"],
        api_key=os.environ["UNIFI_LOCAL_KEY"],
    ) as client:
        async for site in client.sites.iter_all():
            async for device in client.devices.iter_all(site_id=site.id):
                print(f"{site.name}: {device.name} ({device.model})")


asyncio.run(main())
```

- **Services.** Each service is its own module: `network`, `protect`, `mobility`, `innerspace` and `site_manager`.
- **Cloud.** `Network.cloud(console_id=..., api_key=...)` makes the same calls through `api.ui.com`. It needs a Site
  Manager API key, not the key from the console.
- **Certificates.** They are always verified, and a console usually makes its own. [Connect to a
  console](https://github.com/guidoiaquinti/unifi-unofficial-sdk/blob/main/docs/certificates.md) shows how to trust it
  with `ssl_context`.
- **Errors.** Every error is a `unifi_unofficial_sdk.core.UnifiError`. API errors carry the status, code, trace ID and
  body.
- **Retries.** Reads are repeated a few times after temporary failures. Writes are sent once.
- **Unknown data.** Fields and values that are newer than this SDK are kept, and never cause an error.
- **Older consoles.** `unifi_unofficial_sdk.network.API_VERSION` is the API version of this package. An operation that a
  console does not have yet raises `NotFoundError`.
- **Versions.** Before 1.0, a new minor version can break code.

# UniFi SDK for TypeScript

Typed clients for the official UniFi APIs: Network, Protect, Mobility, InnerSpace and Site Manager.

This is an independent community project, not affiliated with, endorsed by or supported by Ubiquiti.

```sh
npm install unifi-unofficial-sdk
```

It needs Node.js 22 or later. This program lists the devices of every site on a console:

```ts
import { Network } from "unifi-unofficial-sdk/network";

const client = Network.local({
  baseUrl: process.env.UNIFI_CONSOLE_URL!,
  apiKey: process.env.UNIFI_LOCAL_KEY!,
});
for await (const site of client.sites.listAll()) {
  for await (const device of client.devices.listAll(site.id)) {
    console.log(`${site.name}: ${device.name} (${device.model})`);
  }
}
```

`UNIFI_CONSOLE_URL` is the address of the console, such as `https://unifi.local`.

- **Services.** Each service is its own entry point: `/network`, `/protect`, `/mobility`, `/innerspace` and
  `/site-manager`.
- **Cloud.** `Network.cloud({ consoleId, apiKey })` makes the same calls through `api.ui.com`. It needs a Site Manager
  API key, not the key from the console.
- **Certificates.** They are always verified, and a console usually makes its own. [Connect to a
  console](https://github.com/guidoiaquinti/unifi-unofficial-sdk/blob/main/docs/certificates.md) shows how to trust it
  with `NODE_EXTRA_CA_CERTS`.
- **Errors.** Every error is a `UnifiError` with a `kind`. An `ApiError` also carries the status, code, trace ID and
  body.
- **Retries.** Reads are repeated a few times after temporary failures. Writes are sent once.
- **Unknown data.** Fields and values that are newer than this SDK are kept, and never cause an error.
- **Older consoles.** `API_VERSION` from `/network` is the API version of this package. An operation that a console does
  not have yet throws an `ApiError` of kind `not_found`.
- **Versions.** Before 1.0, a new minor version can break code.

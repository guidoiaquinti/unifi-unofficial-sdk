# UniFi SDK for TypeScript

Typed clients for the official UniFi APIs: Network, Protect, Mobility, InnerSpace and Site Manager.

This is an independent community project. It is not affiliated with, endorsed by or supported by Ubiquiti.

```sh
npm install unifi-unofficial-sdk
```

It needs Node.js 22 or later. This program lists every device of every site on a console in your network:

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

`UNIFI_CONSOLE_URL` is the address of the console, such as `https://unifi.local`. See **Certificates** below.

- **Services.** Each service is its own entry point: `/network`, `/protect`, `/mobility`, `/innerspace` and `/site-manager`. A bundle
  contains only the ones it imports.
- **Cloud.** `Network.cloud({ consoleId, apiKey })` sends the same calls through `api.ui.com`. It needs
  a Site Manager API key, which is not the key you create on the console.
- **Certificates.** They are always verified. A console usually has its own, valid for the name `unifi.local` but not for its
  address. [Connect to a console](https://github.com/guidoiaquinti/unifi-unofficial-sdk/blob/main/docs/certificates.md)
  shows how to trust it with `NODE_EXTRA_CA_CERTS`.
- **Errors.** Every error is a `UnifiError` with a `kind`. An `ApiError` also carries the status, code, trace ID and body.
- **Retries.** Reads are repeated a few times after temporary failures. Writes are sent once.
- **Unknown data.** Fields and values that are newer than this SDK never make a response fail, and are kept.
- **Older consoles.** `API_VERSION` from `/network` is the API version this package was built from. A console
  that does not have an operation yet answers with an `ApiError` of kind `not_found`.
- **Versions.** This package follows Semantic Versioning. Before 1.0, a new minor version can break code.

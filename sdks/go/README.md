# UniFi SDK for Go

Typed clients for the official UniFi APIs: Network, Protect, Mobility, InnerSpace and Site Manager.

This is an independent community project. It is not affiliated with, endorsed by or supported by Ubiquiti.

```sh
go get github.com/guidoiaquinti/unifi-unofficial-sdk/sdks/go
```

It needs Go 1.26 or later. This program lists every device of every site on a console in your network:

```go
package main

import (
	"context"
	"fmt"
	"log"
	"os"

	"github.com/guidoiaquinti/unifi-unofficial-sdk/sdks/go/network"
)

func main() {
	client, err := network.NewLocal(os.Getenv("UNIFI_CONSOLE_URL"), os.Getenv("UNIFI_LOCAL_KEY"))
	if err != nil {
		log.Fatal(err)
	}
	ctx := context.Background()
	for site, err := range client.Sites.All(ctx, nil) {
		if err != nil {
			log.Fatal(err)
		}
		for device, err := range client.Devices.All(ctx, site.ID, nil) {
			if err != nil {
				log.Fatal(err)
			}
			fmt.Printf("%s: %s (%s)\n", site.Name, device.Name, device.Model)
		}
	}
}
```

`UNIFI_CONSOLE_URL` is the address of the console, such as `https://unifi.local`. See **Certificates** below.

- **Services.** Each service is its own package: `network`, `protect`, `mobility`, `innerspace` and `sitemanager`. A program
  contains only the ones it imports.
- **Cloud.** `network.NewCloud(consoleID, apiKey)` sends the same calls through `api.ui.com`. It needs
  a Site Manager API key, which is not the key you create on the console.
- **Certificates.** They are always verified. A console usually has its own, valid for the name `unifi.local` but not for its
  address. [Connect to a console](https://github.com/guidoiaquinti/unifi-unofficial-sdk/blob/main/docs/certificates.md)
  shows how to trust it with `core.WithRootCAs`.
- **Errors.** Use `errors.Is(err, core.ErrNotFound)` for the kind of error, and `errors.As` with `*core.APIError` for its details.
- **Retries.** Reads are repeated a few times after temporary failures. Writes are sent once.
- **Unknown data.** Fields and values that are newer than this SDK never make a response fail, and are kept.
- **Older consoles.** `network.APIVersion` is the API version this package was built from. A console
  that does not have an operation yet answers with `core.ErrNotFound`.
- **Versions.** This package follows Semantic Versioning. Before 1.0, a new minor version can break code.

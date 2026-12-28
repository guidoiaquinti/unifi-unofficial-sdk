// List every device of every site, on a console in your network or through the UniFi cloud.
package main

import (
	"context"
	"fmt"
	"log"
	"os"

	"github.com/guidoiaquinti/unifi-unofficial-sdk/sdks/go/core"
	"github.com/guidoiaquinti/unifi-unofficial-sdk/sdks/go/network"
)

func connect() (*network.Client, error) {
	if console := os.Getenv("UNIFI_CONSOLE_ID"); console != "" {
		var options []core.Option
		if url := os.Getenv("UNIFI_CLOUD_URL"); url != "" { // only tests set this
			options = append(options, core.WithCloudURL(url))
		}
		return network.NewCloud(console, os.Getenv("UNIFI_CLOUD_KEY"), options...)
	}
	return network.NewLocal(os.Getenv("UNIFI_CONSOLE_URL"), os.Getenv("UNIFI_LOCAL_KEY"))
}

func run(ctx context.Context) error {
	client, err := connect()
	if err != nil {
		return err
	}
	for site, err := range client.Sites.All(ctx, nil) {
		if err != nil {
			return err
		}
		for device, err := range client.Devices.All(ctx, site.ID, nil) {
			if err != nil {
				return err
			}
			fmt.Printf("%s: %s (%s)\n", site.Name, device.Name, device.Model)
		}
	}
	return nil
}

func main() {
	if err := run(context.Background()); err != nil {
		log.Fatal(err)
	}
}

// Package sitemanager is a client for the official UniFi Site Manager API.
// It is a community project and is not affiliated with Ubiquiti.
package sitemanager

import "github.com/guidoiaquinti/unifi-unofficial-sdk/sdks/go/core"

// Client calls Site Manager, which runs in the UniFi cloud.
type Client struct{ API }

// NewCloud creates a client that authenticates with a UniFi cloud API key.
func NewCloud(apiKey string, options ...core.Option) (*Client, error) {
	transport, err := core.NewCloudTransport(apiKey, options...)
	if err != nil {
		return nil, err
	}
	return &Client{newAPI(transport)}, nil
}

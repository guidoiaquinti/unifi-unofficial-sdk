// Package protect is a client for the official UniFi Protect API.
// It is a community project and is not affiliated with Ubiquiti.
package protect

import "github.com/guidoiaquinti/unifi-unofficial-sdk/sdks/go/core"

const prefix = "/proxy/protect/integration"

// Client calls Protect on one console.
type Client struct{ API }

// NewLocal connects to a console on your network, such as https://unifi.local,
// with an API key created on that console.
func NewLocal(baseURL, apiKey string, options ...core.Option) (*Client, error) {
	transport, err := core.NewLocalTransport(baseURL, prefix, apiKey, options...)
	if err != nil {
		return nil, err
	}
	return &Client{newAPI(transport)}, nil
}

// NewCloud connects to a console through the UniFi cloud, with a cloud API key.
func NewCloud(consoleID, apiKey string, options ...core.Option) (*Client, error) {
	transport, err := core.NewConsoleTransport(consoleID, prefix, apiKey, options...)
	if err != nil {
		return nil, err
	}
	return &Client{newAPI(transport)}, nil
}

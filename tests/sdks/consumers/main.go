package main

import (
	"context"
	"crypto/x509"
	"encoding/json"
	"errors"
	"fmt"
	"log"
	"net/http"
	"os"
	"strings"
	"time"

	"github.com/guidoiaquinti/unifi-unofficial-sdk/sdks/go/core"
	"github.com/guidoiaquinti/unifi-unofficial-sdk/sdks/go/protect"
	"github.com/guidoiaquinti/unifi-unofficial-sdk/sdks/go/sitemanager"
)

type scenario struct {
	Name, Action, APIKey, BaseURL, ID string
	TimeoutMs, Retries                int
}

// traced counts requests, like a tracing tool that replaces the default transport.
type traced struct {
	http.RoundTripper
	count *int
}

func (t traced) RoundTrip(request *http.Request) (*http.Response, error) {
	*t.count++
	return t.RoundTripper.RoundTrip(request)
}

var kinds = []struct {
	target error
	name   string
}{
	{core.ErrAuthentication, "authentication"},
	{core.ErrPermission, "permission"},
	{core.ErrNotFound, "not_found"},
	{core.ErrRateLimit, "rate_limit"},
	{core.ErrServer, "server"},
	{core.ErrTimeout, "timeout"},
	{core.ErrTransport, "transport"},
	{core.ErrDecode, "decode"},
	{core.ErrPagination, "pagination"},
	{core.ErrConfiguration, "configuration"},
}

// roots holds the certificate of the mock console.
var roots = x509.NewCertPool()

func optional(text string) any {
	if text == "" {
		return nil
	}
	return text
}

func describe(err error) map[string]any {
	result := map[string]any{"kind": "api", "text": err.Error()}
	for _, kind := range kinds {
		if errors.Is(err, kind.target) {
			result["kind"] = kind.name
		}
	}
	var api *core.APIError
	if errors.As(err, &api) {
		result["status"], result["code"], result["traceId"] = api.Status, optional(api.Code), optional(api.TraceID)
		result["body"], result["retryAfter"] = api.Body, nil
		if api.RetryAfter != nil {
			result["retryAfter"] = api.RetryAfter.Seconds()
		}
	}
	return result
}

func stream(s scenario, result map[string]any, options []core.Option) error {
	client, err := protect.NewLocal(s.BaseURL, s.APIKey, options...)
	if s.Action == "stream-cloud" {
		client, err = protect.NewCloud("AB12:34", s.APIKey, options...)
	}
	if err != nil {
		return err
	}
	ids := []string{}
	defer func() { result["ids"] = ids }()
	ctx := context.Background()
	if s.Action == "stream-closed" {
		var cancel context.CancelFunc
		ctx, cancel = context.WithTimeout(ctx, 200*time.Millisecond)
		defer cancel()
	}
	for event, err := range client.Subscribe.Events(ctx) {
		if err != nil {
			return err
		}
		ids = append(ids, kindOf(event))
		if s.Action == "stream-flood" {
			time.Sleep(time.Second)
			break
		}
	}
	return nil
}

func kindOf(event any) string {
	data, _ := json.Marshal(event)
	return core.Tag(data, "type")
}

func execute(s scenario, result map[string]any) error {
	options := []core.Option{core.WithCloudURL(s.BaseURL), core.WithTimeout(time.Duration(s.TimeoutMs) * time.Millisecond),
		core.WithRetry(core.RetryPolicy{MaxRetries: 2, BaseDelay: 10 * time.Millisecond, MaxDelay: time.Second})}
	if s.Retries > 0 {
		options = append(options, core.WithRetry(core.RetryPolicy{MaxRetries: s.Retries}))
	}
	if s.Name != "replaced-transport" {
		options = append(options, core.WithRootCAs(roots))
	}
	if strings.HasPrefix(s.Name, "replaced-transport") {
		count, before := 0, http.DefaultTransport
		http.DefaultTransport = traced{before, &count}
		defer func() { http.DefaultTransport, result["traced"] = before, count }()
	}
	if strings.HasPrefix(s.Action, "stream") {
		return stream(s, result, options)
	}
	client, err := sitemanager.NewCloud(s.APIKey, options...)
	if err != nil {
		return err
	}
	transport, err := core.NewCloudTransport(s.APIKey)
	if err != nil {
		return err
	}
	result["debug"] = fmt.Sprintf("%v %+v %#v %v %+v %#v %s", client, client, client, transport, transport, *transport, transport)
	ctx := context.Background()
	switch s.Action {
	case "list":
		ids := []string{}
		defer func() { result["ids"] = ids }()
		for host, err := range client.Hosts.All(ctx, &sitemanager.HostsListParams{PageSize: core.Ptr("2")}) {
			if err != nil {
				return err
			}
			ids = append(ids, *host.ID)
		}
	case "devices":
		_, err = client.Devices.List(ctx, &sitemanager.DevicesListParams{HostIDs: []string{"a", "b&c"}})
	case "get":
		var response *sitemanager.HostResponse
		if response, err = client.Hosts.Get(ctx, s.ID); err == nil {
			result["json"] = response
		}
	case "query":
		site := &sitemanager.IspMetricsQuerySite{HostID: "h", SiteID: "s"}
		_, err = client.IspMetrics.Query(ctx, "5m", &sitemanager.IspMetricsQuery{Sites: []*sitemanager.IspMetricsQuerySite{site}})
	}
	return err
}

func main() {
	var task struct {
		CA        string
		Scenarios []scenario
	}
	if err := json.NewDecoder(os.Stdin).Decode(&task); err != nil {
		log.Fatal(err)
	}
	if pem, err := os.ReadFile(task.CA); err != nil || !roots.AppendCertsFromPEM(pem) {
		log.Fatal("no certificate: ", err)
	}
	results := map[string]map[string]any{}
	for _, s := range task.Scenarios {
		result := map[string]any{}
		if err := execute(s, result); err != nil {
			result["error"] = describe(err)
		}
		results[s.Name] = result
	}
	if err := json.NewEncoder(os.Stdout).Encode(results); err != nil {
		log.Fatal(err)
	}
}

// Code generated from the official UniFi Site Manager API v1.0.0. DO NOT EDIT.

package sitemanager

import (
	"context"
	"iter"

	"github.com/guidoiaquinti/unifi-unofficial-sdk/sdks/go/core"
)

// DevicesListParams holds the optional and query parameters of Devices.List.
type DevicesListParams struct {
	HostIDs   []string
	NextToken *string
	PageSize  *string
	Time      *string
}

// DevicesAPI groups the devices operations.
type DevicesAPI struct{ transport *core.Transport }

// List calls GET /v1/devices.
func (a *DevicesAPI) List(ctx context.Context, params *DevicesListParams) (*HostDevicesPage, error) {
	var result HostDevicesPage
	req := core.Request{Method: "GET"}
	req.Literal("/v1/devices")
	if params != nil {
		req.Query("hostIds[]", params.HostIDs)
		req.Query("nextToken", params.NextToken)
		req.Query("pageSize", params.PageSize)
		req.Query("time", params.Time)
	}
	if err := a.transport.Do(ctx, &req, &result); err != nil {
		return nil, err
	}
	return &result, nil
}

// All yields every item, requesting further pages only when they are needed.
func (a *DevicesAPI) All(ctx context.Context, params *DevicesListParams) iter.Seq2[HostDevices, error] {
	return core.IterateToken(func(cursor *string) ([]HostDevices, *string, error) {
		var p DevicesListParams
		if params != nil {
			p = *params
		}
		p.NextToken = cursor
		page, err := a.List(ctx, &p)
		if err != nil {
			return nil, nil, err
		}
		return core.Values(page.Data), page.NextToken, nil
	})
}

// HostsListParams holds the optional and query parameters of Hosts.List.
type HostsListParams struct {
	NextToken *string
	PageSize  *string
}

// HostsAPI groups the hosts operations.
type HostsAPI struct{ transport *core.Transport }

// List calls GET /v1/hosts.
func (a *HostsAPI) List(ctx context.Context, params *HostsListParams) (*HostPage, error) {
	var result HostPage
	req := core.Request{Method: "GET"}
	req.Literal("/v1/hosts")
	if params != nil {
		req.Query("nextToken", params.NextToken)
		req.Query("pageSize", params.PageSize)
	}
	if err := a.transport.Do(ctx, &req, &result); err != nil {
		return nil, err
	}
	return &result, nil
}

// All yields every item, requesting further pages only when they are needed.
func (a *HostsAPI) All(ctx context.Context, params *HostsListParams) iter.Seq2[Host, error] {
	return core.IterateToken(func(cursor *string) ([]Host, *string, error) {
		var p HostsListParams
		if params != nil {
			p = *params
		}
		p.NextToken = cursor
		page, err := a.List(ctx, &p)
		if err != nil {
			return nil, nil, err
		}
		return page.Data, page.NextToken, nil
	})
}

// Get calls GET /v1/hosts/{id}.
func (a *HostsAPI) Get(ctx context.Context, id string) (*HostResponse, error) {
	var result HostResponse
	req := core.Request{Method: "GET"}
	req.Literal("/v1/hosts/")
	req.Segment(id)
	if err := a.transport.Do(ctx, &req, &result); err != nil {
		return nil, err
	}
	return &result, nil
}

// IspMetricsGetParams holds the optional and query parameters of IspMetrics.Get.
type IspMetricsGetParams struct {
	BeginTimestamp *string
	Duration       *string
	EndTimestamp   *string
}

// IspMetricsAPI groups the isp-metrics operations.
type IspMetricsAPI struct{ transport *core.Transport }

// Get calls GET /v1/isp-metrics/{type}.
func (a *IspMetricsAPI) Get(ctx context.Context, type_ string, params *IspMetricsGetParams) (*IspMetricsResponse, error) {
	var result IspMetricsResponse
	req := core.Request{Method: "GET"}
	req.Literal("/v1/isp-metrics/")
	req.Segment(type_)
	if params != nil {
		req.Query("beginTimestamp", params.BeginTimestamp)
		req.Query("duration", params.Duration)
		req.Query("endTimestamp", params.EndTimestamp)
	}
	if err := a.transport.Do(ctx, &req, &result); err != nil {
		return nil, err
	}
	return &result, nil
}

// Query calls POST /v1/isp-metrics/{type}/query.
func (a *IspMetricsAPI) Query(ctx context.Context, type_ string, body *IspMetricsQuery) (*IspMetricsQueryResponse, error) {
	var result IspMetricsQueryResponse
	req := core.Request{Method: "POST"}
	req.Body = body
	req.Literal("/v1/isp-metrics/")
	req.Segment(type_)
	req.Literal("/query")
	if err := a.transport.Do(ctx, &req, &result); err != nil {
		return nil, err
	}
	return &result, nil
}

// SdWanConfigsAPI groups the sd-wan-configs operations.
type SdWanConfigsAPI struct{ transport *core.Transport }

// List calls GET /v1/sd-wan-configs.
func (a *SdWanConfigsAPI) List(ctx context.Context) (*SdWanConfigListResponse, error) {
	var result SdWanConfigListResponse
	req := core.Request{Method: "GET"}
	req.Literal("/v1/sd-wan-configs")
	if err := a.transport.Do(ctx, &req, &result); err != nil {
		return nil, err
	}
	return &result, nil
}

// Get calls GET /v1/sd-wan-configs/{id}.
func (a *SdWanConfigsAPI) Get(ctx context.Context, id string) (*SdWanConfigResponse, error) {
	var result SdWanConfigResponse
	req := core.Request{Method: "GET"}
	req.Literal("/v1/sd-wan-configs/")
	req.Segment(id)
	if err := a.transport.Do(ctx, &req, &result); err != nil {
		return nil, err
	}
	return &result, nil
}

// GetStatus calls GET /v1/sd-wan-configs/{id}/status.
func (a *SdWanConfigsAPI) GetStatus(ctx context.Context, id string) (*SdWanConfigStatusResponse, error) {
	var result SdWanConfigStatusResponse
	req := core.Request{Method: "GET"}
	req.Literal("/v1/sd-wan-configs/")
	req.Segment(id)
	req.Literal("/status")
	if err := a.transport.Do(ctx, &req, &result); err != nil {
		return nil, err
	}
	return &result, nil
}

// SitesListParams holds the optional and query parameters of Sites.List.
type SitesListParams struct {
	NextToken *string
	PageSize  *string
}

// SitesAPI groups the sites operations.
type SitesAPI struct{ transport *core.Transport }

// List calls GET /v1/sites.
func (a *SitesAPI) List(ctx context.Context, params *SitesListParams) (*SitePage, error) {
	var result SitePage
	req := core.Request{Method: "GET"}
	req.Literal("/v1/sites")
	if params != nil {
		req.Query("nextToken", params.NextToken)
		req.Query("pageSize", params.PageSize)
	}
	if err := a.transport.Do(ctx, &req, &result); err != nil {
		return nil, err
	}
	return &result, nil
}

// All yields every item, requesting further pages only when they are needed.
func (a *SitesAPI) All(ctx context.Context, params *SitesListParams) iter.Seq2[Site, error] {
	return core.IterateToken(func(cursor *string) ([]Site, *string, error) {
		var p SitesListParams
		if params != nil {
			p = *params
		}
		p.NextToken = cursor
		page, err := a.List(ctx, &p)
		if err != nil {
			return nil, nil, err
		}
		return core.Values(page.Data), page.NextToken, nil
	})
}

// WhoamiAPI groups the whoami operations.
type WhoamiAPI struct{ transport *core.Transport }

// Get calls GET /v1/whoami.
func (a *WhoamiAPI) Get(ctx context.Context) (*WhoamiResponse, error) {
	var result WhoamiResponse
	req := core.Request{Method: "GET"}
	req.Literal("/v1/whoami")
	if err := a.transport.Do(ctx, &req, &result); err != nil {
		return nil, err
	}
	return &result, nil
}

// API is every documented Site Manager operation, grouped by resource.
type API struct {
	Devices      *DevicesAPI
	Hosts        *HostsAPI
	IspMetrics   *IspMetricsAPI
	SdWanConfigs *SdWanConfigsAPI
	Sites        *SitesAPI
	Whoami       *WhoamiAPI
}

func newAPI(transport *core.Transport) API {
	return API{
		Devices:      &DevicesAPI{transport},
		Hosts:        &HostsAPI{transport},
		IspMetrics:   &IspMetricsAPI{transport},
		SdWanConfigs: &SdWanConfigsAPI{transport},
		Sites:        &SitesAPI{transport},
		Whoami:       &WhoamiAPI{transport},
	}
}

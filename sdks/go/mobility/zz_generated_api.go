// Code generated from the official UniFi Mobility API v1.0.0. DO NOT EDIT.

package mobility

import (
	"context"
	"iter"

	"github.com/guidoiaquinti/unifi-unofficial-sdk/sdks/go/core"
)

// AdminsAPI groups the admins operations.
type AdminsAPI struct{ transport *core.Transport }

// List calls GET /v1/mobility/workspaces/{workspaceID}/admins.
func (a *AdminsAPI) List(ctx context.Context, workspaceID string) (*AdminListResponse, error) {
	var result AdminListResponse
	req := core.Request{Method: "GET"}
	req.Literal("/v1/mobility/workspaces/")
	req.Segment(workspaceID)
	req.Literal("/admins")
	if err := a.transport.Do(ctx, &req, &result); err != nil {
		return nil, err
	}
	return &result, nil
}

// DevicesListParams holds the optional and query parameters of Devices.List.
type DevicesListParams struct {
	Limit  *int64
	Offset *int64
}

// DevicesListClientsParams holds the optional and query parameters of Devices.ListClients.
type DevicesListClientsParams struct {
	Limit  *int64
	Offset *int64
}

// DevicesAPI groups the devices operations.
type DevicesAPI struct{ transport *core.Transport }

// List calls GET /v1/mobility/workspaces/{workspaceID}/devices.
func (a *DevicesAPI) List(ctx context.Context, workspaceID string, params *DevicesListParams) (*DeviceListResponse, error) {
	var result DeviceListResponse
	req := core.Request{Method: "GET"}
	req.Literal("/v1/mobility/workspaces/")
	req.Segment(workspaceID)
	req.Literal("/devices")
	if params != nil {
		req.Query("limit", params.Limit)
		req.Query("offset", params.Offset)
	}
	if err := a.transport.Do(ctx, &req, &result); err != nil {
		return nil, err
	}
	return &result, nil
}

// All yields every item, requesting further pages only when they are needed.
func (a *DevicesAPI) All(ctx context.Context, workspaceID string, params *DevicesListParams) iter.Seq2[DeviceSummary, error] {
	return core.IterateOffset(func(cursor *int64) ([]DeviceSummary, core.Position, error) {
		var p DevicesListParams
		if params != nil {
			p = *params
		}
		if p.Limit == nil {
			p.Limit = core.Ptr[int64](200)
		}
		p.Offset = cursor
		page, err := a.List(ctx, workspaceID, &p)
		if err != nil {
			return nil, core.Position{}, err
		}
		return page.Data, core.Position{Offset: page.Offset, Total: page.Total}, nil
	})
}

// Get calls GET /v1/mobility/workspaces/{workspaceID}/devices/{deviceID}.
func (a *DevicesAPI) Get(ctx context.Context, deviceID string, workspaceID string) (*DeviceDetailResponse, error) {
	var result DeviceDetailResponse
	req := core.Request{Method: "GET"}
	req.Literal("/v1/mobility/workspaces/")
	req.Segment(workspaceID)
	req.Literal("/devices/")
	req.Segment(deviceID)
	if err := a.transport.Do(ctx, &req, &result); err != nil {
		return nil, err
	}
	return &result, nil
}

// UpdateName calls PUT /v1/mobility/workspaces/{workspaceID}/devices/{deviceID}.
func (a *DevicesAPI) UpdateName(ctx context.Context, deviceID string, workspaceID string, body UpdateDeviceNameReq) error {
	req := core.Request{Method: "PUT"}
	req.Body = body
	req.Literal("/v1/mobility/workspaces/")
	req.Segment(workspaceID)
	req.Literal("/devices/")
	req.Segment(deviceID)
	if err := a.transport.Do(ctx, &req, nil); err != nil {
		return err
	}
	return nil
}

// ListClients calls GET /v1/mobility/workspaces/{workspaceID}/devices/{deviceID}/clients.
func (a *DevicesAPI) ListClients(ctx context.Context, deviceID string, workspaceID string, params *DevicesListClientsParams) (*DeviceClientListResponse, error) {
	var result DeviceClientListResponse
	req := core.Request{Method: "GET"}
	req.Literal("/v1/mobility/workspaces/")
	req.Segment(workspaceID)
	req.Literal("/devices/")
	req.Segment(deviceID)
	req.Literal("/clients")
	if params != nil {
		req.Query("limit", params.Limit)
		req.Query("offset", params.Offset)
	}
	if err := a.transport.Do(ctx, &req, &result); err != nil {
		return nil, err
	}
	return &result, nil
}

// AllClients yields every item, requesting further pages only when they are needed.
func (a *DevicesAPI) AllClients(ctx context.Context, deviceID string, workspaceID string, params *DevicesListClientsParams) iter.Seq2[DeviceClient, error] {
	return core.IterateOffset(func(cursor *int64) ([]DeviceClient, core.Position, error) {
		var p DevicesListClientsParams
		if params != nil {
			p = *params
		}
		if p.Limit == nil {
			p.Limit = core.Ptr[int64](200)
		}
		p.Offset = cursor
		page, err := a.ListClients(ctx, deviceID, workspaceID, &p)
		if err != nil {
			return nil, core.Position{}, err
		}
		return page.Data, core.Position{Offset: page.Offset, Total: page.Total}, nil
	})
}

// UpdateNetwork calls PUT /v1/mobility/workspaces/{workspaceID}/devices/{deviceID}/network.
func (a *DevicesAPI) UpdateNetwork(ctx context.Context, deviceID string, workspaceID string, body UpdateNetworkReq) error {
	req := core.Request{Method: "PUT"}
	req.Body = body
	req.Literal("/v1/mobility/workspaces/")
	req.Segment(workspaceID)
	req.Literal("/devices/")
	req.Segment(deviceID)
	req.Literal("/network")
	if err := a.transport.Do(ctx, &req, nil); err != nil {
		return err
	}
	return nil
}

// UpdateWireless calls PUT /v1/mobility/workspaces/{workspaceID}/devices/{deviceID}/wireless.
func (a *DevicesAPI) UpdateWireless(ctx context.Context, deviceID string, workspaceID string, body UpdateWirelessReq) error {
	req := core.Request{Method: "PUT"}
	req.Body = body
	req.Literal("/v1/mobility/workspaces/")
	req.Segment(workspaceID)
	req.Literal("/devices/")
	req.Segment(deviceID)
	req.Literal("/wireless")
	if err := a.transport.Do(ctx, &req, nil); err != nil {
		return err
	}
	return nil
}

// WorkspacesAPI groups the workspaces operations.
type WorkspacesAPI struct{ transport *core.Transport }

// List calls GET /v1/mobility/workspaces.
func (a *WorkspacesAPI) List(ctx context.Context) (*WorkspaceListResponse, error) {
	var result WorkspaceListResponse
	req := core.Request{Method: "GET"}
	req.Literal("/v1/mobility/workspaces")
	if err := a.transport.Do(ctx, &req, &result); err != nil {
		return nil, err
	}
	return &result, nil
}

// API is every documented Mobility operation, grouped by resource.
type API struct {
	Admins     *AdminsAPI
	Devices    *DevicesAPI
	Workspaces *WorkspacesAPI
}

func newAPI(transport *core.Transport) API {
	return API{
		Admins:     &AdminsAPI{transport},
		Devices:    &DevicesAPI{transport},
		Workspaces: &WorkspacesAPI{transport},
	}
}

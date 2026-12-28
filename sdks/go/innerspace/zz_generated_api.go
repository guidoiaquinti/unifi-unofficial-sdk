// Code generated from the official UniFi InnerSpace API v1.3.23. DO NOT EDIT.

package innerspace

import (
	"context"

	"github.com/guidoiaquinti/unifi-unofficial-sdk/sdks/go/core"
)

// AccessPointsListParams holds the optional and query parameters of AccessPoints.List.
type AccessPointsListParams struct {
	SiteID *string
}

// AccessPointsAPI groups the access-points operations.
type AccessPointsAPI struct{ transport *core.Transport }

// List calls GET /v1/access_points.
func (a *AccessPointsAPI) List(ctx context.Context, params *AccessPointsListParams) (*AccessPointList, error) {
	var result AccessPointList
	req := core.Request{Method: "GET"}
	req.Literal("/v1/access_points")
	if params != nil {
		req.Query("siteId", params.SiteID)
	}
	if err := a.transport.Do(ctx, &req, &result); err != nil {
		return nil, err
	}
	return &result, nil
}

// AssetsAPI groups the assets operations.
type AssetsAPI struct{ transport *core.Transport }

// Get calls GET /v1/assets/{planId}/{filename}.
func (a *AssetsAPI) Get(ctx context.Context, filename string, planID string) (*core.Download, error) {
	result := new(core.Download)
	req := core.Request{Method: "GET"}
	req.Binary = true
	req.Literal("/v1/assets/")
	req.Segment(planID)
	req.Literal("/")
	req.Segment(filename)
	if err := a.transport.Do(ctx, &req, result); err != nil {
		return nil, err
	}
	return result, nil
}

// FloorPlansListParams holds the optional and query parameters of FloorPlans.List.
type FloorPlansListParams struct {
	SiteID *string
}

// FloorPlansAPI groups the floor-plans operations.
type FloorPlansAPI struct{ transport *core.Transport }

// List calls GET /v1/floor_plans.
func (a *FloorPlansAPI) List(ctx context.Context, params *FloorPlansListParams) (*FloorPlanList, error) {
	var result FloorPlanList
	req := core.Request{Method: "GET"}
	req.Literal("/v1/floor_plans")
	if params != nil {
		req.Query("siteId", params.SiteID)
	}
	if err := a.transport.Do(ctx, &req, &result); err != nil {
		return nil, err
	}
	return &result, nil
}

// InventoryGetParams holds the optional and query parameters of Inventory.Get.
type InventoryGetParams struct {
	SiteID *string
}

// InventoryAPI groups the inventory operations.
type InventoryAPI struct{ transport *core.Transport }

// Get calls GET /v1/inventory.
func (a *InventoryAPI) Get(ctx context.Context, params *InventoryGetParams) (*Inventory, error) {
	var result Inventory
	req := core.Request{Method: "GET"}
	req.Literal("/v1/inventory")
	if params != nil {
		req.Query("siteId", params.SiteID)
	}
	if err := a.transport.Do(ctx, &req, &result); err != nil {
		return nil, err
	}
	return &result, nil
}

// ProjectGetParams holds the optional and query parameters of Project.Get.
type ProjectGetParams struct {
	Mode *GetProjectMode
}

// ProjectAPI groups the project operations.
type ProjectAPI struct{ transport *core.Transport }

// Get calls GET /v1/project.
func (a *ProjectAPI) Get(ctx context.Context, params *ProjectGetParams) (*ProjectResponse, error) {
	var result ProjectResponse
	req := core.Request{Method: "GET"}
	req.Literal("/v1/project")
	if params != nil {
		req.Query("mode", params.Mode)
	}
	if err := a.transport.Do(ctx, &req, &result); err != nil {
		return nil, err
	}
	return &result, nil
}

// SwitchesListParams holds the optional and query parameters of Switches.List.
type SwitchesListParams struct {
	SiteID *string
}

// SwitchesAPI groups the switches operations.
type SwitchesAPI struct{ transport *core.Transport }

// List calls GET /v1/switches.
func (a *SwitchesAPI) List(ctx context.Context, params *SwitchesListParams) (*SwitchList, error) {
	var result SwitchList
	req := core.Request{Method: "GET"}
	req.Literal("/v1/switches")
	if params != nil {
		req.Query("siteId", params.SiteID)
	}
	if err := a.transport.Do(ctx, &req, &result); err != nil {
		return nil, err
	}
	return &result, nil
}

// API is every documented InnerSpace operation, grouped by resource.
type API struct {
	AccessPoints *AccessPointsAPI
	Assets       *AssetsAPI
	FloorPlans   *FloorPlansAPI
	Inventory    *InventoryAPI
	Project      *ProjectAPI
	Switches     *SwitchesAPI
}

func newAPI(transport *core.Transport) API {
	return API{
		AccessPoints: &AccessPointsAPI{transport},
		Assets:       &AssetsAPI{transport},
		FloorPlans:   &FloorPlansAPI{transport},
		Inventory:    &InventoryAPI{transport},
		Project:      &ProjectAPI{transport},
		Switches:     &SwitchesAPI{transport},
	}
}

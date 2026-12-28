// Code generated from the official UniFi Network API v11.1.65. DO NOT EDIT.

package network

import (
	"context"
	"iter"

	"github.com/guidoiaquinti/unifi-unofficial-sdk/sdks/go/core"
)

// AclRulesListParams holds the optional and query parameters of AclRules.List.
type AclRulesListParams struct {
	Filter *string
	Limit  *int64
	Offset *int64
}

// AclRulesAPI groups the acl-rules operations.
type AclRulesAPI struct{ transport *core.Transport }

// List calls GET /v1/sites/{siteId}/acl-rules.
func (a *AclRulesAPI) List(ctx context.Context, siteID string, params *AclRulesListParams) (*AclRulePage, error) {
	var result AclRulePage
	req := core.Request{Method: "GET"}
	req.Literal("/v1/sites/")
	req.Segment(siteID)
	req.Literal("/acl-rules")
	if params != nil {
		req.Query("filter", params.Filter)
		req.Query("limit", params.Limit)
		req.Query("offset", params.Offset)
	}
	if err := a.transport.Do(ctx, &req, &result); err != nil {
		return nil, err
	}
	return &result, nil
}

// All yields every item, requesting further pages only when they are needed.
func (a *AclRulesAPI) All(ctx context.Context, siteID string, params *AclRulesListParams) iter.Seq2[AclRuleObject, error] {
	return core.IterateOffset(func(cursor *int64) ([]AclRuleObject, core.Position, error) {
		var p AclRulesListParams
		if params != nil {
			p = *params
		}
		if p.Limit == nil {
			p.Limit = core.Ptr[int64](200)
		}
		p.Offset = cursor
		page, err := a.List(ctx, siteID, &p)
		if err != nil {
			return nil, core.Position{}, err
		}
		return page.Data, core.Position{Offset: &page.Offset, Total: &page.TotalCount}, nil
	})
}

// Create calls POST /v1/sites/{siteId}/acl-rules.
func (a *AclRulesAPI) Create(ctx context.Context, siteID string, body AclRuleUpdate) (AclRule, error) {
	var result AclRule
	req := core.Request{Method: "POST"}
	req.Body = body
	req.Literal("/v1/sites/")
	req.Segment(siteID)
	req.Literal("/acl-rules")
	if err := a.transport.Do(ctx, &req, &result); err != nil {
		return result, err
	}
	return result, nil
}

// GetOrdering calls GET /v1/sites/{siteId}/acl-rules/ordering.
func (a *AclRulesAPI) GetOrdering(ctx context.Context, siteID string) (*AclRuleOrdering, error) {
	var result AclRuleOrdering
	req := core.Request{Method: "GET"}
	req.Literal("/v1/sites/")
	req.Segment(siteID)
	req.Literal("/acl-rules/ordering")
	if err := a.transport.Do(ctx, &req, &result); err != nil {
		return nil, err
	}
	return &result, nil
}

// UpdateOrdering calls PUT /v1/sites/{siteId}/acl-rules/ordering.
func (a *AclRulesAPI) UpdateOrdering(ctx context.Context, siteID string, body AclRuleOrdering) (*AclRuleOrdering, error) {
	var result AclRuleOrdering
	req := core.Request{Method: "PUT"}
	req.Body = body
	req.Literal("/v1/sites/")
	req.Segment(siteID)
	req.Literal("/acl-rules/ordering")
	if err := a.transport.Do(ctx, &req, &result); err != nil {
		return nil, err
	}
	return &result, nil
}

// Delete calls DELETE /v1/sites/{siteId}/acl-rules/{aclRuleId}.
func (a *AclRulesAPI) Delete(ctx context.Context, aclRuleID string, siteID string) error {
	req := core.Request{Method: "DELETE"}
	req.Literal("/v1/sites/")
	req.Segment(siteID)
	req.Literal("/acl-rules/")
	req.Segment(aclRuleID)
	if err := a.transport.Do(ctx, &req, nil); err != nil {
		return err
	}
	return nil
}

// Get calls GET /v1/sites/{siteId}/acl-rules/{aclRuleId}.
func (a *AclRulesAPI) Get(ctx context.Context, aclRuleID string, siteID string) (AclRule, error) {
	var result AclRule
	req := core.Request{Method: "GET"}
	req.Literal("/v1/sites/")
	req.Segment(siteID)
	req.Literal("/acl-rules/")
	req.Segment(aclRuleID)
	if err := a.transport.Do(ctx, &req, &result); err != nil {
		return result, err
	}
	return result, nil
}

// Update calls PUT /v1/sites/{siteId}/acl-rules/{aclRuleId}.
func (a *AclRulesAPI) Update(ctx context.Context, aclRuleID string, siteID string, body AclRuleUpdate) (AclRule, error) {
	var result AclRule
	req := core.Request{Method: "PUT"}
	req.Body = body
	req.Literal("/v1/sites/")
	req.Segment(siteID)
	req.Literal("/acl-rules/")
	req.Segment(aclRuleID)
	if err := a.transport.Do(ctx, &req, &result); err != nil {
		return result, err
	}
	return result, nil
}

// ClientsListParams holds the optional and query parameters of Clients.List.
type ClientsListParams struct {
	Filter *string
	Limit  *int64
	Offset *int64
}

// ClientsAPI groups the clients operations.
type ClientsAPI struct{ transport *core.Transport }

// List calls GET /v1/sites/{siteId}/clients.
func (a *ClientsAPI) List(ctx context.Context, siteID string, params *ClientsListParams) (*ClientOverviewPage, error) {
	var result ClientOverviewPage
	req := core.Request{Method: "GET"}
	req.Literal("/v1/sites/")
	req.Segment(siteID)
	req.Literal("/clients")
	if params != nil {
		req.Query("filter", params.Filter)
		req.Query("limit", params.Limit)
		req.Query("offset", params.Offset)
	}
	if err := a.transport.Do(ctx, &req, &result); err != nil {
		return nil, err
	}
	return &result, nil
}

// All yields every item, requesting further pages only when they are needed.
func (a *ClientsAPI) All(ctx context.Context, siteID string, params *ClientsListParams) iter.Seq2[ClientOverview, error] {
	return core.IterateOffset(func(cursor *int64) ([]ClientOverview, core.Position, error) {
		var p ClientsListParams
		if params != nil {
			p = *params
		}
		if p.Limit == nil {
			p.Limit = core.Ptr[int64](200)
		}
		p.Offset = cursor
		page, err := a.List(ctx, siteID, &p)
		if err != nil {
			return nil, core.Position{}, err
		}
		return page.Data, core.Position{Offset: &page.Offset, Total: &page.TotalCount}, nil
	})
}

// Get calls GET /v1/sites/{siteId}/clients/{clientId}.
func (a *ClientsAPI) Get(ctx context.Context, clientID string, siteID string) (ClientDetails, error) {
	var result ClientDetails
	req := core.Request{Method: "GET"}
	req.Literal("/v1/sites/")
	req.Segment(siteID)
	req.Literal("/clients/")
	req.Segment(clientID)
	if err := a.transport.Do(ctx, &req, &result); err != nil {
		return result, err
	}
	return result, nil
}

// ExecuteAction calls POST /v1/sites/{siteId}/clients/{clientId}/actions.
func (a *ClientsAPI) ExecuteAction(ctx context.Context, clientID string, siteID string, body ClientActionRequest) (ClientActionResponse, error) {
	var result ClientActionResponse
	req := core.Request{Method: "POST"}
	req.Body = body
	req.Literal("/v1/sites/")
	req.Segment(siteID)
	req.Literal("/clients/")
	req.Segment(clientID)
	req.Literal("/actions")
	if err := a.transport.Do(ctx, &req, &result); err != nil {
		return result, err
	}
	return result, nil
}

// CountriesListParams holds the optional and query parameters of Countries.List.
type CountriesListParams struct {
	Filter *string
	Limit  *int64
	Offset *int64
}

// CountriesAPI groups the countries operations.
type CountriesAPI struct{ transport *core.Transport }

// List calls GET /v1/countries.
func (a *CountriesAPI) List(ctx context.Context, params *CountriesListParams) (*CountryDefinitionPage, error) {
	var result CountryDefinitionPage
	req := core.Request{Method: "GET"}
	req.Literal("/v1/countries")
	if params != nil {
		req.Query("filter", params.Filter)
		req.Query("limit", params.Limit)
		req.Query("offset", params.Offset)
	}
	if err := a.transport.Do(ctx, &req, &result); err != nil {
		return nil, err
	}
	return &result, nil
}

// All yields every item, requesting further pages only when they are needed.
func (a *CountriesAPI) All(ctx context.Context, params *CountriesListParams) iter.Seq2[CountryDefinition, error] {
	return core.IterateOffset(func(cursor *int64) ([]CountryDefinition, core.Position, error) {
		var p CountriesListParams
		if params != nil {
			p = *params
		}
		if p.Limit == nil {
			p.Limit = core.Ptr[int64](200)
		}
		p.Offset = cursor
		page, err := a.List(ctx, &p)
		if err != nil {
			return nil, core.Position{}, err
		}
		return page.Data, core.Position{Offset: &page.Offset, Total: &page.TotalCount}, nil
	})
}

// DeviceTagsListParams holds the optional and query parameters of DeviceTags.List.
type DeviceTagsListParams struct {
	Filter *string
	Limit  *int64
	Offset *int64
}

// DeviceTagsAPI groups the device-tags operations.
type DeviceTagsAPI struct{ transport *core.Transport }

// List calls GET /v1/sites/{siteId}/device-tags.
func (a *DeviceTagsAPI) List(ctx context.Context, siteID string, params *DeviceTagsListParams) (*DeviceTagPage, error) {
	var result DeviceTagPage
	req := core.Request{Method: "GET"}
	req.Literal("/v1/sites/")
	req.Segment(siteID)
	req.Literal("/device-tags")
	if params != nil {
		req.Query("filter", params.Filter)
		req.Query("limit", params.Limit)
		req.Query("offset", params.Offset)
	}
	if err := a.transport.Do(ctx, &req, &result); err != nil {
		return nil, err
	}
	return &result, nil
}

// All yields every item, requesting further pages only when they are needed.
func (a *DeviceTagsAPI) All(ctx context.Context, siteID string, params *DeviceTagsListParams) iter.Seq2[DeviceTag, error] {
	return core.IterateOffset(func(cursor *int64) ([]DeviceTag, core.Position, error) {
		var p DeviceTagsListParams
		if params != nil {
			p = *params
		}
		if p.Limit == nil {
			p.Limit = core.Ptr[int64](200)
		}
		p.Offset = cursor
		page, err := a.List(ctx, siteID, &p)
		if err != nil {
			return nil, core.Position{}, err
		}
		return page.Data, core.Position{Offset: &page.Offset, Total: &page.TotalCount}, nil
	})
}

// DevicesListParams holds the optional and query parameters of Devices.List.
type DevicesListParams struct {
	Filter *string
	Limit  *int64
	Offset *int64
}

// DevicesAPI groups the devices operations.
type DevicesAPI struct{ transport *core.Transport }

// List calls GET /v1/sites/{siteId}/devices.
func (a *DevicesAPI) List(ctx context.Context, siteID string, params *DevicesListParams) (*AdoptedDeviceOverviewPage, error) {
	var result AdoptedDeviceOverviewPage
	req := core.Request{Method: "GET"}
	req.Literal("/v1/sites/")
	req.Segment(siteID)
	req.Literal("/devices")
	if params != nil {
		req.Query("filter", params.Filter)
		req.Query("limit", params.Limit)
		req.Query("offset", params.Offset)
	}
	if err := a.transport.Do(ctx, &req, &result); err != nil {
		return nil, err
	}
	return &result, nil
}

// All yields every item, requesting further pages only when they are needed.
func (a *DevicesAPI) All(ctx context.Context, siteID string, params *DevicesListParams) iter.Seq2[AdoptedDeviceOverview, error] {
	return core.IterateOffset(func(cursor *int64) ([]AdoptedDeviceOverview, core.Position, error) {
		var p DevicesListParams
		if params != nil {
			p = *params
		}
		if p.Limit == nil {
			p.Limit = core.Ptr[int64](200)
		}
		p.Offset = cursor
		page, err := a.List(ctx, siteID, &p)
		if err != nil {
			return nil, core.Position{}, err
		}
		return page.Data, core.Position{Offset: &page.Offset, Total: &page.TotalCount}, nil
	})
}

// Adopt calls POST /v1/sites/{siteId}/devices.
func (a *DevicesAPI) Adopt(ctx context.Context, siteID string, body DeviceAdoptionRequest) (*AdoptedDeviceDetails, error) {
	var result AdoptedDeviceDetails
	req := core.Request{Method: "POST"}
	req.Body = body
	req.Literal("/v1/sites/")
	req.Segment(siteID)
	req.Literal("/devices")
	if err := a.transport.Do(ctx, &req, &result); err != nil {
		return nil, err
	}
	return &result, nil
}

// Remove calls DELETE /v1/sites/{siteId}/devices/{deviceId}.
func (a *DevicesAPI) Remove(ctx context.Context, deviceID string, siteID string) error {
	req := core.Request{Method: "DELETE"}
	req.Literal("/v1/sites/")
	req.Segment(siteID)
	req.Literal("/devices/")
	req.Segment(deviceID)
	if err := a.transport.Do(ctx, &req, nil); err != nil {
		return err
	}
	return nil
}

// Get calls GET /v1/sites/{siteId}/devices/{deviceId}.
func (a *DevicesAPI) Get(ctx context.Context, deviceID string, siteID string) (*AdoptedDeviceDetails, error) {
	var result AdoptedDeviceDetails
	req := core.Request{Method: "GET"}
	req.Literal("/v1/sites/")
	req.Segment(siteID)
	req.Literal("/devices/")
	req.Segment(deviceID)
	if err := a.transport.Do(ctx, &req, &result); err != nil {
		return nil, err
	}
	return &result, nil
}

// ExecuteAction calls POST /v1/sites/{siteId}/devices/{deviceId}/actions.
func (a *DevicesAPI) ExecuteAction(ctx context.Context, deviceID string, siteID string, body DeviceActionRequest) error {
	req := core.Request{Method: "POST"}
	req.Body = body
	req.Literal("/v1/sites/")
	req.Segment(siteID)
	req.Literal("/devices/")
	req.Segment(deviceID)
	req.Literal("/actions")
	if err := a.transport.Do(ctx, &req, nil); err != nil {
		return err
	}
	return nil
}

// ExecutePortAction calls POST /v1/sites/{siteId}/devices/{deviceId}/interfaces/ports/{portIdx}/actions.
func (a *DevicesAPI) ExecutePortAction(ctx context.Context, deviceID string, portIdx int64, siteID string, body PortActionRequest) error {
	req := core.Request{Method: "POST"}
	req.Body = body
	req.Literal("/v1/sites/")
	req.Segment(siteID)
	req.Literal("/devices/")
	req.Segment(deviceID)
	req.Literal("/interfaces/ports/")
	req.Segment(portIdx)
	req.Literal("/actions")
	if err := a.transport.Do(ctx, &req, nil); err != nil {
		return err
	}
	return nil
}

// GetLatestStatistics calls GET /v1/sites/{siteId}/devices/{deviceId}/statistics/latest.
func (a *DevicesAPI) GetLatestStatistics(ctx context.Context, deviceID string, siteID string) (*LatestStatisticsForADevice, error) {
	var result LatestStatisticsForADevice
	req := core.Request{Method: "GET"}
	req.Literal("/v1/sites/")
	req.Segment(siteID)
	req.Literal("/devices/")
	req.Segment(deviceID)
	req.Literal("/statistics/latest")
	if err := a.transport.Do(ctx, &req, &result); err != nil {
		return nil, err
	}
	return &result, nil
}

// DnsListPoliciesParams holds the optional and query parameters of Dns.ListPolicies.
type DnsListPoliciesParams struct {
	Filter *string
	Limit  *int64
	Offset *int64
}

// DnsAPI groups the dns operations.
type DnsAPI struct{ transport *core.Transport }

// ListPolicies calls GET /v1/sites/{siteId}/dns/policies.
func (a *DnsAPI) ListPolicies(ctx context.Context, siteID string, params *DnsListPoliciesParams) (*DnsPolicyPage, error) {
	var result DnsPolicyPage
	req := core.Request{Method: "GET"}
	req.Literal("/v1/sites/")
	req.Segment(siteID)
	req.Literal("/dns/policies")
	if params != nil {
		req.Query("filter", params.Filter)
		req.Query("limit", params.Limit)
		req.Query("offset", params.Offset)
	}
	if err := a.transport.Do(ctx, &req, &result); err != nil {
		return nil, err
	}
	return &result, nil
}

// AllPolicies yields every item, requesting further pages only when they are needed.
func (a *DnsAPI) AllPolicies(ctx context.Context, siteID string, params *DnsListPoliciesParams) iter.Seq2[DnsPolicy, error] {
	return core.IterateOffset(func(cursor *int64) ([]DnsPolicy, core.Position, error) {
		var p DnsListPoliciesParams
		if params != nil {
			p = *params
		}
		if p.Limit == nil {
			p.Limit = core.Ptr[int64](200)
		}
		p.Offset = cursor
		page, err := a.ListPolicies(ctx, siteID, &p)
		if err != nil {
			return nil, core.Position{}, err
		}
		return page.Data, core.Position{Offset: &page.Offset, Total: &page.TotalCount}, nil
	})
}

// CreatePolicy calls POST /v1/sites/{siteId}/dns/policies.
func (a *DnsAPI) CreatePolicy(ctx context.Context, siteID string, body CreateOrUpdateDnsPolicy) (DnsPolicy, error) {
	var result DnsPolicy
	req := core.Request{Method: "POST"}
	req.Body = body
	req.Literal("/v1/sites/")
	req.Segment(siteID)
	req.Literal("/dns/policies")
	if err := a.transport.Do(ctx, &req, &result); err != nil {
		return result, err
	}
	return result, nil
}

// DeletePolicy calls DELETE /v1/sites/{siteId}/dns/policies/{dnsPolicyId}.
func (a *DnsAPI) DeletePolicy(ctx context.Context, dnsPolicyID string, siteID string) error {
	req := core.Request{Method: "DELETE"}
	req.Literal("/v1/sites/")
	req.Segment(siteID)
	req.Literal("/dns/policies/")
	req.Segment(dnsPolicyID)
	if err := a.transport.Do(ctx, &req, nil); err != nil {
		return err
	}
	return nil
}

// GetPolicy calls GET /v1/sites/{siteId}/dns/policies/{dnsPolicyId}.
func (a *DnsAPI) GetPolicy(ctx context.Context, dnsPolicyID string, siteID string) (DnsPolicy, error) {
	var result DnsPolicy
	req := core.Request{Method: "GET"}
	req.Literal("/v1/sites/")
	req.Segment(siteID)
	req.Literal("/dns/policies/")
	req.Segment(dnsPolicyID)
	if err := a.transport.Do(ctx, &req, &result); err != nil {
		return result, err
	}
	return result, nil
}

// UpdatePolicy calls PUT /v1/sites/{siteId}/dns/policies/{dnsPolicyId}.
func (a *DnsAPI) UpdatePolicy(ctx context.Context, dnsPolicyID string, siteID string, body CreateOrUpdateDnsPolicy) (DnsPolicy, error) {
	var result DnsPolicy
	req := core.Request{Method: "PUT"}
	req.Body = body
	req.Literal("/v1/sites/")
	req.Segment(siteID)
	req.Literal("/dns/policies/")
	req.Segment(dnsPolicyID)
	if err := a.transport.Do(ctx, &req, &result); err != nil {
		return result, err
	}
	return result, nil
}

// DpiListApplicationsParams holds the optional and query parameters of Dpi.ListApplications.
type DpiListApplicationsParams struct {
	Filter *string
	Limit  *int64
	Offset *int64
}

// DpiListCategoriesParams holds the optional and query parameters of Dpi.ListCategories.
type DpiListCategoriesParams struct {
	Filter *string
	Limit  *int64
	Offset *int64
}

// DpiAPI groups the dpi operations.
type DpiAPI struct{ transport *core.Transport }

// ListApplications calls GET /v1/dpi/applications.
func (a *DpiAPI) ListApplications(ctx context.Context, params *DpiListApplicationsParams) (*DpiApplicationPage, error) {
	var result DpiApplicationPage
	req := core.Request{Method: "GET"}
	req.Literal("/v1/dpi/applications")
	if params != nil {
		req.Query("filter", params.Filter)
		req.Query("limit", params.Limit)
		req.Query("offset", params.Offset)
	}
	if err := a.transport.Do(ctx, &req, &result); err != nil {
		return nil, err
	}
	return &result, nil
}

// AllApplications yields every item, requesting further pages only when they are needed.
func (a *DpiAPI) AllApplications(ctx context.Context, params *DpiListApplicationsParams) iter.Seq2[DpiApplication, error] {
	return core.IterateOffset(func(cursor *int64) ([]DpiApplication, core.Position, error) {
		var p DpiListApplicationsParams
		if params != nil {
			p = *params
		}
		if p.Limit == nil {
			p.Limit = core.Ptr[int64](200)
		}
		p.Offset = cursor
		page, err := a.ListApplications(ctx, &p)
		if err != nil {
			return nil, core.Position{}, err
		}
		return page.Data, core.Position{Offset: &page.Offset, Total: &page.TotalCount}, nil
	})
}

// ListCategories calls GET /v1/dpi/categories.
func (a *DpiAPI) ListCategories(ctx context.Context, params *DpiListCategoriesParams) (*DpiCategoryPage, error) {
	var result DpiCategoryPage
	req := core.Request{Method: "GET"}
	req.Literal("/v1/dpi/categories")
	if params != nil {
		req.Query("filter", params.Filter)
		req.Query("limit", params.Limit)
		req.Query("offset", params.Offset)
	}
	if err := a.transport.Do(ctx, &req, &result); err != nil {
		return nil, err
	}
	return &result, nil
}

// AllCategories yields every item, requesting further pages only when they are needed.
func (a *DpiAPI) AllCategories(ctx context.Context, params *DpiListCategoriesParams) iter.Seq2[DpiCategory, error] {
	return core.IterateOffset(func(cursor *int64) ([]DpiCategory, core.Position, error) {
		var p DpiListCategoriesParams
		if params != nil {
			p = *params
		}
		if p.Limit == nil {
			p.Limit = core.Ptr[int64](200)
		}
		p.Offset = cursor
		page, err := a.ListCategories(ctx, &p)
		if err != nil {
			return nil, core.Position{}, err
		}
		return page.Data, core.Position{Offset: &page.Offset, Total: &page.TotalCount}, nil
	})
}

// FirewallListPoliciesParams holds the optional and query parameters of Firewall.ListPolicies.
type FirewallListPoliciesParams struct {
	Filter *string
	Limit  *int64
	Offset *int64
}

// FirewallGetPoliciesOrderingParams holds the optional and query parameters of Firewall.GetPoliciesOrdering.
type FirewallGetPoliciesOrderingParams struct {
	DestinationFirewallZoneID string
	SourceFirewallZoneID      string
}

// FirewallUpdatePoliciesOrderingParams holds the optional and query parameters of Firewall.UpdatePoliciesOrdering.
type FirewallUpdatePoliciesOrderingParams struct {
	DestinationFirewallZoneID string
	SourceFirewallZoneID      string
}

// FirewallListZonesParams holds the optional and query parameters of Firewall.ListZones.
type FirewallListZonesParams struct {
	Filter *string
	Limit  *int64
	Offset *int64
}

// FirewallAPI groups the firewall operations.
type FirewallAPI struct{ transport *core.Transport }

// ListPolicies calls GET /v1/sites/{siteId}/firewall/policies.
func (a *FirewallAPI) ListPolicies(ctx context.Context, siteID string, params *FirewallListPoliciesParams) (*FirewallPolicyPage, error) {
	var result FirewallPolicyPage
	req := core.Request{Method: "GET"}
	req.Literal("/v1/sites/")
	req.Segment(siteID)
	req.Literal("/firewall/policies")
	if params != nil {
		req.Query("filter", params.Filter)
		req.Query("limit", params.Limit)
		req.Query("offset", params.Offset)
	}
	if err := a.transport.Do(ctx, &req, &result); err != nil {
		return nil, err
	}
	return &result, nil
}

// AllPolicies yields every item, requesting further pages only when they are needed.
func (a *FirewallAPI) AllPolicies(ctx context.Context, siteID string, params *FirewallListPoliciesParams) iter.Seq2[FirewallPolicy, error] {
	return core.IterateOffset(func(cursor *int64) ([]FirewallPolicy, core.Position, error) {
		var p FirewallListPoliciesParams
		if params != nil {
			p = *params
		}
		if p.Limit == nil {
			p.Limit = core.Ptr[int64](200)
		}
		p.Offset = cursor
		page, err := a.ListPolicies(ctx, siteID, &p)
		if err != nil {
			return nil, core.Position{}, err
		}
		return page.Data, core.Position{Offset: &page.Offset, Total: &page.TotalCount}, nil
	})
}

// CreatePolicy calls POST /v1/sites/{siteId}/firewall/policies.
func (a *FirewallAPI) CreatePolicy(ctx context.Context, siteID string, body CreateOrUpdateFirewallPolicy) (*FirewallPolicy, error) {
	var result FirewallPolicy
	req := core.Request{Method: "POST"}
	req.Body = body
	req.Literal("/v1/sites/")
	req.Segment(siteID)
	req.Literal("/firewall/policies")
	if err := a.transport.Do(ctx, &req, &result); err != nil {
		return nil, err
	}
	return &result, nil
}

// GetPoliciesOrdering calls GET /v1/sites/{siteId}/firewall/policies/ordering.
func (a *FirewallAPI) GetPoliciesOrdering(ctx context.Context, siteID string, params *FirewallGetPoliciesOrderingParams) (*FirewallPolicyOrdering, error) {
	var result FirewallPolicyOrdering
	req := core.Request{Method: "GET"}
	req.Literal("/v1/sites/")
	req.Segment(siteID)
	req.Literal("/firewall/policies/ordering")
	if params != nil {
		req.Query("destinationFirewallZoneId", params.DestinationFirewallZoneID)
		req.Query("sourceFirewallZoneId", params.SourceFirewallZoneID)
	}
	if err := a.transport.Do(ctx, &req, &result); err != nil {
		return nil, err
	}
	return &result, nil
}

// UpdatePoliciesOrdering calls PUT /v1/sites/{siteId}/firewall/policies/ordering.
func (a *FirewallAPI) UpdatePoliciesOrdering(ctx context.Context, siteID string, body FirewallPolicyOrdering, params *FirewallUpdatePoliciesOrderingParams) (*FirewallPolicyOrdering, error) {
	var result FirewallPolicyOrdering
	req := core.Request{Method: "PUT"}
	req.Body = body
	req.Literal("/v1/sites/")
	req.Segment(siteID)
	req.Literal("/firewall/policies/ordering")
	if params != nil {
		req.Query("destinationFirewallZoneId", params.DestinationFirewallZoneID)
		req.Query("sourceFirewallZoneId", params.SourceFirewallZoneID)
	}
	if err := a.transport.Do(ctx, &req, &result); err != nil {
		return nil, err
	}
	return &result, nil
}

// DeletePolicy calls DELETE /v1/sites/{siteId}/firewall/policies/{firewallPolicyId}.
func (a *FirewallAPI) DeletePolicy(ctx context.Context, firewallPolicyID string, siteID string) error {
	req := core.Request{Method: "DELETE"}
	req.Literal("/v1/sites/")
	req.Segment(siteID)
	req.Literal("/firewall/policies/")
	req.Segment(firewallPolicyID)
	if err := a.transport.Do(ctx, &req, nil); err != nil {
		return err
	}
	return nil
}

// GetPolicy calls GET /v1/sites/{siteId}/firewall/policies/{firewallPolicyId}.
func (a *FirewallAPI) GetPolicy(ctx context.Context, firewallPolicyID string, siteID string) (*FirewallPolicy, error) {
	var result FirewallPolicy
	req := core.Request{Method: "GET"}
	req.Literal("/v1/sites/")
	req.Segment(siteID)
	req.Literal("/firewall/policies/")
	req.Segment(firewallPolicyID)
	if err := a.transport.Do(ctx, &req, &result); err != nil {
		return nil, err
	}
	return &result, nil
}

// PatchPolicy calls PATCH /v1/sites/{siteId}/firewall/policies/{firewallPolicyId}.
func (a *FirewallAPI) PatchPolicy(ctx context.Context, firewallPolicyID string, siteID string, body PatchFirewallPolicy) (*FirewallPolicy, error) {
	var result FirewallPolicy
	req := core.Request{Method: "PATCH"}
	req.Body = body
	req.Literal("/v1/sites/")
	req.Segment(siteID)
	req.Literal("/firewall/policies/")
	req.Segment(firewallPolicyID)
	if err := a.transport.Do(ctx, &req, &result); err != nil {
		return nil, err
	}
	return &result, nil
}

// UpdatePolicy calls PUT /v1/sites/{siteId}/firewall/policies/{firewallPolicyId}.
func (a *FirewallAPI) UpdatePolicy(ctx context.Context, firewallPolicyID string, siteID string, body CreateOrUpdateFirewallPolicy) (*FirewallPolicy, error) {
	var result FirewallPolicy
	req := core.Request{Method: "PUT"}
	req.Body = body
	req.Literal("/v1/sites/")
	req.Segment(siteID)
	req.Literal("/firewall/policies/")
	req.Segment(firewallPolicyID)
	if err := a.transport.Do(ctx, &req, &result); err != nil {
		return nil, err
	}
	return &result, nil
}

// ListZones calls GET /v1/sites/{siteId}/firewall/zones.
func (a *FirewallAPI) ListZones(ctx context.Context, siteID string, params *FirewallListZonesParams) (*FirewallZonesPage, error) {
	var result FirewallZonesPage
	req := core.Request{Method: "GET"}
	req.Literal("/v1/sites/")
	req.Segment(siteID)
	req.Literal("/firewall/zones")
	if params != nil {
		req.Query("filter", params.Filter)
		req.Query("limit", params.Limit)
		req.Query("offset", params.Offset)
	}
	if err := a.transport.Do(ctx, &req, &result); err != nil {
		return nil, err
	}
	return &result, nil
}

// AllZones yields every item, requesting further pages only when they are needed.
func (a *FirewallAPI) AllZones(ctx context.Context, siteID string, params *FirewallListZonesParams) iter.Seq2[FirewallZone, error] {
	return core.IterateOffset(func(cursor *int64) ([]FirewallZone, core.Position, error) {
		var p FirewallListZonesParams
		if params != nil {
			p = *params
		}
		if p.Limit == nil {
			p.Limit = core.Ptr[int64](200)
		}
		p.Offset = cursor
		page, err := a.ListZones(ctx, siteID, &p)
		if err != nil {
			return nil, core.Position{}, err
		}
		return page.Data, core.Position{Offset: &page.Offset, Total: &page.TotalCount}, nil
	})
}

// CreateZone calls POST /v1/sites/{siteId}/firewall/zones.
func (a *FirewallAPI) CreateZone(ctx context.Context, siteID string, body CreateOrUpdateFirewallZone) (*FirewallZone, error) {
	var result FirewallZone
	req := core.Request{Method: "POST"}
	req.Body = body
	req.Literal("/v1/sites/")
	req.Segment(siteID)
	req.Literal("/firewall/zones")
	if err := a.transport.Do(ctx, &req, &result); err != nil {
		return nil, err
	}
	return &result, nil
}

// DeleteZone calls DELETE /v1/sites/{siteId}/firewall/zones/{firewallZoneId}.
func (a *FirewallAPI) DeleteZone(ctx context.Context, firewallZoneID string, siteID string) error {
	req := core.Request{Method: "DELETE"}
	req.Literal("/v1/sites/")
	req.Segment(siteID)
	req.Literal("/firewall/zones/")
	req.Segment(firewallZoneID)
	if err := a.transport.Do(ctx, &req, nil); err != nil {
		return err
	}
	return nil
}

// GetZone calls GET /v1/sites/{siteId}/firewall/zones/{firewallZoneId}.
func (a *FirewallAPI) GetZone(ctx context.Context, firewallZoneID string, siteID string) (*FirewallZone, error) {
	var result FirewallZone
	req := core.Request{Method: "GET"}
	req.Literal("/v1/sites/")
	req.Segment(siteID)
	req.Literal("/firewall/zones/")
	req.Segment(firewallZoneID)
	if err := a.transport.Do(ctx, &req, &result); err != nil {
		return nil, err
	}
	return &result, nil
}

// UpdateZone calls PUT /v1/sites/{siteId}/firewall/zones/{firewallZoneId}.
func (a *FirewallAPI) UpdateZone(ctx context.Context, firewallZoneID string, siteID string, body CreateOrUpdateFirewallZone) (*FirewallZone, error) {
	var result FirewallZone
	req := core.Request{Method: "PUT"}
	req.Body = body
	req.Literal("/v1/sites/")
	req.Segment(siteID)
	req.Literal("/firewall/zones/")
	req.Segment(firewallZoneID)
	if err := a.transport.Do(ctx, &req, &result); err != nil {
		return nil, err
	}
	return &result, nil
}

// HotspotUnauthorizeGuestsParams holds the optional and query parameters of Hotspot.UnauthorizeGuests.
type HotspotUnauthorizeGuestsParams struct {
	Filter string
}

// HotspotListGuestsParams holds the optional and query parameters of Hotspot.ListGuests.
type HotspotListGuestsParams struct {
	Filter *string
	Limit  *int64
	Offset *int64
}

// HotspotDeleteVouchersParams holds the optional and query parameters of Hotspot.DeleteVouchers.
type HotspotDeleteVouchersParams struct {
	Filter string
}

// HotspotListVouchersParams holds the optional and query parameters of Hotspot.ListVouchers.
type HotspotListVouchersParams struct {
	Filter *string
	Limit  *int64
	Offset *int64
}

// HotspotAPI groups the hotspot operations.
type HotspotAPI struct{ transport *core.Transport }

// UnauthorizeGuests calls DELETE /v1/sites/{siteId}/hotspot/guests.
func (a *HotspotAPI) UnauthorizeGuests(ctx context.Context, siteID string, params *HotspotUnauthorizeGuestsParams) (*HotspotGuestUnauthorizationResult, error) {
	var result HotspotGuestUnauthorizationResult
	req := core.Request{Method: "DELETE"}
	req.Literal("/v1/sites/")
	req.Segment(siteID)
	req.Literal("/hotspot/guests")
	if params != nil {
		req.Query("filter", params.Filter)
	}
	if err := a.transport.Do(ctx, &req, &result); err != nil {
		return nil, err
	}
	return &result, nil
}

// ListGuests calls GET /v1/sites/{siteId}/hotspot/guests.
func (a *HotspotAPI) ListGuests(ctx context.Context, siteID string, params *HotspotListGuestsParams) (*HotspotGuestPage, error) {
	var result HotspotGuestPage
	req := core.Request{Method: "GET"}
	req.Literal("/v1/sites/")
	req.Segment(siteID)
	req.Literal("/hotspot/guests")
	if params != nil {
		req.Query("filter", params.Filter)
		req.Query("limit", params.Limit)
		req.Query("offset", params.Offset)
	}
	if err := a.transport.Do(ctx, &req, &result); err != nil {
		return nil, err
	}
	return &result, nil
}

// AllGuests yields every item, requesting further pages only when they are needed.
func (a *HotspotAPI) AllGuests(ctx context.Context, siteID string, params *HotspotListGuestsParams) iter.Seq2[HotspotGuest, error] {
	return core.IterateOffset(func(cursor *int64) ([]HotspotGuest, core.Position, error) {
		var p HotspotListGuestsParams
		if params != nil {
			p = *params
		}
		if p.Limit == nil {
			p.Limit = core.Ptr[int64](200)
		}
		p.Offset = cursor
		page, err := a.ListGuests(ctx, siteID, &p)
		if err != nil {
			return nil, core.Position{}, err
		}
		return page.Data, core.Position{Offset: &page.Offset, Total: &page.TotalCount}, nil
	})
}

// UnauthorizeGuest calls DELETE /v1/sites/{siteId}/hotspot/guests/{guestId}.
func (a *HotspotAPI) UnauthorizeGuest(ctx context.Context, guestID string, siteID string) (*HotspotGuestUnauthorizationResult, error) {
	var result HotspotGuestUnauthorizationResult
	req := core.Request{Method: "DELETE"}
	req.Literal("/v1/sites/")
	req.Segment(siteID)
	req.Literal("/hotspot/guests/")
	req.Segment(guestID)
	if err := a.transport.Do(ctx, &req, &result); err != nil {
		return nil, err
	}
	return &result, nil
}

// GetGuest calls GET /v1/sites/{siteId}/hotspot/guests/{guestId}.
func (a *HotspotAPI) GetGuest(ctx context.Context, guestID string, siteID string) (*HotspotGuest, error) {
	var result HotspotGuest
	req := core.Request{Method: "GET"}
	req.Literal("/v1/sites/")
	req.Segment(siteID)
	req.Literal("/hotspot/guests/")
	req.Segment(guestID)
	if err := a.transport.Do(ctx, &req, &result); err != nil {
		return nil, err
	}
	return &result, nil
}

// RevokePersonalWifiPassword calls DELETE /v1/sites/{siteId}/hotspot/guests/{guestId}/personal-wifi-password.
func (a *HotspotAPI) RevokePersonalWifiPassword(ctx context.Context, guestID string, siteID string) error {
	req := core.Request{Method: "DELETE"}
	req.Literal("/v1/sites/")
	req.Segment(siteID)
	req.Literal("/hotspot/guests/")
	req.Segment(guestID)
	req.Literal("/personal-wifi-password")
	if err := a.transport.Do(ctx, &req, nil); err != nil {
		return err
	}
	return nil
}

// IssuePersonalWifiPassword calls POST /v1/sites/{siteId}/hotspot/guests/{guestId}/personal-wifi-password.
func (a *HotspotAPI) IssuePersonalWifiPassword(ctx context.Context, guestID string, siteID string) (*HotspotGuestPersonalWifiPassword, error) {
	var result HotspotGuestPersonalWifiPassword
	req := core.Request{Method: "POST"}
	req.Literal("/v1/sites/")
	req.Segment(siteID)
	req.Literal("/hotspot/guests/")
	req.Segment(guestID)
	req.Literal("/personal-wifi-password")
	if err := a.transport.Do(ctx, &req, &result); err != nil {
		return nil, err
	}
	return &result, nil
}

// DeleteVouchers calls DELETE /v1/sites/{siteId}/hotspot/vouchers.
func (a *HotspotAPI) DeleteVouchers(ctx context.Context, siteID string, params *HotspotDeleteVouchersParams) (*VoucherDeletionResults, error) {
	var result VoucherDeletionResults
	req := core.Request{Method: "DELETE"}
	req.Literal("/v1/sites/")
	req.Segment(siteID)
	req.Literal("/hotspot/vouchers")
	if params != nil {
		req.Query("filter", params.Filter)
	}
	if err := a.transport.Do(ctx, &req, &result); err != nil {
		return nil, err
	}
	return &result, nil
}

// ListVouchers calls GET /v1/sites/{siteId}/hotspot/vouchers.
func (a *HotspotAPI) ListVouchers(ctx context.Context, siteID string, params *HotspotListVouchersParams) (*HotspotVoucherDetailPage, error) {
	var result HotspotVoucherDetailPage
	req := core.Request{Method: "GET"}
	req.Literal("/v1/sites/")
	req.Segment(siteID)
	req.Literal("/hotspot/vouchers")
	if params != nil {
		req.Query("filter", params.Filter)
		req.Query("limit", params.Limit)
		req.Query("offset", params.Offset)
	}
	if err := a.transport.Do(ctx, &req, &result); err != nil {
		return nil, err
	}
	return &result, nil
}

// AllVouchers yields every item, requesting further pages only when they are needed.
func (a *HotspotAPI) AllVouchers(ctx context.Context, siteID string, params *HotspotListVouchersParams) iter.Seq2[HotspotVoucherDetails, error] {
	return core.IterateOffset(func(cursor *int64) ([]HotspotVoucherDetails, core.Position, error) {
		var p HotspotListVouchersParams
		if params != nil {
			p = *params
		}
		if p.Limit == nil {
			p.Limit = core.Ptr[int64](1000)
		}
		p.Offset = cursor
		page, err := a.ListVouchers(ctx, siteID, &p)
		if err != nil {
			return nil, core.Position{}, err
		}
		return page.Data, core.Position{Offset: &page.Offset, Total: &page.TotalCount}, nil
	})
}

// CreateVouchers calls POST /v1/sites/{siteId}/hotspot/vouchers.
func (a *HotspotAPI) CreateVouchers(ctx context.Context, siteID string, body HotspotVoucherCreationRequest) (*VoucherCreationResult, error) {
	var result VoucherCreationResult
	req := core.Request{Method: "POST"}
	req.Body = body
	req.Literal("/v1/sites/")
	req.Segment(siteID)
	req.Literal("/hotspot/vouchers")
	if err := a.transport.Do(ctx, &req, &result); err != nil {
		return nil, err
	}
	return &result, nil
}

// DeleteVoucher calls DELETE /v1/sites/{siteId}/hotspot/vouchers/{voucherId}.
func (a *HotspotAPI) DeleteVoucher(ctx context.Context, siteID string, voucherID string) (*VoucherDeletionResults, error) {
	var result VoucherDeletionResults
	req := core.Request{Method: "DELETE"}
	req.Literal("/v1/sites/")
	req.Segment(siteID)
	req.Literal("/hotspot/vouchers/")
	req.Segment(voucherID)
	if err := a.transport.Do(ctx, &req, &result); err != nil {
		return nil, err
	}
	return &result, nil
}

// GetVoucher calls GET /v1/sites/{siteId}/hotspot/vouchers/{voucherId}.
func (a *HotspotAPI) GetVoucher(ctx context.Context, siteID string, voucherID string) (*HotspotVoucherDetails, error) {
	var result HotspotVoucherDetails
	req := core.Request{Method: "GET"}
	req.Literal("/v1/sites/")
	req.Segment(siteID)
	req.Literal("/hotspot/vouchers/")
	req.Segment(voucherID)
	if err := a.transport.Do(ctx, &req, &result); err != nil {
		return nil, err
	}
	return &result, nil
}

// InfoAPI groups the info operations.
type InfoAPI struct{ transport *core.Transport }

// Get calls GET /v1/info.
func (a *InfoAPI) Get(ctx context.Context) (*ApplicationInfo, error) {
	var result ApplicationInfo
	req := core.Request{Method: "GET"}
	req.Literal("/v1/info")
	if err := a.transport.Do(ctx, &req, &result); err != nil {
		return nil, err
	}
	return &result, nil
}

// NetworksListParams holds the optional and query parameters of Networks.List.
type NetworksListParams struct {
	Filter *string
	Limit  *int64
	Offset *int64
}

// NetworksDeleteParams holds the optional and query parameters of Networks.Delete.
type NetworksDeleteParams struct {
	Force *bool
}

// NetworksAPI groups the networks operations.
type NetworksAPI struct{ transport *core.Transport }

// List calls GET /v1/sites/{siteId}/networks.
func (a *NetworksAPI) List(ctx context.Context, siteID string, params *NetworksListParams) (*NetworkOverviewPage, error) {
	var result NetworkOverviewPage
	req := core.Request{Method: "GET"}
	req.Literal("/v1/sites/")
	req.Segment(siteID)
	req.Literal("/networks")
	if params != nil {
		req.Query("filter", params.Filter)
		req.Query("limit", params.Limit)
		req.Query("offset", params.Offset)
	}
	if err := a.transport.Do(ctx, &req, &result); err != nil {
		return nil, err
	}
	return &result, nil
}

// All yields every item, requesting further pages only when they are needed.
func (a *NetworksAPI) All(ctx context.Context, siteID string, params *NetworksListParams) iter.Seq2[NetworkOverview, error] {
	return core.IterateOffset(func(cursor *int64) ([]NetworkOverview, core.Position, error) {
		var p NetworksListParams
		if params != nil {
			p = *params
		}
		if p.Limit == nil {
			p.Limit = core.Ptr[int64](200)
		}
		p.Offset = cursor
		page, err := a.List(ctx, siteID, &p)
		if err != nil {
			return nil, core.Position{}, err
		}
		return page.Data, core.Position{Offset: &page.Offset, Total: &page.TotalCount}, nil
	})
}

// Create calls POST /v1/sites/{siteId}/networks.
func (a *NetworksAPI) Create(ctx context.Context, siteID string, body CreateOrUpdateNetwork) (NetworkDetails, error) {
	var result NetworkDetails
	req := core.Request{Method: "POST"}
	req.Body = body
	req.Literal("/v1/sites/")
	req.Segment(siteID)
	req.Literal("/networks")
	if err := a.transport.Do(ctx, &req, &result); err != nil {
		return result, err
	}
	return result, nil
}

// Delete calls DELETE /v1/sites/{siteId}/networks/{networkId}.
func (a *NetworksAPI) Delete(ctx context.Context, networkID string, siteID string, params *NetworksDeleteParams) error {
	req := core.Request{Method: "DELETE"}
	req.Literal("/v1/sites/")
	req.Segment(siteID)
	req.Literal("/networks/")
	req.Segment(networkID)
	if params != nil {
		req.Query("force", params.Force)
	}
	if err := a.transport.Do(ctx, &req, nil); err != nil {
		return err
	}
	return nil
}

// Get calls GET /v1/sites/{siteId}/networks/{networkId}.
func (a *NetworksAPI) Get(ctx context.Context, networkID string, siteID string) (NetworkDetails, error) {
	var result NetworkDetails
	req := core.Request{Method: "GET"}
	req.Literal("/v1/sites/")
	req.Segment(siteID)
	req.Literal("/networks/")
	req.Segment(networkID)
	if err := a.transport.Do(ctx, &req, &result); err != nil {
		return result, err
	}
	return result, nil
}

// Update calls PUT /v1/sites/{siteId}/networks/{networkId}.
func (a *NetworksAPI) Update(ctx context.Context, networkID string, siteID string, body CreateOrUpdateNetwork) (NetworkDetails, error) {
	var result NetworkDetails
	req := core.Request{Method: "PUT"}
	req.Body = body
	req.Literal("/v1/sites/")
	req.Segment(siteID)
	req.Literal("/networks/")
	req.Segment(networkID)
	if err := a.transport.Do(ctx, &req, &result); err != nil {
		return result, err
	}
	return result, nil
}

// GetReferences calls GET /v1/sites/{siteId}/networks/{networkId}/references.
func (a *NetworksAPI) GetReferences(ctx context.Context, networkID string, siteID string) (*NetworkReferences, error) {
	var result NetworkReferences
	req := core.Request{Method: "GET"}
	req.Literal("/v1/sites/")
	req.Segment(siteID)
	req.Literal("/networks/")
	req.Segment(networkID)
	req.Literal("/references")
	if err := a.transport.Do(ctx, &req, &result); err != nil {
		return nil, err
	}
	return &result, nil
}

// PendingDevicesListParams holds the optional and query parameters of PendingDevices.List.
type PendingDevicesListParams struct {
	Filter *string
	Limit  *int64
	Offset *int64
}

// PendingDevicesAPI groups the pending-devices operations.
type PendingDevicesAPI struct{ transport *core.Transport }

// List calls GET /v1/pending-devices.
func (a *PendingDevicesAPI) List(ctx context.Context, params *PendingDevicesListParams) (*DevicePendingAdoptionPage, error) {
	var result DevicePendingAdoptionPage
	req := core.Request{Method: "GET"}
	req.Literal("/v1/pending-devices")
	if params != nil {
		req.Query("filter", params.Filter)
		req.Query("limit", params.Limit)
		req.Query("offset", params.Offset)
	}
	if err := a.transport.Do(ctx, &req, &result); err != nil {
		return nil, err
	}
	return &result, nil
}

// All yields every item, requesting further pages only when they are needed.
func (a *PendingDevicesAPI) All(ctx context.Context, params *PendingDevicesListParams) iter.Seq2[DevicePendingAdoption, error] {
	return core.IterateOffset(func(cursor *int64) ([]DevicePendingAdoption, core.Position, error) {
		var p PendingDevicesListParams
		if params != nil {
			p = *params
		}
		if p.Limit == nil {
			p.Limit = core.Ptr[int64](200)
		}
		p.Offset = cursor
		page, err := a.List(ctx, &p)
		if err != nil {
			return nil, core.Position{}, err
		}
		return page.Data, core.Position{Offset: &page.Offset, Total: &page.TotalCount}, nil
	})
}

// RadiusListProfilesParams holds the optional and query parameters of Radius.ListProfiles.
type RadiusListProfilesParams struct {
	Filter *string
	Limit  *int64
	Offset *int64
}

// RadiusAPI groups the radius operations.
type RadiusAPI struct{ transport *core.Transport }

// ListProfiles calls GET /v1/sites/{siteId}/radius/profiles.
func (a *RadiusAPI) ListProfiles(ctx context.Context, siteID string, params *RadiusListProfilesParams) (*RadiusProfileOverviewPage, error) {
	var result RadiusProfileOverviewPage
	req := core.Request{Method: "GET"}
	req.Literal("/v1/sites/")
	req.Segment(siteID)
	req.Literal("/radius/profiles")
	if params != nil {
		req.Query("filter", params.Filter)
		req.Query("limit", params.Limit)
		req.Query("offset", params.Offset)
	}
	if err := a.transport.Do(ctx, &req, &result); err != nil {
		return nil, err
	}
	return &result, nil
}

// AllProfiles yields every item, requesting further pages only when they are needed.
func (a *RadiusAPI) AllProfiles(ctx context.Context, siteID string, params *RadiusListProfilesParams) iter.Seq2[RadiusProfileOverview, error] {
	return core.IterateOffset(func(cursor *int64) ([]RadiusProfileOverview, core.Position, error) {
		var p RadiusListProfilesParams
		if params != nil {
			p = *params
		}
		if p.Limit == nil {
			p.Limit = core.Ptr[int64](200)
		}
		p.Offset = cursor
		page, err := a.ListProfiles(ctx, siteID, &p)
		if err != nil {
			return nil, core.Position{}, err
		}
		return page.Data, core.Position{Offset: &page.Offset, Total: &page.TotalCount}, nil
	})
}

// SitesListParams holds the optional and query parameters of Sites.List.
type SitesListParams struct {
	Filter *string
	Limit  *int64
	Offset *int64
}

// SitesAPI groups the sites operations.
type SitesAPI struct{ transport *core.Transport }

// List calls GET /v1/sites.
func (a *SitesAPI) List(ctx context.Context, params *SitesListParams) (*SiteOverviewPage, error) {
	var result SiteOverviewPage
	req := core.Request{Method: "GET"}
	req.Literal("/v1/sites")
	if params != nil {
		req.Query("filter", params.Filter)
		req.Query("limit", params.Limit)
		req.Query("offset", params.Offset)
	}
	if err := a.transport.Do(ctx, &req, &result); err != nil {
		return nil, err
	}
	return &result, nil
}

// All yields every item, requesting further pages only when they are needed.
func (a *SitesAPI) All(ctx context.Context, params *SitesListParams) iter.Seq2[SiteOverview, error] {
	return core.IterateOffset(func(cursor *int64) ([]SiteOverview, core.Position, error) {
		var p SitesListParams
		if params != nil {
			p = *params
		}
		if p.Limit == nil {
			p.Limit = core.Ptr[int64](200)
		}
		p.Offset = cursor
		page, err := a.List(ctx, &p)
		if err != nil {
			return nil, core.Position{}, err
		}
		return page.Data, core.Position{Offset: &page.Offset, Total: &page.TotalCount}, nil
	})
}

// SwitchingListLagsParams holds the optional and query parameters of Switching.ListLags.
type SwitchingListLagsParams struct {
	Filter *string
	Limit  *int64
	Offset *int64
}

// SwitchingListMcLagDomainsParams holds the optional and query parameters of Switching.ListMcLagDomains.
type SwitchingListMcLagDomainsParams struct {
	Filter *string
	Limit  *int64
	Offset *int64
}

// SwitchingListSwitchStacksParams holds the optional and query parameters of Switching.ListSwitchStacks.
type SwitchingListSwitchStacksParams struct {
	Filter *string
	Limit  *int64
	Offset *int64
}

// SwitchingAPI groups the switching operations.
type SwitchingAPI struct{ transport *core.Transport }

// ListLags calls GET /v1/sites/{siteId}/switching/lags.
func (a *SwitchingAPI) ListLags(ctx context.Context, siteID string, params *SwitchingListLagsParams) (*LagPage, error) {
	var result LagPage
	req := core.Request{Method: "GET"}
	req.Literal("/v1/sites/")
	req.Segment(siteID)
	req.Literal("/switching/lags")
	if params != nil {
		req.Query("filter", params.Filter)
		req.Query("limit", params.Limit)
		req.Query("offset", params.Offset)
	}
	if err := a.transport.Do(ctx, &req, &result); err != nil {
		return nil, err
	}
	return &result, nil
}

// AllLags yields every item, requesting further pages only when they are needed.
func (a *SwitchingAPI) AllLags(ctx context.Context, siteID string, params *SwitchingListLagsParams) iter.Seq2[LagDetails, error] {
	return core.IterateOffset(func(cursor *int64) ([]LagDetails, core.Position, error) {
		var p SwitchingListLagsParams
		if params != nil {
			p = *params
		}
		if p.Limit == nil {
			p.Limit = core.Ptr[int64](200)
		}
		p.Offset = cursor
		page, err := a.ListLags(ctx, siteID, &p)
		if err != nil {
			return nil, core.Position{}, err
		}
		return page.Data, core.Position{Offset: &page.Offset, Total: &page.TotalCount}, nil
	})
}

// GetLag calls GET /v1/sites/{siteId}/switching/lags/{lagId}.
func (a *SwitchingAPI) GetLag(ctx context.Context, lagID string, siteID string) (LagDetails, error) {
	var result LagDetails
	req := core.Request{Method: "GET"}
	req.Literal("/v1/sites/")
	req.Segment(siteID)
	req.Literal("/switching/lags/")
	req.Segment(lagID)
	if err := a.transport.Do(ctx, &req, &result); err != nil {
		return result, err
	}
	return result, nil
}

// ListMcLagDomains calls GET /v1/sites/{siteId}/switching/mc-lag-domains.
func (a *SwitchingAPI) ListMcLagDomains(ctx context.Context, siteID string, params *SwitchingListMcLagDomainsParams) (*McLagDomainDtoPage, error) {
	var result McLagDomainDtoPage
	req := core.Request{Method: "GET"}
	req.Literal("/v1/sites/")
	req.Segment(siteID)
	req.Literal("/switching/mc-lag-domains")
	if params != nil {
		req.Query("filter", params.Filter)
		req.Query("limit", params.Limit)
		req.Query("offset", params.Offset)
	}
	if err := a.transport.Do(ctx, &req, &result); err != nil {
		return nil, err
	}
	return &result, nil
}

// AllMcLagDomains yields every item, requesting further pages only when they are needed.
func (a *SwitchingAPI) AllMcLagDomains(ctx context.Context, siteID string, params *SwitchingListMcLagDomainsParams) iter.Seq2[McLagDomain, error] {
	return core.IterateOffset(func(cursor *int64) ([]McLagDomain, core.Position, error) {
		var p SwitchingListMcLagDomainsParams
		if params != nil {
			p = *params
		}
		if p.Limit == nil {
			p.Limit = core.Ptr[int64](200)
		}
		p.Offset = cursor
		page, err := a.ListMcLagDomains(ctx, siteID, &p)
		if err != nil {
			return nil, core.Position{}, err
		}
		return page.Data, core.Position{Offset: &page.Offset, Total: &page.TotalCount}, nil
	})
}

// GetMcLagDomain calls GET /v1/sites/{siteId}/switching/mc-lag-domains/{mcLagDomainId}.
func (a *SwitchingAPI) GetMcLagDomain(ctx context.Context, mcLagDomainID string, siteID string) (*McLagDomain, error) {
	var result McLagDomain
	req := core.Request{Method: "GET"}
	req.Literal("/v1/sites/")
	req.Segment(siteID)
	req.Literal("/switching/mc-lag-domains/")
	req.Segment(mcLagDomainID)
	if err := a.transport.Do(ctx, &req, &result); err != nil {
		return nil, err
	}
	return &result, nil
}

// ListSwitchStacks calls GET /v1/sites/{siteId}/switching/switch-stacks.
func (a *SwitchingAPI) ListSwitchStacks(ctx context.Context, siteID string, params *SwitchingListSwitchStacksParams) (*SwitchStackDtoPage, error) {
	var result SwitchStackDtoPage
	req := core.Request{Method: "GET"}
	req.Literal("/v1/sites/")
	req.Segment(siteID)
	req.Literal("/switching/switch-stacks")
	if params != nil {
		req.Query("filter", params.Filter)
		req.Query("limit", params.Limit)
		req.Query("offset", params.Offset)
	}
	if err := a.transport.Do(ctx, &req, &result); err != nil {
		return nil, err
	}
	return &result, nil
}

// AllSwitchStacks yields every item, requesting further pages only when they are needed.
func (a *SwitchingAPI) AllSwitchStacks(ctx context.Context, siteID string, params *SwitchingListSwitchStacksParams) iter.Seq2[SwitchStack, error] {
	return core.IterateOffset(func(cursor *int64) ([]SwitchStack, core.Position, error) {
		var p SwitchingListSwitchStacksParams
		if params != nil {
			p = *params
		}
		if p.Limit == nil {
			p.Limit = core.Ptr[int64](200)
		}
		p.Offset = cursor
		page, err := a.ListSwitchStacks(ctx, siteID, &p)
		if err != nil {
			return nil, core.Position{}, err
		}
		return page.Data, core.Position{Offset: &page.Offset, Total: &page.TotalCount}, nil
	})
}

// GetSwitchStack calls GET /v1/sites/{siteId}/switching/switch-stacks/{switchStackId}.
func (a *SwitchingAPI) GetSwitchStack(ctx context.Context, siteID string, switchStackID string) (*SwitchStack, error) {
	var result SwitchStack
	req := core.Request{Method: "GET"}
	req.Literal("/v1/sites/")
	req.Segment(siteID)
	req.Literal("/switching/switch-stacks/")
	req.Segment(switchStackID)
	if err := a.transport.Do(ctx, &req, &result); err != nil {
		return nil, err
	}
	return &result, nil
}

// TrafficMatchingListsListParams holds the optional and query parameters of TrafficMatchingLists.List.
type TrafficMatchingListsListParams struct {
	Filter *string
	Limit  *int64
	Offset *int64
}

// TrafficMatchingListsAPI groups the traffic-matching-lists operations.
type TrafficMatchingListsAPI struct{ transport *core.Transport }

// List calls GET /v1/sites/{siteId}/traffic-matching-lists.
func (a *TrafficMatchingListsAPI) List(ctx context.Context, siteID string, params *TrafficMatchingListsListParams) (*TrafficMatchingListsPage, error) {
	var result TrafficMatchingListsPage
	req := core.Request{Method: "GET"}
	req.Literal("/v1/sites/")
	req.Segment(siteID)
	req.Literal("/traffic-matching-lists")
	if params != nil {
		req.Query("filter", params.Filter)
		req.Query("limit", params.Limit)
		req.Query("offset", params.Offset)
	}
	if err := a.transport.Do(ctx, &req, &result); err != nil {
		return nil, err
	}
	return &result, nil
}

// All yields every item, requesting further pages only when they are needed.
func (a *TrafficMatchingListsAPI) All(ctx context.Context, siteID string, params *TrafficMatchingListsListParams) iter.Seq2[TrafficMatchingList, error] {
	return core.IterateOffset(func(cursor *int64) ([]TrafficMatchingList, core.Position, error) {
		var p TrafficMatchingListsListParams
		if params != nil {
			p = *params
		}
		if p.Limit == nil {
			p.Limit = core.Ptr[int64](200)
		}
		p.Offset = cursor
		page, err := a.List(ctx, siteID, &p)
		if err != nil {
			return nil, core.Position{}, err
		}
		return page.Data, core.Position{Offset: &page.Offset, Total: &page.TotalCount}, nil
	})
}

// Create calls POST /v1/sites/{siteId}/traffic-matching-lists.
func (a *TrafficMatchingListsAPI) Create(ctx context.Context, siteID string, body CreateOrUpdateTrafficMatchingList) (TrafficMatchingList, error) {
	var result TrafficMatchingList
	req := core.Request{Method: "POST"}
	req.Body = body
	req.Literal("/v1/sites/")
	req.Segment(siteID)
	req.Literal("/traffic-matching-lists")
	if err := a.transport.Do(ctx, &req, &result); err != nil {
		return result, err
	}
	return result, nil
}

// Delete calls DELETE /v1/sites/{siteId}/traffic-matching-lists/{trafficMatchingListId}.
func (a *TrafficMatchingListsAPI) Delete(ctx context.Context, siteID string, trafficMatchingListID string) error {
	req := core.Request{Method: "DELETE"}
	req.Literal("/v1/sites/")
	req.Segment(siteID)
	req.Literal("/traffic-matching-lists/")
	req.Segment(trafficMatchingListID)
	if err := a.transport.Do(ctx, &req, nil); err != nil {
		return err
	}
	return nil
}

// Get calls GET /v1/sites/{siteId}/traffic-matching-lists/{trafficMatchingListId}.
func (a *TrafficMatchingListsAPI) Get(ctx context.Context, siteID string, trafficMatchingListID string) (TrafficMatchingList, error) {
	var result TrafficMatchingList
	req := core.Request{Method: "GET"}
	req.Literal("/v1/sites/")
	req.Segment(siteID)
	req.Literal("/traffic-matching-lists/")
	req.Segment(trafficMatchingListID)
	if err := a.transport.Do(ctx, &req, &result); err != nil {
		return result, err
	}
	return result, nil
}

// Update calls PUT /v1/sites/{siteId}/traffic-matching-lists/{trafficMatchingListId}.
func (a *TrafficMatchingListsAPI) Update(ctx context.Context, siteID string, trafficMatchingListID string, body CreateOrUpdateTrafficMatchingList) (TrafficMatchingList, error) {
	var result TrafficMatchingList
	req := core.Request{Method: "PUT"}
	req.Body = body
	req.Literal("/v1/sites/")
	req.Segment(siteID)
	req.Literal("/traffic-matching-lists/")
	req.Segment(trafficMatchingListID)
	if err := a.transport.Do(ctx, &req, &result); err != nil {
		return result, err
	}
	return result, nil
}

// VpnListServersParams holds the optional and query parameters of Vpn.ListServers.
type VpnListServersParams struct {
	Filter *string
	Limit  *int64
	Offset *int64
}

// VpnListSiteToSiteTunnelsParams holds the optional and query parameters of Vpn.ListSiteToSiteTunnels.
type VpnListSiteToSiteTunnelsParams struct {
	Filter *string
	Limit  *int64
	Offset *int64
}

// VpnAPI groups the vpn operations.
type VpnAPI struct{ transport *core.Transport }

// ListServers calls GET /v1/sites/{siteId}/vpn/servers.
func (a *VpnAPI) ListServers(ctx context.Context, siteID string, params *VpnListServersParams) (*VpnServerOverviewPage, error) {
	var result VpnServerOverviewPage
	req := core.Request{Method: "GET"}
	req.Literal("/v1/sites/")
	req.Segment(siteID)
	req.Literal("/vpn/servers")
	if params != nil {
		req.Query("filter", params.Filter)
		req.Query("limit", params.Limit)
		req.Query("offset", params.Offset)
	}
	if err := a.transport.Do(ctx, &req, &result); err != nil {
		return nil, err
	}
	return &result, nil
}

// AllServers yields every item, requesting further pages only when they are needed.
func (a *VpnAPI) AllServers(ctx context.Context, siteID string, params *VpnListServersParams) iter.Seq2[VpnServerOverview, error] {
	return core.IterateOffset(func(cursor *int64) ([]VpnServerOverview, core.Position, error) {
		var p VpnListServersParams
		if params != nil {
			p = *params
		}
		if p.Limit == nil {
			p.Limit = core.Ptr[int64](200)
		}
		p.Offset = cursor
		page, err := a.ListServers(ctx, siteID, &p)
		if err != nil {
			return nil, core.Position{}, err
		}
		return page.Data, core.Position{Offset: &page.Offset, Total: &page.TotalCount}, nil
	})
}

// ListSiteToSiteTunnels calls GET /v1/sites/{siteId}/vpn/site-to-site-tunnels.
func (a *VpnAPI) ListSiteToSiteTunnels(ctx context.Context, siteID string, params *VpnListSiteToSiteTunnelsParams) (*SiteToSiteVpnTunnelOverviewPage, error) {
	var result SiteToSiteVpnTunnelOverviewPage
	req := core.Request{Method: "GET"}
	req.Literal("/v1/sites/")
	req.Segment(siteID)
	req.Literal("/vpn/site-to-site-tunnels")
	if params != nil {
		req.Query("filter", params.Filter)
		req.Query("limit", params.Limit)
		req.Query("offset", params.Offset)
	}
	if err := a.transport.Do(ctx, &req, &result); err != nil {
		return nil, err
	}
	return &result, nil
}

// AllSiteToSiteTunnels yields every item, requesting further pages only when they are needed.
func (a *VpnAPI) AllSiteToSiteTunnels(ctx context.Context, siteID string, params *VpnListSiteToSiteTunnelsParams) iter.Seq2[SiteToSiteVpnTunnelOverview, error] {
	return core.IterateOffset(func(cursor *int64) ([]SiteToSiteVpnTunnelOverview, core.Position, error) {
		var p VpnListSiteToSiteTunnelsParams
		if params != nil {
			p = *params
		}
		if p.Limit == nil {
			p.Limit = core.Ptr[int64](200)
		}
		p.Offset = cursor
		page, err := a.ListSiteToSiteTunnels(ctx, siteID, &p)
		if err != nil {
			return nil, core.Position{}, err
		}
		return page.Data, core.Position{Offset: &page.Offset, Total: &page.TotalCount}, nil
	})
}

// WansListParams holds the optional and query parameters of Wans.List.
type WansListParams struct {
	Limit  *int64
	Offset *int64
}

// WansAPI groups the wans operations.
type WansAPI struct{ transport *core.Transport }

// List calls GET /v1/sites/{siteId}/wans.
func (a *WansAPI) List(ctx context.Context, siteID string, params *WansListParams) (*WanOverviewPage, error) {
	var result WanOverviewPage
	req := core.Request{Method: "GET"}
	req.Literal("/v1/sites/")
	req.Segment(siteID)
	req.Literal("/wans")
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
func (a *WansAPI) All(ctx context.Context, siteID string, params *WansListParams) iter.Seq2[WanOverview, error] {
	return core.IterateOffset(func(cursor *int64) ([]WanOverview, core.Position, error) {
		var p WansListParams
		if params != nil {
			p = *params
		}
		if p.Limit == nil {
			p.Limit = core.Ptr[int64](200)
		}
		p.Offset = cursor
		page, err := a.List(ctx, siteID, &p)
		if err != nil {
			return nil, core.Position{}, err
		}
		return page.Data, core.Position{Offset: &page.Offset, Total: &page.TotalCount}, nil
	})
}

// WifiListBroadcastsParams holds the optional and query parameters of Wifi.ListBroadcasts.
type WifiListBroadcastsParams struct {
	Filter *string
	Limit  *int64
	Offset *int64
}

// WifiDeleteBroadcastParams holds the optional and query parameters of Wifi.DeleteBroadcast.
type WifiDeleteBroadcastParams struct {
	Force *bool
}

// WifiAPI groups the wifi operations.
type WifiAPI struct{ transport *core.Transport }

// ListBroadcasts calls GET /v1/sites/{siteId}/wifi/broadcasts.
func (a *WifiAPI) ListBroadcasts(ctx context.Context, siteID string, params *WifiListBroadcastsParams) (*WifiBroadcastPage, error) {
	var result WifiBroadcastPage
	req := core.Request{Method: "GET"}
	req.Literal("/v1/sites/")
	req.Segment(siteID)
	req.Literal("/wifi/broadcasts")
	if params != nil {
		req.Query("filter", params.Filter)
		req.Query("limit", params.Limit)
		req.Query("offset", params.Offset)
	}
	if err := a.transport.Do(ctx, &req, &result); err != nil {
		return nil, err
	}
	return &result, nil
}

// AllBroadcasts yields every item, requesting further pages only when they are needed.
func (a *WifiAPI) AllBroadcasts(ctx context.Context, siteID string, params *WifiListBroadcastsParams) iter.Seq2[WifiBroadcastOverview, error] {
	return core.IterateOffset(func(cursor *int64) ([]WifiBroadcastOverview, core.Position, error) {
		var p WifiListBroadcastsParams
		if params != nil {
			p = *params
		}
		if p.Limit == nil {
			p.Limit = core.Ptr[int64](200)
		}
		p.Offset = cursor
		page, err := a.ListBroadcasts(ctx, siteID, &p)
		if err != nil {
			return nil, core.Position{}, err
		}
		return page.Data, core.Position{Offset: &page.Offset, Total: &page.TotalCount}, nil
	})
}

// CreateBroadcast calls POST /v1/sites/{siteId}/wifi/broadcasts.
func (a *WifiAPI) CreateBroadcast(ctx context.Context, siteID string, body WifiBroadcastCreateOrUpdate) (WifiBroadcastDetails, error) {
	var result WifiBroadcastDetails
	req := core.Request{Method: "POST"}
	req.Body = body
	req.Literal("/v1/sites/")
	req.Segment(siteID)
	req.Literal("/wifi/broadcasts")
	if err := a.transport.Do(ctx, &req, &result); err != nil {
		return result, err
	}
	return result, nil
}

// DeleteBroadcast calls DELETE /v1/sites/{siteId}/wifi/broadcasts/{wifiBroadcastId}.
func (a *WifiAPI) DeleteBroadcast(ctx context.Context, siteID string, wifiBroadcastID string, params *WifiDeleteBroadcastParams) error {
	req := core.Request{Method: "DELETE"}
	req.Literal("/v1/sites/")
	req.Segment(siteID)
	req.Literal("/wifi/broadcasts/")
	req.Segment(wifiBroadcastID)
	if params != nil {
		req.Query("force", params.Force)
	}
	if err := a.transport.Do(ctx, &req, nil); err != nil {
		return err
	}
	return nil
}

// GetBroadcast calls GET /v1/sites/{siteId}/wifi/broadcasts/{wifiBroadcastId}.
func (a *WifiAPI) GetBroadcast(ctx context.Context, siteID string, wifiBroadcastID string) (WifiBroadcastDetails, error) {
	var result WifiBroadcastDetails
	req := core.Request{Method: "GET"}
	req.Literal("/v1/sites/")
	req.Segment(siteID)
	req.Literal("/wifi/broadcasts/")
	req.Segment(wifiBroadcastID)
	if err := a.transport.Do(ctx, &req, &result); err != nil {
		return result, err
	}
	return result, nil
}

// UpdateBroadcast calls PUT /v1/sites/{siteId}/wifi/broadcasts/{wifiBroadcastId}.
func (a *WifiAPI) UpdateBroadcast(ctx context.Context, siteID string, wifiBroadcastID string, body WifiBroadcastCreateOrUpdate) (WifiBroadcastDetails, error) {
	var result WifiBroadcastDetails
	req := core.Request{Method: "PUT"}
	req.Body = body
	req.Literal("/v1/sites/")
	req.Segment(siteID)
	req.Literal("/wifi/broadcasts/")
	req.Segment(wifiBroadcastID)
	if err := a.transport.Do(ctx, &req, &result); err != nil {
		return result, err
	}
	return result, nil
}

// API is every documented Network operation, grouped by resource.
type API struct {
	AclRules             *AclRulesAPI
	Clients              *ClientsAPI
	Countries            *CountriesAPI
	DeviceTags           *DeviceTagsAPI
	Devices              *DevicesAPI
	Dns                  *DnsAPI
	Dpi                  *DpiAPI
	Firewall             *FirewallAPI
	Hotspot              *HotspotAPI
	Info                 *InfoAPI
	Networks             *NetworksAPI
	PendingDevices       *PendingDevicesAPI
	Radius               *RadiusAPI
	Sites                *SitesAPI
	Switching            *SwitchingAPI
	TrafficMatchingLists *TrafficMatchingListsAPI
	Vpn                  *VpnAPI
	Wans                 *WansAPI
	Wifi                 *WifiAPI
}

func newAPI(transport *core.Transport) API {
	return API{
		AclRules:             &AclRulesAPI{transport},
		Clients:              &ClientsAPI{transport},
		Countries:            &CountriesAPI{transport},
		DeviceTags:           &DeviceTagsAPI{transport},
		Devices:              &DevicesAPI{transport},
		Dns:                  &DnsAPI{transport},
		Dpi:                  &DpiAPI{transport},
		Firewall:             &FirewallAPI{transport},
		Hotspot:              &HotspotAPI{transport},
		Info:                 &InfoAPI{transport},
		Networks:             &NetworksAPI{transport},
		PendingDevices:       &PendingDevicesAPI{transport},
		Radius:               &RadiusAPI{transport},
		Sites:                &SitesAPI{transport},
		Switching:            &SwitchingAPI{transport},
		TrafficMatchingLists: &TrafficMatchingListsAPI{transport},
		Vpn:                  &VpnAPI{transport},
		Wans:                 &WansAPI{transport},
		Wifi:                 &WifiAPI{transport},
	}
}

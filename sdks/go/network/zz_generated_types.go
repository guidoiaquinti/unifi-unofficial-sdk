// Code generated from the official UniFi Network API v11.1.65. DO NOT EDIT.

package network

import (
	"encoding/json"
	"github.com/guidoiaquinti/unifi-unofficial-sdk/sdks/go/core"
)

// APIVersion is the contract version this package was generated from.
const APIVersion = "v11.1.65"

// AclRule holds one of its variants. Only Raw is set when the type is newer than this SDK.
type AclRule struct {
	IPAclRule  *IPAclRule
	MacAclRule *MacAclRule
	Raw        json.RawMessage
}

func (m *AclRule) UnmarshalJSON(data []byte) error {
	*m = AclRule{Raw: append(json.RawMessage(nil), data...)}
	switch core.Tag(data, "type") {
	case "IPV4":
		return json.Unmarshal(data, &m.IPAclRule)
	case "MAC":
		return json.Unmarshal(data, &m.MacAclRule)
	}
	return nil
}

func (m AclRule) MarshalJSON() ([]byte, error) {
	switch {
	case m.IPAclRule != nil:
		return json.Marshal(m.IPAclRule)
	case m.MacAclRule != nil:
		return json.Marshal(m.MacAclRule)
	case m.Raw != nil:
		return m.Raw, nil
	}
	return []byte("null"), nil
}

// AclRuleDeviceFilter holds one of its variants. Only Raw is set when the type is newer than this SDK.
type AclRuleDeviceFilter struct {
	AclRuleDevicesFilter *AclRuleDevicesFilter
	Raw                  json.RawMessage
}

func (m *AclRuleDeviceFilter) UnmarshalJSON(data []byte) error {
	*m = AclRuleDeviceFilter{Raw: append(json.RawMessage(nil), data...)}
	switch core.Tag(data, "type") {
	case "DEVICES":
		return json.Unmarshal(data, &m.AclRuleDevicesFilter)
	}
	return nil
}

func (m AclRuleDeviceFilter) MarshalJSON() ([]byte, error) {
	switch {
	case m.AclRuleDevicesFilter != nil:
		return json.Marshal(m.AclRuleDevicesFilter)
	case m.Raw != nil:
		return m.Raw, nil
	}
	return []byte("null"), nil
}

// AclRuleDevicesFilter is an API object.
type AclRuleDevicesFilter struct {
	DeviceIDs []string `json:"deviceIds"`
	Type      string   `json:"type"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *AclRuleDevicesFilter) UnmarshalJSON(data []byte) error {
	type plain AclRuleDevicesFilter
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m AclRuleDevicesFilter) MarshalJSON() ([]byte, error) {
	type plain AclRuleDevicesFilter
	if m.Type == "" {
		m.Type = "DEVICES"
	}
	return core.EncodeObject(plain(m), m.Extra)
}

// AclRuleObject holds one of its variants. Only Raw is set when the type is newer than this SDK.
type AclRuleObject struct {
	IPAclRule  *IPAclRule
	MacAclRule *MacAclRule
	Raw        json.RawMessage
}

func (m *AclRuleObject) UnmarshalJSON(data []byte) error {
	*m = AclRuleObject{Raw: append(json.RawMessage(nil), data...)}
	switch core.Tag(data, "type") {
	case "IPV4":
		return json.Unmarshal(data, &m.IPAclRule)
	case "MAC":
		return json.Unmarshal(data, &m.MacAclRule)
	}
	return nil
}

func (m AclRuleObject) MarshalJSON() ([]byte, error) {
	switch {
	case m.IPAclRule != nil:
		return json.Marshal(m.IPAclRule)
	case m.MacAclRule != nil:
		return json.Marshal(m.MacAclRule)
	case m.Raw != nil:
		return m.Raw, nil
	}
	return []byte("null"), nil
}

// AclRuleObjectAction lists the known values. Newer values are kept as they are.
type AclRuleObjectAction string

const (
	AclRuleObjectActionAllow AclRuleObjectAction = "ALLOW"
	AclRuleObjectActionBlock AclRuleObjectAction = "BLOCK"
)

// AclRuleOrdering is an API object.
type AclRuleOrdering struct {
	OrderedAclRuleIDs []string `json:"orderedAclRuleIds"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *AclRuleOrdering) UnmarshalJSON(data []byte) error {
	type plain AclRuleOrdering
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m AclRuleOrdering) MarshalJSON() ([]byte, error) {
	type plain AclRuleOrdering
	return core.EncodeObject(plain(m), m.Extra)
}

// AclRulePage is an API object.
type AclRulePage struct {
	Count      int64           `json:"count"`
	Data       []AclRuleObject `json:"data"`
	Limit      int64           `json:"limit"`
	Offset     int64           `json:"offset"`
	TotalCount int64           `json:"totalCount"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *AclRulePage) UnmarshalJSON(data []byte) error {
	type plain AclRulePage
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m AclRulePage) MarshalJSON() ([]byte, error) {
	type plain AclRulePage
	return core.EncodeObject(plain(m), m.Extra)
}

// AclRuleUpdate holds one of its variants. Only Raw is set when the type is newer than this SDK.
type AclRuleUpdate struct {
	IPAclRuleCreateUpdate  *IPAclRuleCreateUpdate
	MacAclRuleCreateUpdate *MacAclRuleCreateUpdate
	Raw                    json.RawMessage
}

func (m *AclRuleUpdate) UnmarshalJSON(data []byte) error {
	*m = AclRuleUpdate{Raw: append(json.RawMessage(nil), data...)}
	switch core.Tag(data, "type") {
	case "IPV4":
		return json.Unmarshal(data, &m.IPAclRuleCreateUpdate)
	case "MAC":
		return json.Unmarshal(data, &m.MacAclRuleCreateUpdate)
	}
	return nil
}

func (m AclRuleUpdate) MarshalJSON() ([]byte, error) {
	switch {
	case m.IPAclRuleCreateUpdate != nil:
		return json.Marshal(m.IPAclRuleCreateUpdate)
	case m.MacAclRuleCreateUpdate != nil:
		return json.Marshal(m.MacAclRuleCreateUpdate)
	case m.Raw != nil:
		return m.Raw, nil
	}
	return []byte("null"), nil
}

// AclRuleUpdateAction lists the known values. Newer values are kept as they are.
type AclRuleUpdateAction string

const (
	AclRuleUpdateActionAllow AclRuleUpdateAction = "ALLOW"
	AclRuleUpdateActionBlock AclRuleUpdateAction = "BLOCK"
)

// AddressIpv4Matching is an API object.
type AddressIpv4Matching struct {
	Type  string `json:"type"`
	Value string `json:"value"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *AddressIpv4Matching) UnmarshalJSON(data []byte) error {
	type plain AddressIpv4Matching
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m AddressIpv4Matching) MarshalJSON() ([]byte, error) {
	type plain AddressIpv4Matching
	if m.Type == "" {
		m.Type = "IP_ADDRESS"
	}
	return core.EncodeObject(plain(m), m.Extra)
}

// AddressIpv6Matching is an API object.
type AddressIpv6Matching struct {
	Type  string `json:"type"`
	Value string `json:"value"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *AddressIpv6Matching) UnmarshalJSON(data []byte) error {
	type plain AddressIpv6Matching
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m AddressIpv6Matching) MarshalJSON() ([]byte, error) {
	type plain AddressIpv6Matching
	if m.Type == "" {
		m.Type = "IP_ADDRESS"
	}
	return core.EncodeObject(plain(m), m.Extra)
}

// AddressRangeIpv4Matching is an API object.
type AddressRangeIpv4Matching struct {
	Start string `json:"start"`
	Stop  string `json:"stop"`
	Type  string `json:"type"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *AddressRangeIpv4Matching) UnmarshalJSON(data []byte) error {
	type plain AddressRangeIpv4Matching
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m AddressRangeIpv4Matching) MarshalJSON() ([]byte, error) {
	type plain AddressRangeIpv4Matching
	if m.Type == "" {
		m.Type = "IP_ADDRESS_RANGE"
	}
	return core.EncodeObject(plain(m), m.Extra)
}

// AdoptedDeviceDetails is an API object.
type AdoptedDeviceDetails struct {
	AdoptedAt         *string                        `json:"adoptedAt,omitzero"`
	ConfigurationID   string                         `json:"configurationId"`
	Features          DeviceFeatures                 `json:"features"`
	FirmwareUpdatable bool                           `json:"firmwareUpdatable"`
	FirmwareVersion   *string                        `json:"firmwareVersion,omitzero"`
	ID                string                         `json:"id"`
	Interfaces        DevicePhysicalInterfaces       `json:"interfaces"`
	IPAddress         string                         `json:"ipAddress"`
	MacAddress        string                         `json:"macAddress"`
	Model             string                         `json:"model"`
	Name              string                         `json:"name"`
	ProvisionedAt     *string                        `json:"provisionedAt,omitzero"`
	State             AdoptedDeviceDetailsState      `json:"state"`
	Supported         bool                           `json:"supported"`
	Uplink            *DeviceUplinkInterfaceOverview `json:"uplink,omitzero"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *AdoptedDeviceDetails) UnmarshalJSON(data []byte) error {
	type plain AdoptedDeviceDetails
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m AdoptedDeviceDetails) MarshalJSON() ([]byte, error) {
	type plain AdoptedDeviceDetails
	return core.EncodeObject(plain(m), m.Extra)
}

// AdoptedDeviceDetailsState lists the known values. Newer values are kept as they are.
type AdoptedDeviceDetailsState string

const (
	AdoptedDeviceDetailsStateOnline                AdoptedDeviceDetailsState = "ONLINE"
	AdoptedDeviceDetailsStateOffline               AdoptedDeviceDetailsState = "OFFLINE"
	AdoptedDeviceDetailsStatePendingAdoption       AdoptedDeviceDetailsState = "PENDING_ADOPTION"
	AdoptedDeviceDetailsStateUpdating              AdoptedDeviceDetailsState = "UPDATING"
	AdoptedDeviceDetailsStateGettingReady          AdoptedDeviceDetailsState = "GETTING_READY"
	AdoptedDeviceDetailsStateAdopting              AdoptedDeviceDetailsState = "ADOPTING"
	AdoptedDeviceDetailsStateDeleting              AdoptedDeviceDetailsState = "DELETING"
	AdoptedDeviceDetailsStateConnectionInterrupted AdoptedDeviceDetailsState = "CONNECTION_INTERRUPTED"
	AdoptedDeviceDetailsStateIsolated              AdoptedDeviceDetailsState = "ISOLATED"
	AdoptedDeviceDetailsStateU5GIncorrectTopology  AdoptedDeviceDetailsState = "U5G_INCORRECT_TOPOLOGY"
)

// AdoptedDeviceOverview is an API object.
type AdoptedDeviceOverview struct {
	Features          []AdoptedDeviceOverviewFeature   `json:"features"`
	FirmwareUpdatable bool                             `json:"firmwareUpdatable"`
	FirmwareVersion   *string                          `json:"firmwareVersion,omitzero"`
	ID                string                           `json:"id"`
	Interfaces        []AdoptedDeviceOverviewInterface `json:"interfaces"`
	IPAddress         string                           `json:"ipAddress"`
	MacAddress        string                           `json:"macAddress"`
	Model             string                           `json:"model"`
	Name              string                           `json:"name"`
	State             AdoptedDeviceOverviewState       `json:"state"`
	Supported         bool                             `json:"supported"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *AdoptedDeviceOverview) UnmarshalJSON(data []byte) error {
	type plain AdoptedDeviceOverview
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m AdoptedDeviceOverview) MarshalJSON() ([]byte, error) {
	type plain AdoptedDeviceOverview
	return core.EncodeObject(plain(m), m.Extra)
}

// AdoptedDeviceOverviewFeature lists the known values. Newer values are kept as they are.
type AdoptedDeviceOverviewFeature string

const (
	AdoptedDeviceOverviewFeatureSwitching   AdoptedDeviceOverviewFeature = "switching"
	AdoptedDeviceOverviewFeatureAccessPoint AdoptedDeviceOverviewFeature = "accessPoint"
	AdoptedDeviceOverviewFeatureGateway     AdoptedDeviceOverviewFeature = "gateway"
)

// AdoptedDeviceOverviewInterface lists the known values. Newer values are kept as they are.
type AdoptedDeviceOverviewInterface string

const (
	AdoptedDeviceOverviewInterfacePorts  AdoptedDeviceOverviewInterface = "ports"
	AdoptedDeviceOverviewInterfaceRadios AdoptedDeviceOverviewInterface = "radios"
)

// AdoptedDeviceOverviewPage is an API object.
type AdoptedDeviceOverviewPage struct {
	Count      int64                   `json:"count"`
	Data       []AdoptedDeviceOverview `json:"data"`
	Limit      int64                   `json:"limit"`
	Offset     int64                   `json:"offset"`
	TotalCount int64                   `json:"totalCount"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *AdoptedDeviceOverviewPage) UnmarshalJSON(data []byte) error {
	type plain AdoptedDeviceOverviewPage
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m AdoptedDeviceOverviewPage) MarshalJSON() ([]byte, error) {
	type plain AdoptedDeviceOverviewPage
	return core.EncodeObject(plain(m), m.Extra)
}

// AdoptedDeviceOverviewState lists the known values. Newer values are kept as they are.
type AdoptedDeviceOverviewState string

const (
	AdoptedDeviceOverviewStateOnline                AdoptedDeviceOverviewState = "ONLINE"
	AdoptedDeviceOverviewStateOffline               AdoptedDeviceOverviewState = "OFFLINE"
	AdoptedDeviceOverviewStatePendingAdoption       AdoptedDeviceOverviewState = "PENDING_ADOPTION"
	AdoptedDeviceOverviewStateUpdating              AdoptedDeviceOverviewState = "UPDATING"
	AdoptedDeviceOverviewStateGettingReady          AdoptedDeviceOverviewState = "GETTING_READY"
	AdoptedDeviceOverviewStateAdopting              AdoptedDeviceOverviewState = "ADOPTING"
	AdoptedDeviceOverviewStateDeleting              AdoptedDeviceOverviewState = "DELETING"
	AdoptedDeviceOverviewStateConnectionInterrupted AdoptedDeviceOverviewState = "CONNECTION_INTERRUPTED"
	AdoptedDeviceOverviewStateIsolated              AdoptedDeviceOverviewState = "ISOLATED"
	AdoptedDeviceOverviewStateU5GIncorrectTopology  AdoptedDeviceOverviewState = "U5G_INCORRECT_TOPOLOGY"
)

// ApplicationInfo is an API object.
type ApplicationInfo struct {
	ApplicationVersion string `json:"applicationVersion"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *ApplicationInfo) UnmarshalJSON(data []byte) error {
	type plain ApplicationInfo
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m ApplicationInfo) MarshalJSON() ([]byte, error) {
	type plain ApplicationInfo
	return core.EncodeObject(plain(m), m.Extra)
}

// BlackoutScheduleConfigurationPerDay holds one of its variants. Only Raw is set when the type is newer than this SDK.
type BlackoutScheduleConfigurationPerDay struct {
	WifiBlackoutScheduleConfigurationPerAllDay           *WifiBlackoutScheduleConfigurationPerAllDay
	WifiBlackoutScheduleConfigurationPerDayWithTimeRange *WifiBlackoutScheduleConfigurationPerDayWithTimeRange
	Raw                                                  json.RawMessage
}

func (m *BlackoutScheduleConfigurationPerDay) UnmarshalJSON(data []byte) error {
	*m = BlackoutScheduleConfigurationPerDay{Raw: append(json.RawMessage(nil), data...)}
	switch core.Tag(data, "type") {
	case "ALL_DAY":
		return json.Unmarshal(data, &m.WifiBlackoutScheduleConfigurationPerAllDay)
	case "TIME_RANGE":
		return json.Unmarshal(data, &m.WifiBlackoutScheduleConfigurationPerDayWithTimeRange)
	}
	return nil
}

func (m BlackoutScheduleConfigurationPerDay) MarshalJSON() ([]byte, error) {
	switch {
	case m.WifiBlackoutScheduleConfigurationPerAllDay != nil:
		return json.Marshal(m.WifiBlackoutScheduleConfigurationPerAllDay)
	case m.WifiBlackoutScheduleConfigurationPerDayWithTimeRange != nil:
		return json.Marshal(m.WifiBlackoutScheduleConfigurationPerDayWithTimeRange)
	case m.Raw != nil:
		return m.Raw, nil
	}
	return []byte("null"), nil
}

// BlackoutScheduleConfigurationPerDayDay lists the known values. Newer values are kept as they are.
type BlackoutScheduleConfigurationPerDayDay string

const (
	BlackoutScheduleConfigurationPerDayDaySun BlackoutScheduleConfigurationPerDayDay = "SUN"
	BlackoutScheduleConfigurationPerDayDayMon BlackoutScheduleConfigurationPerDayDay = "MON"
	BlackoutScheduleConfigurationPerDayDayTue BlackoutScheduleConfigurationPerDayDay = "TUE"
	BlackoutScheduleConfigurationPerDayDayWed BlackoutScheduleConfigurationPerDayDay = "WED"
	BlackoutScheduleConfigurationPerDayDayThu BlackoutScheduleConfigurationPerDayDay = "THU"
	BlackoutScheduleConfigurationPerDayDayFri BlackoutScheduleConfigurationPerDayDay = "FRI"
	BlackoutScheduleConfigurationPerDayDaySat BlackoutScheduleConfigurationPerDayDay = "SAT"
)

// BroadcastingDeviceFilter holds one of its variants. Only Raw is set when the type is newer than this SDK.
type BroadcastingDeviceFilter struct {
	WifiDeviceTagsFilter *WifiDeviceTagsFilter
	WifiDevicesFilter    *WifiDevicesFilter
	Raw                  json.RawMessage
}

func (m *BroadcastingDeviceFilter) UnmarshalJSON(data []byte) error {
	*m = BroadcastingDeviceFilter{Raw: append(json.RawMessage(nil), data...)}
	switch core.Tag(data, "type") {
	case "DEVICE_TAGS":
		return json.Unmarshal(data, &m.WifiDeviceTagsFilter)
	case "DEVICES":
		return json.Unmarshal(data, &m.WifiDevicesFilter)
	}
	return nil
}

func (m BroadcastingDeviceFilter) MarshalJSON() ([]byte, error) {
	switch {
	case m.WifiDeviceTagsFilter != nil:
		return json.Marshal(m.WifiDeviceTagsFilter)
	case m.WifiDevicesFilter != nil:
		return json.Marshal(m.WifiDevicesFilter)
	case m.Raw != nil:
		return m.Raw, nil
	}
	return []byte("null"), nil
}

// ClientActionRequest holds one of its variants. Only Raw is set when the type is newer than this SDK.
type ClientActionRequest struct {
	GuestAccessAuthorizationRequest   *GuestAccessAuthorizationRequest
	GuestAccessUnauthorizationRequest *GuestAccessUnauthorizationRequest
	Raw                               json.RawMessage
}

func (m *ClientActionRequest) UnmarshalJSON(data []byte) error {
	*m = ClientActionRequest{Raw: append(json.RawMessage(nil), data...)}
	switch core.Tag(data, "action") {
	case "AUTHORIZE_GUEST_ACCESS":
		return json.Unmarshal(data, &m.GuestAccessAuthorizationRequest)
	case "UNAUTHORIZE_GUEST_ACCESS":
		return json.Unmarshal(data, &m.GuestAccessUnauthorizationRequest)
	}
	return nil
}

func (m ClientActionRequest) MarshalJSON() ([]byte, error) {
	switch {
	case m.GuestAccessAuthorizationRequest != nil:
		return json.Marshal(m.GuestAccessAuthorizationRequest)
	case m.GuestAccessUnauthorizationRequest != nil:
		return json.Marshal(m.GuestAccessUnauthorizationRequest)
	case m.Raw != nil:
		return m.Raw, nil
	}
	return []byte("null"), nil
}

// ClientActionResponse holds one of its variants. Only Raw is set when the type is newer than this SDK.
type ClientActionResponse struct {
	GuestAccessAuthorizationResponse   *GuestAccessAuthorizationResponse
	GuestAccessUnauthorizationResponse *GuestAccessUnauthorizationResponse
	Raw                                json.RawMessage
}

func (m *ClientActionResponse) UnmarshalJSON(data []byte) error {
	*m = ClientActionResponse{Raw: append(json.RawMessage(nil), data...)}
	switch core.Tag(data, "action") {
	case "AUTHORIZE_GUEST_ACCESS":
		return json.Unmarshal(data, &m.GuestAccessAuthorizationResponse)
	case "UNAUTHORIZE_GUEST_ACCESS":
		return json.Unmarshal(data, &m.GuestAccessUnauthorizationResponse)
	}
	return nil
}

func (m ClientActionResponse) MarshalJSON() ([]byte, error) {
	switch {
	case m.GuestAccessAuthorizationResponse != nil:
		return json.Marshal(m.GuestAccessAuthorizationResponse)
	case m.GuestAccessUnauthorizationResponse != nil:
		return json.Marshal(m.GuestAccessUnauthorizationResponse)
	case m.Raw != nil:
		return m.Raw, nil
	}
	return []byte("null"), nil
}

// ClientDetails holds one of its variants. Only Raw is set when the type is newer than this SDK.
type ClientDetails struct {
	TeleportClientConnectionDetails *TeleportClientConnectionDetails
	VpnClientConnectionDetails      *VpnClientConnectionDetails
	WiredClientDetails              *WiredClientDetails
	WirelessClientDetails           *WirelessClientDetails
	Raw                             json.RawMessage
}

func (m *ClientDetails) UnmarshalJSON(data []byte) error {
	*m = ClientDetails{Raw: append(json.RawMessage(nil), data...)}
	switch core.Tag(data, "type") {
	case "TELEPORT":
		return json.Unmarshal(data, &m.TeleportClientConnectionDetails)
	case "VPN":
		return json.Unmarshal(data, &m.VpnClientConnectionDetails)
	case "WIRED":
		return json.Unmarshal(data, &m.WiredClientDetails)
	case "WIRELESS":
		return json.Unmarshal(data, &m.WirelessClientDetails)
	}
	return nil
}

func (m ClientDetails) MarshalJSON() ([]byte, error) {
	switch {
	case m.TeleportClientConnectionDetails != nil:
		return json.Marshal(m.TeleportClientConnectionDetails)
	case m.VpnClientConnectionDetails != nil:
		return json.Marshal(m.VpnClientConnectionDetails)
	case m.WiredClientDetails != nil:
		return json.Marshal(m.WiredClientDetails)
	case m.WirelessClientDetails != nil:
		return json.Marshal(m.WirelessClientDetails)
	case m.Raw != nil:
		return m.Raw, nil
	}
	return []byte("null"), nil
}

// ClientOverview holds one of its variants. Only Raw is set when the type is newer than this SDK.
type ClientOverview struct {
	TeleportClientConnectionOverview *TeleportClientConnectionOverview
	VpnClientConnectionOverview      *VpnClientConnectionOverview
	WiredClientOverview              *WiredClientOverview
	WirelessClientOverview           *WirelessClientOverview
	Raw                              json.RawMessage
}

func (m *ClientOverview) UnmarshalJSON(data []byte) error {
	*m = ClientOverview{Raw: append(json.RawMessage(nil), data...)}
	switch core.Tag(data, "type") {
	case "TELEPORT":
		return json.Unmarshal(data, &m.TeleportClientConnectionOverview)
	case "VPN":
		return json.Unmarshal(data, &m.VpnClientConnectionOverview)
	case "WIRED":
		return json.Unmarshal(data, &m.WiredClientOverview)
	case "WIRELESS":
		return json.Unmarshal(data, &m.WirelessClientOverview)
	}
	return nil
}

func (m ClientOverview) MarshalJSON() ([]byte, error) {
	switch {
	case m.TeleportClientConnectionOverview != nil:
		return json.Marshal(m.TeleportClientConnectionOverview)
	case m.VpnClientConnectionOverview != nil:
		return json.Marshal(m.VpnClientConnectionOverview)
	case m.WiredClientOverview != nil:
		return json.Marshal(m.WiredClientOverview)
	case m.WirelessClientOverview != nil:
		return json.Marshal(m.WirelessClientOverview)
	case m.Raw != nil:
		return m.Raw, nil
	}
	return []byte("null"), nil
}

// ClientOverviewPage is an API object.
type ClientOverviewPage struct {
	Count      int64            `json:"count"`
	Data       []ClientOverview `json:"data"`
	Limit      int64            `json:"limit"`
	Offset     int64            `json:"offset"`
	TotalCount int64            `json:"totalCount"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *ClientOverviewPage) UnmarshalJSON(data []byte) error {
	type plain ClientOverviewPage
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m ClientOverviewPage) MarshalJSON() ([]byte, error) {
	type plain ClientOverviewPage
	return core.EncodeObject(plain(m), m.Extra)
}

// CountryDefinition is an API object.
type CountryDefinition struct {
	Code string `json:"code"`
	Name string `json:"name"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *CountryDefinition) UnmarshalJSON(data []byte) error {
	type plain CountryDefinition
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m CountryDefinition) MarshalJSON() ([]byte, error) {
	type plain CountryDefinition
	return core.EncodeObject(plain(m), m.Extra)
}

// CountryDefinitionPage is an API object.
type CountryDefinitionPage struct {
	Count      int64               `json:"count"`
	Data       []CountryDefinition `json:"data"`
	Limit      int64               `json:"limit"`
	Offset     int64               `json:"offset"`
	TotalCount int64               `json:"totalCount"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *CountryDefinitionPage) UnmarshalJSON(data []byte) error {
	type plain CountryDefinitionPage
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m CountryDefinitionPage) MarshalJSON() ([]byte, error) {
	type plain CountryDefinitionPage
	return core.EncodeObject(plain(m), m.Extra)
}

// CreateOrUpdateDnsPolicy holds one of its variants. Only Raw is set when the type is newer than this SDK.
type CreateOrUpdateDnsPolicy struct {
	DnsARecordCreateUpdate             *DnsARecordCreateUpdate
	DnsAaaaRecordCreateUpdate          *DnsAaaaRecordCreateUpdate
	DnsCnameRecordCreateUpdate         *DnsCnameRecordCreateUpdate
	DnsForwardDomainPolicyCreateUpdate *DnsForwardDomainPolicyCreateUpdate
	DnsMxRecordCreateUpdate            *DnsMxRecordCreateUpdate
	DnsSrvRecordCreateUpdate           *DnsSrvRecordCreateUpdate
	DnsTxtRecordCreateUpdate           *DnsTxtRecordCreateUpdate
	Raw                                json.RawMessage
}

func (m *CreateOrUpdateDnsPolicy) UnmarshalJSON(data []byte) error {
	*m = CreateOrUpdateDnsPolicy{Raw: append(json.RawMessage(nil), data...)}
	switch core.Tag(data, "type") {
	case "A_RECORD":
		return json.Unmarshal(data, &m.DnsARecordCreateUpdate)
	case "AAAA_RECORD":
		return json.Unmarshal(data, &m.DnsAaaaRecordCreateUpdate)
	case "CNAME_RECORD":
		return json.Unmarshal(data, &m.DnsCnameRecordCreateUpdate)
	case "FORWARD_DOMAIN":
		return json.Unmarshal(data, &m.DnsForwardDomainPolicyCreateUpdate)
	case "MX_RECORD":
		return json.Unmarshal(data, &m.DnsMxRecordCreateUpdate)
	case "SRV_RECORD":
		return json.Unmarshal(data, &m.DnsSrvRecordCreateUpdate)
	case "TXT_RECORD":
		return json.Unmarshal(data, &m.DnsTxtRecordCreateUpdate)
	}
	return nil
}

func (m CreateOrUpdateDnsPolicy) MarshalJSON() ([]byte, error) {
	switch {
	case m.DnsARecordCreateUpdate != nil:
		return json.Marshal(m.DnsARecordCreateUpdate)
	case m.DnsAaaaRecordCreateUpdate != nil:
		return json.Marshal(m.DnsAaaaRecordCreateUpdate)
	case m.DnsCnameRecordCreateUpdate != nil:
		return json.Marshal(m.DnsCnameRecordCreateUpdate)
	case m.DnsForwardDomainPolicyCreateUpdate != nil:
		return json.Marshal(m.DnsForwardDomainPolicyCreateUpdate)
	case m.DnsMxRecordCreateUpdate != nil:
		return json.Marshal(m.DnsMxRecordCreateUpdate)
	case m.DnsSrvRecordCreateUpdate != nil:
		return json.Marshal(m.DnsSrvRecordCreateUpdate)
	case m.DnsTxtRecordCreateUpdate != nil:
		return json.Marshal(m.DnsTxtRecordCreateUpdate)
	case m.Raw != nil:
		return m.Raw, nil
	}
	return []byte("null"), nil
}

// CreateOrUpdateFirewallPolicy is an API object.
type CreateOrUpdateFirewallPolicy struct {
	Action                FirewallPolicyAction                                `json:"action"`
	ConnectionStateFilter []CreateOrUpdateFirewallPolicyConnectionStateFilter `json:"connectionStateFilter,omitzero"`
	Description           *string                                             `json:"description,omitzero"`
	Destination           FirewallPolicyDestination                           `json:"destination"`
	Enabled               bool                                                `json:"enabled"`
	IPProtocolScope       FirewallPolicyIPProtocolScope                       `json:"ipProtocolScope"`
	IpsecFilter           *CreateOrUpdateFirewallPolicyIpsecFilter            `json:"ipsecFilter,omitzero"`
	LoggingEnabled        bool                                                `json:"loggingEnabled"`
	Name                  string                                              `json:"name"`
	ReportFlowEnabled     *bool                                               `json:"reportFlowEnabled,omitzero"`
	Schedule              *FirewallSchedule                                   `json:"schedule,omitzero"`
	Source                FirewallPolicySource                                `json:"source"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *CreateOrUpdateFirewallPolicy) UnmarshalJSON(data []byte) error {
	type plain CreateOrUpdateFirewallPolicy
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m CreateOrUpdateFirewallPolicy) MarshalJSON() ([]byte, error) {
	type plain CreateOrUpdateFirewallPolicy
	return core.EncodeObject(plain(m), m.Extra)
}

// CreateOrUpdateFirewallPolicyConnectionStateFilter lists the known values. Newer values are kept as they are.
type CreateOrUpdateFirewallPolicyConnectionStateFilter string

const (
	CreateOrUpdateFirewallPolicyConnectionStateFilterNew         CreateOrUpdateFirewallPolicyConnectionStateFilter = "NEW"
	CreateOrUpdateFirewallPolicyConnectionStateFilterInvalid     CreateOrUpdateFirewallPolicyConnectionStateFilter = "INVALID"
	CreateOrUpdateFirewallPolicyConnectionStateFilterEstablished CreateOrUpdateFirewallPolicyConnectionStateFilter = "ESTABLISHED"
	CreateOrUpdateFirewallPolicyConnectionStateFilterRelated     CreateOrUpdateFirewallPolicyConnectionStateFilter = "RELATED"
)

// CreateOrUpdateFirewallPolicyIpsecFilter lists the known values. Newer values are kept as they are.
type CreateOrUpdateFirewallPolicyIpsecFilter string

const (
	CreateOrUpdateFirewallPolicyIpsecFilterMatchEncrypted    CreateOrUpdateFirewallPolicyIpsecFilter = "MATCH_ENCRYPTED"
	CreateOrUpdateFirewallPolicyIpsecFilterMatchNotEncrypted CreateOrUpdateFirewallPolicyIpsecFilter = "MATCH_NOT_ENCRYPTED"
)

// CreateOrUpdateFirewallZone is an API object.
type CreateOrUpdateFirewallZone struct {
	Name       string   `json:"name"`
	NetworkIDs []string `json:"networkIds"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *CreateOrUpdateFirewallZone) UnmarshalJSON(data []byte) error {
	type plain CreateOrUpdateFirewallZone
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m CreateOrUpdateFirewallZone) MarshalJSON() ([]byte, error) {
	type plain CreateOrUpdateFirewallZone
	return core.EncodeObject(plain(m), m.Extra)
}

// CreateOrUpdateNetwork holds one of its variants. Only Raw is set when the type is newer than this SDK.
type CreateOrUpdateNetwork struct {
	GatewayManagedNetworkCreateUpdate *GatewayManagedNetworkCreateUpdate
	SwitchManagedNetworkCreateUpdate  *SwitchManagedNetworkCreateUpdate
	UnmanagedNetworkCreateUpdate      *UnmanagedNetworkCreateUpdate
	Raw                               json.RawMessage
}

func (m *CreateOrUpdateNetwork) UnmarshalJSON(data []byte) error {
	*m = CreateOrUpdateNetwork{Raw: append(json.RawMessage(nil), data...)}
	switch core.Tag(data, "management") {
	case "GATEWAY":
		return json.Unmarshal(data, &m.GatewayManagedNetworkCreateUpdate)
	case "SWITCH":
		return json.Unmarshal(data, &m.SwitchManagedNetworkCreateUpdate)
	case "UNMANAGED":
		return json.Unmarshal(data, &m.UnmanagedNetworkCreateUpdate)
	}
	return nil
}

func (m CreateOrUpdateNetwork) MarshalJSON() ([]byte, error) {
	switch {
	case m.GatewayManagedNetworkCreateUpdate != nil:
		return json.Marshal(m.GatewayManagedNetworkCreateUpdate)
	case m.SwitchManagedNetworkCreateUpdate != nil:
		return json.Marshal(m.SwitchManagedNetworkCreateUpdate)
	case m.UnmanagedNetworkCreateUpdate != nil:
		return json.Marshal(m.UnmanagedNetworkCreateUpdate)
	case m.Raw != nil:
		return m.Raw, nil
	}
	return []byte("null"), nil
}

// CreateOrUpdateTrafficMatchingList holds one of its variants. Only Raw is set when the type is newer than this SDK.
type CreateOrUpdateTrafficMatchingList struct {
	IPV4TrafficMatchingListCreateUpdate *IPV4TrafficMatchingListCreateUpdate
	IPV6TrafficMatchingListCreateUpdate *IPV6TrafficMatchingListCreateUpdate
	PortTrafficMatchingListCreateUpdate *PortTrafficMatchingListCreateUpdate
	Raw                                 json.RawMessage
}

func (m *CreateOrUpdateTrafficMatchingList) UnmarshalJSON(data []byte) error {
	*m = CreateOrUpdateTrafficMatchingList{Raw: append(json.RawMessage(nil), data...)}
	switch core.Tag(data, "type") {
	case "IPV4_ADDRESSES":
		return json.Unmarshal(data, &m.IPV4TrafficMatchingListCreateUpdate)
	case "IPV6_ADDRESSES":
		return json.Unmarshal(data, &m.IPV6TrafficMatchingListCreateUpdate)
	case "PORTS":
		return json.Unmarshal(data, &m.PortTrafficMatchingListCreateUpdate)
	}
	return nil
}

func (m CreateOrUpdateTrafficMatchingList) MarshalJSON() ([]byte, error) {
	switch {
	case m.IPV4TrafficMatchingListCreateUpdate != nil:
		return json.Marshal(m.IPV4TrafficMatchingListCreateUpdate)
	case m.IPV6TrafficMatchingListCreateUpdate != nil:
		return json.Marshal(m.IPV6TrafficMatchingListCreateUpdate)
	case m.PortTrafficMatchingListCreateUpdate != nil:
		return json.Marshal(m.PortTrafficMatchingListCreateUpdate)
	case m.Raw != nil:
		return m.Raw, nil
	}
	return []byte("null"), nil
}

// DefaultClientAccessDetails is an API object.
type DefaultClientAccessDetails struct {
	Type string `json:"type"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *DefaultClientAccessDetails) UnmarshalJSON(data []byte) error {
	type plain DefaultClientAccessDetails
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m DefaultClientAccessDetails) MarshalJSON() ([]byte, error) {
	type plain DefaultClientAccessDetails
	if m.Type == "" {
		m.Type = "DEFAULT"
	}
	return core.EncodeObject(plain(m), m.Extra)
}

// DefaultClientAccessOverview is an API object.
type DefaultClientAccessOverview struct {
	Type string `json:"type"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *DefaultClientAccessOverview) UnmarshalJSON(data []byte) error {
	type plain DefaultClientAccessOverview
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m DefaultClientAccessOverview) MarshalJSON() ([]byte, error) {
	type plain DefaultClientAccessOverview
	if m.Type == "" {
		m.Type = "DEFAULT"
	}
	return core.EncodeObject(plain(m), m.Extra)
}

// DerivedEntityMetadata is an API object.
type DerivedEntityMetadata struct {
	Origin string `json:"origin"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *DerivedEntityMetadata) UnmarshalJSON(data []byte) error {
	type plain DerivedEntityMetadata
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m DerivedEntityMetadata) MarshalJSON() ([]byte, error) {
	type plain DerivedEntityMetadata
	if m.Origin == "" {
		m.Origin = "DERIVED"
	}
	return core.EncodeObject(plain(m), m.Extra)
}

// DeviceActionRequest holds one of its variants. Only Raw is set when the type is newer than this SDK.
type DeviceActionRequest struct {
	DeviceRestartRequest *DeviceRestartRequest
	Raw                  json.RawMessage
}

func (m *DeviceActionRequest) UnmarshalJSON(data []byte) error {
	*m = DeviceActionRequest{Raw: append(json.RawMessage(nil), data...)}
	switch core.Tag(data, "action") {
	case "RESTART":
		return json.Unmarshal(data, &m.DeviceRestartRequest)
	}
	return nil
}

func (m DeviceActionRequest) MarshalJSON() ([]byte, error) {
	switch {
	case m.DeviceRestartRequest != nil:
		return json.Marshal(m.DeviceRestartRequest)
	case m.Raw != nil:
		return m.Raw, nil
	}
	return []byte("null"), nil
}

// DeviceAdoptionRequest is an API object.
type DeviceAdoptionRequest struct {
	IgnoreDeviceLimit bool   `json:"ignoreDeviceLimit"`
	MacAddress        string `json:"macAddress"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *DeviceAdoptionRequest) UnmarshalJSON(data []byte) error {
	type plain DeviceAdoptionRequest
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m DeviceAdoptionRequest) MarshalJSON() ([]byte, error) {
	type plain DeviceAdoptionRequest
	return core.EncodeObject(plain(m), m.Extra)
}

// DeviceFeatures is an API object.
type DeviceFeatures struct {
	AccessPoint json.RawMessage           `json:"accessPoint,omitzero"`
	Switching   *SwitchingFeatureOverview `json:"switching,omitzero"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *DeviceFeatures) UnmarshalJSON(data []byte) error {
	type plain DeviceFeatures
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m DeviceFeatures) MarshalJSON() ([]byte, error) {
	type plain DeviceFeatures
	return core.EncodeObject(plain(m), m.Extra)
}

// DevicePendingAdoption is an API object.
type DevicePendingAdoption struct {
	AdoptionTargetSiteIDs []string                       `json:"adoptionTargetSiteIds"`
	Features              []DevicePendingAdoptionFeature `json:"features"`
	FirmwareUpdatable     bool                           `json:"firmwareUpdatable"`
	FirmwareVersion       *string                        `json:"firmwareVersion,omitzero"`
	IPAddress             string                         `json:"ipAddress"`
	MacAddress            string                         `json:"macAddress"`
	Model                 string                         `json:"model"`
	State                 DevicePendingAdoptionState     `json:"state"`
	Supported             bool                           `json:"supported"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *DevicePendingAdoption) UnmarshalJSON(data []byte) error {
	type plain DevicePendingAdoption
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m DevicePendingAdoption) MarshalJSON() ([]byte, error) {
	type plain DevicePendingAdoption
	return core.EncodeObject(plain(m), m.Extra)
}

// DevicePendingAdoptionFeature lists the known values. Newer values are kept as they are.
type DevicePendingAdoptionFeature string

const (
	DevicePendingAdoptionFeatureSwitching   DevicePendingAdoptionFeature = "switching"
	DevicePendingAdoptionFeatureAccessPoint DevicePendingAdoptionFeature = "accessPoint"
	DevicePendingAdoptionFeatureGateway     DevicePendingAdoptionFeature = "gateway"
)

// DevicePendingAdoptionPage is an API object.
type DevicePendingAdoptionPage struct {
	Count      int64                   `json:"count"`
	Data       []DevicePendingAdoption `json:"data"`
	Limit      int64                   `json:"limit"`
	Offset     int64                   `json:"offset"`
	TotalCount int64                   `json:"totalCount"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *DevicePendingAdoptionPage) UnmarshalJSON(data []byte) error {
	type plain DevicePendingAdoptionPage
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m DevicePendingAdoptionPage) MarshalJSON() ([]byte, error) {
	type plain DevicePendingAdoptionPage
	return core.EncodeObject(plain(m), m.Extra)
}

// DevicePendingAdoptionState lists the known values. Newer values are kept as they are.
type DevicePendingAdoptionState string

const (
	DevicePendingAdoptionStateOnline                DevicePendingAdoptionState = "ONLINE"
	DevicePendingAdoptionStateOffline               DevicePendingAdoptionState = "OFFLINE"
	DevicePendingAdoptionStatePendingAdoption       DevicePendingAdoptionState = "PENDING_ADOPTION"
	DevicePendingAdoptionStateUpdating              DevicePendingAdoptionState = "UPDATING"
	DevicePendingAdoptionStateGettingReady          DevicePendingAdoptionState = "GETTING_READY"
	DevicePendingAdoptionStateAdopting              DevicePendingAdoptionState = "ADOPTING"
	DevicePendingAdoptionStateDeleting              DevicePendingAdoptionState = "DELETING"
	DevicePendingAdoptionStateConnectionInterrupted DevicePendingAdoptionState = "CONNECTION_INTERRUPTED"
	DevicePendingAdoptionStateIsolated              DevicePendingAdoptionState = "ISOLATED"
	DevicePendingAdoptionStateU5GIncorrectTopology  DevicePendingAdoptionState = "U5G_INCORRECT_TOPOLOGY"
)

// DevicePhysicalInterfaces is an API object.
type DevicePhysicalInterfaces struct {
	Ports  []PortOverview          `json:"ports,omitzero"`
	Radios []WirelessRadioOverview `json:"radios,omitzero"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *DevicePhysicalInterfaces) UnmarshalJSON(data []byte) error {
	type plain DevicePhysicalInterfaces
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m DevicePhysicalInterfaces) MarshalJSON() ([]byte, error) {
	type plain DevicePhysicalInterfaces
	return core.EncodeObject(plain(m), m.Extra)
}

// DeviceRestartRequest is an API object.
type DeviceRestartRequest struct {
	Action string `json:"action"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *DeviceRestartRequest) UnmarshalJSON(data []byte) error {
	type plain DeviceRestartRequest
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m DeviceRestartRequest) MarshalJSON() ([]byte, error) {
	type plain DeviceRestartRequest
	if m.Action == "" {
		m.Action = "RESTART"
	}
	return core.EncodeObject(plain(m), m.Extra)
}

// DeviceTag is an API object.
type DeviceTag struct {
	DeviceIDs []string                         `json:"deviceIds"`
	ID        string                           `json:"id"`
	Metadata  UserOrOrchestratedEntityMetadata `json:"metadata"`
	Name      string                           `json:"name"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *DeviceTag) UnmarshalJSON(data []byte) error {
	type plain DeviceTag
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m DeviceTag) MarshalJSON() ([]byte, error) {
	type plain DeviceTag
	return core.EncodeObject(plain(m), m.Extra)
}

// DeviceTagPage is an API object.
type DeviceTagPage struct {
	Count      int64       `json:"count"`
	Data       []DeviceTag `json:"data"`
	Limit      int64       `json:"limit"`
	Offset     int64       `json:"offset"`
	TotalCount int64       `json:"totalCount"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *DeviceTagPage) UnmarshalJSON(data []byte) error {
	type plain DeviceTagPage
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m DeviceTagPage) MarshalJSON() ([]byte, error) {
	type plain DeviceTagPage
	return core.EncodeObject(plain(m), m.Extra)
}

// DeviceUplinkInterfaceOverview is an API object.
type DeviceUplinkInterfaceOverview struct {
	DeviceID string `json:"deviceId"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *DeviceUplinkInterfaceOverview) UnmarshalJSON(data []byte) error {
	type plain DeviceUplinkInterfaceOverview
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m DeviceUplinkInterfaceOverview) MarshalJSON() ([]byte, error) {
	type plain DeviceUplinkInterfaceOverview
	return core.EncodeObject(plain(m), m.Extra)
}

// DhcpConfigurationForIpv6Network is an API object.
type DhcpConfigurationForIpv6Network struct {
	IPAddressSuffixRange Ipv6AddressSuffixRangeSelector `json:"ipAddressSuffixRange"`
	LeaseTimeSeconds     int64                          `json:"leaseTimeSeconds"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *DhcpConfigurationForIpv6Network) UnmarshalJSON(data []byte) error {
	type plain DhcpConfigurationForIpv6Network
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m DhcpConfigurationForIpv6Network) MarshalJSON() ([]byte, error) {
	type plain DhcpConfigurationForIpv6Network
	return core.EncodeObject(plain(m), m.Extra)
}

// DnsARecord is an API object.
type DnsARecord struct {
	Domain      string                    `json:"domain"`
	Enabled     bool                      `json:"enabled"`
	ID          string                    `json:"id"`
	Ipv4Address string                    `json:"ipv4Address"`
	Metadata    UserDefinedEntityMetadata `json:"metadata"`
	TtlSeconds  int64                     `json:"ttlSeconds"`
	Type        string                    `json:"type"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *DnsARecord) UnmarshalJSON(data []byte) error {
	type plain DnsARecord
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m DnsARecord) MarshalJSON() ([]byte, error) {
	type plain DnsARecord
	if m.Type == "" {
		m.Type = "A_RECORD"
	}
	return core.EncodeObject(plain(m), m.Extra)
}

// DnsARecordCreateUpdate is an API object.
type DnsARecordCreateUpdate struct {
	Domain      string `json:"domain"`
	Enabled     bool   `json:"enabled"`
	Ipv4Address string `json:"ipv4Address"`
	TtlSeconds  int64  `json:"ttlSeconds"`
	Type        string `json:"type"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *DnsARecordCreateUpdate) UnmarshalJSON(data []byte) error {
	type plain DnsARecordCreateUpdate
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m DnsARecordCreateUpdate) MarshalJSON() ([]byte, error) {
	type plain DnsARecordCreateUpdate
	if m.Type == "" {
		m.Type = "A_RECORD"
	}
	return core.EncodeObject(plain(m), m.Extra)
}

// DnsAaaaRecord is an API object.
type DnsAaaaRecord struct {
	Domain      string                    `json:"domain"`
	Enabled     bool                      `json:"enabled"`
	ID          string                    `json:"id"`
	Ipv6Address string                    `json:"ipv6Address"`
	Metadata    UserDefinedEntityMetadata `json:"metadata"`
	TtlSeconds  int64                     `json:"ttlSeconds"`
	Type        string                    `json:"type"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *DnsAaaaRecord) UnmarshalJSON(data []byte) error {
	type plain DnsAaaaRecord
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m DnsAaaaRecord) MarshalJSON() ([]byte, error) {
	type plain DnsAaaaRecord
	if m.Type == "" {
		m.Type = "AAAA_RECORD"
	}
	return core.EncodeObject(plain(m), m.Extra)
}

// DnsAaaaRecordCreateUpdate is an API object.
type DnsAaaaRecordCreateUpdate struct {
	Domain      string `json:"domain"`
	Enabled     bool   `json:"enabled"`
	Ipv6Address string `json:"ipv6Address"`
	TtlSeconds  int64  `json:"ttlSeconds"`
	Type        string `json:"type"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *DnsAaaaRecordCreateUpdate) UnmarshalJSON(data []byte) error {
	type plain DnsAaaaRecordCreateUpdate
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m DnsAaaaRecordCreateUpdate) MarshalJSON() ([]byte, error) {
	type plain DnsAaaaRecordCreateUpdate
	if m.Type == "" {
		m.Type = "AAAA_RECORD"
	}
	return core.EncodeObject(plain(m), m.Extra)
}

// DnsAssistanceConfiguration holds one of its variants. Only Raw is set when the type is newer than this SDK.
type DnsAssistanceConfiguration struct {
	WifiDnsAssistanceAutoConfiguration   *WifiDnsAssistanceAutoConfiguration
	WifiDnsAssistanceManualConfiguration *WifiDnsAssistanceManualConfiguration
	Raw                                  json.RawMessage
}

func (m *DnsAssistanceConfiguration) UnmarshalJSON(data []byte) error {
	*m = DnsAssistanceConfiguration{Raw: append(json.RawMessage(nil), data...)}
	switch core.Tag(data, "mode") {
	case "AUTO":
		return json.Unmarshal(data, &m.WifiDnsAssistanceAutoConfiguration)
	case "MANUAL":
		return json.Unmarshal(data, &m.WifiDnsAssistanceManualConfiguration)
	}
	return nil
}

func (m DnsAssistanceConfiguration) MarshalJSON() ([]byte, error) {
	switch {
	case m.WifiDnsAssistanceAutoConfiguration != nil:
		return json.Marshal(m.WifiDnsAssistanceAutoConfiguration)
	case m.WifiDnsAssistanceManualConfiguration != nil:
		return json.Marshal(m.WifiDnsAssistanceManualConfiguration)
	case m.Raw != nil:
		return m.Raw, nil
	}
	return []byte("null"), nil
}

// DnsCnameRecord is an API object.
type DnsCnameRecord struct {
	Domain       string                    `json:"domain"`
	Enabled      bool                      `json:"enabled"`
	ID           string                    `json:"id"`
	Metadata     UserDefinedEntityMetadata `json:"metadata"`
	TargetDomain string                    `json:"targetDomain"`
	TtlSeconds   int64                     `json:"ttlSeconds"`
	Type         string                    `json:"type"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *DnsCnameRecord) UnmarshalJSON(data []byte) error {
	type plain DnsCnameRecord
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m DnsCnameRecord) MarshalJSON() ([]byte, error) {
	type plain DnsCnameRecord
	if m.Type == "" {
		m.Type = "CNAME_RECORD"
	}
	return core.EncodeObject(plain(m), m.Extra)
}

// DnsCnameRecordCreateUpdate is an API object.
type DnsCnameRecordCreateUpdate struct {
	Domain       string `json:"domain"`
	Enabled      bool   `json:"enabled"`
	TargetDomain string `json:"targetDomain"`
	TtlSeconds   int64  `json:"ttlSeconds"`
	Type         string `json:"type"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *DnsCnameRecordCreateUpdate) UnmarshalJSON(data []byte) error {
	type plain DnsCnameRecordCreateUpdate
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m DnsCnameRecordCreateUpdate) MarshalJSON() ([]byte, error) {
	type plain DnsCnameRecordCreateUpdate
	if m.Type == "" {
		m.Type = "CNAME_RECORD"
	}
	return core.EncodeObject(plain(m), m.Extra)
}

// DnsForwardDomainPolicy is an API object.
type DnsForwardDomainPolicy struct {
	Domain    string                    `json:"domain"`
	Enabled   bool                      `json:"enabled"`
	ID        string                    `json:"id"`
	IPAddress string                    `json:"ipAddress"`
	Metadata  UserDefinedEntityMetadata `json:"metadata"`
	Type      string                    `json:"type"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *DnsForwardDomainPolicy) UnmarshalJSON(data []byte) error {
	type plain DnsForwardDomainPolicy
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m DnsForwardDomainPolicy) MarshalJSON() ([]byte, error) {
	type plain DnsForwardDomainPolicy
	if m.Type == "" {
		m.Type = "FORWARD_DOMAIN"
	}
	return core.EncodeObject(plain(m), m.Extra)
}

// DnsForwardDomainPolicyCreateUpdate is an API object.
type DnsForwardDomainPolicyCreateUpdate struct {
	Domain    string `json:"domain"`
	Enabled   bool   `json:"enabled"`
	IPAddress string `json:"ipAddress"`
	Type      string `json:"type"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *DnsForwardDomainPolicyCreateUpdate) UnmarshalJSON(data []byte) error {
	type plain DnsForwardDomainPolicyCreateUpdate
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m DnsForwardDomainPolicyCreateUpdate) MarshalJSON() ([]byte, error) {
	type plain DnsForwardDomainPolicyCreateUpdate
	if m.Type == "" {
		m.Type = "FORWARD_DOMAIN"
	}
	return core.EncodeObject(plain(m), m.Extra)
}

// DnsMxRecord is an API object.
type DnsMxRecord struct {
	Domain           string                    `json:"domain"`
	Enabled          bool                      `json:"enabled"`
	ID               string                    `json:"id"`
	MailServerDomain string                    `json:"mailServerDomain"`
	Metadata         UserDefinedEntityMetadata `json:"metadata"`
	Priority         int64                     `json:"priority"`
	Type             string                    `json:"type"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *DnsMxRecord) UnmarshalJSON(data []byte) error {
	type plain DnsMxRecord
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m DnsMxRecord) MarshalJSON() ([]byte, error) {
	type plain DnsMxRecord
	if m.Type == "" {
		m.Type = "MX_RECORD"
	}
	return core.EncodeObject(plain(m), m.Extra)
}

// DnsMxRecordCreateUpdate is an API object.
type DnsMxRecordCreateUpdate struct {
	Domain           string `json:"domain"`
	Enabled          bool   `json:"enabled"`
	MailServerDomain string `json:"mailServerDomain"`
	Priority         int64  `json:"priority"`
	Type             string `json:"type"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *DnsMxRecordCreateUpdate) UnmarshalJSON(data []byte) error {
	type plain DnsMxRecordCreateUpdate
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m DnsMxRecordCreateUpdate) MarshalJSON() ([]byte, error) {
	type plain DnsMxRecordCreateUpdate
	if m.Type == "" {
		m.Type = "MX_RECORD"
	}
	return core.EncodeObject(plain(m), m.Extra)
}

// DnsPolicy holds one of its variants. Only Raw is set when the type is newer than this SDK.
type DnsPolicy struct {
	DnsARecord             *DnsARecord
	DnsAaaaRecord          *DnsAaaaRecord
	DnsCnameRecord         *DnsCnameRecord
	DnsForwardDomainPolicy *DnsForwardDomainPolicy
	DnsMxRecord            *DnsMxRecord
	DnsSrvRecord           *DnsSrvRecord
	DnsTxtRecord           *DnsTxtRecord
	Raw                    json.RawMessage
}

func (m *DnsPolicy) UnmarshalJSON(data []byte) error {
	*m = DnsPolicy{Raw: append(json.RawMessage(nil), data...)}
	switch core.Tag(data, "type") {
	case "A_RECORD":
		return json.Unmarshal(data, &m.DnsARecord)
	case "AAAA_RECORD":
		return json.Unmarshal(data, &m.DnsAaaaRecord)
	case "CNAME_RECORD":
		return json.Unmarshal(data, &m.DnsCnameRecord)
	case "FORWARD_DOMAIN":
		return json.Unmarshal(data, &m.DnsForwardDomainPolicy)
	case "MX_RECORD":
		return json.Unmarshal(data, &m.DnsMxRecord)
	case "SRV_RECORD":
		return json.Unmarshal(data, &m.DnsSrvRecord)
	case "TXT_RECORD":
		return json.Unmarshal(data, &m.DnsTxtRecord)
	}
	return nil
}

func (m DnsPolicy) MarshalJSON() ([]byte, error) {
	switch {
	case m.DnsARecord != nil:
		return json.Marshal(m.DnsARecord)
	case m.DnsAaaaRecord != nil:
		return json.Marshal(m.DnsAaaaRecord)
	case m.DnsCnameRecord != nil:
		return json.Marshal(m.DnsCnameRecord)
	case m.DnsForwardDomainPolicy != nil:
		return json.Marshal(m.DnsForwardDomainPolicy)
	case m.DnsMxRecord != nil:
		return json.Marshal(m.DnsMxRecord)
	case m.DnsSrvRecord != nil:
		return json.Marshal(m.DnsSrvRecord)
	case m.DnsTxtRecord != nil:
		return json.Marshal(m.DnsTxtRecord)
	case m.Raw != nil:
		return m.Raw, nil
	}
	return []byte("null"), nil
}

// DnsPolicyPage is an API object.
type DnsPolicyPage struct {
	Count      int64       `json:"count"`
	Data       []DnsPolicy `json:"data"`
	Limit      int64       `json:"limit"`
	Offset     int64       `json:"offset"`
	TotalCount int64       `json:"totalCount"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *DnsPolicyPage) UnmarshalJSON(data []byte) error {
	type plain DnsPolicyPage
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m DnsPolicyPage) MarshalJSON() ([]byte, error) {
	type plain DnsPolicyPage
	return core.EncodeObject(plain(m), m.Extra)
}

// DnsSrvRecord is an API object.
type DnsSrvRecord struct {
	Domain       string                    `json:"domain"`
	Enabled      bool                      `json:"enabled"`
	ID           string                    `json:"id"`
	Metadata     UserDefinedEntityMetadata `json:"metadata"`
	Port         int64                     `json:"port"`
	Priority     int64                     `json:"priority"`
	Protocol     string                    `json:"protocol"`
	ServerDomain string                    `json:"serverDomain"`
	Service      string                    `json:"service"`
	Type         string                    `json:"type"`
	Weight       int64                     `json:"weight"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *DnsSrvRecord) UnmarshalJSON(data []byte) error {
	type plain DnsSrvRecord
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m DnsSrvRecord) MarshalJSON() ([]byte, error) {
	type plain DnsSrvRecord
	if m.Type == "" {
		m.Type = "SRV_RECORD"
	}
	return core.EncodeObject(plain(m), m.Extra)
}

// DnsSrvRecordCreateUpdate is an API object.
type DnsSrvRecordCreateUpdate struct {
	Domain       string `json:"domain"`
	Enabled      bool   `json:"enabled"`
	Port         int64  `json:"port"`
	Priority     int64  `json:"priority"`
	Protocol     string `json:"protocol"`
	ServerDomain string `json:"serverDomain"`
	Service      string `json:"service"`
	Type         string `json:"type"`
	Weight       int64  `json:"weight"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *DnsSrvRecordCreateUpdate) UnmarshalJSON(data []byte) error {
	type plain DnsSrvRecordCreateUpdate
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m DnsSrvRecordCreateUpdate) MarshalJSON() ([]byte, error) {
	type plain DnsSrvRecordCreateUpdate
	if m.Type == "" {
		m.Type = "SRV_RECORD"
	}
	return core.EncodeObject(plain(m), m.Extra)
}

// DnsTxtRecord is an API object.
type DnsTxtRecord struct {
	Domain   string                    `json:"domain"`
	Enabled  bool                      `json:"enabled"`
	ID       string                    `json:"id"`
	Metadata UserDefinedEntityMetadata `json:"metadata"`
	Text     string                    `json:"text"`
	Type     string                    `json:"type"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *DnsTxtRecord) UnmarshalJSON(data []byte) error {
	type plain DnsTxtRecord
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m DnsTxtRecord) MarshalJSON() ([]byte, error) {
	type plain DnsTxtRecord
	if m.Type == "" {
		m.Type = "TXT_RECORD"
	}
	return core.EncodeObject(plain(m), m.Extra)
}

// DnsTxtRecordCreateUpdate is an API object.
type DnsTxtRecordCreateUpdate struct {
	Domain  string `json:"domain"`
	Enabled bool   `json:"enabled"`
	Text    string `json:"text"`
	Type    string `json:"type"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *DnsTxtRecordCreateUpdate) UnmarshalJSON(data []byte) error {
	type plain DnsTxtRecordCreateUpdate
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m DnsTxtRecordCreateUpdate) MarshalJSON() ([]byte, error) {
	type plain DnsTxtRecordCreateUpdate
	if m.Type == "" {
		m.Type = "TXT_RECORD"
	}
	return core.EncodeObject(plain(m), m.Extra)
}

// DpiApplication is an API object.
type DpiApplication struct {
	ID   int64  `json:"id"`
	Name string `json:"name"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *DpiApplication) UnmarshalJSON(data []byte) error {
	type plain DpiApplication
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m DpiApplication) MarshalJSON() ([]byte, error) {
	type plain DpiApplication
	return core.EncodeObject(plain(m), m.Extra)
}

// DpiApplicationPage is an API object.
type DpiApplicationPage struct {
	Count      int64            `json:"count"`
	Data       []DpiApplication `json:"data"`
	Limit      int64            `json:"limit"`
	Offset     int64            `json:"offset"`
	TotalCount int64            `json:"totalCount"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *DpiApplicationPage) UnmarshalJSON(data []byte) error {
	type plain DpiApplicationPage
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m DpiApplicationPage) MarshalJSON() ([]byte, error) {
	type plain DpiApplicationPage
	return core.EncodeObject(plain(m), m.Extra)
}

// DpiCategory is an API object.
type DpiCategory struct {
	ID   int64  `json:"id"`
	Name string `json:"name"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *DpiCategory) UnmarshalJSON(data []byte) error {
	type plain DpiCategory
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m DpiCategory) MarshalJSON() ([]byte, error) {
	type plain DpiCategory
	return core.EncodeObject(plain(m), m.Extra)
}

// DpiCategoryPage is an API object.
type DpiCategoryPage struct {
	Count      int64         `json:"count"`
	Data       []DpiCategory `json:"data"`
	Limit      int64         `json:"limit"`
	Offset     int64         `json:"offset"`
	TotalCount int64         `json:"totalCount"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *DpiCategoryPage) UnmarshalJSON(data []byte) error {
	type plain DpiCategoryPage
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m DpiCategoryPage) MarshalJSON() ([]byte, error) {
	type plain DpiCategoryPage
	return core.EncodeObject(plain(m), m.Extra)
}

// FirewallPolicy is an API object.
type FirewallPolicy struct {
	Action                FirewallPolicyAction                       `json:"action"`
	ConnectionStateFilter []FirewallPolicyConnectionStateFilter      `json:"connectionStateFilter,omitzero"`
	Description           *string                                    `json:"description,omitzero"`
	Destination           FirewallPolicyDestination                  `json:"destination"`
	Enabled               bool                                       `json:"enabled"`
	ID                    string                                     `json:"id"`
	Index                 int64                                      `json:"index"`
	IPProtocolScope       FirewallPolicyIPProtocolScope              `json:"ipProtocolScope"`
	IpsecFilter           *FirewallPolicyIpsecFilter                 `json:"ipsecFilter,omitzero"`
	LoggingEnabled        bool                                       `json:"loggingEnabled"`
	Metadata              UserOrSystemDefinedOrDerivedEntityMetadata `json:"metadata"`
	Name                  string                                     `json:"name"`
	ReportFlowEnabled     bool                                       `json:"reportFlowEnabled"`
	Schedule              *FirewallSchedule                          `json:"schedule,omitzero"`
	Source                FirewallPolicySource                       `json:"source"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *FirewallPolicy) UnmarshalJSON(data []byte) error {
	type plain FirewallPolicy
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m FirewallPolicy) MarshalJSON() ([]byte, error) {
	type plain FirewallPolicy
	return core.EncodeObject(plain(m), m.Extra)
}

// FirewallPolicyAction holds one of its variants. Only Raw is set when the type is newer than this SDK.
type FirewallPolicyAction struct {
	FirewallPolicyActionAllow  *FirewallPolicyActionAllow
	FirewallPolicyActionBlock  *FirewallPolicyActionBlock
	FirewallPolicyActionReject *FirewallPolicyActionReject
	Raw                        json.RawMessage
}

func (m *FirewallPolicyAction) UnmarshalJSON(data []byte) error {
	*m = FirewallPolicyAction{Raw: append(json.RawMessage(nil), data...)}
	switch core.Tag(data, "type") {
	case "ALLOW":
		return json.Unmarshal(data, &m.FirewallPolicyActionAllow)
	case "BLOCK":
		return json.Unmarshal(data, &m.FirewallPolicyActionBlock)
	case "REJECT":
		return json.Unmarshal(data, &m.FirewallPolicyActionReject)
	}
	return nil
}

func (m FirewallPolicyAction) MarshalJSON() ([]byte, error) {
	switch {
	case m.FirewallPolicyActionAllow != nil:
		return json.Marshal(m.FirewallPolicyActionAllow)
	case m.FirewallPolicyActionBlock != nil:
		return json.Marshal(m.FirewallPolicyActionBlock)
	case m.FirewallPolicyActionReject != nil:
		return json.Marshal(m.FirewallPolicyActionReject)
	case m.Raw != nil:
		return m.Raw, nil
	}
	return []byte("null"), nil
}

// FirewallPolicyActionAllow is an API object.
type FirewallPolicyActionAllow struct {
	AllowReturnTraffic bool   `json:"allowReturnTraffic"`
	Type               string `json:"type"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *FirewallPolicyActionAllow) UnmarshalJSON(data []byte) error {
	type plain FirewallPolicyActionAllow
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m FirewallPolicyActionAllow) MarshalJSON() ([]byte, error) {
	type plain FirewallPolicyActionAllow
	if m.Type == "" {
		m.Type = "ALLOW"
	}
	return core.EncodeObject(plain(m), m.Extra)
}

// FirewallPolicyActionBlock is an API object.
type FirewallPolicyActionBlock struct {
	Type string `json:"type"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *FirewallPolicyActionBlock) UnmarshalJSON(data []byte) error {
	type plain FirewallPolicyActionBlock
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m FirewallPolicyActionBlock) MarshalJSON() ([]byte, error) {
	type plain FirewallPolicyActionBlock
	if m.Type == "" {
		m.Type = "BLOCK"
	}
	return core.EncodeObject(plain(m), m.Extra)
}

// FirewallPolicyActionReject is an API object.
type FirewallPolicyActionReject struct {
	Type string `json:"type"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *FirewallPolicyActionReject) UnmarshalJSON(data []byte) error {
	type plain FirewallPolicyActionReject
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m FirewallPolicyActionReject) MarshalJSON() ([]byte, error) {
	type plain FirewallPolicyActionReject
	if m.Type == "" {
		m.Type = "REJECT"
	}
	return core.EncodeObject(plain(m), m.Extra)
}

// FirewallPolicyApplicationCategoryFilter is an API object.
type FirewallPolicyApplicationCategoryFilter struct {
	ApplicationCategoryIDs []int64 `json:"applicationCategoryIds"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *FirewallPolicyApplicationCategoryFilter) UnmarshalJSON(data []byte) error {
	type plain FirewallPolicyApplicationCategoryFilter
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m FirewallPolicyApplicationCategoryFilter) MarshalJSON() ([]byte, error) {
	type plain FirewallPolicyApplicationCategoryFilter
	return core.EncodeObject(plain(m), m.Extra)
}

// FirewallPolicyApplicationFilter is an API object.
type FirewallPolicyApplicationFilter struct {
	ApplicationIDs []int64 `json:"applicationIds"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *FirewallPolicyApplicationFilter) UnmarshalJSON(data []byte) error {
	type plain FirewallPolicyApplicationFilter
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m FirewallPolicyApplicationFilter) MarshalJSON() ([]byte, error) {
	type plain FirewallPolicyApplicationFilter
	return core.EncodeObject(plain(m), m.Extra)
}

// FirewallPolicyConnectionStateFilter lists the known values. Newer values are kept as they are.
type FirewallPolicyConnectionStateFilter string

const (
	FirewallPolicyConnectionStateFilterNew         FirewallPolicyConnectionStateFilter = "NEW"
	FirewallPolicyConnectionStateFilterInvalid     FirewallPolicyConnectionStateFilter = "INVALID"
	FirewallPolicyConnectionStateFilterEstablished FirewallPolicyConnectionStateFilter = "ESTABLISHED"
	FirewallPolicyConnectionStateFilterRelated     FirewallPolicyConnectionStateFilter = "RELATED"
)

// FirewallPolicyDestination is an API object.
type FirewallPolicyDestination struct {
	TrafficFilter *FirewallPolicyDestinationTrafficFilter `json:"trafficFilter,omitzero"`
	ZoneID        string                                  `json:"zoneId"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *FirewallPolicyDestination) UnmarshalJSON(data []byte) error {
	type plain FirewallPolicyDestination
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m FirewallPolicyDestination) MarshalJSON() ([]byte, error) {
	type plain FirewallPolicyDestination
	return core.EncodeObject(plain(m), m.Extra)
}

// FirewallPolicyDestinationApplicationCategoryFilter is an API object.
type FirewallPolicyDestinationApplicationCategoryFilter struct {
	ApplicationCategoryFilter FirewallPolicyApplicationCategoryFilter `json:"applicationCategoryFilter"`
	PortFilter                *FirewallPolicyPortFilter               `json:"portFilter,omitzero"`
	Type                      string                                  `json:"type"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *FirewallPolicyDestinationApplicationCategoryFilter) UnmarshalJSON(data []byte) error {
	type plain FirewallPolicyDestinationApplicationCategoryFilter
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m FirewallPolicyDestinationApplicationCategoryFilter) MarshalJSON() ([]byte, error) {
	type plain FirewallPolicyDestinationApplicationCategoryFilter
	if m.Type == "" {
		m.Type = "APPLICATION_CATEGORY"
	}
	return core.EncodeObject(plain(m), m.Extra)
}

// FirewallPolicyDestinationApplicationFilter is an API object.
type FirewallPolicyDestinationApplicationFilter struct {
	ApplicationFilter FirewallPolicyApplicationFilter `json:"applicationFilter"`
	PortFilter        *FirewallPolicyPortFilter       `json:"portFilter,omitzero"`
	Type              string                          `json:"type"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *FirewallPolicyDestinationApplicationFilter) UnmarshalJSON(data []byte) error {
	type plain FirewallPolicyDestinationApplicationFilter
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m FirewallPolicyDestinationApplicationFilter) MarshalJSON() ([]byte, error) {
	type plain FirewallPolicyDestinationApplicationFilter
	if m.Type == "" {
		m.Type = "APPLICATION"
	}
	return core.EncodeObject(plain(m), m.Extra)
}

// FirewallPolicyDestinationDomainFilter is an API object.
type FirewallPolicyDestinationDomainFilter struct {
	DomainFilter FirewallPolicyDomainFilter `json:"domainFilter"`
	PortFilter   *FirewallPolicyPortFilter  `json:"portFilter,omitzero"`
	Type         string                     `json:"type"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *FirewallPolicyDestinationDomainFilter) UnmarshalJSON(data []byte) error {
	type plain FirewallPolicyDestinationDomainFilter
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m FirewallPolicyDestinationDomainFilter) MarshalJSON() ([]byte, error) {
	type plain FirewallPolicyDestinationDomainFilter
	if m.Type == "" {
		m.Type = "DOMAIN"
	}
	return core.EncodeObject(plain(m), m.Extra)
}

// FirewallPolicyDestinationIPAddressFilter is an API object.
type FirewallPolicyDestinationIPAddressFilter struct {
	IPAddressFilter FirewallPolicyIPAddressFilter `json:"ipAddressFilter"`
	PortFilter      *FirewallPolicyPortFilter     `json:"portFilter,omitzero"`
	Type            string                        `json:"type"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *FirewallPolicyDestinationIPAddressFilter) UnmarshalJSON(data []byte) error {
	type plain FirewallPolicyDestinationIPAddressFilter
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m FirewallPolicyDestinationIPAddressFilter) MarshalJSON() ([]byte, error) {
	type plain FirewallPolicyDestinationIPAddressFilter
	if m.Type == "" {
		m.Type = "IP_ADDRESS"
	}
	return core.EncodeObject(plain(m), m.Extra)
}

// FirewallPolicyDestinationIpv6IidFilter is an API object.
type FirewallPolicyDestinationIpv6IidFilter struct {
	Ipv6IidFilter FirewallPolicyIpv6InterfaceIdentifierFilter `json:"ipv6IidFilter"`
	PortFilter    *FirewallPolicyPortFilter                   `json:"portFilter,omitzero"`
	Type          string                                      `json:"type"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *FirewallPolicyDestinationIpv6IidFilter) UnmarshalJSON(data []byte) error {
	type plain FirewallPolicyDestinationIpv6IidFilter
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m FirewallPolicyDestinationIpv6IidFilter) MarshalJSON() ([]byte, error) {
	type plain FirewallPolicyDestinationIpv6IidFilter
	if m.Type == "" {
		m.Type = "IPV6_IID"
	}
	return core.EncodeObject(plain(m), m.Extra)
}

// FirewallPolicyDestinationNetworkFilter is an API object.
type FirewallPolicyDestinationNetworkFilter struct {
	NetworkFilter FirewallPolicyNetworkFilter `json:"networkFilter"`
	PortFilter    *FirewallPolicyPortFilter   `json:"portFilter,omitzero"`
	Type          string                      `json:"type"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *FirewallPolicyDestinationNetworkFilter) UnmarshalJSON(data []byte) error {
	type plain FirewallPolicyDestinationNetworkFilter
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m FirewallPolicyDestinationNetworkFilter) MarshalJSON() ([]byte, error) {
	type plain FirewallPolicyDestinationNetworkFilter
	if m.Type == "" {
		m.Type = "NETWORK"
	}
	return core.EncodeObject(plain(m), m.Extra)
}

// FirewallPolicyDestinationPortFilter is an API object.
type FirewallPolicyDestinationPortFilter struct {
	PortFilter FirewallPolicyPortFilter `json:"portFilter"`
	Type       string                   `json:"type"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *FirewallPolicyDestinationPortFilter) UnmarshalJSON(data []byte) error {
	type plain FirewallPolicyDestinationPortFilter
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m FirewallPolicyDestinationPortFilter) MarshalJSON() ([]byte, error) {
	type plain FirewallPolicyDestinationPortFilter
	if m.Type == "" {
		m.Type = "PORT"
	}
	return core.EncodeObject(plain(m), m.Extra)
}

// FirewallPolicyDestinationRegionFilter is an API object.
type FirewallPolicyDestinationRegionFilter struct {
	PortFilter   *FirewallPolicyPortFilter  `json:"portFilter,omitzero"`
	RegionFilter FirewallPolicyRegionFilter `json:"regionFilter"`
	Type         string                     `json:"type"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *FirewallPolicyDestinationRegionFilter) UnmarshalJSON(data []byte) error {
	type plain FirewallPolicyDestinationRegionFilter
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m FirewallPolicyDestinationRegionFilter) MarshalJSON() ([]byte, error) {
	type plain FirewallPolicyDestinationRegionFilter
	if m.Type == "" {
		m.Type = "REGION"
	}
	return core.EncodeObject(plain(m), m.Extra)
}

// FirewallPolicyDestinationSiteToSiteVpnTunnelFilter is an API object.
type FirewallPolicyDestinationSiteToSiteVpnTunnelFilter struct {
	PortFilter                *FirewallPolicyPortFilter               `json:"portFilter,omitzero"`
	SiteToSiteVpnTunnelFilter FirewallPolicySiteToSiteVpnTunnelFilter `json:"siteToSiteVpnTunnelFilter"`
	Type                      string                                  `json:"type"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *FirewallPolicyDestinationSiteToSiteVpnTunnelFilter) UnmarshalJSON(data []byte) error {
	type plain FirewallPolicyDestinationSiteToSiteVpnTunnelFilter
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m FirewallPolicyDestinationSiteToSiteVpnTunnelFilter) MarshalJSON() ([]byte, error) {
	type plain FirewallPolicyDestinationSiteToSiteVpnTunnelFilter
	if m.Type == "" {
		m.Type = "SITE_TO_SITE_VPN_TUNNEL"
	}
	return core.EncodeObject(plain(m), m.Extra)
}

// FirewallPolicyDestinationTrafficFilter holds one of its variants. Only Raw is set when the type is newer than this SDK.
type FirewallPolicyDestinationTrafficFilter struct {
	FirewallPolicyDestinationApplicationCategoryFilter *FirewallPolicyDestinationApplicationCategoryFilter
	FirewallPolicyDestinationApplicationFilter         *FirewallPolicyDestinationApplicationFilter
	FirewallPolicyDestinationDomainFilter              *FirewallPolicyDestinationDomainFilter
	FirewallPolicyDestinationIPAddressFilter           *FirewallPolicyDestinationIPAddressFilter
	FirewallPolicyDestinationIpv6IidFilter             *FirewallPolicyDestinationIpv6IidFilter
	FirewallPolicyDestinationNetworkFilter             *FirewallPolicyDestinationNetworkFilter
	FirewallPolicyDestinationPortFilter                *FirewallPolicyDestinationPortFilter
	FirewallPolicyDestinationRegionFilter              *FirewallPolicyDestinationRegionFilter
	FirewallPolicyDestinationSiteToSiteVpnTunnelFilter *FirewallPolicyDestinationSiteToSiteVpnTunnelFilter
	FirewallPolicyDestinationVpnServerFilter           *FirewallPolicyDestinationVpnServerFilter
	Raw                                                json.RawMessage
}

func (m *FirewallPolicyDestinationTrafficFilter) UnmarshalJSON(data []byte) error {
	*m = FirewallPolicyDestinationTrafficFilter{Raw: append(json.RawMessage(nil), data...)}
	switch core.Tag(data, "type") {
	case "APPLICATION_CATEGORY":
		return json.Unmarshal(data, &m.FirewallPolicyDestinationApplicationCategoryFilter)
	case "APPLICATION":
		return json.Unmarshal(data, &m.FirewallPolicyDestinationApplicationFilter)
	case "DOMAIN":
		return json.Unmarshal(data, &m.FirewallPolicyDestinationDomainFilter)
	case "IP_ADDRESS":
		return json.Unmarshal(data, &m.FirewallPolicyDestinationIPAddressFilter)
	case "IPV6_IID":
		return json.Unmarshal(data, &m.FirewallPolicyDestinationIpv6IidFilter)
	case "NETWORK":
		return json.Unmarshal(data, &m.FirewallPolicyDestinationNetworkFilter)
	case "PORT":
		return json.Unmarshal(data, &m.FirewallPolicyDestinationPortFilter)
	case "REGION":
		return json.Unmarshal(data, &m.FirewallPolicyDestinationRegionFilter)
	case "SITE_TO_SITE_VPN_TUNNEL":
		return json.Unmarshal(data, &m.FirewallPolicyDestinationSiteToSiteVpnTunnelFilter)
	case "VPN_SERVER":
		return json.Unmarshal(data, &m.FirewallPolicyDestinationVpnServerFilter)
	}
	return nil
}

func (m FirewallPolicyDestinationTrafficFilter) MarshalJSON() ([]byte, error) {
	switch {
	case m.FirewallPolicyDestinationApplicationCategoryFilter != nil:
		return json.Marshal(m.FirewallPolicyDestinationApplicationCategoryFilter)
	case m.FirewallPolicyDestinationApplicationFilter != nil:
		return json.Marshal(m.FirewallPolicyDestinationApplicationFilter)
	case m.FirewallPolicyDestinationDomainFilter != nil:
		return json.Marshal(m.FirewallPolicyDestinationDomainFilter)
	case m.FirewallPolicyDestinationIPAddressFilter != nil:
		return json.Marshal(m.FirewallPolicyDestinationIPAddressFilter)
	case m.FirewallPolicyDestinationIpv6IidFilter != nil:
		return json.Marshal(m.FirewallPolicyDestinationIpv6IidFilter)
	case m.FirewallPolicyDestinationNetworkFilter != nil:
		return json.Marshal(m.FirewallPolicyDestinationNetworkFilter)
	case m.FirewallPolicyDestinationPortFilter != nil:
		return json.Marshal(m.FirewallPolicyDestinationPortFilter)
	case m.FirewallPolicyDestinationRegionFilter != nil:
		return json.Marshal(m.FirewallPolicyDestinationRegionFilter)
	case m.FirewallPolicyDestinationSiteToSiteVpnTunnelFilter != nil:
		return json.Marshal(m.FirewallPolicyDestinationSiteToSiteVpnTunnelFilter)
	case m.FirewallPolicyDestinationVpnServerFilter != nil:
		return json.Marshal(m.FirewallPolicyDestinationVpnServerFilter)
	case m.Raw != nil:
		return m.Raw, nil
	}
	return []byte("null"), nil
}

// FirewallPolicyDestinationVpnServerFilter is an API object.
type FirewallPolicyDestinationVpnServerFilter struct {
	PortFilter      *FirewallPolicyPortFilter     `json:"portFilter,omitzero"`
	Type            string                        `json:"type"`
	VpnServerFilter FirewallPolicyVpnServerFilter `json:"vpnServerFilter"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *FirewallPolicyDestinationVpnServerFilter) UnmarshalJSON(data []byte) error {
	type plain FirewallPolicyDestinationVpnServerFilter
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m FirewallPolicyDestinationVpnServerFilter) MarshalJSON() ([]byte, error) {
	type plain FirewallPolicyDestinationVpnServerFilter
	if m.Type == "" {
		m.Type = "VPN_SERVER"
	}
	return core.EncodeObject(plain(m), m.Extra)
}

// FirewallPolicyDomainFilter holds one of its variants. Only Raw is set when the type is newer than this SDK.
type FirewallPolicyDomainFilter struct {
	FirewallPolicySpecificDomainFilter *FirewallPolicySpecificDomainFilter
	Raw                                json.RawMessage
}

func (m *FirewallPolicyDomainFilter) UnmarshalJSON(data []byte) error {
	*m = FirewallPolicyDomainFilter{Raw: append(json.RawMessage(nil), data...)}
	switch core.Tag(data, "type") {
	case "DOMAINS":
		return json.Unmarshal(data, &m.FirewallPolicySpecificDomainFilter)
	}
	return nil
}

func (m FirewallPolicyDomainFilter) MarshalJSON() ([]byte, error) {
	switch {
	case m.FirewallPolicySpecificDomainFilter != nil:
		return json.Marshal(m.FirewallPolicySpecificDomainFilter)
	case m.Raw != nil:
		return m.Raw, nil
	}
	return []byte("null"), nil
}

// FirewallPolicyIPAddressFilter holds one of its variants. Only Raw is set when the type is newer than this SDK.
type FirewallPolicyIPAddressFilter struct {
	FirewallPolicyIPAddressTrafficMatchingListFilter *FirewallPolicyIPAddressTrafficMatchingListFilter
	FirewallPolicySpecificIPAddressFilter            *FirewallPolicySpecificIPAddressFilter
	Raw                                              json.RawMessage
}

func (m *FirewallPolicyIPAddressFilter) UnmarshalJSON(data []byte) error {
	*m = FirewallPolicyIPAddressFilter{Raw: append(json.RawMessage(nil), data...)}
	switch core.Tag(data, "type") {
	case "TRAFFIC_MATCHING_LIST":
		return json.Unmarshal(data, &m.FirewallPolicyIPAddressTrafficMatchingListFilter)
	case "IP_ADDRESSES":
		return json.Unmarshal(data, &m.FirewallPolicySpecificIPAddressFilter)
	}
	return nil
}

func (m FirewallPolicyIPAddressFilter) MarshalJSON() ([]byte, error) {
	switch {
	case m.FirewallPolicyIPAddressTrafficMatchingListFilter != nil:
		return json.Marshal(m.FirewallPolicyIPAddressTrafficMatchingListFilter)
	case m.FirewallPolicySpecificIPAddressFilter != nil:
		return json.Marshal(m.FirewallPolicySpecificIPAddressFilter)
	case m.Raw != nil:
		return m.Raw, nil
	}
	return []byte("null"), nil
}

// FirewallPolicyIPAddressTrafficMatchingListFilter is an API object.
type FirewallPolicyIPAddressTrafficMatchingListFilter struct {
	MatchOpposite         bool   `json:"matchOpposite"`
	TrafficMatchingListID string `json:"trafficMatchingListId"`
	Type                  string `json:"type"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *FirewallPolicyIPAddressTrafficMatchingListFilter) UnmarshalJSON(data []byte) error {
	type plain FirewallPolicyIPAddressTrafficMatchingListFilter
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m FirewallPolicyIPAddressTrafficMatchingListFilter) MarshalJSON() ([]byte, error) {
	type plain FirewallPolicyIPAddressTrafficMatchingListFilter
	if m.Type == "" {
		m.Type = "TRAFFIC_MATCHING_LIST"
	}
	return core.EncodeObject(plain(m), m.Extra)
}

// FirewallPolicyIPMatchingIPAddress is an API object.
type FirewallPolicyIPMatchingIPAddress struct {
	Type  string `json:"type"`
	Value string `json:"value"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *FirewallPolicyIPMatchingIPAddress) UnmarshalJSON(data []byte) error {
	type plain FirewallPolicyIPMatchingIPAddress
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m FirewallPolicyIPMatchingIPAddress) MarshalJSON() ([]byte, error) {
	type plain FirewallPolicyIPMatchingIPAddress
	if m.Type == "" {
		m.Type = "IP_ADDRESS"
	}
	return core.EncodeObject(plain(m), m.Extra)
}

// FirewallPolicyIPMatchingRange is an API object.
type FirewallPolicyIPMatchingRange struct {
	Start string `json:"start"`
	Stop  string `json:"stop"`
	Type  string `json:"type"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *FirewallPolicyIPMatchingRange) UnmarshalJSON(data []byte) error {
	type plain FirewallPolicyIPMatchingRange
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m FirewallPolicyIPMatchingRange) MarshalJSON() ([]byte, error) {
	type plain FirewallPolicyIPMatchingRange
	if m.Type == "" {
		m.Type = "IP_ADDRESS_RANGE"
	}
	return core.EncodeObject(plain(m), m.Extra)
}

// FirewallPolicyIPMatchingSubnet is an API object.
type FirewallPolicyIPMatchingSubnet struct {
	Type  string `json:"type"`
	Value string `json:"value"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *FirewallPolicyIPMatchingSubnet) UnmarshalJSON(data []byte) error {
	type plain FirewallPolicyIPMatchingSubnet
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m FirewallPolicyIPMatchingSubnet) MarshalJSON() ([]byte, error) {
	type plain FirewallPolicyIPMatchingSubnet
	if m.Type == "" {
		m.Type = "SUBNET"
	}
	return core.EncodeObject(plain(m), m.Extra)
}

// FirewallPolicyIPProtocolScope holds one of its variants. Only Raw is set when the type is newer than this SDK.
type FirewallPolicyIPProtocolScope struct {
	FirewallPolicyIpv4AndIpv6ProtocolScope *FirewallPolicyIpv4AndIpv6ProtocolScope
	FirewallPolicyIpv4ProtocolScope        *FirewallPolicyIpv4ProtocolScope
	FirewallPolicyIpv6ProtocolScope        *FirewallPolicyIpv6ProtocolScope
	Raw                                    json.RawMessage
}

func (m *FirewallPolicyIPProtocolScope) UnmarshalJSON(data []byte) error {
	*m = FirewallPolicyIPProtocolScope{Raw: append(json.RawMessage(nil), data...)}
	switch core.Tag(data, "ipVersion") {
	case "IPV4_AND_IPV6":
		return json.Unmarshal(data, &m.FirewallPolicyIpv4AndIpv6ProtocolScope)
	case "IPV4":
		return json.Unmarshal(data, &m.FirewallPolicyIpv4ProtocolScope)
	case "IPV6":
		return json.Unmarshal(data, &m.FirewallPolicyIpv6ProtocolScope)
	}
	return nil
}

func (m FirewallPolicyIPProtocolScope) MarshalJSON() ([]byte, error) {
	switch {
	case m.FirewallPolicyIpv4AndIpv6ProtocolScope != nil:
		return json.Marshal(m.FirewallPolicyIpv4AndIpv6ProtocolScope)
	case m.FirewallPolicyIpv4ProtocolScope != nil:
		return json.Marshal(m.FirewallPolicyIpv4ProtocolScope)
	case m.FirewallPolicyIpv6ProtocolScope != nil:
		return json.Marshal(m.FirewallPolicyIpv6ProtocolScope)
	case m.Raw != nil:
		return m.Raw, nil
	}
	return []byte("null"), nil
}

// FirewallPolicyIpsecFilter lists the known values. Newer values are kept as they are.
type FirewallPolicyIpsecFilter string

const (
	FirewallPolicyIpsecFilterMatchEncrypted    FirewallPolicyIpsecFilter = "MATCH_ENCRYPTED"
	FirewallPolicyIpsecFilterMatchNotEncrypted FirewallPolicyIpsecFilter = "MATCH_NOT_ENCRYPTED"
)

// FirewallPolicyIpv4AndIpv6NamedProtocol holds one of its variants. Only Raw is set when the type is newer than this SDK.
type FirewallPolicyIpv4AndIpv6NamedProtocol struct {
	FirewallPolicyIpv4AndIpv6NamedProtocolDefault *FirewallPolicyIpv4AndIpv6NamedProtocolDefault
	Raw                                           json.RawMessage
}

func (m *FirewallPolicyIpv4AndIpv6NamedProtocol) UnmarshalJSON(data []byte) error {
	*m = FirewallPolicyIpv4AndIpv6NamedProtocol{Raw: append(json.RawMessage(nil), data...)}
	switch core.Tag(data, "name") {
	case "AH", "DCCP", "EIGRP", "ESP", "GRE", "IPCOMP", "ISIS", "L2TP", "MANET", "MOBILITY_HEADER", "MPLS_IN_IP", "OSPF", "PIM", "RSVP", "SCTP", "SHIM6", "TCP", "UDP", "VRRP":
		return json.Unmarshal(data, &m.FirewallPolicyIpv4AndIpv6NamedProtocolDefault)
	}
	return nil
}

func (m FirewallPolicyIpv4AndIpv6NamedProtocol) MarshalJSON() ([]byte, error) {
	switch {
	case m.FirewallPolicyIpv4AndIpv6NamedProtocolDefault != nil:
		return json.Marshal(m.FirewallPolicyIpv4AndIpv6NamedProtocolDefault)
	case m.Raw != nil:
		return m.Raw, nil
	}
	return []byte("null"), nil
}

// FirewallPolicyIpv4AndIpv6NamedProtocolDefault is an API object.
type FirewallPolicyIpv4AndIpv6NamedProtocolDefault struct {
	Name FirewallPolicyIpv4AndIpv6NamedProtocolName `json:"name"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *FirewallPolicyIpv4AndIpv6NamedProtocolDefault) UnmarshalJSON(data []byte) error {
	type plain FirewallPolicyIpv4AndIpv6NamedProtocolDefault
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m FirewallPolicyIpv4AndIpv6NamedProtocolDefault) MarshalJSON() ([]byte, error) {
	type plain FirewallPolicyIpv4AndIpv6NamedProtocolDefault
	return core.EncodeObject(plain(m), m.Extra)
}

// FirewallPolicyIpv4AndIpv6NamedProtocolFilter is an API object.
type FirewallPolicyIpv4AndIpv6NamedProtocolFilter struct {
	MatchOpposite bool                                   `json:"matchOpposite"`
	Protocol      FirewallPolicyIpv4AndIpv6NamedProtocol `json:"protocol"`
	Type          string                                 `json:"type"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *FirewallPolicyIpv4AndIpv6NamedProtocolFilter) UnmarshalJSON(data []byte) error {
	type plain FirewallPolicyIpv4AndIpv6NamedProtocolFilter
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m FirewallPolicyIpv4AndIpv6NamedProtocolFilter) MarshalJSON() ([]byte, error) {
	type plain FirewallPolicyIpv4AndIpv6NamedProtocolFilter
	if m.Type == "" {
		m.Type = "NAMED_PROTOCOL"
	}
	return core.EncodeObject(plain(m), m.Extra)
}

// FirewallPolicyIpv4AndIpv6NamedProtocolName lists the known values. Newer values are kept as they are.
type FirewallPolicyIpv4AndIpv6NamedProtocolName string

const (
	FirewallPolicyIpv4AndIpv6NamedProtocolNameAh             FirewallPolicyIpv4AndIpv6NamedProtocolName = "ah"
	FirewallPolicyIpv4AndIpv6NamedProtocolNameAx25           FirewallPolicyIpv4AndIpv6NamedProtocolName = "ax.25"
	FirewallPolicyIpv4AndIpv6NamedProtocolNameDccp           FirewallPolicyIpv4AndIpv6NamedProtocolName = "dccp"
	FirewallPolicyIpv4AndIpv6NamedProtocolNameDdp            FirewallPolicyIpv4AndIpv6NamedProtocolName = "ddp"
	FirewallPolicyIpv4AndIpv6NamedProtocolNameEgp            FirewallPolicyIpv4AndIpv6NamedProtocolName = "egp"
	FirewallPolicyIpv4AndIpv6NamedProtocolNameEigrp          FirewallPolicyIpv4AndIpv6NamedProtocolName = "eigrp"
	FirewallPolicyIpv4AndIpv6NamedProtocolNameEncap          FirewallPolicyIpv4AndIpv6NamedProtocolName = "encap"
	FirewallPolicyIpv4AndIpv6NamedProtocolNameEsp            FirewallPolicyIpv4AndIpv6NamedProtocolName = "esp"
	FirewallPolicyIpv4AndIpv6NamedProtocolNameEtherip        FirewallPolicyIpv4AndIpv6NamedProtocolName = "etherip"
	FirewallPolicyIpv4AndIpv6NamedProtocolNameFc             FirewallPolicyIpv4AndIpv6NamedProtocolName = "fc"
	FirewallPolicyIpv4AndIpv6NamedProtocolNameGgp            FirewallPolicyIpv4AndIpv6NamedProtocolName = "ggp"
	FirewallPolicyIpv4AndIpv6NamedProtocolNameGre            FirewallPolicyIpv4AndIpv6NamedProtocolName = "gre"
	FirewallPolicyIpv4AndIpv6NamedProtocolNameHip            FirewallPolicyIpv4AndIpv6NamedProtocolName = "hip"
	FirewallPolicyIpv4AndIpv6NamedProtocolNameHmp            FirewallPolicyIpv4AndIpv6NamedProtocolName = "hmp"
	FirewallPolicyIpv4AndIpv6NamedProtocolNameIcmp           FirewallPolicyIpv4AndIpv6NamedProtocolName = "icmp"
	FirewallPolicyIpv4AndIpv6NamedProtocolNameIcmpv6         FirewallPolicyIpv4AndIpv6NamedProtocolName = "icmpv6"
	FirewallPolicyIpv4AndIpv6NamedProtocolNameIdprCmtp       FirewallPolicyIpv4AndIpv6NamedProtocolName = "idpr-cmtp"
	FirewallPolicyIpv4AndIpv6NamedProtocolNameIdrp           FirewallPolicyIpv4AndIpv6NamedProtocolName = "idrp"
	FirewallPolicyIpv4AndIpv6NamedProtocolNameIgmp           FirewallPolicyIpv4AndIpv6NamedProtocolName = "igmp"
	FirewallPolicyIpv4AndIpv6NamedProtocolNameIgp            FirewallPolicyIpv4AndIpv6NamedProtocolName = "igp"
	FirewallPolicyIpv4AndIpv6NamedProtocolNameIP             FirewallPolicyIpv4AndIpv6NamedProtocolName = "ip"
	FirewallPolicyIpv4AndIpv6NamedProtocolNameIpcomp         FirewallPolicyIpv4AndIpv6NamedProtocolName = "ipcomp"
	FirewallPolicyIpv4AndIpv6NamedProtocolNameIpencap        FirewallPolicyIpv4AndIpv6NamedProtocolName = "ipencap"
	FirewallPolicyIpv4AndIpv6NamedProtocolNameIpip           FirewallPolicyIpv4AndIpv6NamedProtocolName = "ipip"
	FirewallPolicyIpv4AndIpv6NamedProtocolNameIpv6           FirewallPolicyIpv4AndIpv6NamedProtocolName = "ipv6"
	FirewallPolicyIpv4AndIpv6NamedProtocolNameIpv6Frag       FirewallPolicyIpv4AndIpv6NamedProtocolName = "ipv6-frag"
	FirewallPolicyIpv4AndIpv6NamedProtocolNameIpv6Nonxt      FirewallPolicyIpv4AndIpv6NamedProtocolName = "ipv6-nonxt"
	FirewallPolicyIpv4AndIpv6NamedProtocolNameIpv6Opts       FirewallPolicyIpv4AndIpv6NamedProtocolName = "ipv6-opts"
	FirewallPolicyIpv4AndIpv6NamedProtocolNameIpv6Route      FirewallPolicyIpv4AndIpv6NamedProtocolName = "ipv6-route"
	FirewallPolicyIpv4AndIpv6NamedProtocolNameIsis           FirewallPolicyIpv4AndIpv6NamedProtocolName = "isis"
	FirewallPolicyIpv4AndIpv6NamedProtocolNameIsoTp4         FirewallPolicyIpv4AndIpv6NamedProtocolName = "iso-tp4"
	FirewallPolicyIpv4AndIpv6NamedProtocolNameL2Tp           FirewallPolicyIpv4AndIpv6NamedProtocolName = "l2tp"
	FirewallPolicyIpv4AndIpv6NamedProtocolNameManet          FirewallPolicyIpv4AndIpv6NamedProtocolName = "manet"
	FirewallPolicyIpv4AndIpv6NamedProtocolNameMobilityHeader FirewallPolicyIpv4AndIpv6NamedProtocolName = "mobility-header"
	FirewallPolicyIpv4AndIpv6NamedProtocolNameMplsInIP       FirewallPolicyIpv4AndIpv6NamedProtocolName = "mpls-in-ip"
	FirewallPolicyIpv4AndIpv6NamedProtocolNameOspf           FirewallPolicyIpv4AndIpv6NamedProtocolName = "ospf"
	FirewallPolicyIpv4AndIpv6NamedProtocolNamePim            FirewallPolicyIpv4AndIpv6NamedProtocolName = "pim"
	FirewallPolicyIpv4AndIpv6NamedProtocolNamePup            FirewallPolicyIpv4AndIpv6NamedProtocolName = "pup"
	FirewallPolicyIpv4AndIpv6NamedProtocolNameRdp            FirewallPolicyIpv4AndIpv6NamedProtocolName = "rdp"
	FirewallPolicyIpv4AndIpv6NamedProtocolNameRohc           FirewallPolicyIpv4AndIpv6NamedProtocolName = "rohc"
	FirewallPolicyIpv4AndIpv6NamedProtocolNameRspf           FirewallPolicyIpv4AndIpv6NamedProtocolName = "rspf"
	FirewallPolicyIpv4AndIpv6NamedProtocolNameRsvp           FirewallPolicyIpv4AndIpv6NamedProtocolName = "rsvp"
	FirewallPolicyIpv4AndIpv6NamedProtocolNameSctp           FirewallPolicyIpv4AndIpv6NamedProtocolName = "sctp"
	FirewallPolicyIpv4AndIpv6NamedProtocolNameShim6          FirewallPolicyIpv4AndIpv6NamedProtocolName = "shim6"
	FirewallPolicyIpv4AndIpv6NamedProtocolNameSkip           FirewallPolicyIpv4AndIpv6NamedProtocolName = "skip"
	FirewallPolicyIpv4AndIpv6NamedProtocolNameSt             FirewallPolicyIpv4AndIpv6NamedProtocolName = "st"
	FirewallPolicyIpv4AndIpv6NamedProtocolNameTcp            FirewallPolicyIpv4AndIpv6NamedProtocolName = "tcp"
	FirewallPolicyIpv4AndIpv6NamedProtocolNameTcpUdp         FirewallPolicyIpv4AndIpv6NamedProtocolName = "tcp_udp"
	FirewallPolicyIpv4AndIpv6NamedProtocolNameUdp            FirewallPolicyIpv4AndIpv6NamedProtocolName = "udp"
	FirewallPolicyIpv4AndIpv6NamedProtocolNameUdplite        FirewallPolicyIpv4AndIpv6NamedProtocolName = "udplite"
	FirewallPolicyIpv4AndIpv6NamedProtocolNameVmtp           FirewallPolicyIpv4AndIpv6NamedProtocolName = "vmtp"
	FirewallPolicyIpv4AndIpv6NamedProtocolNameVrrp           FirewallPolicyIpv4AndIpv6NamedProtocolName = "vrrp"
	FirewallPolicyIpv4AndIpv6NamedProtocolNameWesp           FirewallPolicyIpv4AndIpv6NamedProtocolName = "wesp"
	FirewallPolicyIpv4AndIpv6NamedProtocolNameXnsIdp         FirewallPolicyIpv4AndIpv6NamedProtocolName = "xns-idp"
	FirewallPolicyIpv4AndIpv6NamedProtocolNameXtp            FirewallPolicyIpv4AndIpv6NamedProtocolName = "xtp"
)

// FirewallPolicyIpv4AndIpv6Protocol holds one of its variants. Only Raw is set when the type is newer than this SDK.
type FirewallPolicyIpv4AndIpv6Protocol struct {
	FirewallPolicyIpv4AndIpv6NamedProtocolFilter  *FirewallPolicyIpv4AndIpv6NamedProtocolFilter
	FirewallPolicyIpv4AndIpv6ProtocolNumber       *FirewallPolicyIpv4AndIpv6ProtocolNumber
	FirewallPolicyIpv4AndIpv6ProtocolPresetFilter *FirewallPolicyIpv4AndIpv6ProtocolPresetFilter
	Raw                                           json.RawMessage
}

func (m *FirewallPolicyIpv4AndIpv6Protocol) UnmarshalJSON(data []byte) error {
	*m = FirewallPolicyIpv4AndIpv6Protocol{Raw: append(json.RawMessage(nil), data...)}
	switch core.Tag(data, "type") {
	case "NAMED_PROTOCOL":
		return json.Unmarshal(data, &m.FirewallPolicyIpv4AndIpv6NamedProtocolFilter)
	case "PROTOCOL_NUMBER":
		return json.Unmarshal(data, &m.FirewallPolicyIpv4AndIpv6ProtocolNumber)
	case "PRESET":
		return json.Unmarshal(data, &m.FirewallPolicyIpv4AndIpv6ProtocolPresetFilter)
	}
	return nil
}

func (m FirewallPolicyIpv4AndIpv6Protocol) MarshalJSON() ([]byte, error) {
	switch {
	case m.FirewallPolicyIpv4AndIpv6NamedProtocolFilter != nil:
		return json.Marshal(m.FirewallPolicyIpv4AndIpv6NamedProtocolFilter)
	case m.FirewallPolicyIpv4AndIpv6ProtocolNumber != nil:
		return json.Marshal(m.FirewallPolicyIpv4AndIpv6ProtocolNumber)
	case m.FirewallPolicyIpv4AndIpv6ProtocolPresetFilter != nil:
		return json.Marshal(m.FirewallPolicyIpv4AndIpv6ProtocolPresetFilter)
	case m.Raw != nil:
		return m.Raw, nil
	}
	return []byte("null"), nil
}

// FirewallPolicyIpv4AndIpv6ProtocolNumber is an API object.
type FirewallPolicyIpv4AndIpv6ProtocolNumber struct {
	MatchOpposite  bool   `json:"matchOpposite"`
	ProtocolNumber int64  `json:"protocolNumber"`
	Type           string `json:"type"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *FirewallPolicyIpv4AndIpv6ProtocolNumber) UnmarshalJSON(data []byte) error {
	type plain FirewallPolicyIpv4AndIpv6ProtocolNumber
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m FirewallPolicyIpv4AndIpv6ProtocolNumber) MarshalJSON() ([]byte, error) {
	type plain FirewallPolicyIpv4AndIpv6ProtocolNumber
	if m.Type == "" {
		m.Type = "PROTOCOL_NUMBER"
	}
	return core.EncodeObject(plain(m), m.Extra)
}

// FirewallPolicyIpv4AndIpv6ProtocolPreset holds one of its variants. Only Raw is set when the type is newer than this SDK.
type FirewallPolicyIpv4AndIpv6ProtocolPreset struct {
	FirewallPolicyIpv4AndIpv6ProtocolPresetTcpUdp *FirewallPolicyIpv4AndIpv6ProtocolPresetTcpUdp
	Raw                                           json.RawMessage
}

func (m *FirewallPolicyIpv4AndIpv6ProtocolPreset) UnmarshalJSON(data []byte) error {
	*m = FirewallPolicyIpv4AndIpv6ProtocolPreset{Raw: append(json.RawMessage(nil), data...)}
	switch core.Tag(data, "name") {
	case "TCP_UDP":
		return json.Unmarshal(data, &m.FirewallPolicyIpv4AndIpv6ProtocolPresetTcpUdp)
	}
	return nil
}

func (m FirewallPolicyIpv4AndIpv6ProtocolPreset) MarshalJSON() ([]byte, error) {
	switch {
	case m.FirewallPolicyIpv4AndIpv6ProtocolPresetTcpUdp != nil:
		return json.Marshal(m.FirewallPolicyIpv4AndIpv6ProtocolPresetTcpUdp)
	case m.Raw != nil:
		return m.Raw, nil
	}
	return []byte("null"), nil
}

// FirewallPolicyIpv4AndIpv6ProtocolPresetFilter is an API object.
type FirewallPolicyIpv4AndIpv6ProtocolPresetFilter struct {
	Preset FirewallPolicyIpv4AndIpv6ProtocolPreset `json:"preset"`
	Type   string                                  `json:"type"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *FirewallPolicyIpv4AndIpv6ProtocolPresetFilter) UnmarshalJSON(data []byte) error {
	type plain FirewallPolicyIpv4AndIpv6ProtocolPresetFilter
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m FirewallPolicyIpv4AndIpv6ProtocolPresetFilter) MarshalJSON() ([]byte, error) {
	type plain FirewallPolicyIpv4AndIpv6ProtocolPresetFilter
	if m.Type == "" {
		m.Type = "PRESET"
	}
	return core.EncodeObject(plain(m), m.Extra)
}

// FirewallPolicyIpv4AndIpv6ProtocolPresetTcpUdp is an API object.
type FirewallPolicyIpv4AndIpv6ProtocolPresetTcpUdp struct {
	Name string `json:"name"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *FirewallPolicyIpv4AndIpv6ProtocolPresetTcpUdp) UnmarshalJSON(data []byte) error {
	type plain FirewallPolicyIpv4AndIpv6ProtocolPresetTcpUdp
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m FirewallPolicyIpv4AndIpv6ProtocolPresetTcpUdp) MarshalJSON() ([]byte, error) {
	type plain FirewallPolicyIpv4AndIpv6ProtocolPresetTcpUdp
	if m.Name == "" {
		m.Name = "TCP_UDP"
	}
	return core.EncodeObject(plain(m), m.Extra)
}

// FirewallPolicyIpv4AndIpv6ProtocolScope is an API object.
type FirewallPolicyIpv4AndIpv6ProtocolScope struct {
	IPVersion      string                             `json:"ipVersion"`
	ProtocolFilter *FirewallPolicyIpv4AndIpv6Protocol `json:"protocolFilter,omitzero"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *FirewallPolicyIpv4AndIpv6ProtocolScope) UnmarshalJSON(data []byte) error {
	type plain FirewallPolicyIpv4AndIpv6ProtocolScope
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m FirewallPolicyIpv4AndIpv6ProtocolScope) MarshalJSON() ([]byte, error) {
	type plain FirewallPolicyIpv4AndIpv6ProtocolScope
	if m.IPVersion == "" {
		m.IPVersion = "IPV4_AND_IPV6"
	}
	return core.EncodeObject(plain(m), m.Extra)
}

// FirewallPolicyIpv4NamedProtocol holds one of its variants. Only Raw is set when the type is newer than this SDK.
type FirewallPolicyIpv4NamedProtocol struct {
	FirewallPolicyIpv4NamedProtocolDefault *FirewallPolicyIpv4NamedProtocolDefault
	FirewallPolicyIpv4NamedProtocolIcmp    *FirewallPolicyIpv4NamedProtocolIcmp
	Raw                                    json.RawMessage
}

func (m *FirewallPolicyIpv4NamedProtocol) UnmarshalJSON(data []byte) error {
	*m = FirewallPolicyIpv4NamedProtocol{Raw: append(json.RawMessage(nil), data...)}
	switch core.Tag(data, "name") {
	case "AH", "AX_25", "DCCP", "DDP", "EGP", "EIGRP", "ENCAP", "ESP", "ETHERIP", "FC", "GGP", "GRE", "HIP", "HMP", "IDPR_CMTP", "IDRP", "IGMP", "IGP", "IP", "IPCOMP", "IPENCAP", "IPIP", "ISIS", "ISO_TP4", "L2TP", "MANET", "MOBILITY_HEADER", "MPLS_IN_IP", "OSPF", "PIM", "PUP", "RDP", "ROHC", "RSPF", "RSVP", "SCTP", "SHIM6", "SKIP", "ST", "TCP", "UDP", "UDPLITE", "VMTP", "VRRP", "WESP", "XNS_IDP", "XTP":
		return json.Unmarshal(data, &m.FirewallPolicyIpv4NamedProtocolDefault)
	case "ICMP":
		return json.Unmarshal(data, &m.FirewallPolicyIpv4NamedProtocolIcmp)
	}
	return nil
}

func (m FirewallPolicyIpv4NamedProtocol) MarshalJSON() ([]byte, error) {
	switch {
	case m.FirewallPolicyIpv4NamedProtocolDefault != nil:
		return json.Marshal(m.FirewallPolicyIpv4NamedProtocolDefault)
	case m.FirewallPolicyIpv4NamedProtocolIcmp != nil:
		return json.Marshal(m.FirewallPolicyIpv4NamedProtocolIcmp)
	case m.Raw != nil:
		return m.Raw, nil
	}
	return []byte("null"), nil
}

// FirewallPolicyIpv4NamedProtocolDefault is an API object.
type FirewallPolicyIpv4NamedProtocolDefault struct {
	Name *FirewallPolicyIpv4NamedProtocolName `json:"name,omitzero"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *FirewallPolicyIpv4NamedProtocolDefault) UnmarshalJSON(data []byte) error {
	type plain FirewallPolicyIpv4NamedProtocolDefault
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m FirewallPolicyIpv4NamedProtocolDefault) MarshalJSON() ([]byte, error) {
	type plain FirewallPolicyIpv4NamedProtocolDefault
	return core.EncodeObject(plain(m), m.Extra)
}

// FirewallPolicyIpv4NamedProtocolFilter is an API object.
type FirewallPolicyIpv4NamedProtocolFilter struct {
	MatchOpposite bool                            `json:"matchOpposite"`
	Protocol      FirewallPolicyIpv4NamedProtocol `json:"protocol"`
	Type          string                          `json:"type"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *FirewallPolicyIpv4NamedProtocolFilter) UnmarshalJSON(data []byte) error {
	type plain FirewallPolicyIpv4NamedProtocolFilter
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m FirewallPolicyIpv4NamedProtocolFilter) MarshalJSON() ([]byte, error) {
	type plain FirewallPolicyIpv4NamedProtocolFilter
	if m.Type == "" {
		m.Type = "NAMED_PROTOCOL"
	}
	return core.EncodeObject(plain(m), m.Extra)
}

// FirewallPolicyIpv4NamedProtocolIcmp is an API object.
type FirewallPolicyIpv4NamedProtocolIcmp struct {
	Name           *FirewallPolicyIpv4NamedProtocolName               `json:"name,omitzero"`
	TypenameFilter *FirewallPolicyIpv4NamedProtocolIcmpTypenameFilter `json:"typenameFilter,omitzero"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *FirewallPolicyIpv4NamedProtocolIcmp) UnmarshalJSON(data []byte) error {
	type plain FirewallPolicyIpv4NamedProtocolIcmp
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m FirewallPolicyIpv4NamedProtocolIcmp) MarshalJSON() ([]byte, error) {
	type plain FirewallPolicyIpv4NamedProtocolIcmp
	if m.Name == nil {
		m.Name = core.Ptr(FirewallPolicyIpv4NamedProtocolName("ICMP"))
	}
	return core.EncodeObject(plain(m), m.Extra)
}

// FirewallPolicyIpv4NamedProtocolIcmpTypenameFilter lists the known values. Newer values are kept as they are.
type FirewallPolicyIpv4NamedProtocolIcmpTypenameFilter string

const (
	FirewallPolicyIpv4NamedProtocolIcmpTypenameFilterAddressMaskReply        FirewallPolicyIpv4NamedProtocolIcmpTypenameFilter = "ADDRESS_MASK_REPLY"
	FirewallPolicyIpv4NamedProtocolIcmpTypenameFilterAddressMaskRequest      FirewallPolicyIpv4NamedProtocolIcmpTypenameFilter = "ADDRESS_MASK_REQUEST"
	FirewallPolicyIpv4NamedProtocolIcmpTypenameFilterCommunicationProhibited FirewallPolicyIpv4NamedProtocolIcmpTypenameFilter = "COMMUNICATION_PROHIBITED"
	FirewallPolicyIpv4NamedProtocolIcmpTypenameFilterDestinationUnreachable  FirewallPolicyIpv4NamedProtocolIcmpTypenameFilter = "DESTINATION_UNREACHABLE"
	FirewallPolicyIpv4NamedProtocolIcmpTypenameFilterEchoReply               FirewallPolicyIpv4NamedProtocolIcmpTypenameFilter = "ECHO_REPLY"
	FirewallPolicyIpv4NamedProtocolIcmpTypenameFilterEchoRequest             FirewallPolicyIpv4NamedProtocolIcmpTypenameFilter = "ECHO_REQUEST"
	FirewallPolicyIpv4NamedProtocolIcmpTypenameFilterFragmentationNeeded     FirewallPolicyIpv4NamedProtocolIcmpTypenameFilter = "FRAGMENTATION_NEEDED"
	FirewallPolicyIpv4NamedProtocolIcmpTypenameFilterHostPrecedenceViolation FirewallPolicyIpv4NamedProtocolIcmpTypenameFilter = "HOST_PRECEDENCE_VIOLATION"
	FirewallPolicyIpv4NamedProtocolIcmpTypenameFilterHostProhibited          FirewallPolicyIpv4NamedProtocolIcmpTypenameFilter = "HOST_PROHIBITED"
	FirewallPolicyIpv4NamedProtocolIcmpTypenameFilterHostRedirect            FirewallPolicyIpv4NamedProtocolIcmpTypenameFilter = "HOST_REDIRECT"
	FirewallPolicyIpv4NamedProtocolIcmpTypenameFilterHostUnknown             FirewallPolicyIpv4NamedProtocolIcmpTypenameFilter = "HOST_UNKNOWN"
	FirewallPolicyIpv4NamedProtocolIcmpTypenameFilterHostUnreachable         FirewallPolicyIpv4NamedProtocolIcmpTypenameFilter = "HOST_UNREACHABLE"
	FirewallPolicyIpv4NamedProtocolIcmpTypenameFilterIPHeaderBad             FirewallPolicyIpv4NamedProtocolIcmpTypenameFilter = "IP_HEADER_BAD"
	FirewallPolicyIpv4NamedProtocolIcmpTypenameFilterNetworkProhibited       FirewallPolicyIpv4NamedProtocolIcmpTypenameFilter = "NETWORK_PROHIBITED"
	FirewallPolicyIpv4NamedProtocolIcmpTypenameFilterNetworkRedirect         FirewallPolicyIpv4NamedProtocolIcmpTypenameFilter = "NETWORK_REDIRECT"
	FirewallPolicyIpv4NamedProtocolIcmpTypenameFilterNetworkUnknown          FirewallPolicyIpv4NamedProtocolIcmpTypenameFilter = "NETWORK_UNKNOWN"
	FirewallPolicyIpv4NamedProtocolIcmpTypenameFilterNetworkUnreachable      FirewallPolicyIpv4NamedProtocolIcmpTypenameFilter = "NETWORK_UNREACHABLE"
	FirewallPolicyIpv4NamedProtocolIcmpTypenameFilterParameterProblem        FirewallPolicyIpv4NamedProtocolIcmpTypenameFilter = "PARAMETER_PROBLEM"
	FirewallPolicyIpv4NamedProtocolIcmpTypenameFilterPortUnreachable         FirewallPolicyIpv4NamedProtocolIcmpTypenameFilter = "PORT_UNREACHABLE"
	FirewallPolicyIpv4NamedProtocolIcmpTypenameFilterPrecedenceCutoff        FirewallPolicyIpv4NamedProtocolIcmpTypenameFilter = "PRECEDENCE_CUTOFF"
	FirewallPolicyIpv4NamedProtocolIcmpTypenameFilterProtocolUnreachable     FirewallPolicyIpv4NamedProtocolIcmpTypenameFilter = "PROTOCOL_UNREACHABLE"
	FirewallPolicyIpv4NamedProtocolIcmpTypenameFilterRedirect                FirewallPolicyIpv4NamedProtocolIcmpTypenameFilter = "REDIRECT"
	FirewallPolicyIpv4NamedProtocolIcmpTypenameFilterRequiredOptionMissing   FirewallPolicyIpv4NamedProtocolIcmpTypenameFilter = "REQUIRED_OPTION_MISSING"
	FirewallPolicyIpv4NamedProtocolIcmpTypenameFilterRouterAdvertisement     FirewallPolicyIpv4NamedProtocolIcmpTypenameFilter = "ROUTER_ADVERTISEMENT"
	FirewallPolicyIpv4NamedProtocolIcmpTypenameFilterRouterSolicitation      FirewallPolicyIpv4NamedProtocolIcmpTypenameFilter = "ROUTER_SOLICITATION"
	FirewallPolicyIpv4NamedProtocolIcmpTypenameFilterSourceQuench            FirewallPolicyIpv4NamedProtocolIcmpTypenameFilter = "SOURCE_QUENCH"
	FirewallPolicyIpv4NamedProtocolIcmpTypenameFilterSourceRouteFailed       FirewallPolicyIpv4NamedProtocolIcmpTypenameFilter = "SOURCE_ROUTE_FAILED"
	FirewallPolicyIpv4NamedProtocolIcmpTypenameFilterTimeExceeded            FirewallPolicyIpv4NamedProtocolIcmpTypenameFilter = "TIME_EXCEEDED"
	FirewallPolicyIpv4NamedProtocolIcmpTypenameFilterTimestampReply          FirewallPolicyIpv4NamedProtocolIcmpTypenameFilter = "TIMESTAMP_REPLY"
	FirewallPolicyIpv4NamedProtocolIcmpTypenameFilterTimestampRequest        FirewallPolicyIpv4NamedProtocolIcmpTypenameFilter = "TIMESTAMP_REQUEST"
	FirewallPolicyIpv4NamedProtocolIcmpTypenameFilterTosHostRedirect         FirewallPolicyIpv4NamedProtocolIcmpTypenameFilter = "TOS_HOST_REDIRECT"
	FirewallPolicyIpv4NamedProtocolIcmpTypenameFilterTosHostUnreachable      FirewallPolicyIpv4NamedProtocolIcmpTypenameFilter = "TOS_HOST_UNREACHABLE"
	FirewallPolicyIpv4NamedProtocolIcmpTypenameFilterTosNetworkRedirect      FirewallPolicyIpv4NamedProtocolIcmpTypenameFilter = "TOS_NETWORK_REDIRECT"
	FirewallPolicyIpv4NamedProtocolIcmpTypenameFilterTosNetworkUnreachable   FirewallPolicyIpv4NamedProtocolIcmpTypenameFilter = "TOS_NETWORK_UNREACHABLE"
	FirewallPolicyIpv4NamedProtocolIcmpTypenameFilterTtlZeroDuringReassembly FirewallPolicyIpv4NamedProtocolIcmpTypenameFilter = "TTL_ZERO_DURING_REASSEMBLY"
	FirewallPolicyIpv4NamedProtocolIcmpTypenameFilterTtlZeroDuringTransit    FirewallPolicyIpv4NamedProtocolIcmpTypenameFilter = "TTL_ZERO_DURING_TRANSIT"
)

// FirewallPolicyIpv4NamedProtocolName lists the known values. Newer values are kept as they are.
type FirewallPolicyIpv4NamedProtocolName string

const (
	FirewallPolicyIpv4NamedProtocolNameAh             FirewallPolicyIpv4NamedProtocolName = "ah"
	FirewallPolicyIpv4NamedProtocolNameAx25           FirewallPolicyIpv4NamedProtocolName = "ax.25"
	FirewallPolicyIpv4NamedProtocolNameDccp           FirewallPolicyIpv4NamedProtocolName = "dccp"
	FirewallPolicyIpv4NamedProtocolNameDdp            FirewallPolicyIpv4NamedProtocolName = "ddp"
	FirewallPolicyIpv4NamedProtocolNameEgp            FirewallPolicyIpv4NamedProtocolName = "egp"
	FirewallPolicyIpv4NamedProtocolNameEigrp          FirewallPolicyIpv4NamedProtocolName = "eigrp"
	FirewallPolicyIpv4NamedProtocolNameEncap          FirewallPolicyIpv4NamedProtocolName = "encap"
	FirewallPolicyIpv4NamedProtocolNameEsp            FirewallPolicyIpv4NamedProtocolName = "esp"
	FirewallPolicyIpv4NamedProtocolNameEtherip        FirewallPolicyIpv4NamedProtocolName = "etherip"
	FirewallPolicyIpv4NamedProtocolNameFc             FirewallPolicyIpv4NamedProtocolName = "fc"
	FirewallPolicyIpv4NamedProtocolNameGgp            FirewallPolicyIpv4NamedProtocolName = "ggp"
	FirewallPolicyIpv4NamedProtocolNameGre            FirewallPolicyIpv4NamedProtocolName = "gre"
	FirewallPolicyIpv4NamedProtocolNameHip            FirewallPolicyIpv4NamedProtocolName = "hip"
	FirewallPolicyIpv4NamedProtocolNameHmp            FirewallPolicyIpv4NamedProtocolName = "hmp"
	FirewallPolicyIpv4NamedProtocolNameIcmp           FirewallPolicyIpv4NamedProtocolName = "icmp"
	FirewallPolicyIpv4NamedProtocolNameIcmpv6         FirewallPolicyIpv4NamedProtocolName = "icmpv6"
	FirewallPolicyIpv4NamedProtocolNameIdprCmtp       FirewallPolicyIpv4NamedProtocolName = "idpr-cmtp"
	FirewallPolicyIpv4NamedProtocolNameIdrp           FirewallPolicyIpv4NamedProtocolName = "idrp"
	FirewallPolicyIpv4NamedProtocolNameIgmp           FirewallPolicyIpv4NamedProtocolName = "igmp"
	FirewallPolicyIpv4NamedProtocolNameIgp            FirewallPolicyIpv4NamedProtocolName = "igp"
	FirewallPolicyIpv4NamedProtocolNameIP             FirewallPolicyIpv4NamedProtocolName = "ip"
	FirewallPolicyIpv4NamedProtocolNameIpcomp         FirewallPolicyIpv4NamedProtocolName = "ipcomp"
	FirewallPolicyIpv4NamedProtocolNameIpencap        FirewallPolicyIpv4NamedProtocolName = "ipencap"
	FirewallPolicyIpv4NamedProtocolNameIpip           FirewallPolicyIpv4NamedProtocolName = "ipip"
	FirewallPolicyIpv4NamedProtocolNameIpv6           FirewallPolicyIpv4NamedProtocolName = "ipv6"
	FirewallPolicyIpv4NamedProtocolNameIpv6Frag       FirewallPolicyIpv4NamedProtocolName = "ipv6-frag"
	FirewallPolicyIpv4NamedProtocolNameIpv6Nonxt      FirewallPolicyIpv4NamedProtocolName = "ipv6-nonxt"
	FirewallPolicyIpv4NamedProtocolNameIpv6Opts       FirewallPolicyIpv4NamedProtocolName = "ipv6-opts"
	FirewallPolicyIpv4NamedProtocolNameIpv6Route      FirewallPolicyIpv4NamedProtocolName = "ipv6-route"
	FirewallPolicyIpv4NamedProtocolNameIsis           FirewallPolicyIpv4NamedProtocolName = "isis"
	FirewallPolicyIpv4NamedProtocolNameIsoTp4         FirewallPolicyIpv4NamedProtocolName = "iso-tp4"
	FirewallPolicyIpv4NamedProtocolNameL2Tp           FirewallPolicyIpv4NamedProtocolName = "l2tp"
	FirewallPolicyIpv4NamedProtocolNameManet          FirewallPolicyIpv4NamedProtocolName = "manet"
	FirewallPolicyIpv4NamedProtocolNameMobilityHeader FirewallPolicyIpv4NamedProtocolName = "mobility-header"
	FirewallPolicyIpv4NamedProtocolNameMplsInIP       FirewallPolicyIpv4NamedProtocolName = "mpls-in-ip"
	FirewallPolicyIpv4NamedProtocolNameOspf           FirewallPolicyIpv4NamedProtocolName = "ospf"
	FirewallPolicyIpv4NamedProtocolNamePim            FirewallPolicyIpv4NamedProtocolName = "pim"
	FirewallPolicyIpv4NamedProtocolNamePup            FirewallPolicyIpv4NamedProtocolName = "pup"
	FirewallPolicyIpv4NamedProtocolNameRdp            FirewallPolicyIpv4NamedProtocolName = "rdp"
	FirewallPolicyIpv4NamedProtocolNameRohc           FirewallPolicyIpv4NamedProtocolName = "rohc"
	FirewallPolicyIpv4NamedProtocolNameRspf           FirewallPolicyIpv4NamedProtocolName = "rspf"
	FirewallPolicyIpv4NamedProtocolNameRsvp           FirewallPolicyIpv4NamedProtocolName = "rsvp"
	FirewallPolicyIpv4NamedProtocolNameSctp           FirewallPolicyIpv4NamedProtocolName = "sctp"
	FirewallPolicyIpv4NamedProtocolNameShim6          FirewallPolicyIpv4NamedProtocolName = "shim6"
	FirewallPolicyIpv4NamedProtocolNameSkip           FirewallPolicyIpv4NamedProtocolName = "skip"
	FirewallPolicyIpv4NamedProtocolNameSt             FirewallPolicyIpv4NamedProtocolName = "st"
	FirewallPolicyIpv4NamedProtocolNameTcp            FirewallPolicyIpv4NamedProtocolName = "tcp"
	FirewallPolicyIpv4NamedProtocolNameTcpUdp         FirewallPolicyIpv4NamedProtocolName = "tcp_udp"
	FirewallPolicyIpv4NamedProtocolNameUdp            FirewallPolicyIpv4NamedProtocolName = "udp"
	FirewallPolicyIpv4NamedProtocolNameUdplite        FirewallPolicyIpv4NamedProtocolName = "udplite"
	FirewallPolicyIpv4NamedProtocolNameVmtp           FirewallPolicyIpv4NamedProtocolName = "vmtp"
	FirewallPolicyIpv4NamedProtocolNameVrrp           FirewallPolicyIpv4NamedProtocolName = "vrrp"
	FirewallPolicyIpv4NamedProtocolNameWesp           FirewallPolicyIpv4NamedProtocolName = "wesp"
	FirewallPolicyIpv4NamedProtocolNameXnsIdp         FirewallPolicyIpv4NamedProtocolName = "xns-idp"
	FirewallPolicyIpv4NamedProtocolNameXtp            FirewallPolicyIpv4NamedProtocolName = "xtp"
)

// FirewallPolicyIpv4Protocol holds one of its variants. Only Raw is set when the type is newer than this SDK.
type FirewallPolicyIpv4Protocol struct {
	FirewallPolicyIpv4NamedProtocolFilter  *FirewallPolicyIpv4NamedProtocolFilter
	FirewallPolicyIpv4ProtocolNumber       *FirewallPolicyIpv4ProtocolNumber
	FirewallPolicyIpv4ProtocolPresetFilter *FirewallPolicyIpv4ProtocolPresetFilter
	Raw                                    json.RawMessage
}

func (m *FirewallPolicyIpv4Protocol) UnmarshalJSON(data []byte) error {
	*m = FirewallPolicyIpv4Protocol{Raw: append(json.RawMessage(nil), data...)}
	switch core.Tag(data, "type") {
	case "NAMED_PROTOCOL":
		return json.Unmarshal(data, &m.FirewallPolicyIpv4NamedProtocolFilter)
	case "PROTOCOL_NUMBER":
		return json.Unmarshal(data, &m.FirewallPolicyIpv4ProtocolNumber)
	case "PRESET":
		return json.Unmarshal(data, &m.FirewallPolicyIpv4ProtocolPresetFilter)
	}
	return nil
}

func (m FirewallPolicyIpv4Protocol) MarshalJSON() ([]byte, error) {
	switch {
	case m.FirewallPolicyIpv4NamedProtocolFilter != nil:
		return json.Marshal(m.FirewallPolicyIpv4NamedProtocolFilter)
	case m.FirewallPolicyIpv4ProtocolNumber != nil:
		return json.Marshal(m.FirewallPolicyIpv4ProtocolNumber)
	case m.FirewallPolicyIpv4ProtocolPresetFilter != nil:
		return json.Marshal(m.FirewallPolicyIpv4ProtocolPresetFilter)
	case m.Raw != nil:
		return m.Raw, nil
	}
	return []byte("null"), nil
}

// FirewallPolicyIpv4ProtocolNumber is an API object.
type FirewallPolicyIpv4ProtocolNumber struct {
	MatchOpposite  bool   `json:"matchOpposite"`
	ProtocolNumber int64  `json:"protocolNumber"`
	Type           string `json:"type"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *FirewallPolicyIpv4ProtocolNumber) UnmarshalJSON(data []byte) error {
	type plain FirewallPolicyIpv4ProtocolNumber
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m FirewallPolicyIpv4ProtocolNumber) MarshalJSON() ([]byte, error) {
	type plain FirewallPolicyIpv4ProtocolNumber
	if m.Type == "" {
		m.Type = "PROTOCOL_NUMBER"
	}
	return core.EncodeObject(plain(m), m.Extra)
}

// FirewallPolicyIpv4ProtocolPreset holds one of its variants. Only Raw is set when the type is newer than this SDK.
type FirewallPolicyIpv4ProtocolPreset struct {
	FirewallPolicyIpv4ProtocolPresetTcpUdp *FirewallPolicyIpv4ProtocolPresetTcpUdp
	Raw                                    json.RawMessage
}

func (m *FirewallPolicyIpv4ProtocolPreset) UnmarshalJSON(data []byte) error {
	*m = FirewallPolicyIpv4ProtocolPreset{Raw: append(json.RawMessage(nil), data...)}
	switch core.Tag(data, "name") {
	case "TCP_UDP":
		return json.Unmarshal(data, &m.FirewallPolicyIpv4ProtocolPresetTcpUdp)
	}
	return nil
}

func (m FirewallPolicyIpv4ProtocolPreset) MarshalJSON() ([]byte, error) {
	switch {
	case m.FirewallPolicyIpv4ProtocolPresetTcpUdp != nil:
		return json.Marshal(m.FirewallPolicyIpv4ProtocolPresetTcpUdp)
	case m.Raw != nil:
		return m.Raw, nil
	}
	return []byte("null"), nil
}

// FirewallPolicyIpv4ProtocolPresetFilter is an API object.
type FirewallPolicyIpv4ProtocolPresetFilter struct {
	Preset FirewallPolicyIpv4ProtocolPreset `json:"preset"`
	Type   string                           `json:"type"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *FirewallPolicyIpv4ProtocolPresetFilter) UnmarshalJSON(data []byte) error {
	type plain FirewallPolicyIpv4ProtocolPresetFilter
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m FirewallPolicyIpv4ProtocolPresetFilter) MarshalJSON() ([]byte, error) {
	type plain FirewallPolicyIpv4ProtocolPresetFilter
	if m.Type == "" {
		m.Type = "PRESET"
	}
	return core.EncodeObject(plain(m), m.Extra)
}

// FirewallPolicyIpv4ProtocolPresetTcpUdp is an API object.
type FirewallPolicyIpv4ProtocolPresetTcpUdp struct {
	Name string `json:"name"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *FirewallPolicyIpv4ProtocolPresetTcpUdp) UnmarshalJSON(data []byte) error {
	type plain FirewallPolicyIpv4ProtocolPresetTcpUdp
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m FirewallPolicyIpv4ProtocolPresetTcpUdp) MarshalJSON() ([]byte, error) {
	type plain FirewallPolicyIpv4ProtocolPresetTcpUdp
	if m.Name == "" {
		m.Name = "TCP_UDP"
	}
	return core.EncodeObject(plain(m), m.Extra)
}

// FirewallPolicyIpv4ProtocolScope is an API object.
type FirewallPolicyIpv4ProtocolScope struct {
	IPVersion      string                      `json:"ipVersion"`
	ProtocolFilter *FirewallPolicyIpv4Protocol `json:"protocolFilter,omitzero"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *FirewallPolicyIpv4ProtocolScope) UnmarshalJSON(data []byte) error {
	type plain FirewallPolicyIpv4ProtocolScope
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m FirewallPolicyIpv4ProtocolScope) MarshalJSON() ([]byte, error) {
	type plain FirewallPolicyIpv4ProtocolScope
	if m.IPVersion == "" {
		m.IPVersion = "IPV4"
	}
	return core.EncodeObject(plain(m), m.Extra)
}

// FirewallPolicyIpv6InterfaceIdentifierFilter is an API object.
type FirewallPolicyIpv6InterfaceIdentifierFilter struct {
	Ipv6Iid       string `json:"ipv6Iid"`
	MatchOpposite bool   `json:"matchOpposite"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *FirewallPolicyIpv6InterfaceIdentifierFilter) UnmarshalJSON(data []byte) error {
	type plain FirewallPolicyIpv6InterfaceIdentifierFilter
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m FirewallPolicyIpv6InterfaceIdentifierFilter) MarshalJSON() ([]byte, error) {
	type plain FirewallPolicyIpv6InterfaceIdentifierFilter
	return core.EncodeObject(plain(m), m.Extra)
}

// FirewallPolicyIpv6NamedProtocol holds one of its variants. Only Raw is set when the type is newer than this SDK.
type FirewallPolicyIpv6NamedProtocol struct {
	FirewallPolicyIpv6NamedProtocolDefault *FirewallPolicyIpv6NamedProtocolDefault
	FirewallPolicyIpv6NamedProtocolIcmpv6  *FirewallPolicyIpv6NamedProtocolIcmpv6
	Raw                                    json.RawMessage
}

func (m *FirewallPolicyIpv6NamedProtocol) UnmarshalJSON(data []byte) error {
	*m = FirewallPolicyIpv6NamedProtocol{Raw: append(json.RawMessage(nil), data...)}
	switch core.Tag(data, "name") {
	case "AH", "DCCP", "EIGRP", "ESP", "GRE", "IPCOMP", "IPV6", "IPV6_FRAG", "IPV6_NONXT", "IPV6_OPTS", "IPV6_ROUTE", "ISIS", "L2TP", "MANET", "MOBILITY_HEADER", "MPLS_IN_IP", "OSPF", "PIM", "RSVP", "SCTP", "SHIM6", "TCP", "UDP", "VRRP":
		return json.Unmarshal(data, &m.FirewallPolicyIpv6NamedProtocolDefault)
	case "ICMPV6":
		return json.Unmarshal(data, &m.FirewallPolicyIpv6NamedProtocolIcmpv6)
	}
	return nil
}

func (m FirewallPolicyIpv6NamedProtocol) MarshalJSON() ([]byte, error) {
	switch {
	case m.FirewallPolicyIpv6NamedProtocolDefault != nil:
		return json.Marshal(m.FirewallPolicyIpv6NamedProtocolDefault)
	case m.FirewallPolicyIpv6NamedProtocolIcmpv6 != nil:
		return json.Marshal(m.FirewallPolicyIpv6NamedProtocolIcmpv6)
	case m.Raw != nil:
		return m.Raw, nil
	}
	return []byte("null"), nil
}

// FirewallPolicyIpv6NamedProtocolDefault is an API object.
type FirewallPolicyIpv6NamedProtocolDefault struct {
	Name *FirewallPolicyIpv6NamedProtocolName `json:"name,omitzero"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *FirewallPolicyIpv6NamedProtocolDefault) UnmarshalJSON(data []byte) error {
	type plain FirewallPolicyIpv6NamedProtocolDefault
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m FirewallPolicyIpv6NamedProtocolDefault) MarshalJSON() ([]byte, error) {
	type plain FirewallPolicyIpv6NamedProtocolDefault
	return core.EncodeObject(plain(m), m.Extra)
}

// FirewallPolicyIpv6NamedProtocolFilter is an API object.
type FirewallPolicyIpv6NamedProtocolFilter struct {
	MatchOpposite bool                            `json:"matchOpposite"`
	Protocol      FirewallPolicyIpv6NamedProtocol `json:"protocol"`
	Type          string                          `json:"type"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *FirewallPolicyIpv6NamedProtocolFilter) UnmarshalJSON(data []byte) error {
	type plain FirewallPolicyIpv6NamedProtocolFilter
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m FirewallPolicyIpv6NamedProtocolFilter) MarshalJSON() ([]byte, error) {
	type plain FirewallPolicyIpv6NamedProtocolFilter
	if m.Type == "" {
		m.Type = "NAMED_PROTOCOL"
	}
	return core.EncodeObject(plain(m), m.Extra)
}

// FirewallPolicyIpv6NamedProtocolIcmpv6 is an API object.
type FirewallPolicyIpv6NamedProtocolIcmpv6 struct {
	Name           *FirewallPolicyIpv6NamedProtocolName                 `json:"name,omitzero"`
	TypenameFilter *FirewallPolicyIpv6NamedProtocolIcmpv6TypenameFilter `json:"typenameFilter,omitzero"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *FirewallPolicyIpv6NamedProtocolIcmpv6) UnmarshalJSON(data []byte) error {
	type plain FirewallPolicyIpv6NamedProtocolIcmpv6
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m FirewallPolicyIpv6NamedProtocolIcmpv6) MarshalJSON() ([]byte, error) {
	type plain FirewallPolicyIpv6NamedProtocolIcmpv6
	if m.Name == nil {
		m.Name = core.Ptr(FirewallPolicyIpv6NamedProtocolName("ICMPV6"))
	}
	return core.EncodeObject(plain(m), m.Extra)
}

// FirewallPolicyIpv6NamedProtocolIcmpv6TypenameFilter lists the known values. Newer values are kept as they are.
type FirewallPolicyIpv6NamedProtocolIcmpv6TypenameFilter string

const (
	FirewallPolicyIpv6NamedProtocolIcmpv6TypenameFilterAddressUnreachable      FirewallPolicyIpv6NamedProtocolIcmpv6TypenameFilter = "ADDRESS_UNREACHABLE"
	FirewallPolicyIpv6NamedProtocolIcmpv6TypenameFilterBadHeader               FirewallPolicyIpv6NamedProtocolIcmpv6TypenameFilter = "BAD_HEADER"
	FirewallPolicyIpv6NamedProtocolIcmpv6TypenameFilterBeyondScope             FirewallPolicyIpv6NamedProtocolIcmpv6TypenameFilter = "BEYOND_SCOPE"
	FirewallPolicyIpv6NamedProtocolIcmpv6TypenameFilterCommunicationProhibited FirewallPolicyIpv6NamedProtocolIcmpv6TypenameFilter = "COMMUNICATION_PROHIBITED"
	FirewallPolicyIpv6NamedProtocolIcmpv6TypenameFilterDestinationUnreachable  FirewallPolicyIpv6NamedProtocolIcmpv6TypenameFilter = "DESTINATION_UNREACHABLE"
	FirewallPolicyIpv6NamedProtocolIcmpv6TypenameFilterEchoReply               FirewallPolicyIpv6NamedProtocolIcmpv6TypenameFilter = "ECHO_REPLY"
	FirewallPolicyIpv6NamedProtocolIcmpv6TypenameFilterEchoRequest             FirewallPolicyIpv6NamedProtocolIcmpv6TypenameFilter = "ECHO_REQUEST"
	FirewallPolicyIpv6NamedProtocolIcmpv6TypenameFilterFailedPolicy            FirewallPolicyIpv6NamedProtocolIcmpv6TypenameFilter = "FAILED_POLICY"
	FirewallPolicyIpv6NamedProtocolIcmpv6TypenameFilterNeighborAdvertisement   FirewallPolicyIpv6NamedProtocolIcmpv6TypenameFilter = "NEIGHBOR_ADVERTISEMENT"
	FirewallPolicyIpv6NamedProtocolIcmpv6TypenameFilterNeighborSolicitation    FirewallPolicyIpv6NamedProtocolIcmpv6TypenameFilter = "NEIGHBOR_SOLICITATION"
	FirewallPolicyIpv6NamedProtocolIcmpv6TypenameFilterNoRoute                 FirewallPolicyIpv6NamedProtocolIcmpv6TypenameFilter = "NO_ROUTE"
	FirewallPolicyIpv6NamedProtocolIcmpv6TypenameFilterPacketTooBig            FirewallPolicyIpv6NamedProtocolIcmpv6TypenameFilter = "PACKET_TOO_BIG"
	FirewallPolicyIpv6NamedProtocolIcmpv6TypenameFilterParameterProblem        FirewallPolicyIpv6NamedProtocolIcmpv6TypenameFilter = "PARAMETER_PROBLEM"
	FirewallPolicyIpv6NamedProtocolIcmpv6TypenameFilterPortUnreachable         FirewallPolicyIpv6NamedProtocolIcmpv6TypenameFilter = "PORT_UNREACHABLE"
	FirewallPolicyIpv6NamedProtocolIcmpv6TypenameFilterRedirect                FirewallPolicyIpv6NamedProtocolIcmpv6TypenameFilter = "REDIRECT"
	FirewallPolicyIpv6NamedProtocolIcmpv6TypenameFilterRejectRoute             FirewallPolicyIpv6NamedProtocolIcmpv6TypenameFilter = "REJECT_ROUTE"
	FirewallPolicyIpv6NamedProtocolIcmpv6TypenameFilterRouterAdvertisement     FirewallPolicyIpv6NamedProtocolIcmpv6TypenameFilter = "ROUTER_ADVERTISEMENT"
	FirewallPolicyIpv6NamedProtocolIcmpv6TypenameFilterRouterSolicitation      FirewallPolicyIpv6NamedProtocolIcmpv6TypenameFilter = "ROUTER_SOLICITATION"
	FirewallPolicyIpv6NamedProtocolIcmpv6TypenameFilterTimeExceeded            FirewallPolicyIpv6NamedProtocolIcmpv6TypenameFilter = "TIME_EXCEEDED"
	FirewallPolicyIpv6NamedProtocolIcmpv6TypenameFilterTtlZeroDuringReassembly FirewallPolicyIpv6NamedProtocolIcmpv6TypenameFilter = "TTL_ZERO_DURING_REASSEMBLY"
	FirewallPolicyIpv6NamedProtocolIcmpv6TypenameFilterTtlZeroDuringTransit    FirewallPolicyIpv6NamedProtocolIcmpv6TypenameFilter = "TTL_ZERO_DURING_TRANSIT"
	FirewallPolicyIpv6NamedProtocolIcmpv6TypenameFilterUnknownHeaderType       FirewallPolicyIpv6NamedProtocolIcmpv6TypenameFilter = "UNKNOWN_HEADER_TYPE"
	FirewallPolicyIpv6NamedProtocolIcmpv6TypenameFilterUnknownOption           FirewallPolicyIpv6NamedProtocolIcmpv6TypenameFilter = "UNKNOWN_OPTION"
)

// FirewallPolicyIpv6NamedProtocolName lists the known values. Newer values are kept as they are.
type FirewallPolicyIpv6NamedProtocolName string

const (
	FirewallPolicyIpv6NamedProtocolNameAh             FirewallPolicyIpv6NamedProtocolName = "ah"
	FirewallPolicyIpv6NamedProtocolNameAx25           FirewallPolicyIpv6NamedProtocolName = "ax.25"
	FirewallPolicyIpv6NamedProtocolNameDccp           FirewallPolicyIpv6NamedProtocolName = "dccp"
	FirewallPolicyIpv6NamedProtocolNameDdp            FirewallPolicyIpv6NamedProtocolName = "ddp"
	FirewallPolicyIpv6NamedProtocolNameEgp            FirewallPolicyIpv6NamedProtocolName = "egp"
	FirewallPolicyIpv6NamedProtocolNameEigrp          FirewallPolicyIpv6NamedProtocolName = "eigrp"
	FirewallPolicyIpv6NamedProtocolNameEncap          FirewallPolicyIpv6NamedProtocolName = "encap"
	FirewallPolicyIpv6NamedProtocolNameEsp            FirewallPolicyIpv6NamedProtocolName = "esp"
	FirewallPolicyIpv6NamedProtocolNameEtherip        FirewallPolicyIpv6NamedProtocolName = "etherip"
	FirewallPolicyIpv6NamedProtocolNameFc             FirewallPolicyIpv6NamedProtocolName = "fc"
	FirewallPolicyIpv6NamedProtocolNameGgp            FirewallPolicyIpv6NamedProtocolName = "ggp"
	FirewallPolicyIpv6NamedProtocolNameGre            FirewallPolicyIpv6NamedProtocolName = "gre"
	FirewallPolicyIpv6NamedProtocolNameHip            FirewallPolicyIpv6NamedProtocolName = "hip"
	FirewallPolicyIpv6NamedProtocolNameHmp            FirewallPolicyIpv6NamedProtocolName = "hmp"
	FirewallPolicyIpv6NamedProtocolNameIcmp           FirewallPolicyIpv6NamedProtocolName = "icmp"
	FirewallPolicyIpv6NamedProtocolNameIcmpv6         FirewallPolicyIpv6NamedProtocolName = "icmpv6"
	FirewallPolicyIpv6NamedProtocolNameIdprCmtp       FirewallPolicyIpv6NamedProtocolName = "idpr-cmtp"
	FirewallPolicyIpv6NamedProtocolNameIdrp           FirewallPolicyIpv6NamedProtocolName = "idrp"
	FirewallPolicyIpv6NamedProtocolNameIgmp           FirewallPolicyIpv6NamedProtocolName = "igmp"
	FirewallPolicyIpv6NamedProtocolNameIgp            FirewallPolicyIpv6NamedProtocolName = "igp"
	FirewallPolicyIpv6NamedProtocolNameIP             FirewallPolicyIpv6NamedProtocolName = "ip"
	FirewallPolicyIpv6NamedProtocolNameIpcomp         FirewallPolicyIpv6NamedProtocolName = "ipcomp"
	FirewallPolicyIpv6NamedProtocolNameIpencap        FirewallPolicyIpv6NamedProtocolName = "ipencap"
	FirewallPolicyIpv6NamedProtocolNameIpip           FirewallPolicyIpv6NamedProtocolName = "ipip"
	FirewallPolicyIpv6NamedProtocolNameIpv6           FirewallPolicyIpv6NamedProtocolName = "ipv6"
	FirewallPolicyIpv6NamedProtocolNameIpv6Frag       FirewallPolicyIpv6NamedProtocolName = "ipv6-frag"
	FirewallPolicyIpv6NamedProtocolNameIpv6Nonxt      FirewallPolicyIpv6NamedProtocolName = "ipv6-nonxt"
	FirewallPolicyIpv6NamedProtocolNameIpv6Opts       FirewallPolicyIpv6NamedProtocolName = "ipv6-opts"
	FirewallPolicyIpv6NamedProtocolNameIpv6Route      FirewallPolicyIpv6NamedProtocolName = "ipv6-route"
	FirewallPolicyIpv6NamedProtocolNameIsis           FirewallPolicyIpv6NamedProtocolName = "isis"
	FirewallPolicyIpv6NamedProtocolNameIsoTp4         FirewallPolicyIpv6NamedProtocolName = "iso-tp4"
	FirewallPolicyIpv6NamedProtocolNameL2Tp           FirewallPolicyIpv6NamedProtocolName = "l2tp"
	FirewallPolicyIpv6NamedProtocolNameManet          FirewallPolicyIpv6NamedProtocolName = "manet"
	FirewallPolicyIpv6NamedProtocolNameMobilityHeader FirewallPolicyIpv6NamedProtocolName = "mobility-header"
	FirewallPolicyIpv6NamedProtocolNameMplsInIP       FirewallPolicyIpv6NamedProtocolName = "mpls-in-ip"
	FirewallPolicyIpv6NamedProtocolNameOspf           FirewallPolicyIpv6NamedProtocolName = "ospf"
	FirewallPolicyIpv6NamedProtocolNamePim            FirewallPolicyIpv6NamedProtocolName = "pim"
	FirewallPolicyIpv6NamedProtocolNamePup            FirewallPolicyIpv6NamedProtocolName = "pup"
	FirewallPolicyIpv6NamedProtocolNameRdp            FirewallPolicyIpv6NamedProtocolName = "rdp"
	FirewallPolicyIpv6NamedProtocolNameRohc           FirewallPolicyIpv6NamedProtocolName = "rohc"
	FirewallPolicyIpv6NamedProtocolNameRspf           FirewallPolicyIpv6NamedProtocolName = "rspf"
	FirewallPolicyIpv6NamedProtocolNameRsvp           FirewallPolicyIpv6NamedProtocolName = "rsvp"
	FirewallPolicyIpv6NamedProtocolNameSctp           FirewallPolicyIpv6NamedProtocolName = "sctp"
	FirewallPolicyIpv6NamedProtocolNameShim6          FirewallPolicyIpv6NamedProtocolName = "shim6"
	FirewallPolicyIpv6NamedProtocolNameSkip           FirewallPolicyIpv6NamedProtocolName = "skip"
	FirewallPolicyIpv6NamedProtocolNameSt             FirewallPolicyIpv6NamedProtocolName = "st"
	FirewallPolicyIpv6NamedProtocolNameTcp            FirewallPolicyIpv6NamedProtocolName = "tcp"
	FirewallPolicyIpv6NamedProtocolNameTcpUdp         FirewallPolicyIpv6NamedProtocolName = "tcp_udp"
	FirewallPolicyIpv6NamedProtocolNameUdp            FirewallPolicyIpv6NamedProtocolName = "udp"
	FirewallPolicyIpv6NamedProtocolNameUdplite        FirewallPolicyIpv6NamedProtocolName = "udplite"
	FirewallPolicyIpv6NamedProtocolNameVmtp           FirewallPolicyIpv6NamedProtocolName = "vmtp"
	FirewallPolicyIpv6NamedProtocolNameVrrp           FirewallPolicyIpv6NamedProtocolName = "vrrp"
	FirewallPolicyIpv6NamedProtocolNameWesp           FirewallPolicyIpv6NamedProtocolName = "wesp"
	FirewallPolicyIpv6NamedProtocolNameXnsIdp         FirewallPolicyIpv6NamedProtocolName = "xns-idp"
	FirewallPolicyIpv6NamedProtocolNameXtp            FirewallPolicyIpv6NamedProtocolName = "xtp"
)

// FirewallPolicyIpv6Protocol holds one of its variants. Only Raw is set when the type is newer than this SDK.
type FirewallPolicyIpv6Protocol struct {
	FirewallPolicyIpv4ProtocolNumber       *FirewallPolicyIpv4ProtocolNumber
	FirewallPolicyIpv6NamedProtocolFilter  *FirewallPolicyIpv6NamedProtocolFilter
	FirewallPolicyIpv6ProtocolPresetFilter *FirewallPolicyIpv6ProtocolPresetFilter
	Raw                                    json.RawMessage
}

func (m *FirewallPolicyIpv6Protocol) UnmarshalJSON(data []byte) error {
	*m = FirewallPolicyIpv6Protocol{Raw: append(json.RawMessage(nil), data...)}
	switch core.Tag(data, "type") {
	case "PROTOCOL_NUMBER":
		return json.Unmarshal(data, &m.FirewallPolicyIpv4ProtocolNumber)
	case "NAMED_PROTOCOL":
		return json.Unmarshal(data, &m.FirewallPolicyIpv6NamedProtocolFilter)
	case "PRESET":
		return json.Unmarshal(data, &m.FirewallPolicyIpv6ProtocolPresetFilter)
	}
	return nil
}

func (m FirewallPolicyIpv6Protocol) MarshalJSON() ([]byte, error) {
	switch {
	case m.FirewallPolicyIpv4ProtocolNumber != nil:
		return json.Marshal(m.FirewallPolicyIpv4ProtocolNumber)
	case m.FirewallPolicyIpv6NamedProtocolFilter != nil:
		return json.Marshal(m.FirewallPolicyIpv6NamedProtocolFilter)
	case m.FirewallPolicyIpv6ProtocolPresetFilter != nil:
		return json.Marshal(m.FirewallPolicyIpv6ProtocolPresetFilter)
	case m.Raw != nil:
		return m.Raw, nil
	}
	return []byte("null"), nil
}

// FirewallPolicyIpv6ProtocolPreset holds one of its variants. Only Raw is set when the type is newer than this SDK.
type FirewallPolicyIpv6ProtocolPreset struct {
	FirewallPolicyIpv6ProtocolPresetTcpUdp *FirewallPolicyIpv6ProtocolPresetTcpUdp
	Raw                                    json.RawMessage
}

func (m *FirewallPolicyIpv6ProtocolPreset) UnmarshalJSON(data []byte) error {
	*m = FirewallPolicyIpv6ProtocolPreset{Raw: append(json.RawMessage(nil), data...)}
	switch core.Tag(data, "name") {
	case "TCP_UDP":
		return json.Unmarshal(data, &m.FirewallPolicyIpv6ProtocolPresetTcpUdp)
	}
	return nil
}

func (m FirewallPolicyIpv6ProtocolPreset) MarshalJSON() ([]byte, error) {
	switch {
	case m.FirewallPolicyIpv6ProtocolPresetTcpUdp != nil:
		return json.Marshal(m.FirewallPolicyIpv6ProtocolPresetTcpUdp)
	case m.Raw != nil:
		return m.Raw, nil
	}
	return []byte("null"), nil
}

// FirewallPolicyIpv6ProtocolPresetFilter is an API object.
type FirewallPolicyIpv6ProtocolPresetFilter struct {
	Preset FirewallPolicyIpv6ProtocolPreset `json:"preset"`
	Type   string                           `json:"type"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *FirewallPolicyIpv6ProtocolPresetFilter) UnmarshalJSON(data []byte) error {
	type plain FirewallPolicyIpv6ProtocolPresetFilter
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m FirewallPolicyIpv6ProtocolPresetFilter) MarshalJSON() ([]byte, error) {
	type plain FirewallPolicyIpv6ProtocolPresetFilter
	if m.Type == "" {
		m.Type = "PRESET"
	}
	return core.EncodeObject(plain(m), m.Extra)
}

// FirewallPolicyIpv6ProtocolPresetTcpUdp is an API object.
type FirewallPolicyIpv6ProtocolPresetTcpUdp struct {
	Name string `json:"name"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *FirewallPolicyIpv6ProtocolPresetTcpUdp) UnmarshalJSON(data []byte) error {
	type plain FirewallPolicyIpv6ProtocolPresetTcpUdp
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m FirewallPolicyIpv6ProtocolPresetTcpUdp) MarshalJSON() ([]byte, error) {
	type plain FirewallPolicyIpv6ProtocolPresetTcpUdp
	if m.Name == "" {
		m.Name = "TCP_UDP"
	}
	return core.EncodeObject(plain(m), m.Extra)
}

// FirewallPolicyIpv6ProtocolScope is an API object.
type FirewallPolicyIpv6ProtocolScope struct {
	IPVersion      string                      `json:"ipVersion"`
	ProtocolFilter *FirewallPolicyIpv6Protocol `json:"protocolFilter,omitzero"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *FirewallPolicyIpv6ProtocolScope) UnmarshalJSON(data []byte) error {
	type plain FirewallPolicyIpv6ProtocolScope
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m FirewallPolicyIpv6ProtocolScope) MarshalJSON() ([]byte, error) {
	type plain FirewallPolicyIpv6ProtocolScope
	if m.IPVersion == "" {
		m.IPVersion = "IPV6"
	}
	return core.EncodeObject(plain(m), m.Extra)
}

// FirewallPolicyMacAddressFilter is an API object.
type FirewallPolicyMacAddressFilter struct {
	MacAddresses []string `json:"macAddresses"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *FirewallPolicyMacAddressFilter) UnmarshalJSON(data []byte) error {
	type plain FirewallPolicyMacAddressFilter
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m FirewallPolicyMacAddressFilter) MarshalJSON() ([]byte, error) {
	type plain FirewallPolicyMacAddressFilter
	return core.EncodeObject(plain(m), m.Extra)
}

// FirewallPolicyNetworkFilter is an API object.
type FirewallPolicyNetworkFilter struct {
	MatchOpposite bool     `json:"matchOpposite"`
	NetworkIDs    []string `json:"networkIds"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *FirewallPolicyNetworkFilter) UnmarshalJSON(data []byte) error {
	type plain FirewallPolicyNetworkFilter
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m FirewallPolicyNetworkFilter) MarshalJSON() ([]byte, error) {
	type plain FirewallPolicyNetworkFilter
	return core.EncodeObject(plain(m), m.Extra)
}

// FirewallPolicyOrdering is an API object.
type FirewallPolicyOrdering struct {
	OrderedFirewallPolicyIDs OrderedFirewallPolicyIDs `json:"orderedFirewallPolicyIds"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *FirewallPolicyOrdering) UnmarshalJSON(data []byte) error {
	type plain FirewallPolicyOrdering
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m FirewallPolicyOrdering) MarshalJSON() ([]byte, error) {
	type plain FirewallPolicyOrdering
	return core.EncodeObject(plain(m), m.Extra)
}

// FirewallPolicyPage is an API object.
type FirewallPolicyPage struct {
	Count      int64            `json:"count"`
	Data       []FirewallPolicy `json:"data"`
	Limit      int64            `json:"limit"`
	Offset     int64            `json:"offset"`
	TotalCount int64            `json:"totalCount"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *FirewallPolicyPage) UnmarshalJSON(data []byte) error {
	type plain FirewallPolicyPage
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m FirewallPolicyPage) MarshalJSON() ([]byte, error) {
	type plain FirewallPolicyPage
	return core.EncodeObject(plain(m), m.Extra)
}

// FirewallPolicyPortFilter holds one of its variants. Only Raw is set when the type is newer than this SDK.
type FirewallPolicyPortFilter struct {
	FirewallPolicyPortReferenceFilter *FirewallPolicyPortReferenceFilter
	FirewallPolicyPortValueFilter     *FirewallPolicyPortValueFilter
	Raw                               json.RawMessage
}

func (m *FirewallPolicyPortFilter) UnmarshalJSON(data []byte) error {
	*m = FirewallPolicyPortFilter{Raw: append(json.RawMessage(nil), data...)}
	switch core.Tag(data, "type") {
	case "TRAFFIC_MATCHING_LIST":
		return json.Unmarshal(data, &m.FirewallPolicyPortReferenceFilter)
	case "PORTS":
		return json.Unmarshal(data, &m.FirewallPolicyPortValueFilter)
	}
	return nil
}

func (m FirewallPolicyPortFilter) MarshalJSON() ([]byte, error) {
	switch {
	case m.FirewallPolicyPortReferenceFilter != nil:
		return json.Marshal(m.FirewallPolicyPortReferenceFilter)
	case m.FirewallPolicyPortValueFilter != nil:
		return json.Marshal(m.FirewallPolicyPortValueFilter)
	case m.Raw != nil:
		return m.Raw, nil
	}
	return []byte("null"), nil
}

// FirewallPolicyPortReferenceFilter is an API object.
type FirewallPolicyPortReferenceFilter struct {
	MatchOpposite         bool   `json:"matchOpposite"`
	TrafficMatchingListID string `json:"trafficMatchingListId"`
	Type                  string `json:"type"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *FirewallPolicyPortReferenceFilter) UnmarshalJSON(data []byte) error {
	type plain FirewallPolicyPortReferenceFilter
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m FirewallPolicyPortReferenceFilter) MarshalJSON() ([]byte, error) {
	type plain FirewallPolicyPortReferenceFilter
	if m.Type == "" {
		m.Type = "TRAFFIC_MATCHING_LIST"
	}
	return core.EncodeObject(plain(m), m.Extra)
}

// FirewallPolicyPortValueFilter is an API object.
type FirewallPolicyPortValueFilter struct {
	Items         []PortMatching `json:"items"`
	MatchOpposite bool           `json:"matchOpposite"`
	Type          string         `json:"type"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *FirewallPolicyPortValueFilter) UnmarshalJSON(data []byte) error {
	type plain FirewallPolicyPortValueFilter
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m FirewallPolicyPortValueFilter) MarshalJSON() ([]byte, error) {
	type plain FirewallPolicyPortValueFilter
	if m.Type == "" {
		m.Type = "PORTS"
	}
	return core.EncodeObject(plain(m), m.Extra)
}

// FirewallPolicyRegionFilter is an API object.
type FirewallPolicyRegionFilter struct {
	Regions []FirewallPolicyRegionFilterRegion `json:"regions"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *FirewallPolicyRegionFilter) UnmarshalJSON(data []byte) error {
	type plain FirewallPolicyRegionFilter
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m FirewallPolicyRegionFilter) MarshalJSON() ([]byte, error) {
	type plain FirewallPolicyRegionFilter
	return core.EncodeObject(plain(m), m.Extra)
}

// FirewallPolicyRegionFilterRegion lists the known values. Newer values are kept as they are.
type FirewallPolicyRegionFilterRegion string

const (
	FirewallPolicyRegionFilterRegionAd FirewallPolicyRegionFilterRegion = "AD"
	FirewallPolicyRegionFilterRegionAe FirewallPolicyRegionFilterRegion = "AE"
	FirewallPolicyRegionFilterRegionAf FirewallPolicyRegionFilterRegion = "AF"
	FirewallPolicyRegionFilterRegionAg FirewallPolicyRegionFilterRegion = "AG"
	FirewallPolicyRegionFilterRegionAi FirewallPolicyRegionFilterRegion = "AI"
	FirewallPolicyRegionFilterRegionAl FirewallPolicyRegionFilterRegion = "AL"
	FirewallPolicyRegionFilterRegionAm FirewallPolicyRegionFilterRegion = "AM"
	FirewallPolicyRegionFilterRegionAo FirewallPolicyRegionFilterRegion = "AO"
	FirewallPolicyRegionFilterRegionAq FirewallPolicyRegionFilterRegion = "AQ"
	FirewallPolicyRegionFilterRegionAr FirewallPolicyRegionFilterRegion = "AR"
	FirewallPolicyRegionFilterRegionAs FirewallPolicyRegionFilterRegion = "AS"
	FirewallPolicyRegionFilterRegionAt FirewallPolicyRegionFilterRegion = "AT"
	FirewallPolicyRegionFilterRegionAu FirewallPolicyRegionFilterRegion = "AU"
	FirewallPolicyRegionFilterRegionAw FirewallPolicyRegionFilterRegion = "AW"
	FirewallPolicyRegionFilterRegionAx FirewallPolicyRegionFilterRegion = "AX"
	FirewallPolicyRegionFilterRegionAz FirewallPolicyRegionFilterRegion = "AZ"
	FirewallPolicyRegionFilterRegionBa FirewallPolicyRegionFilterRegion = "BA"
	FirewallPolicyRegionFilterRegionBb FirewallPolicyRegionFilterRegion = "BB"
	FirewallPolicyRegionFilterRegionBd FirewallPolicyRegionFilterRegion = "BD"
	FirewallPolicyRegionFilterRegionBe FirewallPolicyRegionFilterRegion = "BE"
	FirewallPolicyRegionFilterRegionBf FirewallPolicyRegionFilterRegion = "BF"
	FirewallPolicyRegionFilterRegionBg FirewallPolicyRegionFilterRegion = "BG"
	FirewallPolicyRegionFilterRegionBh FirewallPolicyRegionFilterRegion = "BH"
	FirewallPolicyRegionFilterRegionBi FirewallPolicyRegionFilterRegion = "BI"
	FirewallPolicyRegionFilterRegionBj FirewallPolicyRegionFilterRegion = "BJ"
	FirewallPolicyRegionFilterRegionBl FirewallPolicyRegionFilterRegion = "BL"
	FirewallPolicyRegionFilterRegionBm FirewallPolicyRegionFilterRegion = "BM"
	FirewallPolicyRegionFilterRegionBn FirewallPolicyRegionFilterRegion = "BN"
	FirewallPolicyRegionFilterRegionBo FirewallPolicyRegionFilterRegion = "BO"
	FirewallPolicyRegionFilterRegionBq FirewallPolicyRegionFilterRegion = "BQ"
	FirewallPolicyRegionFilterRegionBr FirewallPolicyRegionFilterRegion = "BR"
	FirewallPolicyRegionFilterRegionBs FirewallPolicyRegionFilterRegion = "BS"
	FirewallPolicyRegionFilterRegionBt FirewallPolicyRegionFilterRegion = "BT"
	FirewallPolicyRegionFilterRegionBw FirewallPolicyRegionFilterRegion = "BW"
	FirewallPolicyRegionFilterRegionBy FirewallPolicyRegionFilterRegion = "BY"
	FirewallPolicyRegionFilterRegionBz FirewallPolicyRegionFilterRegion = "BZ"
	FirewallPolicyRegionFilterRegionCa FirewallPolicyRegionFilterRegion = "CA"
	FirewallPolicyRegionFilterRegionCc FirewallPolicyRegionFilterRegion = "CC"
	FirewallPolicyRegionFilterRegionCd FirewallPolicyRegionFilterRegion = "CD"
	FirewallPolicyRegionFilterRegionCf FirewallPolicyRegionFilterRegion = "CF"
	FirewallPolicyRegionFilterRegionCg FirewallPolicyRegionFilterRegion = "CG"
	FirewallPolicyRegionFilterRegionCh FirewallPolicyRegionFilterRegion = "CH"
	FirewallPolicyRegionFilterRegionCi FirewallPolicyRegionFilterRegion = "CI"
	FirewallPolicyRegionFilterRegionCk FirewallPolicyRegionFilterRegion = "CK"
	FirewallPolicyRegionFilterRegionCl FirewallPolicyRegionFilterRegion = "CL"
	FirewallPolicyRegionFilterRegionCm FirewallPolicyRegionFilterRegion = "CM"
	FirewallPolicyRegionFilterRegionCn FirewallPolicyRegionFilterRegion = "CN"
	FirewallPolicyRegionFilterRegionCo FirewallPolicyRegionFilterRegion = "CO"
	FirewallPolicyRegionFilterRegionCr FirewallPolicyRegionFilterRegion = "CR"
	FirewallPolicyRegionFilterRegionCu FirewallPolicyRegionFilterRegion = "CU"
	FirewallPolicyRegionFilterRegionCv FirewallPolicyRegionFilterRegion = "CV"
	FirewallPolicyRegionFilterRegionCw FirewallPolicyRegionFilterRegion = "CW"
	FirewallPolicyRegionFilterRegionCx FirewallPolicyRegionFilterRegion = "CX"
	FirewallPolicyRegionFilterRegionCy FirewallPolicyRegionFilterRegion = "CY"
	FirewallPolicyRegionFilterRegionCz FirewallPolicyRegionFilterRegion = "CZ"
	FirewallPolicyRegionFilterRegionDe FirewallPolicyRegionFilterRegion = "DE"
	FirewallPolicyRegionFilterRegionDj FirewallPolicyRegionFilterRegion = "DJ"
	FirewallPolicyRegionFilterRegionDk FirewallPolicyRegionFilterRegion = "DK"
	FirewallPolicyRegionFilterRegionDm FirewallPolicyRegionFilterRegion = "DM"
	FirewallPolicyRegionFilterRegionDo FirewallPolicyRegionFilterRegion = "DO"
	FirewallPolicyRegionFilterRegionDz FirewallPolicyRegionFilterRegion = "DZ"
	FirewallPolicyRegionFilterRegionEc FirewallPolicyRegionFilterRegion = "EC"
	FirewallPolicyRegionFilterRegionEe FirewallPolicyRegionFilterRegion = "EE"
	FirewallPolicyRegionFilterRegionEg FirewallPolicyRegionFilterRegion = "EG"
	FirewallPolicyRegionFilterRegionEh FirewallPolicyRegionFilterRegion = "EH"
	FirewallPolicyRegionFilterRegionEr FirewallPolicyRegionFilterRegion = "ER"
	FirewallPolicyRegionFilterRegionEs FirewallPolicyRegionFilterRegion = "ES"
	FirewallPolicyRegionFilterRegionEt FirewallPolicyRegionFilterRegion = "ET"
	FirewallPolicyRegionFilterRegionFi FirewallPolicyRegionFilterRegion = "FI"
	FirewallPolicyRegionFilterRegionFj FirewallPolicyRegionFilterRegion = "FJ"
	FirewallPolicyRegionFilterRegionFk FirewallPolicyRegionFilterRegion = "FK"
	FirewallPolicyRegionFilterRegionFm FirewallPolicyRegionFilterRegion = "FM"
	FirewallPolicyRegionFilterRegionFo FirewallPolicyRegionFilterRegion = "FO"
	FirewallPolicyRegionFilterRegionFr FirewallPolicyRegionFilterRegion = "FR"
	FirewallPolicyRegionFilterRegionGa FirewallPolicyRegionFilterRegion = "GA"
	FirewallPolicyRegionFilterRegionGb FirewallPolicyRegionFilterRegion = "GB"
	FirewallPolicyRegionFilterRegionGd FirewallPolicyRegionFilterRegion = "GD"
	FirewallPolicyRegionFilterRegionGe FirewallPolicyRegionFilterRegion = "GE"
	FirewallPolicyRegionFilterRegionGf FirewallPolicyRegionFilterRegion = "GF"
	FirewallPolicyRegionFilterRegionGg FirewallPolicyRegionFilterRegion = "GG"
	FirewallPolicyRegionFilterRegionGh FirewallPolicyRegionFilterRegion = "GH"
	FirewallPolicyRegionFilterRegionGi FirewallPolicyRegionFilterRegion = "GI"
	FirewallPolicyRegionFilterRegionGl FirewallPolicyRegionFilterRegion = "GL"
	FirewallPolicyRegionFilterRegionGm FirewallPolicyRegionFilterRegion = "GM"
	FirewallPolicyRegionFilterRegionGn FirewallPolicyRegionFilterRegion = "GN"
	FirewallPolicyRegionFilterRegionGp FirewallPolicyRegionFilterRegion = "GP"
	FirewallPolicyRegionFilterRegionGq FirewallPolicyRegionFilterRegion = "GQ"
	FirewallPolicyRegionFilterRegionGr FirewallPolicyRegionFilterRegion = "GR"
	FirewallPolicyRegionFilterRegionGs FirewallPolicyRegionFilterRegion = "GS"
	FirewallPolicyRegionFilterRegionGt FirewallPolicyRegionFilterRegion = "GT"
	FirewallPolicyRegionFilterRegionGu FirewallPolicyRegionFilterRegion = "GU"
	FirewallPolicyRegionFilterRegionGw FirewallPolicyRegionFilterRegion = "GW"
	FirewallPolicyRegionFilterRegionGy FirewallPolicyRegionFilterRegion = "GY"
	FirewallPolicyRegionFilterRegionHk FirewallPolicyRegionFilterRegion = "HK"
	FirewallPolicyRegionFilterRegionHn FirewallPolicyRegionFilterRegion = "HN"
	FirewallPolicyRegionFilterRegionHr FirewallPolicyRegionFilterRegion = "HR"
	FirewallPolicyRegionFilterRegionHt FirewallPolicyRegionFilterRegion = "HT"
	FirewallPolicyRegionFilterRegionHu FirewallPolicyRegionFilterRegion = "HU"
	FirewallPolicyRegionFilterRegionID FirewallPolicyRegionFilterRegion = "ID"
	FirewallPolicyRegionFilterRegionIe FirewallPolicyRegionFilterRegion = "IE"
	FirewallPolicyRegionFilterRegionIl FirewallPolicyRegionFilterRegion = "IL"
	FirewallPolicyRegionFilterRegionIm FirewallPolicyRegionFilterRegion = "IM"
	FirewallPolicyRegionFilterRegionIn FirewallPolicyRegionFilterRegion = "IN"
	FirewallPolicyRegionFilterRegionIo FirewallPolicyRegionFilterRegion = "IO"
	FirewallPolicyRegionFilterRegionIq FirewallPolicyRegionFilterRegion = "IQ"
	FirewallPolicyRegionFilterRegionIr FirewallPolicyRegionFilterRegion = "IR"
	FirewallPolicyRegionFilterRegionIs FirewallPolicyRegionFilterRegion = "IS"
	FirewallPolicyRegionFilterRegionIt FirewallPolicyRegionFilterRegion = "IT"
	FirewallPolicyRegionFilterRegionJe FirewallPolicyRegionFilterRegion = "JE"
	FirewallPolicyRegionFilterRegionJm FirewallPolicyRegionFilterRegion = "JM"
	FirewallPolicyRegionFilterRegionJo FirewallPolicyRegionFilterRegion = "JO"
	FirewallPolicyRegionFilterRegionJp FirewallPolicyRegionFilterRegion = "JP"
	FirewallPolicyRegionFilterRegionKe FirewallPolicyRegionFilterRegion = "KE"
	FirewallPolicyRegionFilterRegionKg FirewallPolicyRegionFilterRegion = "KG"
	FirewallPolicyRegionFilterRegionKh FirewallPolicyRegionFilterRegion = "KH"
	FirewallPolicyRegionFilterRegionKi FirewallPolicyRegionFilterRegion = "KI"
	FirewallPolicyRegionFilterRegionKm FirewallPolicyRegionFilterRegion = "KM"
	FirewallPolicyRegionFilterRegionKn FirewallPolicyRegionFilterRegion = "KN"
	FirewallPolicyRegionFilterRegionKp FirewallPolicyRegionFilterRegion = "KP"
	FirewallPolicyRegionFilterRegionKr FirewallPolicyRegionFilterRegion = "KR"
	FirewallPolicyRegionFilterRegionKw FirewallPolicyRegionFilterRegion = "KW"
	FirewallPolicyRegionFilterRegionKy FirewallPolicyRegionFilterRegion = "KY"
	FirewallPolicyRegionFilterRegionKz FirewallPolicyRegionFilterRegion = "KZ"
	FirewallPolicyRegionFilterRegionLa FirewallPolicyRegionFilterRegion = "LA"
	FirewallPolicyRegionFilterRegionLb FirewallPolicyRegionFilterRegion = "LB"
	FirewallPolicyRegionFilterRegionLc FirewallPolicyRegionFilterRegion = "LC"
	FirewallPolicyRegionFilterRegionLi FirewallPolicyRegionFilterRegion = "LI"
	FirewallPolicyRegionFilterRegionLk FirewallPolicyRegionFilterRegion = "LK"
	FirewallPolicyRegionFilterRegionLr FirewallPolicyRegionFilterRegion = "LR"
	FirewallPolicyRegionFilterRegionLs FirewallPolicyRegionFilterRegion = "LS"
	FirewallPolicyRegionFilterRegionLt FirewallPolicyRegionFilterRegion = "LT"
	FirewallPolicyRegionFilterRegionLu FirewallPolicyRegionFilterRegion = "LU"
	FirewallPolicyRegionFilterRegionLv FirewallPolicyRegionFilterRegion = "LV"
	FirewallPolicyRegionFilterRegionLy FirewallPolicyRegionFilterRegion = "LY"
	FirewallPolicyRegionFilterRegionMa FirewallPolicyRegionFilterRegion = "MA"
	FirewallPolicyRegionFilterRegionMc FirewallPolicyRegionFilterRegion = "MC"
	FirewallPolicyRegionFilterRegionMd FirewallPolicyRegionFilterRegion = "MD"
	FirewallPolicyRegionFilterRegionMe FirewallPolicyRegionFilterRegion = "ME"
	FirewallPolicyRegionFilterRegionMf FirewallPolicyRegionFilterRegion = "MF"
	FirewallPolicyRegionFilterRegionMg FirewallPolicyRegionFilterRegion = "MG"
	FirewallPolicyRegionFilterRegionMh FirewallPolicyRegionFilterRegion = "MH"
	FirewallPolicyRegionFilterRegionMk FirewallPolicyRegionFilterRegion = "MK"
	FirewallPolicyRegionFilterRegionMl FirewallPolicyRegionFilterRegion = "ML"
	FirewallPolicyRegionFilterRegionMm FirewallPolicyRegionFilterRegion = "MM"
	FirewallPolicyRegionFilterRegionMn FirewallPolicyRegionFilterRegion = "MN"
	FirewallPolicyRegionFilterRegionMo FirewallPolicyRegionFilterRegion = "MO"
	FirewallPolicyRegionFilterRegionMp FirewallPolicyRegionFilterRegion = "MP"
	FirewallPolicyRegionFilterRegionMq FirewallPolicyRegionFilterRegion = "MQ"
	FirewallPolicyRegionFilterRegionMr FirewallPolicyRegionFilterRegion = "MR"
	FirewallPolicyRegionFilterRegionMs FirewallPolicyRegionFilterRegion = "MS"
	FirewallPolicyRegionFilterRegionMt FirewallPolicyRegionFilterRegion = "MT"
	FirewallPolicyRegionFilterRegionMu FirewallPolicyRegionFilterRegion = "MU"
	FirewallPolicyRegionFilterRegionMv FirewallPolicyRegionFilterRegion = "MV"
	FirewallPolicyRegionFilterRegionMw FirewallPolicyRegionFilterRegion = "MW"
	FirewallPolicyRegionFilterRegionMx FirewallPolicyRegionFilterRegion = "MX"
	FirewallPolicyRegionFilterRegionMy FirewallPolicyRegionFilterRegion = "MY"
	FirewallPolicyRegionFilterRegionMz FirewallPolicyRegionFilterRegion = "MZ"
	FirewallPolicyRegionFilterRegionNa FirewallPolicyRegionFilterRegion = "NA"
	FirewallPolicyRegionFilterRegionNc FirewallPolicyRegionFilterRegion = "NC"
	FirewallPolicyRegionFilterRegionNe FirewallPolicyRegionFilterRegion = "NE"
	FirewallPolicyRegionFilterRegionNf FirewallPolicyRegionFilterRegion = "NF"
	FirewallPolicyRegionFilterRegionNg FirewallPolicyRegionFilterRegion = "NG"
	FirewallPolicyRegionFilterRegionNi FirewallPolicyRegionFilterRegion = "NI"
	FirewallPolicyRegionFilterRegionNl FirewallPolicyRegionFilterRegion = "NL"
	FirewallPolicyRegionFilterRegionNo FirewallPolicyRegionFilterRegion = "NO"
	FirewallPolicyRegionFilterRegionNp FirewallPolicyRegionFilterRegion = "NP"
	FirewallPolicyRegionFilterRegionNr FirewallPolicyRegionFilterRegion = "NR"
	FirewallPolicyRegionFilterRegionNu FirewallPolicyRegionFilterRegion = "NU"
	FirewallPolicyRegionFilterRegionNz FirewallPolicyRegionFilterRegion = "NZ"
	FirewallPolicyRegionFilterRegionOm FirewallPolicyRegionFilterRegion = "OM"
	FirewallPolicyRegionFilterRegionPa FirewallPolicyRegionFilterRegion = "PA"
	FirewallPolicyRegionFilterRegionPe FirewallPolicyRegionFilterRegion = "PE"
	FirewallPolicyRegionFilterRegionPf FirewallPolicyRegionFilterRegion = "PF"
	FirewallPolicyRegionFilterRegionPg FirewallPolicyRegionFilterRegion = "PG"
	FirewallPolicyRegionFilterRegionPh FirewallPolicyRegionFilterRegion = "PH"
	FirewallPolicyRegionFilterRegionPk FirewallPolicyRegionFilterRegion = "PK"
	FirewallPolicyRegionFilterRegionPl FirewallPolicyRegionFilterRegion = "PL"
	FirewallPolicyRegionFilterRegionPm FirewallPolicyRegionFilterRegion = "PM"
	FirewallPolicyRegionFilterRegionPn FirewallPolicyRegionFilterRegion = "PN"
	FirewallPolicyRegionFilterRegionPr FirewallPolicyRegionFilterRegion = "PR"
	FirewallPolicyRegionFilterRegionPs FirewallPolicyRegionFilterRegion = "PS"
	FirewallPolicyRegionFilterRegionPt FirewallPolicyRegionFilterRegion = "PT"
	FirewallPolicyRegionFilterRegionPw FirewallPolicyRegionFilterRegion = "PW"
	FirewallPolicyRegionFilterRegionPy FirewallPolicyRegionFilterRegion = "PY"
	FirewallPolicyRegionFilterRegionQa FirewallPolicyRegionFilterRegion = "QA"
	FirewallPolicyRegionFilterRegionRe FirewallPolicyRegionFilterRegion = "RE"
	FirewallPolicyRegionFilterRegionRo FirewallPolicyRegionFilterRegion = "RO"
	FirewallPolicyRegionFilterRegionRs FirewallPolicyRegionFilterRegion = "RS"
	FirewallPolicyRegionFilterRegionRu FirewallPolicyRegionFilterRegion = "RU"
	FirewallPolicyRegionFilterRegionRw FirewallPolicyRegionFilterRegion = "RW"
	FirewallPolicyRegionFilterRegionSa FirewallPolicyRegionFilterRegion = "SA"
	FirewallPolicyRegionFilterRegionSb FirewallPolicyRegionFilterRegion = "SB"
	FirewallPolicyRegionFilterRegionSc FirewallPolicyRegionFilterRegion = "SC"
	FirewallPolicyRegionFilterRegionSd FirewallPolicyRegionFilterRegion = "SD"
	FirewallPolicyRegionFilterRegionSe FirewallPolicyRegionFilterRegion = "SE"
	FirewallPolicyRegionFilterRegionSg FirewallPolicyRegionFilterRegion = "SG"
	FirewallPolicyRegionFilterRegionSh FirewallPolicyRegionFilterRegion = "SH"
	FirewallPolicyRegionFilterRegionSi FirewallPolicyRegionFilterRegion = "SI"
	FirewallPolicyRegionFilterRegionSj FirewallPolicyRegionFilterRegion = "SJ"
	FirewallPolicyRegionFilterRegionSk FirewallPolicyRegionFilterRegion = "SK"
	FirewallPolicyRegionFilterRegionSl FirewallPolicyRegionFilterRegion = "SL"
	FirewallPolicyRegionFilterRegionSm FirewallPolicyRegionFilterRegion = "SM"
	FirewallPolicyRegionFilterRegionSn FirewallPolicyRegionFilterRegion = "SN"
	FirewallPolicyRegionFilterRegionSo FirewallPolicyRegionFilterRegion = "SO"
	FirewallPolicyRegionFilterRegionSr FirewallPolicyRegionFilterRegion = "SR"
	FirewallPolicyRegionFilterRegionSs FirewallPolicyRegionFilterRegion = "SS"
	FirewallPolicyRegionFilterRegionSt FirewallPolicyRegionFilterRegion = "ST"
	FirewallPolicyRegionFilterRegionSv FirewallPolicyRegionFilterRegion = "SV"
	FirewallPolicyRegionFilterRegionSx FirewallPolicyRegionFilterRegion = "SX"
	FirewallPolicyRegionFilterRegionSy FirewallPolicyRegionFilterRegion = "SY"
	FirewallPolicyRegionFilterRegionSz FirewallPolicyRegionFilterRegion = "SZ"
	FirewallPolicyRegionFilterRegionTc FirewallPolicyRegionFilterRegion = "TC"
	FirewallPolicyRegionFilterRegionTd FirewallPolicyRegionFilterRegion = "TD"
	FirewallPolicyRegionFilterRegionTf FirewallPolicyRegionFilterRegion = "TF"
	FirewallPolicyRegionFilterRegionTg FirewallPolicyRegionFilterRegion = "TG"
	FirewallPolicyRegionFilterRegionTh FirewallPolicyRegionFilterRegion = "TH"
	FirewallPolicyRegionFilterRegionTj FirewallPolicyRegionFilterRegion = "TJ"
	FirewallPolicyRegionFilterRegionTk FirewallPolicyRegionFilterRegion = "TK"
	FirewallPolicyRegionFilterRegionTl FirewallPolicyRegionFilterRegion = "TL"
	FirewallPolicyRegionFilterRegionTm FirewallPolicyRegionFilterRegion = "TM"
	FirewallPolicyRegionFilterRegionTn FirewallPolicyRegionFilterRegion = "TN"
	FirewallPolicyRegionFilterRegionTo FirewallPolicyRegionFilterRegion = "TO"
	FirewallPolicyRegionFilterRegionTr FirewallPolicyRegionFilterRegion = "TR"
	FirewallPolicyRegionFilterRegionTt FirewallPolicyRegionFilterRegion = "TT"
	FirewallPolicyRegionFilterRegionTv FirewallPolicyRegionFilterRegion = "TV"
	FirewallPolicyRegionFilterRegionTw FirewallPolicyRegionFilterRegion = "TW"
	FirewallPolicyRegionFilterRegionTz FirewallPolicyRegionFilterRegion = "TZ"
	FirewallPolicyRegionFilterRegionUa FirewallPolicyRegionFilterRegion = "UA"
	FirewallPolicyRegionFilterRegionUg FirewallPolicyRegionFilterRegion = "UG"
	FirewallPolicyRegionFilterRegionUm FirewallPolicyRegionFilterRegion = "UM"
	FirewallPolicyRegionFilterRegionUs FirewallPolicyRegionFilterRegion = "US"
	FirewallPolicyRegionFilterRegionUy FirewallPolicyRegionFilterRegion = "UY"
	FirewallPolicyRegionFilterRegionUz FirewallPolicyRegionFilterRegion = "UZ"
	FirewallPolicyRegionFilterRegionVa FirewallPolicyRegionFilterRegion = "VA"
	FirewallPolicyRegionFilterRegionVc FirewallPolicyRegionFilterRegion = "VC"
	FirewallPolicyRegionFilterRegionVe FirewallPolicyRegionFilterRegion = "VE"
	FirewallPolicyRegionFilterRegionVg FirewallPolicyRegionFilterRegion = "VG"
	FirewallPolicyRegionFilterRegionVi FirewallPolicyRegionFilterRegion = "VI"
	FirewallPolicyRegionFilterRegionVn FirewallPolicyRegionFilterRegion = "VN"
	FirewallPolicyRegionFilterRegionVu FirewallPolicyRegionFilterRegion = "VU"
	FirewallPolicyRegionFilterRegionWf FirewallPolicyRegionFilterRegion = "WF"
	FirewallPolicyRegionFilterRegionWs FirewallPolicyRegionFilterRegion = "WS"
	FirewallPolicyRegionFilterRegionXk FirewallPolicyRegionFilterRegion = "XK"
	FirewallPolicyRegionFilterRegionYe FirewallPolicyRegionFilterRegion = "YE"
	FirewallPolicyRegionFilterRegionYt FirewallPolicyRegionFilterRegion = "YT"
	FirewallPolicyRegionFilterRegionZa FirewallPolicyRegionFilterRegion = "ZA"
	FirewallPolicyRegionFilterRegionZm FirewallPolicyRegionFilterRegion = "ZM"
	FirewallPolicyRegionFilterRegionZw FirewallPolicyRegionFilterRegion = "ZW"
)

// FirewallPolicySiteToSiteVpnTunnelFilter is an API object.
type FirewallPolicySiteToSiteVpnTunnelFilter struct {
	SiteToSiteVpnTunnelID string `json:"siteToSiteVpnTunnelId"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *FirewallPolicySiteToSiteVpnTunnelFilter) UnmarshalJSON(data []byte) error {
	type plain FirewallPolicySiteToSiteVpnTunnelFilter
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m FirewallPolicySiteToSiteVpnTunnelFilter) MarshalJSON() ([]byte, error) {
	type plain FirewallPolicySiteToSiteVpnTunnelFilter
	return core.EncodeObject(plain(m), m.Extra)
}

// FirewallPolicySource is an API object.
type FirewallPolicySource struct {
	TrafficFilter *FirewallPolicySourceTrafficFilter `json:"trafficFilter,omitzero"`
	ZoneID        string                             `json:"zoneId"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *FirewallPolicySource) UnmarshalJSON(data []byte) error {
	type plain FirewallPolicySource
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m FirewallPolicySource) MarshalJSON() ([]byte, error) {
	type plain FirewallPolicySource
	return core.EncodeObject(plain(m), m.Extra)
}

// FirewallPolicySourceDomainFilter is an API object.
type FirewallPolicySourceDomainFilter struct {
	DomainFilter FirewallPolicyDomainFilter `json:"domainFilter"`
	PortFilter   *FirewallPolicyPortFilter  `json:"portFilter,omitzero"`
	Type         string                     `json:"type"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *FirewallPolicySourceDomainFilter) UnmarshalJSON(data []byte) error {
	type plain FirewallPolicySourceDomainFilter
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m FirewallPolicySourceDomainFilter) MarshalJSON() ([]byte, error) {
	type plain FirewallPolicySourceDomainFilter
	if m.Type == "" {
		m.Type = "DOMAIN"
	}
	return core.EncodeObject(plain(m), m.Extra)
}

// FirewallPolicySourceIPAddressFilter is an API object.
type FirewallPolicySourceIPAddressFilter struct {
	IPAddressFilter  FirewallPolicyIPAddressFilter `json:"ipAddressFilter"`
	MacAddressFilter *string                       `json:"macAddressFilter,omitzero"`
	PortFilter       *FirewallPolicyPortFilter     `json:"portFilter,omitzero"`
	Type             string                        `json:"type"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *FirewallPolicySourceIPAddressFilter) UnmarshalJSON(data []byte) error {
	type plain FirewallPolicySourceIPAddressFilter
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m FirewallPolicySourceIPAddressFilter) MarshalJSON() ([]byte, error) {
	type plain FirewallPolicySourceIPAddressFilter
	if m.Type == "" {
		m.Type = "IP_ADDRESS"
	}
	return core.EncodeObject(plain(m), m.Extra)
}

// FirewallPolicySourceIpv6IidFilter is an API object.
type FirewallPolicySourceIpv6IidFilter struct {
	Ipv6IidFilter    FirewallPolicyIpv6InterfaceIdentifierFilter `json:"ipv6IidFilter"`
	MacAddressFilter *string                                     `json:"macAddressFilter,omitzero"`
	PortFilter       *FirewallPolicyPortFilter                   `json:"portFilter,omitzero"`
	Type             string                                      `json:"type"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *FirewallPolicySourceIpv6IidFilter) UnmarshalJSON(data []byte) error {
	type plain FirewallPolicySourceIpv6IidFilter
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m FirewallPolicySourceIpv6IidFilter) MarshalJSON() ([]byte, error) {
	type plain FirewallPolicySourceIpv6IidFilter
	if m.Type == "" {
		m.Type = "IPV6_IID"
	}
	return core.EncodeObject(plain(m), m.Extra)
}

// FirewallPolicySourceMacAddressFilter is an API object.
type FirewallPolicySourceMacAddressFilter struct {
	MacAddressFilter FirewallPolicyMacAddressFilter `json:"macAddressFilter"`
	PortFilter       *FirewallPolicyPortFilter      `json:"portFilter,omitzero"`
	Type             string                         `json:"type"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *FirewallPolicySourceMacAddressFilter) UnmarshalJSON(data []byte) error {
	type plain FirewallPolicySourceMacAddressFilter
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m FirewallPolicySourceMacAddressFilter) MarshalJSON() ([]byte, error) {
	type plain FirewallPolicySourceMacAddressFilter
	if m.Type == "" {
		m.Type = "MAC_ADDRESS"
	}
	return core.EncodeObject(plain(m), m.Extra)
}

// FirewallPolicySourceNetworkFilter is an API object.
type FirewallPolicySourceNetworkFilter struct {
	MacAddressFilter *string                     `json:"macAddressFilter,omitzero"`
	NetworkFilter    FirewallPolicyNetworkFilter `json:"networkFilter"`
	PortFilter       *FirewallPolicyPortFilter   `json:"portFilter,omitzero"`
	Type             string                      `json:"type"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *FirewallPolicySourceNetworkFilter) UnmarshalJSON(data []byte) error {
	type plain FirewallPolicySourceNetworkFilter
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m FirewallPolicySourceNetworkFilter) MarshalJSON() ([]byte, error) {
	type plain FirewallPolicySourceNetworkFilter
	if m.Type == "" {
		m.Type = "NETWORK"
	}
	return core.EncodeObject(plain(m), m.Extra)
}

// FirewallPolicySourcePortFilter is an API object.
type FirewallPolicySourcePortFilter struct {
	PortFilter FirewallPolicyPortFilter `json:"portFilter"`
	Type       string                   `json:"type"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *FirewallPolicySourcePortFilter) UnmarshalJSON(data []byte) error {
	type plain FirewallPolicySourcePortFilter
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m FirewallPolicySourcePortFilter) MarshalJSON() ([]byte, error) {
	type plain FirewallPolicySourcePortFilter
	if m.Type == "" {
		m.Type = "PORT"
	}
	return core.EncodeObject(plain(m), m.Extra)
}

// FirewallPolicySourceRegionFilter is an API object.
type FirewallPolicySourceRegionFilter struct {
	PortFilter   *FirewallPolicyPortFilter  `json:"portFilter,omitzero"`
	RegionFilter FirewallPolicyRegionFilter `json:"regionFilter"`
	Type         string                     `json:"type"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *FirewallPolicySourceRegionFilter) UnmarshalJSON(data []byte) error {
	type plain FirewallPolicySourceRegionFilter
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m FirewallPolicySourceRegionFilter) MarshalJSON() ([]byte, error) {
	type plain FirewallPolicySourceRegionFilter
	if m.Type == "" {
		m.Type = "REGION"
	}
	return core.EncodeObject(plain(m), m.Extra)
}

// FirewallPolicySourceSiteToSiteVpnTunnelFilter is an API object.
type FirewallPolicySourceSiteToSiteVpnTunnelFilter struct {
	PortFilter                *FirewallPolicyPortFilter               `json:"portFilter,omitzero"`
	SiteToSiteVpnTunnelFilter FirewallPolicySiteToSiteVpnTunnelFilter `json:"siteToSiteVpnTunnelFilter"`
	Type                      string                                  `json:"type"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *FirewallPolicySourceSiteToSiteVpnTunnelFilter) UnmarshalJSON(data []byte) error {
	type plain FirewallPolicySourceSiteToSiteVpnTunnelFilter
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m FirewallPolicySourceSiteToSiteVpnTunnelFilter) MarshalJSON() ([]byte, error) {
	type plain FirewallPolicySourceSiteToSiteVpnTunnelFilter
	if m.Type == "" {
		m.Type = "SITE_TO_SITE_VPN_TUNNEL"
	}
	return core.EncodeObject(plain(m), m.Extra)
}

// FirewallPolicySourceTrafficFilter holds one of its variants. Only Raw is set when the type is newer than this SDK.
type FirewallPolicySourceTrafficFilter struct {
	FirewallPolicySourceDomainFilter              *FirewallPolicySourceDomainFilter
	FirewallPolicySourceIPAddressFilter           *FirewallPolicySourceIPAddressFilter
	FirewallPolicySourceIpv6IidFilter             *FirewallPolicySourceIpv6IidFilter
	FirewallPolicySourceMacAddressFilter          *FirewallPolicySourceMacAddressFilter
	FirewallPolicySourceNetworkFilter             *FirewallPolicySourceNetworkFilter
	FirewallPolicySourcePortFilter                *FirewallPolicySourcePortFilter
	FirewallPolicySourceRegionFilter              *FirewallPolicySourceRegionFilter
	FirewallPolicySourceSiteToSiteVpnTunnelFilter *FirewallPolicySourceSiteToSiteVpnTunnelFilter
	FirewallPolicySourceVpnServerFilter           *FirewallPolicySourceVpnServerFilter
	Raw                                           json.RawMessage
}

func (m *FirewallPolicySourceTrafficFilter) UnmarshalJSON(data []byte) error {
	*m = FirewallPolicySourceTrafficFilter{Raw: append(json.RawMessage(nil), data...)}
	switch core.Tag(data, "type") {
	case "DOMAIN":
		return json.Unmarshal(data, &m.FirewallPolicySourceDomainFilter)
	case "IP_ADDRESS":
		return json.Unmarshal(data, &m.FirewallPolicySourceIPAddressFilter)
	case "IPV6_IID":
		return json.Unmarshal(data, &m.FirewallPolicySourceIpv6IidFilter)
	case "MAC_ADDRESS":
		return json.Unmarshal(data, &m.FirewallPolicySourceMacAddressFilter)
	case "NETWORK":
		return json.Unmarshal(data, &m.FirewallPolicySourceNetworkFilter)
	case "PORT":
		return json.Unmarshal(data, &m.FirewallPolicySourcePortFilter)
	case "REGION":
		return json.Unmarshal(data, &m.FirewallPolicySourceRegionFilter)
	case "SITE_TO_SITE_VPN_TUNNEL":
		return json.Unmarshal(data, &m.FirewallPolicySourceSiteToSiteVpnTunnelFilter)
	case "VPN_SERVER":
		return json.Unmarshal(data, &m.FirewallPolicySourceVpnServerFilter)
	}
	return nil
}

func (m FirewallPolicySourceTrafficFilter) MarshalJSON() ([]byte, error) {
	switch {
	case m.FirewallPolicySourceDomainFilter != nil:
		return json.Marshal(m.FirewallPolicySourceDomainFilter)
	case m.FirewallPolicySourceIPAddressFilter != nil:
		return json.Marshal(m.FirewallPolicySourceIPAddressFilter)
	case m.FirewallPolicySourceIpv6IidFilter != nil:
		return json.Marshal(m.FirewallPolicySourceIpv6IidFilter)
	case m.FirewallPolicySourceMacAddressFilter != nil:
		return json.Marshal(m.FirewallPolicySourceMacAddressFilter)
	case m.FirewallPolicySourceNetworkFilter != nil:
		return json.Marshal(m.FirewallPolicySourceNetworkFilter)
	case m.FirewallPolicySourcePortFilter != nil:
		return json.Marshal(m.FirewallPolicySourcePortFilter)
	case m.FirewallPolicySourceRegionFilter != nil:
		return json.Marshal(m.FirewallPolicySourceRegionFilter)
	case m.FirewallPolicySourceSiteToSiteVpnTunnelFilter != nil:
		return json.Marshal(m.FirewallPolicySourceSiteToSiteVpnTunnelFilter)
	case m.FirewallPolicySourceVpnServerFilter != nil:
		return json.Marshal(m.FirewallPolicySourceVpnServerFilter)
	case m.Raw != nil:
		return m.Raw, nil
	}
	return []byte("null"), nil
}

// FirewallPolicySourceVpnServerFilter is an API object.
type FirewallPolicySourceVpnServerFilter struct {
	PortFilter      *FirewallPolicyPortFilter     `json:"portFilter,omitzero"`
	Type            string                        `json:"type"`
	VpnServerFilter FirewallPolicyVpnServerFilter `json:"vpnServerFilter"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *FirewallPolicySourceVpnServerFilter) UnmarshalJSON(data []byte) error {
	type plain FirewallPolicySourceVpnServerFilter
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m FirewallPolicySourceVpnServerFilter) MarshalJSON() ([]byte, error) {
	type plain FirewallPolicySourceVpnServerFilter
	if m.Type == "" {
		m.Type = "VPN_SERVER"
	}
	return core.EncodeObject(plain(m), m.Extra)
}

// FirewallPolicySpecificDomainFilter is an API object.
type FirewallPolicySpecificDomainFilter struct {
	Domains []string `json:"domains"`
	Type    string   `json:"type"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *FirewallPolicySpecificDomainFilter) UnmarshalJSON(data []byte) error {
	type plain FirewallPolicySpecificDomainFilter
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m FirewallPolicySpecificDomainFilter) MarshalJSON() ([]byte, error) {
	type plain FirewallPolicySpecificDomainFilter
	if m.Type == "" {
		m.Type = "DOMAINS"
	}
	return core.EncodeObject(plain(m), m.Extra)
}

// FirewallPolicySpecificIPAddressFilter is an API object.
type FirewallPolicySpecificIPAddressFilter struct {
	Items         []IPMatching `json:"items"`
	MatchOpposite bool         `json:"matchOpposite"`
	Type          string       `json:"type"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *FirewallPolicySpecificIPAddressFilter) UnmarshalJSON(data []byte) error {
	type plain FirewallPolicySpecificIPAddressFilter
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m FirewallPolicySpecificIPAddressFilter) MarshalJSON() ([]byte, error) {
	type plain FirewallPolicySpecificIPAddressFilter
	if m.Type == "" {
		m.Type = "IP_ADDRESSES"
	}
	return core.EncodeObject(plain(m), m.Extra)
}

// FirewallPolicyVpnServerFilter is an API object.
type FirewallPolicyVpnServerFilter struct {
	MatchOpposite bool     `json:"matchOpposite"`
	VpnServerIDs  []string `json:"vpnServerIds"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *FirewallPolicyVpnServerFilter) UnmarshalJSON(data []byte) error {
	type plain FirewallPolicyVpnServerFilter
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m FirewallPolicyVpnServerFilter) MarshalJSON() ([]byte, error) {
	type plain FirewallPolicyVpnServerFilter
	return core.EncodeObject(plain(m), m.Extra)
}

// FirewallSchedule holds one of its variants. Only Raw is set when the type is newer than this SDK.
type FirewallSchedule struct {
	FirewallScheduleCustom      *FirewallScheduleCustom
	FirewallScheduleEveryDay    *FirewallScheduleEveryDay
	FirewallScheduleEveryWeek   *FirewallScheduleEveryWeek
	FirewallScheduleOneTimeOnly *FirewallScheduleOneTimeOnly
	Raw                         json.RawMessage
}

func (m *FirewallSchedule) UnmarshalJSON(data []byte) error {
	*m = FirewallSchedule{Raw: append(json.RawMessage(nil), data...)}
	switch core.Tag(data, "mode") {
	case "CUSTOM":
		return json.Unmarshal(data, &m.FirewallScheduleCustom)
	case "EVERY_DAY":
		return json.Unmarshal(data, &m.FirewallScheduleEveryDay)
	case "EVERY_WEEK":
		return json.Unmarshal(data, &m.FirewallScheduleEveryWeek)
	case "ONE_TIME_ONLY":
		return json.Unmarshal(data, &m.FirewallScheduleOneTimeOnly)
	}
	return nil
}

func (m FirewallSchedule) MarshalJSON() ([]byte, error) {
	switch {
	case m.FirewallScheduleCustom != nil:
		return json.Marshal(m.FirewallScheduleCustom)
	case m.FirewallScheduleEveryDay != nil:
		return json.Marshal(m.FirewallScheduleEveryDay)
	case m.FirewallScheduleEveryWeek != nil:
		return json.Marshal(m.FirewallScheduleEveryWeek)
	case m.FirewallScheduleOneTimeOnly != nil:
		return json.Marshal(m.FirewallScheduleOneTimeOnly)
	case m.Raw != nil:
		return m.Raw, nil
	}
	return []byte("null"), nil
}

// FirewallScheduleCustom is an API object.
type FirewallScheduleCustom struct {
	Mode         string                              `json:"mode"`
	RepeatOnDays []FirewallScheduleCustomRepeatOnDay `json:"repeatOnDays"`
	StartDate    string                              `json:"startDate"`
	StopDate     string                              `json:"stopDate"`
	TimeFilter   *FirewallScheduleTime               `json:"timeFilter,omitzero"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *FirewallScheduleCustom) UnmarshalJSON(data []byte) error {
	type plain FirewallScheduleCustom
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m FirewallScheduleCustom) MarshalJSON() ([]byte, error) {
	type plain FirewallScheduleCustom
	if m.Mode == "" {
		m.Mode = "CUSTOM"
	}
	return core.EncodeObject(plain(m), m.Extra)
}

// FirewallScheduleCustomRepeatOnDay lists the known values. Newer values are kept as they are.
type FirewallScheduleCustomRepeatOnDay string

const (
	FirewallScheduleCustomRepeatOnDayMonday    FirewallScheduleCustomRepeatOnDay = "MONDAY"
	FirewallScheduleCustomRepeatOnDayTuesday   FirewallScheduleCustomRepeatOnDay = "TUESDAY"
	FirewallScheduleCustomRepeatOnDayWednesday FirewallScheduleCustomRepeatOnDay = "WEDNESDAY"
	FirewallScheduleCustomRepeatOnDayThursday  FirewallScheduleCustomRepeatOnDay = "THURSDAY"
	FirewallScheduleCustomRepeatOnDayFriday    FirewallScheduleCustomRepeatOnDay = "FRIDAY"
	FirewallScheduleCustomRepeatOnDaySaturday  FirewallScheduleCustomRepeatOnDay = "SATURDAY"
	FirewallScheduleCustomRepeatOnDaySunday    FirewallScheduleCustomRepeatOnDay = "SUNDAY"
)

// FirewallScheduleEveryDay is an API object.
type FirewallScheduleEveryDay struct {
	Mode       string               `json:"mode"`
	TimeFilter FirewallScheduleTime `json:"timeFilter"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *FirewallScheduleEveryDay) UnmarshalJSON(data []byte) error {
	type plain FirewallScheduleEveryDay
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m FirewallScheduleEveryDay) MarshalJSON() ([]byte, error) {
	type plain FirewallScheduleEveryDay
	if m.Mode == "" {
		m.Mode = "EVERY_DAY"
	}
	return core.EncodeObject(plain(m), m.Extra)
}

// FirewallScheduleEveryWeek is an API object.
type FirewallScheduleEveryWeek struct {
	Mode         string                                 `json:"mode"`
	RepeatOnDays []FirewallScheduleEveryWeekRepeatOnDay `json:"repeatOnDays"`
	TimeFilter   *FirewallScheduleTime                  `json:"timeFilter,omitzero"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *FirewallScheduleEveryWeek) UnmarshalJSON(data []byte) error {
	type plain FirewallScheduleEveryWeek
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m FirewallScheduleEveryWeek) MarshalJSON() ([]byte, error) {
	type plain FirewallScheduleEveryWeek
	if m.Mode == "" {
		m.Mode = "EVERY_WEEK"
	}
	return core.EncodeObject(plain(m), m.Extra)
}

// FirewallScheduleEveryWeekRepeatOnDay lists the known values. Newer values are kept as they are.
type FirewallScheduleEveryWeekRepeatOnDay string

const (
	FirewallScheduleEveryWeekRepeatOnDayMonday    FirewallScheduleEveryWeekRepeatOnDay = "MONDAY"
	FirewallScheduleEveryWeekRepeatOnDayTuesday   FirewallScheduleEveryWeekRepeatOnDay = "TUESDAY"
	FirewallScheduleEveryWeekRepeatOnDayWednesday FirewallScheduleEveryWeekRepeatOnDay = "WEDNESDAY"
	FirewallScheduleEveryWeekRepeatOnDayThursday  FirewallScheduleEveryWeekRepeatOnDay = "THURSDAY"
	FirewallScheduleEveryWeekRepeatOnDayFriday    FirewallScheduleEveryWeekRepeatOnDay = "FRIDAY"
	FirewallScheduleEveryWeekRepeatOnDaySaturday  FirewallScheduleEveryWeekRepeatOnDay = "SATURDAY"
	FirewallScheduleEveryWeekRepeatOnDaySunday    FirewallScheduleEveryWeekRepeatOnDay = "SUNDAY"
)

// FirewallScheduleOneTimeOnly is an API object.
type FirewallScheduleOneTimeOnly struct {
	Date       string               `json:"date"`
	Mode       string               `json:"mode"`
	TimeFilter FirewallScheduleTime `json:"timeFilter"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *FirewallScheduleOneTimeOnly) UnmarshalJSON(data []byte) error {
	type plain FirewallScheduleOneTimeOnly
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m FirewallScheduleOneTimeOnly) MarshalJSON() ([]byte, error) {
	type plain FirewallScheduleOneTimeOnly
	if m.Mode == "" {
		m.Mode = "ONE_TIME_ONLY"
	}
	return core.EncodeObject(plain(m), m.Extra)
}

// FirewallScheduleTime is an API object.
type FirewallScheduleTime struct {
	StartTime string `json:"startTime"`
	StopTime  string `json:"stopTime"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *FirewallScheduleTime) UnmarshalJSON(data []byte) error {
	type plain FirewallScheduleTime
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m FirewallScheduleTime) MarshalJSON() ([]byte, error) {
	type plain FirewallScheduleTime
	return core.EncodeObject(plain(m), m.Extra)
}

// FirewallZone is an API object.
type FirewallZone struct {
	ID         string                            `json:"id"`
	Metadata   UserOrSystemDefinedEntityMetadata `json:"metadata"`
	Name       string                            `json:"name"`
	NetworkIDs []string                          `json:"networkIds"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *FirewallZone) UnmarshalJSON(data []byte) error {
	type plain FirewallZone
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m FirewallZone) MarshalJSON() ([]byte, error) {
	type plain FirewallZone
	return core.EncodeObject(plain(m), m.Extra)
}

// FirewallZonesPage is an API object.
type FirewallZonesPage struct {
	Count      int64          `json:"count"`
	Data       []FirewallZone `json:"data"`
	Limit      int64          `json:"limit"`
	Offset     int64          `json:"offset"`
	TotalCount int64          `json:"totalCount"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *FirewallZonesPage) UnmarshalJSON(data []byte) error {
	type plain FirewallZonesPage
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m FirewallZonesPage) MarshalJSON() ([]byte, error) {
	type plain FirewallZonesPage
	return core.EncodeObject(plain(m), m.Extra)
}

// GatewayManagedIpv4Configuration is an API object.
type GatewayManagedIpv4Configuration struct {
	AdditionalHostIPSubnets           []string                             `json:"additionalHostIpSubnets,omitzero"`
	AutoScaleEnabled                  bool                                 `json:"autoScaleEnabled"`
	DhcpConfiguration                 *GatewayManagedIpv4DhcpConfiguration `json:"dhcpConfiguration,omitzero"`
	HostIPAddress                     string                               `json:"hostIpAddress"`
	NatOutboundIPAddressConfiguration []WanNatOutboundConfiguration        `json:"natOutboundIpAddressConfiguration,omitzero"`
	PrefixLength                      int64                                `json:"prefixLength"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *GatewayManagedIpv4Configuration) UnmarshalJSON(data []byte) error {
	type plain GatewayManagedIpv4Configuration
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m GatewayManagedIpv4Configuration) MarshalJSON() ([]byte, error) {
	type plain GatewayManagedIpv4Configuration
	return core.EncodeObject(plain(m), m.Extra)
}

// GatewayManagedIpv4DhcpConfiguration holds one of its variants. Only Raw is set when the type is newer than this SDK.
type GatewayManagedIpv4DhcpConfiguration struct {
	GatewayManagedIpv4DhcpServerConfiguration *GatewayManagedIpv4DhcpServerConfiguration
	Ipv4DhcpRelayConfiguration                *Ipv4DhcpRelayConfiguration
	Raw                                       json.RawMessage
}

func (m *GatewayManagedIpv4DhcpConfiguration) UnmarshalJSON(data []byte) error {
	*m = GatewayManagedIpv4DhcpConfiguration{Raw: append(json.RawMessage(nil), data...)}
	switch core.Tag(data, "mode") {
	case "SERVER":
		return json.Unmarshal(data, &m.GatewayManagedIpv4DhcpServerConfiguration)
	case "RELAY":
		return json.Unmarshal(data, &m.Ipv4DhcpRelayConfiguration)
	}
	return nil
}

func (m GatewayManagedIpv4DhcpConfiguration) MarshalJSON() ([]byte, error) {
	switch {
	case m.GatewayManagedIpv4DhcpServerConfiguration != nil:
		return json.Marshal(m.GatewayManagedIpv4DhcpServerConfiguration)
	case m.Ipv4DhcpRelayConfiguration != nil:
		return json.Marshal(m.Ipv4DhcpRelayConfiguration)
	case m.Raw != nil:
		return m.Raw, nil
	}
	return []byte("null"), nil
}

// GatewayManagedIpv4DhcpServerConfiguration is an API object.
type GatewayManagedIpv4DhcpServerConfiguration struct {
	DnsServerIPAddressesOverride []string          `json:"dnsServerIpAddressesOverride,omitzero"`
	DomainName                   *string           `json:"domainName,omitzero"`
	GatewayIPAddressOverride     *string           `json:"gatewayIpAddressOverride,omitzero"`
	IPAddressRange               IPAddressRange    `json:"ipAddressRange"`
	LeaseTimeSeconds             int64             `json:"leaseTimeSeconds"`
	Mode                         string            `json:"mode"`
	NtpServerIPAddresses         []string          `json:"ntpServerIpAddresses,omitzero"`
	Option43Value                *string           `json:"option43Value,omitzero"`
	PingConflictDetectionEnabled bool              `json:"pingConflictDetectionEnabled"`
	PxeConfiguration             *PxeConfiguration `json:"pxeConfiguration,omitzero"`
	TftpServerAddress            *string           `json:"tftpServerAddress,omitzero"`
	TimeOffsetSeconds            *int64            `json:"timeOffsetSeconds,omitzero"`
	WinsServerIPAddresses        []string          `json:"winsServerIpAddresses,omitzero"`
	WpadURL                      *string           `json:"wpadUrl,omitzero"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *GatewayManagedIpv4DhcpServerConfiguration) UnmarshalJSON(data []byte) error {
	type plain GatewayManagedIpv4DhcpServerConfiguration
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m GatewayManagedIpv4DhcpServerConfiguration) MarshalJSON() ([]byte, error) {
	type plain GatewayManagedIpv4DhcpServerConfiguration
	if m.Mode == "" {
		m.Mode = "SERVER"
	}
	return core.EncodeObject(plain(m), m.Extra)
}

// GatewayManagedNetworkCreateUpdate is an API object.
type GatewayManagedNetworkCreateUpdate struct {
	CellularBackupEnabled bool                            `json:"cellularBackupEnabled"`
	DhcpGuarding          *NetworkDhcpGuarding            `json:"dhcpGuarding,omitzero"`
	Enabled               bool                            `json:"enabled"`
	InternetAccessEnabled bool                            `json:"internetAccessEnabled"`
	Ipv4Configuration     GatewayManagedIpv4Configuration `json:"ipv4Configuration"`
	Ipv6Configuration     *NetworkIpv6Configuration       `json:"ipv6Configuration,omitzero"`
	IsolationEnabled      bool                            `json:"isolationEnabled"`
	Management            string                          `json:"management"`
	MdnsForwardingEnabled *bool                           `json:"mdnsForwardingEnabled,omitzero"`
	Name                  string                          `json:"name"`
	VlanID                int64                           `json:"vlanId"`
	ZoneID                *string                         `json:"zoneId,omitzero"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *GatewayManagedNetworkCreateUpdate) UnmarshalJSON(data []byte) error {
	type plain GatewayManagedNetworkCreateUpdate
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m GatewayManagedNetworkCreateUpdate) MarshalJSON() ([]byte, error) {
	type plain GatewayManagedNetworkCreateUpdate
	if m.Management == "" {
		m.Management = "GATEWAY"
	}
	return core.EncodeObject(plain(m), m.Extra)
}

// GatewayManagedNetworkDetails is an API object.
type GatewayManagedNetworkDetails struct {
	CellularBackupEnabled bool                                            `json:"cellularBackupEnabled"`
	Default               bool                                            `json:"default"`
	DhcpGuarding          *NetworkDhcpGuarding                            `json:"dhcpGuarding,omitzero"`
	Enabled               bool                                            `json:"enabled"`
	ID                    string                                          `json:"id"`
	InternetAccessEnabled bool                                            `json:"internetAccessEnabled"`
	Ipv4Configuration     GatewayManagedIpv4Configuration                 `json:"ipv4Configuration"`
	Ipv6Configuration     *NetworkIpv6Configuration                       `json:"ipv6Configuration,omitzero"`
	IsolationEnabled      bool                                            `json:"isolationEnabled"`
	Management            string                                          `json:"management"`
	MdnsForwardingEnabled bool                                            `json:"mdnsForwardingEnabled"`
	Metadata              UserOrSystemDefinedOrOrchestratedEntityMetadata `json:"metadata"`
	Name                  string                                          `json:"name"`
	VlanID                int64                                           `json:"vlanId"`
	ZoneID                *string                                         `json:"zoneId,omitzero"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *GatewayManagedNetworkDetails) UnmarshalJSON(data []byte) error {
	type plain GatewayManagedNetworkDetails
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m GatewayManagedNetworkDetails) MarshalJSON() ([]byte, error) {
	type plain GatewayManagedNetworkDetails
	if m.Management == "" {
		m.Management = "GATEWAY"
	}
	return core.EncodeObject(plain(m), m.Extra)
}

// GatewayManagedNetworkOverview is an API object.
type GatewayManagedNetworkOverview struct {
	Default    bool                                            `json:"default"`
	Enabled    bool                                            `json:"enabled"`
	ID         string                                          `json:"id"`
	Management string                                          `json:"management"`
	Metadata   UserOrSystemDefinedOrOrchestratedEntityMetadata `json:"metadata"`
	Name       string                                          `json:"name"`
	VlanID     int64                                           `json:"vlanId"`
	ZoneID     *string                                         `json:"zoneId,omitzero"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *GatewayManagedNetworkOverview) UnmarshalJSON(data []byte) error {
	type plain GatewayManagedNetworkOverview
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m GatewayManagedNetworkOverview) MarshalJSON() ([]byte, error) {
	type plain GatewayManagedNetworkOverview
	if m.Management == "" {
		m.Management = "GATEWAY"
	}
	return core.EncodeObject(plain(m), m.Extra)
}

// GuestAccessAuthorizationRequest is an API object.
type GuestAccessAuthorizationRequest struct {
	Action               string `json:"action"`
	DataUsageLimitMBytes *int64 `json:"dataUsageLimitMBytes,omitzero"`
	RxRateLimitKbps      *int64 `json:"rxRateLimitKbps,omitzero"`
	TimeLimitMinutes     *int64 `json:"timeLimitMinutes,omitzero"`
	TxRateLimitKbps      *int64 `json:"txRateLimitKbps,omitzero"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *GuestAccessAuthorizationRequest) UnmarshalJSON(data []byte) error {
	type plain GuestAccessAuthorizationRequest
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m GuestAccessAuthorizationRequest) MarshalJSON() ([]byte, error) {
	type plain GuestAccessAuthorizationRequest
	if m.Action == "" {
		m.Action = "AUTHORIZE_GUEST_ACCESS"
	}
	return core.EncodeObject(plain(m), m.Extra)
}

// GuestAccessAuthorizationResponse is an API object.
type GuestAccessAuthorizationResponse struct {
	Action               string                     `json:"action"`
	GrantedAuthorization GuestAuthorizationDetails  `json:"grantedAuthorization"`
	RevokedAuthorization *GuestAuthorizationDetails `json:"revokedAuthorization,omitzero"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *GuestAccessAuthorizationResponse) UnmarshalJSON(data []byte) error {
	type plain GuestAccessAuthorizationResponse
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m GuestAccessAuthorizationResponse) MarshalJSON() ([]byte, error) {
	type plain GuestAccessAuthorizationResponse
	if m.Action == "" {
		m.Action = "AUTHORIZE_GUEST_ACCESS"
	}
	return core.EncodeObject(plain(m), m.Extra)
}

// GuestAccessDetails is an API object.
type GuestAccessDetails struct {
	Authorization *GuestAuthorizationDetails `json:"authorization,omitzero"`
	Authorized    bool                       `json:"authorized"`
	Type          string                     `json:"type"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *GuestAccessDetails) UnmarshalJSON(data []byte) error {
	type plain GuestAccessDetails
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m GuestAccessDetails) MarshalJSON() ([]byte, error) {
	type plain GuestAccessDetails
	if m.Type == "" {
		m.Type = "GUEST"
	}
	return core.EncodeObject(plain(m), m.Extra)
}

// GuestAccessOverview is an API object.
type GuestAccessOverview struct {
	Authorized bool   `json:"authorized"`
	Type       string `json:"type"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *GuestAccessOverview) UnmarshalJSON(data []byte) error {
	type plain GuestAccessOverview
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m GuestAccessOverview) MarshalJSON() ([]byte, error) {
	type plain GuestAccessOverview
	if m.Type == "" {
		m.Type = "GUEST"
	}
	return core.EncodeObject(plain(m), m.Extra)
}

// GuestAccessUnauthorizationRequest is an API object.
type GuestAccessUnauthorizationRequest struct {
	Action string `json:"action"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *GuestAccessUnauthorizationRequest) UnmarshalJSON(data []byte) error {
	type plain GuestAccessUnauthorizationRequest
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m GuestAccessUnauthorizationRequest) MarshalJSON() ([]byte, error) {
	type plain GuestAccessUnauthorizationRequest
	if m.Action == "" {
		m.Action = "UNAUTHORIZE_GUEST_ACCESS"
	}
	return core.EncodeObject(plain(m), m.Extra)
}

// GuestAccessUnauthorizationResponse is an API object.
type GuestAccessUnauthorizationResponse struct {
	Action               string                    `json:"action"`
	RevokedAuthorization GuestAuthorizationDetails `json:"revokedAuthorization"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *GuestAccessUnauthorizationResponse) UnmarshalJSON(data []byte) error {
	type plain GuestAccessUnauthorizationResponse
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m GuestAccessUnauthorizationResponse) MarshalJSON() ([]byte, error) {
	type plain GuestAccessUnauthorizationResponse
	if m.Action == "" {
		m.Action = "UNAUTHORIZE_GUEST_ACCESS"
	}
	return core.EncodeObject(plain(m), m.Extra)
}

// GuestAuthorizationDetails is an API object.
type GuestAuthorizationDetails struct {
	AuthorizationMethod  GuestAuthorizationDetailsAuthorizationMethod `json:"authorizationMethod"`
	AuthorizedAt         string                                       `json:"authorizedAt"`
	DataUsageLimitMBytes *int64                                       `json:"dataUsageLimitMBytes,omitzero"`
	ExpiresAt            string                                       `json:"expiresAt"`
	RxRateLimitKbps      *int64                                       `json:"rxRateLimitKbps,omitzero"`
	TxRateLimitKbps      *int64                                       `json:"txRateLimitKbps,omitzero"`
	Usage                *GuestAuthorizationUsageDetails              `json:"usage,omitzero"`
	VoucherID            *string                                      `json:"voucherId,omitzero"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *GuestAuthorizationDetails) UnmarshalJSON(data []byte) error {
	type plain GuestAuthorizationDetails
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m GuestAuthorizationDetails) MarshalJSON() ([]byte, error) {
	type plain GuestAuthorizationDetails
	return core.EncodeObject(plain(m), m.Extra)
}

// GuestAuthorizationDetailsAuthorizationMethod lists the known values. Newer values are kept as they are.
type GuestAuthorizationDetailsAuthorizationMethod string

const (
	GuestAuthorizationDetailsAuthorizationMethodVoucher GuestAuthorizationDetailsAuthorizationMethod = "VOUCHER"
	GuestAuthorizationDetailsAuthorizationMethodAPI     GuestAuthorizationDetailsAuthorizationMethod = "API"
	GuestAuthorizationDetailsAuthorizationMethodOther   GuestAuthorizationDetailsAuthorizationMethod = "OTHER"
)

// GuestAuthorizationUsageDetails is an API object.
type GuestAuthorizationUsageDetails struct {
	Bytes       int64 `json:"bytes"`
	DurationSec int64 `json:"durationSec"`
	RxBytes     int64 `json:"rxBytes"`
	TxBytes     int64 `json:"txBytes"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *GuestAuthorizationUsageDetails) UnmarshalJSON(data []byte) error {
	type plain GuestAuthorizationUsageDetails
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m GuestAuthorizationUsageDetails) MarshalJSON() ([]byte, error) {
	type plain GuestAuthorizationUsageDetails
	return core.EncodeObject(plain(m), m.Extra)
}

// HotspotGuest is an API object.
type HotspotGuest struct {
	Authorization        GuestAuthorizationDetails         `json:"authorization"`
	GuestDetails         *HotspotGuestDetails              `json:"guestDetails,omitzero"`
	ID                   string                            `json:"id"`
	MacAddress           string                            `json:"macAddress"`
	PersonalWifiPassword *HotspotGuestPersonalWifiPassword `json:"personalWifiPassword,omitzero"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *HotspotGuest) UnmarshalJSON(data []byte) error {
	type plain HotspotGuest
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m HotspotGuest) MarshalJSON() ([]byte, error) {
	type plain HotspotGuest
	return core.EncodeObject(plain(m), m.Extra)
}

// HotspotGuestDetails is an API object.
type HotspotGuestDetails struct {
	Email      *string `json:"email,omitzero"`
	FirstName  *string `json:"firstName,omitzero"`
	LastName   *string `json:"lastName,omitzero"`
	RoomNumber *string `json:"roomNumber,omitzero"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *HotspotGuestDetails) UnmarshalJSON(data []byte) error {
	type plain HotspotGuestDetails
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m HotspotGuestDetails) MarshalJSON() ([]byte, error) {
	type plain HotspotGuestDetails
	return core.EncodeObject(plain(m), m.Extra)
}

// HotspotGuestPage is an API object.
type HotspotGuestPage struct {
	Count      int64          `json:"count"`
	Data       []HotspotGuest `json:"data"`
	Limit      int64          `json:"limit"`
	Offset     int64          `json:"offset"`
	TotalCount int64          `json:"totalCount"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *HotspotGuestPage) UnmarshalJSON(data []byte) error {
	type plain HotspotGuestPage
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m HotspotGuestPage) MarshalJSON() ([]byte, error) {
	type plain HotspotGuestPage
	return core.EncodeObject(plain(m), m.Extra)
}

// HotspotGuestPersonalWifiPassword is an API object.
type HotspotGuestPersonalWifiPassword struct {
	ChosenByGuest bool    `json:"chosenByGuest"`
	Password      *string `json:"password,omitzero"`
	Ssid          string  `json:"ssid"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *HotspotGuestPersonalWifiPassword) UnmarshalJSON(data []byte) error {
	type plain HotspotGuestPersonalWifiPassword
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m HotspotGuestPersonalWifiPassword) MarshalJSON() ([]byte, error) {
	type plain HotspotGuestPersonalWifiPassword
	return core.EncodeObject(plain(m), m.Extra)
}

// HotspotGuestUnauthorizationResult is an API object.
type HotspotGuestUnauthorizationResult struct {
	UnauthorizedGuestDeviceCount int64 `json:"unauthorizedGuestDeviceCount"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *HotspotGuestUnauthorizationResult) UnmarshalJSON(data []byte) error {
	type plain HotspotGuestUnauthorizationResult
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m HotspotGuestUnauthorizationResult) MarshalJSON() ([]byte, error) {
	type plain HotspotGuestUnauthorizationResult
	return core.EncodeObject(plain(m), m.Extra)
}

// HotspotVoucherCreationRequest is an API object.
type HotspotVoucherCreationRequest struct {
	AuthorizedGuestLimit *int64 `json:"authorizedGuestLimit,omitzero"`
	Count                *int64 `json:"count,omitzero"`
	DataUsageLimitMBytes *int64 `json:"dataUsageLimitMBytes,omitzero"`
	Name                 string `json:"name"`
	RxRateLimitKbps      *int64 `json:"rxRateLimitKbps,omitzero"`
	TimeLimitMinutes     int64  `json:"timeLimitMinutes"`
	TxRateLimitKbps      *int64 `json:"txRateLimitKbps,omitzero"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *HotspotVoucherCreationRequest) UnmarshalJSON(data []byte) error {
	type plain HotspotVoucherCreationRequest
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m HotspotVoucherCreationRequest) MarshalJSON() ([]byte, error) {
	type plain HotspotVoucherCreationRequest
	return core.EncodeObject(plain(m), m.Extra)
}

// HotspotVoucherDetailPage is an API object.
type HotspotVoucherDetailPage struct {
	Count      int64                   `json:"count"`
	Data       []HotspotVoucherDetails `json:"data"`
	Limit      int64                   `json:"limit"`
	Offset     int64                   `json:"offset"`
	TotalCount int64                   `json:"totalCount"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *HotspotVoucherDetailPage) UnmarshalJSON(data []byte) error {
	type plain HotspotVoucherDetailPage
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m HotspotVoucherDetailPage) MarshalJSON() ([]byte, error) {
	type plain HotspotVoucherDetailPage
	return core.EncodeObject(plain(m), m.Extra)
}

// HotspotVoucherDetails is an API object.
type HotspotVoucherDetails struct {
	ActivatedAt          *string `json:"activatedAt,omitzero"`
	AuthorizedGuestCount int64   `json:"authorizedGuestCount"`
	AuthorizedGuestLimit *int64  `json:"authorizedGuestLimit,omitzero"`
	Code                 string  `json:"code"`
	CreatedAt            string  `json:"createdAt"`
	DataUsageLimitMBytes *int64  `json:"dataUsageLimitMBytes,omitzero"`
	Expired              bool    `json:"expired"`
	ExpiresAt            *string `json:"expiresAt,omitzero"`
	ID                   string  `json:"id"`
	Name                 string  `json:"name"`
	RxRateLimitKbps      *int64  `json:"rxRateLimitKbps,omitzero"`
	TimeLimitMinutes     int64   `json:"timeLimitMinutes"`
	TxRateLimitKbps      *int64  `json:"txRateLimitKbps,omitzero"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *HotspotVoucherDetails) UnmarshalJSON(data []byte) error {
	type plain HotspotVoucherDetails
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m HotspotVoucherDetails) MarshalJSON() ([]byte, error) {
	type plain HotspotVoucherDetails
	return core.EncodeObject(plain(m), m.Extra)
}

// IntegrationBlackoutScheduleConfiguration is an API object.
type IntegrationBlackoutScheduleConfiguration struct {
	Days []BlackoutScheduleConfigurationPerDay `json:"days"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *IntegrationBlackoutScheduleConfiguration) UnmarshalJSON(data []byte) error {
	type plain IntegrationBlackoutScheduleConfiguration
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m IntegrationBlackoutScheduleConfiguration) MarshalJSON() ([]byte, error) {
	type plain IntegrationBlackoutScheduleConfiguration
	return core.EncodeObject(plain(m), m.Extra)
}

// IntegrationDerivedSiteToSiteTunnelMetadata is an API object.
type IntegrationDerivedSiteToSiteTunnelMetadata struct {
	Origin string                                           `json:"origin"`
	Source IntegrationDerivedSiteToSiteTunnelMetadataSource `json:"source"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *IntegrationDerivedSiteToSiteTunnelMetadata) UnmarshalJSON(data []byte) error {
	type plain IntegrationDerivedSiteToSiteTunnelMetadata
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m IntegrationDerivedSiteToSiteTunnelMetadata) MarshalJSON() ([]byte, error) {
	type plain IntegrationDerivedSiteToSiteTunnelMetadata
	if m.Origin == "" {
		m.Origin = "DERIVED"
	}
	return core.EncodeObject(plain(m), m.Extra)
}

// IntegrationDerivedSiteToSiteTunnelMetadataSource lists the known values. Newer values are kept as they are.
type IntegrationDerivedSiteToSiteTunnelMetadataSource string

const (
	IntegrationDerivedSiteToSiteTunnelMetadataSourceSdwan IntegrationDerivedSiteToSiteTunnelMetadataSource = "SDWAN"
)

// IotOptimizedWifiBroadcastCreateUpdate is an API object.
type IotOptimizedWifiBroadcastCreateUpdate struct {
	BasicDataRateKbpsByFrequencyGHz     *WifiBasicDataRateConfiguration           `json:"basicDataRateKbpsByFrequencyGHz,omitzero"`
	BlackoutScheduleConfiguration       *IntegrationBlackoutScheduleConfiguration `json:"blackoutScheduleConfiguration,omitzero"`
	BroadcastingDeviceFilter            *BroadcastingDeviceFilter                 `json:"broadcastingDeviceFilter,omitzero"`
	Channel2GLockedTo6                  bool                                      `json:"channel2gLockedTo6"`
	ClientFilteringPolicy               *WifiClientFilteringPolicy                `json:"clientFilteringPolicy,omitzero"`
	ClientIsolationEnabled              bool                                      `json:"clientIsolationEnabled"`
	DtimPeriod2GLockedTo3               bool                                      `json:"dtimPeriod2gLockedTo3"`
	Enabled                             bool                                      `json:"enabled"`
	HideName                            bool                                      `json:"hideName"`
	MdnsProxyConfiguration              *MDnsFilteringConfiguration               `json:"mdnsProxyConfiguration,omitzero"`
	MulticastFilteringPolicy            *MulticastFilteringPolicy                 `json:"multicastFilteringPolicy,omitzero"`
	MulticastToUnicastConversionEnabled bool                                      `json:"multicastToUnicastConversionEnabled"`
	Name                                string                                    `json:"name"`
	Network                             *WifiNetworkReference                     `json:"network,omitzero"`
	SecurityConfiguration               WifiSecurityConfigurationDetailObject     `json:"securityConfiguration"`
	Type                                string                                    `json:"type"`
	UapsdEnabled                        bool                                      `json:"uapsdEnabled"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *IotOptimizedWifiBroadcastCreateUpdate) UnmarshalJSON(data []byte) error {
	type plain IotOptimizedWifiBroadcastCreateUpdate
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m IotOptimizedWifiBroadcastCreateUpdate) MarshalJSON() ([]byte, error) {
	type plain IotOptimizedWifiBroadcastCreateUpdate
	if m.Type == "" {
		m.Type = "IOT_OPTIMIZED"
	}
	return core.EncodeObject(plain(m), m.Extra)
}

// IotOptimizedWifiBroadcastDetail is an API object.
type IotOptimizedWifiBroadcastDetail struct {
	BasicDataRateKbpsByFrequencyGHz     *WifiBasicDataRateConfiguration           `json:"basicDataRateKbpsByFrequencyGHz,omitzero"`
	BlackoutScheduleConfiguration       *IntegrationBlackoutScheduleConfiguration `json:"blackoutScheduleConfiguration,omitzero"`
	BroadcastingDeviceFilter            *BroadcastingDeviceFilter                 `json:"broadcastingDeviceFilter,omitzero"`
	Channel2GLockedTo6                  bool                                      `json:"channel2gLockedTo6"`
	ClientFilteringPolicy               *WifiClientFilteringPolicy                `json:"clientFilteringPolicy,omitzero"`
	ClientIsolationEnabled              bool                                      `json:"clientIsolationEnabled"`
	DtimPeriod2GLockedTo3               bool                                      `json:"dtimPeriod2gLockedTo3"`
	Enabled                             bool                                      `json:"enabled"`
	HideName                            bool                                      `json:"hideName"`
	ID                                  string                                    `json:"id"`
	MdnsProxyConfiguration              *MDnsFilteringConfiguration               `json:"mdnsProxyConfiguration,omitzero"`
	Metadata                            UserOrDerivedOrOrchestratedEntityMetadata `json:"metadata"`
	MulticastFilteringPolicy            *MulticastFilteringPolicy                 `json:"multicastFilteringPolicy,omitzero"`
	MulticastToUnicastConversionEnabled bool                                      `json:"multicastToUnicastConversionEnabled"`
	Name                                string                                    `json:"name"`
	Network                             *WifiNetworkReference                     `json:"network,omitzero"`
	SecurityConfiguration               WifiSecurityConfigurationDetailObject     `json:"securityConfiguration"`
	Type                                string                                    `json:"type"`
	UapsdEnabled                        bool                                      `json:"uapsdEnabled"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *IotOptimizedWifiBroadcastDetail) UnmarshalJSON(data []byte) error {
	type plain IotOptimizedWifiBroadcastDetail
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m IotOptimizedWifiBroadcastDetail) MarshalJSON() ([]byte, error) {
	type plain IotOptimizedWifiBroadcastDetail
	if m.Type == "" {
		m.Type = "IOT_OPTIMIZED"
	}
	return core.EncodeObject(plain(m), m.Extra)
}

// IotOptimizedWifiBroadcastOverview is an API object.
type IotOptimizedWifiBroadcastOverview struct {
	BroadcastingDeviceFilter *BroadcastingDeviceFilter                 `json:"broadcastingDeviceFilter,omitzero"`
	Enabled                  bool                                      `json:"enabled"`
	ID                       string                                    `json:"id"`
	Metadata                 UserOrDerivedOrOrchestratedEntityMetadata `json:"metadata"`
	Name                     string                                    `json:"name"`
	Network                  *WifiNetworkReference                     `json:"network,omitzero"`
	SecurityConfiguration    WifiSecurityConfigurationOverview         `json:"securityConfiguration"`
	Type                     string                                    `json:"type"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *IotOptimizedWifiBroadcastOverview) UnmarshalJSON(data []byte) error {
	type plain IotOptimizedWifiBroadcastOverview
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m IotOptimizedWifiBroadcastOverview) MarshalJSON() ([]byte, error) {
	type plain IotOptimizedWifiBroadcastOverview
	if m.Type == "" {
		m.Type = "IOT_OPTIMIZED"
	}
	return core.EncodeObject(plain(m), m.Extra)
}

// IPAclRule is an API object.
type IPAclRule struct {
	Action                AclRuleObjectAction                `json:"action"`
	Description           *string                            `json:"description,omitzero"`
	DestinationFilter     json.RawMessage                    `json:"destinationFilter,omitzero"`
	Enabled               bool                               `json:"enabled"`
	EnforcingDeviceFilter *AclRuleDeviceFilter               `json:"enforcingDeviceFilter,omitzero"`
	ID                    string                             `json:"id"`
	Index                 int64                              `json:"index"`
	Metadata              UserDefinedOrDerivedEntityMetadata `json:"metadata"`
	Name                  string                             `json:"name"`
	ProtocolFilter        []IPAclRuleProtocolFilter          `json:"protocolFilter,omitzero"`
	SourceFilter          json.RawMessage                    `json:"sourceFilter,omitzero"`
	Type                  string                             `json:"type"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *IPAclRule) UnmarshalJSON(data []byte) error {
	type plain IPAclRule
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m IPAclRule) MarshalJSON() ([]byte, error) {
	type plain IPAclRule
	if m.Type == "" {
		m.Type = "IPV4"
	}
	return core.EncodeObject(plain(m), m.Extra)
}

// IPAclRuleCreateUpdate is an API object.
type IPAclRuleCreateUpdate struct {
	Action                AclRuleUpdateAction                   `json:"action"`
	Description           *string                               `json:"description,omitzero"`
	DestinationFilter     *IPAclRuleEndpoint                    `json:"destinationFilter,omitzero"`
	Enabled               bool                                  `json:"enabled"`
	EnforcingDeviceFilter *AclRuleDeviceFilter                  `json:"enforcingDeviceFilter,omitzero"`
	Index                 *int64                                `json:"index,omitzero"`
	Name                  string                                `json:"name"`
	ProtocolFilter        []IPAclRuleCreateUpdateProtocolFilter `json:"protocolFilter,omitzero"`
	SourceFilter          *IPAclRuleEndpoint                    `json:"sourceFilter,omitzero"`
	Type                  string                                `json:"type"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *IPAclRuleCreateUpdate) UnmarshalJSON(data []byte) error {
	type plain IPAclRuleCreateUpdate
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m IPAclRuleCreateUpdate) MarshalJSON() ([]byte, error) {
	type plain IPAclRuleCreateUpdate
	if m.Type == "" {
		m.Type = "IPV4"
	}
	return core.EncodeObject(plain(m), m.Extra)
}

// IPAclRuleCreateUpdateProtocolFilter lists the known values. Newer values are kept as they are.
type IPAclRuleCreateUpdateProtocolFilter string

const (
	IPAclRuleCreateUpdateProtocolFilterTcp IPAclRuleCreateUpdateProtocolFilter = "TCP"
	IPAclRuleCreateUpdateProtocolFilterUdp IPAclRuleCreateUpdateProtocolFilter = "UDP"
)

// IPAclRuleEndpoint holds one of its variants. Only Raw is set when the type is newer than this SDK.
type IPAclRuleEndpoint struct {
	IPAclRuleNetworkEndpointFilter *IPAclRuleNetworkEndpointFilter
	IPAclRulePortEndpointFilter    *IPAclRulePortEndpointFilter
	IPAclRuleSubnetEndpointFilter  *IPAclRuleSubnetEndpointFilter
	Raw                            json.RawMessage
}

func (m *IPAclRuleEndpoint) UnmarshalJSON(data []byte) error {
	*m = IPAclRuleEndpoint{Raw: append(json.RawMessage(nil), data...)}
	switch core.Tag(data, "type") {
	case "NETWORKS":
		return json.Unmarshal(data, &m.IPAclRuleNetworkEndpointFilter)
	case "PORTS":
		return json.Unmarshal(data, &m.IPAclRulePortEndpointFilter)
	case "IP_ADDRESSES_OR_SUBNETS":
		return json.Unmarshal(data, &m.IPAclRuleSubnetEndpointFilter)
	}
	return nil
}

func (m IPAclRuleEndpoint) MarshalJSON() ([]byte, error) {
	switch {
	case m.IPAclRuleNetworkEndpointFilter != nil:
		return json.Marshal(m.IPAclRuleNetworkEndpointFilter)
	case m.IPAclRulePortEndpointFilter != nil:
		return json.Marshal(m.IPAclRulePortEndpointFilter)
	case m.IPAclRuleSubnetEndpointFilter != nil:
		return json.Marshal(m.IPAclRuleSubnetEndpointFilter)
	case m.Raw != nil:
		return m.Raw, nil
	}
	return []byte("null"), nil
}

// IPAclRuleNetworkEndpointFilter is an API object.
type IPAclRuleNetworkEndpointFilter struct {
	NetworkIDs []string `json:"networkIds"`
	PortFilter []int64  `json:"portFilter,omitzero"`
	Type       string   `json:"type"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *IPAclRuleNetworkEndpointFilter) UnmarshalJSON(data []byte) error {
	type plain IPAclRuleNetworkEndpointFilter
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m IPAclRuleNetworkEndpointFilter) MarshalJSON() ([]byte, error) {
	type plain IPAclRuleNetworkEndpointFilter
	if m.Type == "" {
		m.Type = "NETWORKS"
	}
	return core.EncodeObject(plain(m), m.Extra)
}

// IPAclRulePortEndpointFilter is an API object.
type IPAclRulePortEndpointFilter struct {
	PortFilter []int64 `json:"portFilter"`
	Type       string  `json:"type"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *IPAclRulePortEndpointFilter) UnmarshalJSON(data []byte) error {
	type plain IPAclRulePortEndpointFilter
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m IPAclRulePortEndpointFilter) MarshalJSON() ([]byte, error) {
	type plain IPAclRulePortEndpointFilter
	if m.Type == "" {
		m.Type = "PORTS"
	}
	return core.EncodeObject(plain(m), m.Extra)
}

// IPAclRuleProtocolFilter lists the known values. Newer values are kept as they are.
type IPAclRuleProtocolFilter string

const (
	IPAclRuleProtocolFilterTcp IPAclRuleProtocolFilter = "TCP"
	IPAclRuleProtocolFilterUdp IPAclRuleProtocolFilter = "UDP"
)

// IPAclRuleSubnetEndpointFilter is an API object.
type IPAclRuleSubnetEndpointFilter struct {
	IPAddressesOrSubnets []string `json:"ipAddressesOrSubnets"`
	PortFilter           []int64  `json:"portFilter,omitzero"`
	Type                 string   `json:"type"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *IPAclRuleSubnetEndpointFilter) UnmarshalJSON(data []byte) error {
	type plain IPAclRuleSubnetEndpointFilter
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m IPAclRuleSubnetEndpointFilter) MarshalJSON() ([]byte, error) {
	type plain IPAclRuleSubnetEndpointFilter
	if m.Type == "" {
		m.Type = "IP_ADDRESSES_OR_SUBNETS"
	}
	return core.EncodeObject(plain(m), m.Extra)
}

// IPAddressRange is an API object.
type IPAddressRange struct {
	Start string `json:"start"`
	Stop  string `json:"stop"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *IPAddressRange) UnmarshalJSON(data []byte) error {
	type plain IPAddressRange
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m IPAddressRange) MarshalJSON() ([]byte, error) {
	type plain IPAddressRange
	return core.EncodeObject(plain(m), m.Extra)
}

// IPAddressRangeSelector is an API object.
type IPAddressRangeSelector struct {
	Start string `json:"start"`
	Stop  string `json:"stop"`
	Type  string `json:"type"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *IPAddressRangeSelector) UnmarshalJSON(data []byte) error {
	type plain IPAddressRangeSelector
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m IPAddressRangeSelector) MarshalJSON() ([]byte, error) {
	type plain IPAddressRangeSelector
	if m.Type == "" {
		m.Type = "IP_ADDRESS_RANGE"
	}
	return core.EncodeObject(plain(m), m.Extra)
}

// IPAddressSelector holds one of its variants. Only Raw is set when the type is newer than this SDK.
type IPAddressSelector struct {
	IPAddressRangeSelector  *IPAddressRangeSelector
	SingleIPAddressSelector *SingleIPAddressSelector
	Raw                     json.RawMessage
}

func (m *IPAddressSelector) UnmarshalJSON(data []byte) error {
	*m = IPAddressSelector{Raw: append(json.RawMessage(nil), data...)}
	switch core.Tag(data, "type") {
	case "IP_ADDRESS_RANGE":
		return json.Unmarshal(data, &m.IPAddressRangeSelector)
	case "IP_ADDRESS":
		return json.Unmarshal(data, &m.SingleIPAddressSelector)
	}
	return nil
}

func (m IPAddressSelector) MarshalJSON() ([]byte, error) {
	switch {
	case m.IPAddressRangeSelector != nil:
		return json.Marshal(m.IPAddressRangeSelector)
	case m.SingleIPAddressSelector != nil:
		return json.Marshal(m.SingleIPAddressSelector)
	case m.Raw != nil:
		return m.Raw, nil
	}
	return []byte("null"), nil
}

// IPMatching holds one of its variants. Only Raw is set when the type is newer than this SDK.
type IPMatching struct {
	FirewallPolicyIPMatchingIPAddress *FirewallPolicyIPMatchingIPAddress
	FirewallPolicyIPMatchingRange     *FirewallPolicyIPMatchingRange
	FirewallPolicyIPMatchingSubnet    *FirewallPolicyIPMatchingSubnet
	Raw                               json.RawMessage
}

func (m *IPMatching) UnmarshalJSON(data []byte) error {
	*m = IPMatching{Raw: append(json.RawMessage(nil), data...)}
	switch core.Tag(data, "type") {
	case "IP_ADDRESS":
		return json.Unmarshal(data, &m.FirewallPolicyIPMatchingIPAddress)
	case "IP_ADDRESS_RANGE":
		return json.Unmarshal(data, &m.FirewallPolicyIPMatchingRange)
	case "SUBNET":
		return json.Unmarshal(data, &m.FirewallPolicyIPMatchingSubnet)
	}
	return nil
}

func (m IPMatching) MarshalJSON() ([]byte, error) {
	switch {
	case m.FirewallPolicyIPMatchingIPAddress != nil:
		return json.Marshal(m.FirewallPolicyIPMatchingIPAddress)
	case m.FirewallPolicyIPMatchingRange != nil:
		return json.Marshal(m.FirewallPolicyIPMatchingRange)
	case m.FirewallPolicyIPMatchingSubnet != nil:
		return json.Marshal(m.FirewallPolicyIPMatchingSubnet)
	case m.Raw != nil:
		return m.Raw, nil
	}
	return []byte("null"), nil
}

// IPV4TrafficMatchingList is an API object.
type IPV4TrafficMatchingList struct {
	ID    string         `json:"id"`
	Items []Ipv4Matching `json:"items"`
	Name  string         `json:"name"`
	Type  string         `json:"type"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *IPV4TrafficMatchingList) UnmarshalJSON(data []byte) error {
	type plain IPV4TrafficMatchingList
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m IPV4TrafficMatchingList) MarshalJSON() ([]byte, error) {
	type plain IPV4TrafficMatchingList
	if m.Type == "" {
		m.Type = "IPV4_ADDRESSES"
	}
	return core.EncodeObject(plain(m), m.Extra)
}

// IPV4TrafficMatchingListCreateUpdate is an API object.
type IPV4TrafficMatchingListCreateUpdate struct {
	Items []Ipv4Matching `json:"items"`
	Name  string         `json:"name"`
	Type  string         `json:"type"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *IPV4TrafficMatchingListCreateUpdate) UnmarshalJSON(data []byte) error {
	type plain IPV4TrafficMatchingListCreateUpdate
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m IPV4TrafficMatchingListCreateUpdate) MarshalJSON() ([]byte, error) {
	type plain IPV4TrafficMatchingListCreateUpdate
	if m.Type == "" {
		m.Type = "IPV4_ADDRESSES"
	}
	return core.EncodeObject(plain(m), m.Extra)
}

// IPV6TrafficMatchingList is an API object.
type IPV6TrafficMatchingList struct {
	ID    string         `json:"id"`
	Items []Ipv6Matching `json:"items"`
	Name  string         `json:"name"`
	Type  string         `json:"type"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *IPV6TrafficMatchingList) UnmarshalJSON(data []byte) error {
	type plain IPV6TrafficMatchingList
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m IPV6TrafficMatchingList) MarshalJSON() ([]byte, error) {
	type plain IPV6TrafficMatchingList
	if m.Type == "" {
		m.Type = "IPV6_ADDRESSES"
	}
	return core.EncodeObject(plain(m), m.Extra)
}

// IPV6TrafficMatchingListCreateUpdate is an API object.
type IPV6TrafficMatchingListCreateUpdate struct {
	Items []Ipv6Matching `json:"items"`
	Name  string         `json:"name"`
	Type  string         `json:"type"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *IPV6TrafficMatchingListCreateUpdate) UnmarshalJSON(data []byte) error {
	type plain IPV6TrafficMatchingListCreateUpdate
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m IPV6TrafficMatchingListCreateUpdate) MarshalJSON() ([]byte, error) {
	type plain IPV6TrafficMatchingListCreateUpdate
	if m.Type == "" {
		m.Type = "IPV6_ADDRESSES"
	}
	return core.EncodeObject(plain(m), m.Extra)
}

// Ipv4DhcpRelayConfiguration is an API object.
type Ipv4DhcpRelayConfiguration struct {
	DhcpServerIPAddresses []string `json:"dhcpServerIpAddresses"`
	Mode                  string   `json:"mode"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *Ipv4DhcpRelayConfiguration) UnmarshalJSON(data []byte) error {
	type plain Ipv4DhcpRelayConfiguration
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m Ipv4DhcpRelayConfiguration) MarshalJSON() ([]byte, error) {
	type plain Ipv4DhcpRelayConfiguration
	if m.Mode == "" {
		m.Mode = "RELAY"
	}
	return core.EncodeObject(plain(m), m.Extra)
}

// Ipv4DhcpServerConfiguration is an API object.
type Ipv4DhcpServerConfiguration struct {
	DnsServerIPAddressesOverride []string       `json:"dnsServerIpAddressesOverride,omitzero"`
	DomainName                   *string        `json:"domainName,omitzero"`
	GatewayIPAddressOverride     *string        `json:"gatewayIpAddressOverride,omitzero"`
	IPAddressRange               IPAddressRange `json:"ipAddressRange"`
	LeaseTimeSeconds             int64          `json:"leaseTimeSeconds"`
	Mode                         string         `json:"mode"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *Ipv4DhcpServerConfiguration) UnmarshalJSON(data []byte) error {
	type plain Ipv4DhcpServerConfiguration
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m Ipv4DhcpServerConfiguration) MarshalJSON() ([]byte, error) {
	type plain Ipv4DhcpServerConfiguration
	if m.Mode == "" {
		m.Mode = "SERVER"
	}
	return core.EncodeObject(plain(m), m.Extra)
}

// Ipv4Matching holds one of its variants. Only Raw is set when the type is newer than this SDK.
type Ipv4Matching struct {
	AddressIpv4Matching      *AddressIpv4Matching
	AddressRangeIpv4Matching *AddressRangeIpv4Matching
	SubnetIpv4Matching       *SubnetIpv4Matching
	Raw                      json.RawMessage
}

func (m *Ipv4Matching) UnmarshalJSON(data []byte) error {
	*m = Ipv4Matching{Raw: append(json.RawMessage(nil), data...)}
	switch core.Tag(data, "type") {
	case "IP_ADDRESS":
		return json.Unmarshal(data, &m.AddressIpv4Matching)
	case "IP_ADDRESS_RANGE":
		return json.Unmarshal(data, &m.AddressRangeIpv4Matching)
	case "SUBNET":
		return json.Unmarshal(data, &m.SubnetIpv4Matching)
	}
	return nil
}

func (m Ipv4Matching) MarshalJSON() ([]byte, error) {
	switch {
	case m.AddressIpv4Matching != nil:
		return json.Marshal(m.AddressIpv4Matching)
	case m.AddressRangeIpv4Matching != nil:
		return json.Marshal(m.AddressRangeIpv4Matching)
	case m.SubnetIpv4Matching != nil:
		return json.Marshal(m.SubnetIpv4Matching)
	case m.Raw != nil:
		return m.Raw, nil
	}
	return []byte("null"), nil
}

// Ipv6AddressSuffixRangeSelector is an API object.
type Ipv6AddressSuffixRangeSelector struct {
	Start string `json:"start"`
	Stop  string `json:"stop"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *Ipv6AddressSuffixRangeSelector) UnmarshalJSON(data []byte) error {
	type plain Ipv6AddressSuffixRangeSelector
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m Ipv6AddressSuffixRangeSelector) MarshalJSON() ([]byte, error) {
	type plain Ipv6AddressSuffixRangeSelector
	return core.EncodeObject(plain(m), m.Extra)
}

// Ipv6ClientAddressAssignment is an API object.
type Ipv6ClientAddressAssignment struct {
	DhcpConfiguration *DhcpConfigurationForIpv6Network `json:"dhcpConfiguration,omitzero"`
	SlaacEnabled      bool                             `json:"slaacEnabled"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *Ipv6ClientAddressAssignment) UnmarshalJSON(data []byte) error {
	type plain Ipv6ClientAddressAssignment
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m Ipv6ClientAddressAssignment) MarshalJSON() ([]byte, error) {
	type plain Ipv6ClientAddressAssignment
	return core.EncodeObject(plain(m), m.Extra)
}

// Ipv6Matching holds one of its variants. Only Raw is set when the type is newer than this SDK.
type Ipv6Matching struct {
	AddressIpv6Matching *AddressIpv6Matching
	SubnetIpv6Matching  *SubnetIpv6Matching
	Raw                 json.RawMessage
}

func (m *Ipv6Matching) UnmarshalJSON(data []byte) error {
	*m = Ipv6Matching{Raw: append(json.RawMessage(nil), data...)}
	switch core.Tag(data, "type") {
	case "IP_ADDRESS":
		return json.Unmarshal(data, &m.AddressIpv6Matching)
	case "SUBNET":
		return json.Unmarshal(data, &m.SubnetIpv6Matching)
	}
	return nil
}

func (m Ipv6Matching) MarshalJSON() ([]byte, error) {
	switch {
	case m.AddressIpv6Matching != nil:
		return json.Marshal(m.AddressIpv6Matching)
	case m.SubnetIpv6Matching != nil:
		return json.Marshal(m.SubnetIpv6Matching)
	case m.Raw != nil:
		return m.Raw, nil
	}
	return []byte("null"), nil
}

// Ipv6StaticConfiguration is an API object.
type Ipv6StaticConfiguration struct {
	AdditionalHostIPSubnets      []string                          `json:"additionalHostIpSubnets,omitzero"`
	ClientAddressAssignment      Ipv6ClientAddressAssignment       `json:"clientAddressAssignment"`
	DnsServerIPAddressesOverride []string                          `json:"dnsServerIpAddressesOverride,omitzero"`
	HostIPAddress                string                            `json:"hostIpAddress"`
	InterfaceType                string                            `json:"interfaceType"`
	PrefixLength                 int64                             `json:"prefixLength"`
	RouterAdvertisement          *RouterAdvertisementConfiguration `json:"routerAdvertisement,omitzero"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *Ipv6StaticConfiguration) UnmarshalJSON(data []byte) error {
	type plain Ipv6StaticConfiguration
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m Ipv6StaticConfiguration) MarshalJSON() ([]byte, error) {
	type plain Ipv6StaticConfiguration
	if m.InterfaceType == "" {
		m.InterfaceType = "STATIC"
	}
	return core.EncodeObject(plain(m), m.Extra)
}

// L2TpServerOverview is an API object.
type L2TpServerOverview struct {
	Enabled  bool                               `json:"enabled"`
	ID       string                             `json:"id"`
	Metadata UserDefinedOrDerivedEntityMetadata `json:"metadata"`
	Name     string                             `json:"name"`
	Type     string                             `json:"type"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *L2TpServerOverview) UnmarshalJSON(data []byte) error {
	type plain L2TpServerOverview
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m L2TpServerOverview) MarshalJSON() ([]byte, error) {
	type plain L2TpServerOverview
	if m.Type == "" {
		m.Type = "L2TP"
	}
	return core.EncodeObject(plain(m), m.Extra)
}

// LagDetails holds one of its variants. Only Raw is set when the type is newer than this SDK.
type LagDetails struct {
	LocalLagGlobal       *LocalLagGlobal
	McLagGlobal          *McLagGlobal
	SwitchStackLagGlobal *SwitchStackLagGlobal
	Raw                  json.RawMessage
}

func (m *LagDetails) UnmarshalJSON(data []byte) error {
	*m = LagDetails{Raw: append(json.RawMessage(nil), data...)}
	switch core.Tag(data, "type") {
	case "LOCAL":
		return json.Unmarshal(data, &m.LocalLagGlobal)
	case "MULTI_CHASSIS":
		return json.Unmarshal(data, &m.McLagGlobal)
	case "SWITCH_STACK":
		return json.Unmarshal(data, &m.SwitchStackLagGlobal)
	}
	return nil
}

func (m LagDetails) MarshalJSON() ([]byte, error) {
	switch {
	case m.LocalLagGlobal != nil:
		return json.Marshal(m.LocalLagGlobal)
	case m.McLagGlobal != nil:
		return json.Marshal(m.McLagGlobal)
	case m.SwitchStackLagGlobal != nil:
		return json.Marshal(m.SwitchStackLagGlobal)
	case m.Raw != nil:
		return m.Raw, nil
	}
	return []byte("null"), nil
}

// LagMember is an API object.
type LagMember struct {
	DeviceID string  `json:"deviceId"`
	PortIdxs []int64 `json:"portIdxs"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *LagMember) UnmarshalJSON(data []byte) error {
	type plain LagMember
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m LagMember) MarshalJSON() ([]byte, error) {
	type plain LagMember
	return core.EncodeObject(plain(m), m.Extra)
}

// LagPage is an API object.
type LagPage struct {
	Count      int64        `json:"count"`
	Data       []LagDetails `json:"data"`
	Limit      int64        `json:"limit"`
	Offset     int64        `json:"offset"`
	TotalCount int64        `json:"totalCount"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *LagPage) UnmarshalJSON(data []byte) error {
	type plain LagPage
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m LagPage) MarshalJSON() ([]byte, error) {
	type plain LagPage
	return core.EncodeObject(plain(m), m.Extra)
}

// LatestStatisticsForADevice is an API object.
type LatestStatisticsForADevice struct {
	CpuUtilizationPct    *float64                                   `json:"cpuUtilizationPct,omitzero"`
	Interfaces           LatestStatisticsForDeviceInterfaces        `json:"interfaces"`
	LastHeartbeatAt      *string                                    `json:"lastHeartbeatAt,omitzero"`
	LoadAverage15Min     *float64                                   `json:"loadAverage15Min,omitzero"`
	LoadAverage1Min      *float64                                   `json:"loadAverage1Min,omitzero"`
	LoadAverage5Min      *float64                                   `json:"loadAverage5Min,omitzero"`
	MemoryUtilizationPct *float64                                   `json:"memoryUtilizationPct,omitzero"`
	NextHeartbeatAt      *string                                    `json:"nextHeartbeatAt,omitzero"`
	Uplink               *LatestStatisticsForADeviceUplinkInterface `json:"uplink,omitzero"`
	UptimeSec            *int64                                     `json:"uptimeSec,omitzero"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *LatestStatisticsForADevice) UnmarshalJSON(data []byte) error {
	type plain LatestStatisticsForADevice
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m LatestStatisticsForADevice) MarshalJSON() ([]byte, error) {
	type plain LatestStatisticsForADevice
	return core.EncodeObject(plain(m), m.Extra)
}

// LatestStatisticsForADeviceUplinkInterface is an API object.
type LatestStatisticsForADeviceUplinkInterface struct {
	RxRateBps *int64 `json:"rxRateBps,omitzero"`
	TxRateBps *int64 `json:"txRateBps,omitzero"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *LatestStatisticsForADeviceUplinkInterface) UnmarshalJSON(data []byte) error {
	type plain LatestStatisticsForADeviceUplinkInterface
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m LatestStatisticsForADeviceUplinkInterface) MarshalJSON() ([]byte, error) {
	type plain LatestStatisticsForADeviceUplinkInterface
	return core.EncodeObject(plain(m), m.Extra)
}

// LatestStatisticsForDeviceInterfaces is an API object.
type LatestStatisticsForDeviceInterfaces struct {
	Radios []LatestStatisticsForWirelessRadio `json:"radios,omitzero"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *LatestStatisticsForDeviceInterfaces) UnmarshalJSON(data []byte) error {
	type plain LatestStatisticsForDeviceInterfaces
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m LatestStatisticsForDeviceInterfaces) MarshalJSON() ([]byte, error) {
	type plain LatestStatisticsForDeviceInterfaces
	return core.EncodeObject(plain(m), m.Extra)
}

// LatestStatisticsForWirelessRadio is an API object.
type LatestStatisticsForWirelessRadio struct {
	FrequencyGHz float64  `json:"frequencyGHz"`
	TxRetriesPct *float64 `json:"txRetriesPct,omitzero"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *LatestStatisticsForWirelessRadio) UnmarshalJSON(data []byte) error {
	type plain LatestStatisticsForWirelessRadio
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m LatestStatisticsForWirelessRadio) MarshalJSON() ([]byte, error) {
	type plain LatestStatisticsForWirelessRadio
	return core.EncodeObject(plain(m), m.Extra)
}

// LocalClientAccessDetails holds one of its variants. Only Raw is set when the type is newer than this SDK.
type LocalClientAccessDetails struct {
	DefaultClientAccessDetails *DefaultClientAccessDetails
	GuestAccessDetails         *GuestAccessDetails
	Raw                        json.RawMessage
}

func (m *LocalClientAccessDetails) UnmarshalJSON(data []byte) error {
	*m = LocalClientAccessDetails{Raw: append(json.RawMessage(nil), data...)}
	switch core.Tag(data, "type") {
	case "DEFAULT":
		return json.Unmarshal(data, &m.DefaultClientAccessDetails)
	case "GUEST":
		return json.Unmarshal(data, &m.GuestAccessDetails)
	}
	return nil
}

func (m LocalClientAccessDetails) MarshalJSON() ([]byte, error) {
	switch {
	case m.DefaultClientAccessDetails != nil:
		return json.Marshal(m.DefaultClientAccessDetails)
	case m.GuestAccessDetails != nil:
		return json.Marshal(m.GuestAccessDetails)
	case m.Raw != nil:
		return m.Raw, nil
	}
	return []byte("null"), nil
}

// LocalClientAccessOverview holds one of its variants. Only Raw is set when the type is newer than this SDK.
type LocalClientAccessOverview struct {
	DefaultClientAccessOverview *DefaultClientAccessOverview
	GuestAccessOverview         *GuestAccessOverview
	Raw                         json.RawMessage
}

func (m *LocalClientAccessOverview) UnmarshalJSON(data []byte) error {
	*m = LocalClientAccessOverview{Raw: append(json.RawMessage(nil), data...)}
	switch core.Tag(data, "type") {
	case "DEFAULT":
		return json.Unmarshal(data, &m.DefaultClientAccessOverview)
	case "GUEST":
		return json.Unmarshal(data, &m.GuestAccessOverview)
	}
	return nil
}

func (m LocalClientAccessOverview) MarshalJSON() ([]byte, error) {
	switch {
	case m.DefaultClientAccessOverview != nil:
		return json.Marshal(m.DefaultClientAccessOverview)
	case m.GuestAccessOverview != nil:
		return json.Marshal(m.GuestAccessOverview)
	case m.Raw != nil:
		return m.Raw, nil
	}
	return []byte("null"), nil
}

// LocalLagGlobal is an API object.
type LocalLagGlobal struct {
	ID       string                    `json:"id"`
	Members  []LagMember               `json:"members"`
	Metadata UserDefinedEntityMetadata `json:"metadata"`
	Type     string                    `json:"type"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *LocalLagGlobal) UnmarshalJSON(data []byte) error {
	type plain LocalLagGlobal
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m LocalLagGlobal) MarshalJSON() ([]byte, error) {
	type plain LocalLagGlobal
	if m.Type == "" {
		m.Type = "LOCAL"
	}
	return core.EncodeObject(plain(m), m.Extra)
}

// LocalLagLocal is an API object.
type LocalLagLocal struct {
	ID       string                    `json:"id"`
	Metadata UserDefinedEntityMetadata `json:"metadata"`
	PortIdxs []int64                   `json:"portIdxs"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *LocalLagLocal) UnmarshalJSON(data []byte) error {
	type plain LocalLagLocal
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m LocalLagLocal) MarshalJSON() ([]byte, error) {
	type plain LocalLagLocal
	return core.EncodeObject(plain(m), m.Extra)
}

// MDnsFilteringConfiguration holds one of its variants. Only Raw is set when the type is newer than this SDK.
type MDnsFilteringConfiguration struct {
	WifiMdnsProxyAutoConfiguration   *WifiMdnsProxyAutoConfiguration
	WifiMdnsProxyCustomConfiguration *WifiMdnsProxyCustomConfiguration
	Raw                              json.RawMessage
}

func (m *MDnsFilteringConfiguration) UnmarshalJSON(data []byte) error {
	*m = MDnsFilteringConfiguration{Raw: append(json.RawMessage(nil), data...)}
	switch core.Tag(data, "mode") {
	case "AUTO":
		return json.Unmarshal(data, &m.WifiMdnsProxyAutoConfiguration)
	case "CUSTOM":
		return json.Unmarshal(data, &m.WifiMdnsProxyCustomConfiguration)
	}
	return nil
}

func (m MDnsFilteringConfiguration) MarshalJSON() ([]byte, error) {
	switch {
	case m.WifiMdnsProxyAutoConfiguration != nil:
		return json.Marshal(m.WifiMdnsProxyAutoConfiguration)
	case m.WifiMdnsProxyCustomConfiguration != nil:
		return json.Marshal(m.WifiMdnsProxyCustomConfiguration)
	case m.Raw != nil:
		return m.Raw, nil
	}
	return []byte("null"), nil
}

// MDnsProxyPolicy holds one of its variants. Only Raw is set when the type is newer than this SDK.
type MDnsProxyPolicy struct {
	WifiMdnsProxyAllowPolicy *WifiMdnsProxyAllowPolicy
	WifiMdnsProxyBlockPolicy *WifiMdnsProxyBlockPolicy
	Raw                      json.RawMessage
}

func (m *MDnsProxyPolicy) UnmarshalJSON(data []byte) error {
	*m = MDnsProxyPolicy{Raw: append(json.RawMessage(nil), data...)}
	switch core.Tag(data, "action") {
	case "ALLOW":
		return json.Unmarshal(data, &m.WifiMdnsProxyAllowPolicy)
	case "BLOCK":
		return json.Unmarshal(data, &m.WifiMdnsProxyBlockPolicy)
	}
	return nil
}

func (m MDnsProxyPolicy) MarshalJSON() ([]byte, error) {
	switch {
	case m.WifiMdnsProxyAllowPolicy != nil:
		return json.Marshal(m.WifiMdnsProxyAllowPolicy)
	case m.WifiMdnsProxyBlockPolicy != nil:
		return json.Marshal(m.WifiMdnsProxyBlockPolicy)
	case m.Raw != nil:
		return m.Raw, nil
	}
	return []byte("null"), nil
}

// MDnsService holds one of its variants. Only Raw is set when the type is newer than this SDK.
type MDnsService struct {
	WifiMdnsProxyCustomService     *WifiMdnsProxyCustomService
	WifiMdnsProxyPredefinedService *WifiMdnsProxyPredefinedService
	Raw                            json.RawMessage
}

func (m *MDnsService) UnmarshalJSON(data []byte) error {
	*m = MDnsService{Raw: append(json.RawMessage(nil), data...)}
	switch core.Tag(data, "type") {
	case "CUSTOM":
		return json.Unmarshal(data, &m.WifiMdnsProxyCustomService)
	case "PREDEFINED":
		return json.Unmarshal(data, &m.WifiMdnsProxyPredefinedService)
	}
	return nil
}

func (m MDnsService) MarshalJSON() ([]byte, error) {
	switch {
	case m.WifiMdnsProxyCustomService != nil:
		return json.Marshal(m.WifiMdnsProxyCustomService)
	case m.WifiMdnsProxyPredefinedService != nil:
		return json.Marshal(m.WifiMdnsProxyPredefinedService)
	case m.Raw != nil:
		return m.Raw, nil
	}
	return []byte("null"), nil
}

// MacAclRule is an API object.
type MacAclRule struct {
	Action                AclRuleObjectAction                `json:"action"`
	Description           *string                            `json:"description,omitzero"`
	DestinationFilter     json.RawMessage                    `json:"destinationFilter,omitzero"`
	Enabled               bool                               `json:"enabled"`
	EnforcingDeviceFilter *AclRuleDeviceFilter               `json:"enforcingDeviceFilter,omitzero"`
	ID                    string                             `json:"id"`
	Index                 int64                              `json:"index"`
	Metadata              UserDefinedOrDerivedEntityMetadata `json:"metadata"`
	Name                  string                             `json:"name"`
	NetworkIDFilter       string                             `json:"networkIdFilter"`
	SourceFilter          json.RawMessage                    `json:"sourceFilter,omitzero"`
	Type                  string                             `json:"type"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *MacAclRule) UnmarshalJSON(data []byte) error {
	type plain MacAclRule
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m MacAclRule) MarshalJSON() ([]byte, error) {
	type plain MacAclRule
	if m.Type == "" {
		m.Type = "MAC"
	}
	return core.EncodeObject(plain(m), m.Extra)
}

// MacAclRuleCreateUpdate is an API object.
type MacAclRuleCreateUpdate struct {
	Action                AclRuleUpdateAction  `json:"action"`
	Description           *string              `json:"description,omitzero"`
	DestinationFilter     *MacAclRuleEndpoint  `json:"destinationFilter,omitzero"`
	Enabled               bool                 `json:"enabled"`
	EnforcingDeviceFilter *AclRuleDeviceFilter `json:"enforcingDeviceFilter,omitzero"`
	Index                 *int64               `json:"index,omitzero"`
	Name                  string               `json:"name"`
	NetworkIDFilter       string               `json:"networkIdFilter"`
	SourceFilter          *MacAclRuleEndpoint  `json:"sourceFilter,omitzero"`
	Type                  string               `json:"type"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *MacAclRuleCreateUpdate) UnmarshalJSON(data []byte) error {
	type plain MacAclRuleCreateUpdate
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m MacAclRuleCreateUpdate) MarshalJSON() ([]byte, error) {
	type plain MacAclRuleCreateUpdate
	if m.Type == "" {
		m.Type = "MAC"
	}
	return core.EncodeObject(plain(m), m.Extra)
}

// MacAclRuleEndpoint holds one of its variants. Only Raw is set when the type is newer than this SDK.
type MacAclRuleEndpoint struct {
	MacAclRuleMacAddressEndpointFilter *MacAclRuleMacAddressEndpointFilter
	Raw                                json.RawMessage
}

func (m *MacAclRuleEndpoint) UnmarshalJSON(data []byte) error {
	*m = MacAclRuleEndpoint{Raw: append(json.RawMessage(nil), data...)}
	switch core.Tag(data, "type") {
	case "MAC_ADDRESSES":
		return json.Unmarshal(data, &m.MacAclRuleMacAddressEndpointFilter)
	}
	return nil
}

func (m MacAclRuleEndpoint) MarshalJSON() ([]byte, error) {
	switch {
	case m.MacAclRuleMacAddressEndpointFilter != nil:
		return json.Marshal(m.MacAclRuleMacAddressEndpointFilter)
	case m.Raw != nil:
		return m.Raw, nil
	}
	return []byte("null"), nil
}

// MacAclRuleMacAddressEndpointFilter is an API object.
type MacAclRuleMacAddressEndpointFilter struct {
	MacAddresses []string `json:"macAddresses"`
	PrefixLength *int64   `json:"prefixLength,omitzero"`
	Type         string   `json:"type"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *MacAclRuleMacAddressEndpointFilter) UnmarshalJSON(data []byte) error {
	type plain MacAclRuleMacAddressEndpointFilter
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m MacAclRuleMacAddressEndpointFilter) MarshalJSON() ([]byte, error) {
	type plain MacAclRuleMacAddressEndpointFilter
	if m.Type == "" {
		m.Type = "MAC_ADDRESSES"
	}
	return core.EncodeObject(plain(m), m.Extra)
}

// McLagDomain is an API object.
type McLagDomain struct {
	ID       string                    `json:"id"`
	Lags     []McLagLocal              `json:"lags"`
	Metadata UserDefinedEntityMetadata `json:"metadata"`
	Name     string                    `json:"name"`
	Peers    []McLagPeer               `json:"peers"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *McLagDomain) UnmarshalJSON(data []byte) error {
	type plain McLagDomain
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m McLagDomain) MarshalJSON() ([]byte, error) {
	type plain McLagDomain
	return core.EncodeObject(plain(m), m.Extra)
}

// McLagDomainDtoPage is an API object.
type McLagDomainDtoPage struct {
	Count      int64         `json:"count"`
	Data       []McLagDomain `json:"data"`
	Limit      int64         `json:"limit"`
	Offset     int64         `json:"offset"`
	TotalCount int64         `json:"totalCount"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *McLagDomainDtoPage) UnmarshalJSON(data []byte) error {
	type plain McLagDomainDtoPage
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m McLagDomainDtoPage) MarshalJSON() ([]byte, error) {
	type plain McLagDomainDtoPage
	return core.EncodeObject(plain(m), m.Extra)
}

// McLagGlobal is an API object.
type McLagGlobal struct {
	ID            string                    `json:"id"`
	McLagDomainID string                    `json:"mcLagDomainId"`
	Members       []LagMember               `json:"members"`
	Metadata      UserDefinedEntityMetadata `json:"metadata"`
	Type          string                    `json:"type"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *McLagGlobal) UnmarshalJSON(data []byte) error {
	type plain McLagGlobal
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m McLagGlobal) MarshalJSON() ([]byte, error) {
	type plain McLagGlobal
	if m.Type == "" {
		m.Type = "MULTI_CHASSIS"
	}
	return core.EncodeObject(plain(m), m.Extra)
}

// McLagLocal is an API object.
type McLagLocal struct {
	ID       string                    `json:"id"`
	Members  []LagMember               `json:"members"`
	Metadata UserDefinedEntityMetadata `json:"metadata"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *McLagLocal) UnmarshalJSON(data []byte) error {
	type plain McLagLocal
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m McLagLocal) MarshalJSON() ([]byte, error) {
	type plain McLagLocal
	return core.EncodeObject(plain(m), m.Extra)
}

// McLagPeer is an API object.
type McLagPeer struct {
	DeviceID     string        `json:"deviceId"`
	LinkPortIdxs []int64       `json:"linkPortIdxs"`
	Role         McLagPeerRole `json:"role"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *McLagPeer) UnmarshalJSON(data []byte) error {
	type plain McLagPeer
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m McLagPeer) MarshalJSON() ([]byte, error) {
	type plain McLagPeer
	return core.EncodeObject(plain(m), m.Extra)
}

// McLagPeerRole lists the known values. Newer values are kept as they are.
type McLagPeerRole string

const (
	McLagPeerRoleTop    McLagPeerRole = "TOP"
	McLagPeerRoleBottom McLagPeerRole = "BOTTOM"
)

// MulticastFilteringPolicy holds one of its variants. Only Raw is set when the type is newer than this SDK.
type MulticastFilteringPolicy struct {
	WifiMulticastFilteringAllowPolicy *WifiMulticastFilteringAllowPolicy
	WifiMulticastFilteringBlockPolicy *WifiMulticastFilteringBlockPolicy
	Raw                               json.RawMessage
}

func (m *MulticastFilteringPolicy) UnmarshalJSON(data []byte) error {
	*m = MulticastFilteringPolicy{Raw: append(json.RawMessage(nil), data...)}
	switch core.Tag(data, "action") {
	case "ALLOW":
		return json.Unmarshal(data, &m.WifiMulticastFilteringAllowPolicy)
	case "BLOCK":
		return json.Unmarshal(data, &m.WifiMulticastFilteringBlockPolicy)
	}
	return nil
}

func (m MulticastFilteringPolicy) MarshalJSON() ([]byte, error) {
	switch {
	case m.WifiMulticastFilteringAllowPolicy != nil:
		return json.Marshal(m.WifiMulticastFilteringAllowPolicy)
	case m.WifiMulticastFilteringBlockPolicy != nil:
		return json.Marshal(m.WifiMulticastFilteringBlockPolicy)
	case m.Raw != nil:
		return m.Raw, nil
	}
	return []byte("null"), nil
}

// NatOutboundAutoConfiguration is an API object.
type NatOutboundAutoConfiguration struct {
	IPAddressSelectionMode NatOutboundAutoConfigurationIPAddressSelectionMode `json:"ipAddressSelectionMode"`
	Type                   string                                             `json:"type"`
	WanInterfaceID         string                                             `json:"wanInterfaceId"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *NatOutboundAutoConfiguration) UnmarshalJSON(data []byte) error {
	type plain NatOutboundAutoConfiguration
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m NatOutboundAutoConfiguration) MarshalJSON() ([]byte, error) {
	type plain NatOutboundAutoConfiguration
	if m.Type == "" {
		m.Type = "AUTO"
	}
	return core.EncodeObject(plain(m), m.Extra)
}

// NatOutboundAutoConfigurationIPAddressSelectionMode lists the known values. Newer values are kept as they are.
type NatOutboundAutoConfigurationIPAddressSelectionMode string

const (
	NatOutboundAutoConfigurationIPAddressSelectionModeMain NatOutboundAutoConfigurationIPAddressSelectionMode = "MAIN"
	NatOutboundAutoConfigurationIPAddressSelectionModeAll  NatOutboundAutoConfigurationIPAddressSelectionMode = "ALL"
)

// NatOutboundStaticConfiguration is an API object.
type NatOutboundStaticConfiguration struct {
	IPAddressSelectors []IPAddressSelector `json:"ipAddressSelectors"`
	Type               string              `json:"type"`
	WanInterfaceID     string              `json:"wanInterfaceId"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *NatOutboundStaticConfiguration) UnmarshalJSON(data []byte) error {
	type plain NatOutboundStaticConfiguration
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m NatOutboundStaticConfiguration) MarshalJSON() ([]byte, error) {
	type plain NatOutboundStaticConfiguration
	if m.Type == "" {
		m.Type = "STATIC"
	}
	return core.EncodeObject(plain(m), m.Extra)
}

// NetworkDetails holds one of its variants. Only Raw is set when the type is newer than this SDK.
type NetworkDetails struct {
	GatewayManagedNetworkDetails *GatewayManagedNetworkDetails
	SwitchManagedNetworkDetails  *SwitchManagedNetworkDetails
	UnmanagedNetworkDetails      *UnmanagedNetworkDetails
	Raw                          json.RawMessage
}

func (m *NetworkDetails) UnmarshalJSON(data []byte) error {
	*m = NetworkDetails{Raw: append(json.RawMessage(nil), data...)}
	switch core.Tag(data, "management") {
	case "GATEWAY":
		return json.Unmarshal(data, &m.GatewayManagedNetworkDetails)
	case "SWITCH":
		return json.Unmarshal(data, &m.SwitchManagedNetworkDetails)
	case "UNMANAGED":
		return json.Unmarshal(data, &m.UnmanagedNetworkDetails)
	}
	return nil
}

func (m NetworkDetails) MarshalJSON() ([]byte, error) {
	switch {
	case m.GatewayManagedNetworkDetails != nil:
		return json.Marshal(m.GatewayManagedNetworkDetails)
	case m.SwitchManagedNetworkDetails != nil:
		return json.Marshal(m.SwitchManagedNetworkDetails)
	case m.UnmanagedNetworkDetails != nil:
		return json.Marshal(m.UnmanagedNetworkDetails)
	case m.Raw != nil:
		return m.Raw, nil
	}
	return []byte("null"), nil
}

// NetworkDhcpGuarding is an API object.
type NetworkDhcpGuarding struct {
	TrustedDhcpServerIPAddresses []string `json:"trustedDhcpServerIpAddresses"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *NetworkDhcpGuarding) UnmarshalJSON(data []byte) error {
	type plain NetworkDhcpGuarding
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m NetworkDhcpGuarding) MarshalJSON() ([]byte, error) {
	type plain NetworkDhcpGuarding
	return core.EncodeObject(plain(m), m.Extra)
}

// NetworkIpv6Configuration holds one of its variants. Only Raw is set when the type is newer than this SDK.
type NetworkIpv6Configuration struct {
	Ipv6StaticConfiguration           *Ipv6StaticConfiguration
	PrefixDelegationIpv6Configuration *PrefixDelegationIpv6Configuration
	Raw                               json.RawMessage
}

func (m *NetworkIpv6Configuration) UnmarshalJSON(data []byte) error {
	*m = NetworkIpv6Configuration{Raw: append(json.RawMessage(nil), data...)}
	switch core.Tag(data, "interfaceType") {
	case "STATIC":
		return json.Unmarshal(data, &m.Ipv6StaticConfiguration)
	case "PREFIX_DELEGATION":
		return json.Unmarshal(data, &m.PrefixDelegationIpv6Configuration)
	}
	return nil
}

func (m NetworkIpv6Configuration) MarshalJSON() ([]byte, error) {
	switch {
	case m.Ipv6StaticConfiguration != nil:
		return json.Marshal(m.Ipv6StaticConfiguration)
	case m.PrefixDelegationIpv6Configuration != nil:
		return json.Marshal(m.PrefixDelegationIpv6Configuration)
	case m.Raw != nil:
		return m.Raw, nil
	}
	return []byte("null"), nil
}

// NetworkOverview holds one of its variants. Only Raw is set when the type is newer than this SDK.
type NetworkOverview struct {
	GatewayManagedNetworkOverview *GatewayManagedNetworkOverview
	SwitchManagedNetworkOverview  *SwitchManagedNetworkOverview
	UnmanagedNetworkOverview      *UnmanagedNetworkOverview
	Raw                           json.RawMessage
}

func (m *NetworkOverview) UnmarshalJSON(data []byte) error {
	*m = NetworkOverview{Raw: append(json.RawMessage(nil), data...)}
	switch core.Tag(data, "management") {
	case "GATEWAY":
		return json.Unmarshal(data, &m.GatewayManagedNetworkOverview)
	case "SWITCH":
		return json.Unmarshal(data, &m.SwitchManagedNetworkOverview)
	case "UNMANAGED":
		return json.Unmarshal(data, &m.UnmanagedNetworkOverview)
	}
	return nil
}

func (m NetworkOverview) MarshalJSON() ([]byte, error) {
	switch {
	case m.GatewayManagedNetworkOverview != nil:
		return json.Marshal(m.GatewayManagedNetworkOverview)
	case m.SwitchManagedNetworkOverview != nil:
		return json.Marshal(m.SwitchManagedNetworkOverview)
	case m.UnmanagedNetworkOverview != nil:
		return json.Marshal(m.UnmanagedNetworkOverview)
	case m.Raw != nil:
		return m.Raw, nil
	}
	return []byte("null"), nil
}

// NetworkOverviewPage is an API object.
type NetworkOverviewPage struct {
	Count      int64             `json:"count"`
	Data       []NetworkOverview `json:"data"`
	Limit      int64             `json:"limit"`
	Offset     int64             `json:"offset"`
	TotalCount int64             `json:"totalCount"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *NetworkOverviewPage) UnmarshalJSON(data []byte) error {
	type plain NetworkOverviewPage
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m NetworkOverviewPage) MarshalJSON() ([]byte, error) {
	type plain NetworkOverviewPage
	return core.EncodeObject(plain(m), m.Extra)
}

// NetworkReferenceDetail is an API object.
type NetworkReferenceDetail struct {
	ReferenceID string `json:"referenceId"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *NetworkReferenceDetail) UnmarshalJSON(data []byte) error {
	type plain NetworkReferenceDetail
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m NetworkReferenceDetail) MarshalJSON() ([]byte, error) {
	type plain NetworkReferenceDetail
	return core.EncodeObject(plain(m), m.Extra)
}

// NetworkReferenceResource is an API object.
type NetworkReferenceResource struct {
	ReferenceCount int64                                `json:"referenceCount"`
	References     []NetworkReferenceDetail             `json:"references,omitzero"`
	ResourceType   NetworkReferenceResourceResourceType `json:"resourceType"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *NetworkReferenceResource) UnmarshalJSON(data []byte) error {
	type plain NetworkReferenceResource
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m NetworkReferenceResource) MarshalJSON() ([]byte, error) {
	type plain NetworkReferenceResource
	return core.EncodeObject(plain(m), m.Extra)
}

// NetworkReferenceResourceResourceType lists the known values. Newer values are kept as they are.
type NetworkReferenceResourceResourceType string

const (
	NetworkReferenceResourceResourceTypeClient      NetworkReferenceResourceResourceType = "CLIENT"
	NetworkReferenceResourceResourceTypeDevice      NetworkReferenceResourceResourceType = "DEVICE"
	NetworkReferenceResourceResourceTypeStaticRoute NetworkReferenceResourceResourceType = "STATIC_ROUTE"
	NetworkReferenceResourceResourceTypeOspfRoute   NetworkReferenceResourceResourceType = "OSPF_ROUTE"
	NetworkReferenceResourceResourceTypeNextAi      NetworkReferenceResourceResourceType = "NEXT_AI"
	NetworkReferenceResourceResourceTypeWifi        NetworkReferenceResourceResourceType = "WIFI"
	NetworkReferenceResourceResourceTypeNatRule     NetworkReferenceResourceResourceType = "NAT_RULE"
	NetworkReferenceResourceResourceTypeSdWan       NetworkReferenceResourceResourceType = "SD_WAN"
	NetworkReferenceResourceResourceTypeWan         NetworkReferenceResourceResourceType = "WAN"
)

// NetworkReferences is an API object.
type NetworkReferences struct {
	ReferenceResources []NetworkReferenceResource `json:"referenceResources"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *NetworkReferences) UnmarshalJSON(data []byte) error {
	type plain NetworkReferences
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m NetworkReferences) MarshalJSON() ([]byte, error) {
	type plain NetworkReferences
	return core.EncodeObject(plain(m), m.Extra)
}

// NumberPortMatching is an API object.
type NumberPortMatching struct {
	Type  string `json:"type"`
	Value int64  `json:"value"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *NumberPortMatching) UnmarshalJSON(data []byte) error {
	type plain NumberPortMatching
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m NumberPortMatching) MarshalJSON() ([]byte, error) {
	type plain NumberPortMatching
	if m.Type == "" {
		m.Type = "PORT_NUMBER"
	}
	return core.EncodeObject(plain(m), m.Extra)
}

// NumberRangePortMatching is an API object.
type NumberRangePortMatching struct {
	Start int64  `json:"start"`
	Stop  int64  `json:"stop"`
	Type  string `json:"type"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *NumberRangePortMatching) UnmarshalJSON(data []byte) error {
	type plain NumberRangePortMatching
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m NumberRangePortMatching) MarshalJSON() ([]byte, error) {
	type plain NumberRangePortMatching
	if m.Type == "" {
		m.Type = "PORT_NUMBER_RANGE"
	}
	return core.EncodeObject(plain(m), m.Extra)
}

// OpenVpnServerOverview is an API object.
type OpenVpnServerOverview struct {
	Enabled  bool                               `json:"enabled"`
	ID       string                             `json:"id"`
	Metadata UserDefinedOrDerivedEntityMetadata `json:"metadata"`
	Name     string                             `json:"name"`
	Type     string                             `json:"type"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *OpenVpnServerOverview) UnmarshalJSON(data []byte) error {
	type plain OpenVpnServerOverview
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m OpenVpnServerOverview) MarshalJSON() ([]byte, error) {
	type plain OpenVpnServerOverview
	if m.Type == "" {
		m.Type = "OPENVPN"
	}
	return core.EncodeObject(plain(m), m.Extra)
}

// OrchestratedEntityMetadata is an API object.
type OrchestratedEntityMetadata struct {
	Origin string `json:"origin"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *OrchestratedEntityMetadata) UnmarshalJSON(data []byte) error {
	type plain OrchestratedEntityMetadata
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m OrchestratedEntityMetadata) MarshalJSON() ([]byte, error) {
	type plain OrchestratedEntityMetadata
	if m.Origin == "" {
		m.Origin = "ORCHESTRATED"
	}
	return core.EncodeObject(plain(m), m.Extra)
}

// OrderedFirewallPolicyIDs is an API object.
type OrderedFirewallPolicyIDs struct {
	AfterSystemDefined  []string `json:"afterSystemDefined"`
	BeforeSystemDefined []string `json:"beforeSystemDefined"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *OrderedFirewallPolicyIDs) UnmarshalJSON(data []byte) error {
	type plain OrderedFirewallPolicyIDs
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m OrderedFirewallPolicyIDs) MarshalJSON() ([]byte, error) {
	type plain OrderedFirewallPolicyIDs
	return core.EncodeObject(plain(m), m.Extra)
}

// PatchFirewallPolicy is an API object.
type PatchFirewallPolicy struct {
	LoggingEnabled    *bool `json:"loggingEnabled,omitzero"`
	ReportFlowEnabled *bool `json:"reportFlowEnabled,omitzero"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *PatchFirewallPolicy) UnmarshalJSON(data []byte) error {
	type plain PatchFirewallPolicy
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m PatchFirewallPolicy) MarshalJSON() ([]byte, error) {
	type plain PatchFirewallPolicy
	return core.EncodeObject(plain(m), m.Extra)
}

// PortActionRequest holds one of its variants. Only Raw is set when the type is newer than this SDK.
type PortActionRequest struct {
	PortPoEPowerCycleRequest *PortPoEPowerCycleRequest
	Raw                      json.RawMessage
}

func (m *PortActionRequest) UnmarshalJSON(data []byte) error {
	*m = PortActionRequest{Raw: append(json.RawMessage(nil), data...)}
	switch core.Tag(data, "action") {
	case "POWER_CYCLE":
		return json.Unmarshal(data, &m.PortPoEPowerCycleRequest)
	}
	return nil
}

func (m PortActionRequest) MarshalJSON() ([]byte, error) {
	switch {
	case m.PortPoEPowerCycleRequest != nil:
		return json.Marshal(m.PortPoEPowerCycleRequest)
	case m.Raw != nil:
		return m.Raw, nil
	}
	return []byte("null"), nil
}

// PortMatching holds one of its variants. Only Raw is set when the type is newer than this SDK.
type PortMatching struct {
	NumberPortMatching      *NumberPortMatching
	NumberRangePortMatching *NumberRangePortMatching
	Raw                     json.RawMessage
}

func (m *PortMatching) UnmarshalJSON(data []byte) error {
	*m = PortMatching{Raw: append(json.RawMessage(nil), data...)}
	switch core.Tag(data, "type") {
	case "PORT_NUMBER":
		return json.Unmarshal(data, &m.NumberPortMatching)
	case "PORT_NUMBER_RANGE":
		return json.Unmarshal(data, &m.NumberRangePortMatching)
	}
	return nil
}

func (m PortMatching) MarshalJSON() ([]byte, error) {
	switch {
	case m.NumberPortMatching != nil:
		return json.Marshal(m.NumberPortMatching)
	case m.NumberRangePortMatching != nil:
		return json.Marshal(m.NumberRangePortMatching)
	case m.Raw != nil:
		return m.Raw, nil
	}
	return []byte("null"), nil
}

// PortOverview is an API object.
type PortOverview struct {
	Connector    PortOverviewConnector `json:"connector"`
	Idx          int64                 `json:"idx"`
	MaxSpeedMbps int64                 `json:"maxSpeedMbps"`
	Poe          *PortPoEOverview      `json:"poe,omitzero"`
	SpeedMbps    *int64                `json:"speedMbps,omitzero"`
	State        PortOverviewState     `json:"state"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *PortOverview) UnmarshalJSON(data []byte) error {
	type plain PortOverview
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m PortOverview) MarshalJSON() ([]byte, error) {
	type plain PortOverview
	return core.EncodeObject(plain(m), m.Extra)
}

// PortOverviewConnector lists the known values. Newer values are kept as they are.
type PortOverviewConnector string

const (
	PortOverviewConnectorRj45    PortOverviewConnector = "RJ45"
	PortOverviewConnectorSfp     PortOverviewConnector = "SFP"
	PortOverviewConnectorSfpplus PortOverviewConnector = "SFPPLUS"
	PortOverviewConnectorSfp28   PortOverviewConnector = "SFP28"
	PortOverviewConnectorQsfp28  PortOverviewConnector = "QSFP28"
)

// PortOverviewState lists the known values. Newer values are kept as they are.
type PortOverviewState string

const (
	PortOverviewStateUp      PortOverviewState = "UP"
	PortOverviewStateDown    PortOverviewState = "DOWN"
	PortOverviewStateUnknown PortOverviewState = "UNKNOWN"
)

// PortPoEOverview is an API object.
type PortPoEOverview struct {
	Enabled  bool                    `json:"enabled"`
	Standard PortPoEOverviewStandard `json:"standard"`
	State    PortPoEOverviewState    `json:"state"`
	Type     PortPoEOverviewType     `json:"type"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *PortPoEOverview) UnmarshalJSON(data []byte) error {
	type plain PortPoEOverview
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m PortPoEOverview) MarshalJSON() ([]byte, error) {
	type plain PortPoEOverview
	return core.EncodeObject(plain(m), m.Extra)
}

// PortPoEOverviewStandard lists the known values. Newer values are kept as they are.
type PortPoEOverviewStandard string

const (
	PortPoEOverviewStandardN8023af PortPoEOverviewStandard = "802.3af"
	PortPoEOverviewStandardN8023at PortPoEOverviewStandard = "802.3at"
	PortPoEOverviewStandardN8023bt PortPoEOverviewStandard = "802.3bt"
)

// PortPoEOverviewState lists the known values. Newer values are kept as they are.
type PortPoEOverviewState string

const (
	PortPoEOverviewStateUp      PortPoEOverviewState = "UP"
	PortPoEOverviewStateDown    PortPoEOverviewState = "DOWN"
	PortPoEOverviewStateLimited PortPoEOverviewState = "LIMITED"
	PortPoEOverviewStateUnknown PortPoEOverviewState = "UNKNOWN"
)

// PortPoEOverviewType lists the known values. Newer values are kept as they are.
type PortPoEOverviewType string

const (
	PortPoEOverviewTypeN1 PortPoEOverviewType = "1"
	PortPoEOverviewTypeN2 PortPoEOverviewType = "2"
	PortPoEOverviewTypeN3 PortPoEOverviewType = "3"
	PortPoEOverviewTypeN4 PortPoEOverviewType = "4"
)

// PortPoEPowerCycleRequest is an API object.
type PortPoEPowerCycleRequest struct {
	Action string `json:"action"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *PortPoEPowerCycleRequest) UnmarshalJSON(data []byte) error {
	type plain PortPoEPowerCycleRequest
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m PortPoEPowerCycleRequest) MarshalJSON() ([]byte, error) {
	type plain PortPoEPowerCycleRequest
	if m.Action == "" {
		m.Action = "POWER_CYCLE"
	}
	return core.EncodeObject(plain(m), m.Extra)
}

// PortTrafficMatchingList is an API object.
type PortTrafficMatchingList struct {
	ID    string         `json:"id"`
	Items []PortMatching `json:"items"`
	Name  string         `json:"name"`
	Type  string         `json:"type"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *PortTrafficMatchingList) UnmarshalJSON(data []byte) error {
	type plain PortTrafficMatchingList
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m PortTrafficMatchingList) MarshalJSON() ([]byte, error) {
	type plain PortTrafficMatchingList
	if m.Type == "" {
		m.Type = "PORTS"
	}
	return core.EncodeObject(plain(m), m.Extra)
}

// PortTrafficMatchingListCreateUpdate is an API object.
type PortTrafficMatchingListCreateUpdate struct {
	Items []PortMatching `json:"items"`
	Name  string         `json:"name"`
	Type  string         `json:"type"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *PortTrafficMatchingListCreateUpdate) UnmarshalJSON(data []byte) error {
	type plain PortTrafficMatchingListCreateUpdate
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m PortTrafficMatchingListCreateUpdate) MarshalJSON() ([]byte, error) {
	type plain PortTrafficMatchingListCreateUpdate
	if m.Type == "" {
		m.Type = "PORTS"
	}
	return core.EncodeObject(plain(m), m.Extra)
}

// PptpServerOverview is an API object.
type PptpServerOverview struct {
	Enabled  bool                               `json:"enabled"`
	ID       string                             `json:"id"`
	Metadata UserDefinedOrDerivedEntityMetadata `json:"metadata"`
	Name     string                             `json:"name"`
	Type     string                             `json:"type"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *PptpServerOverview) UnmarshalJSON(data []byte) error {
	type plain PptpServerOverview
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m PptpServerOverview) MarshalJSON() ([]byte, error) {
	type plain PptpServerOverview
	if m.Type == "" {
		m.Type = "PPTP"
	}
	return core.EncodeObject(plain(m), m.Extra)
}

// PrefixDelegationIpv6Configuration is an API object.
type PrefixDelegationIpv6Configuration struct {
	AdditionalHostIPSubnets        []string                          `json:"additionalHostIpSubnets,omitzero"`
	ClientAddressAssignment        Ipv6ClientAddressAssignment       `json:"clientAddressAssignment"`
	DnsServerIPAddressesOverride   []string                          `json:"dnsServerIpAddressesOverride,omitzero"`
	InterfaceType                  string                            `json:"interfaceType"`
	PrefixDelegationWanInterfaceID string                            `json:"prefixDelegationWanInterfaceId"`
	RouterAdvertisement            *RouterAdvertisementConfiguration `json:"routerAdvertisement,omitzero"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *PrefixDelegationIpv6Configuration) UnmarshalJSON(data []byte) error {
	type plain PrefixDelegationIpv6Configuration
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m PrefixDelegationIpv6Configuration) MarshalJSON() ([]byte, error) {
	type plain PrefixDelegationIpv6Configuration
	if m.InterfaceType == "" {
		m.InterfaceType = "PREFIX_DELEGATION"
	}
	return core.EncodeObject(plain(m), m.Extra)
}

// PxeConfiguration is an API object.
type PxeConfiguration struct {
	Filename        string `json:"filename"`
	ServerIPAddress string `json:"serverIpAddress"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *PxeConfiguration) UnmarshalJSON(data []byte) error {
	type plain PxeConfiguration
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m PxeConfiguration) MarshalJSON() ([]byte, error) {
	type plain PxeConfiguration
	return core.EncodeObject(plain(m), m.Extra)
}

// RadiusProfileOverview is an API object.
type RadiusProfileOverview struct {
	ID       string                                     `json:"id"`
	Metadata UserOrSystemDefinedOrDerivedEntityMetadata `json:"metadata"`
	Name     string                                     `json:"name"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *RadiusProfileOverview) UnmarshalJSON(data []byte) error {
	type plain RadiusProfileOverview
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m RadiusProfileOverview) MarshalJSON() ([]byte, error) {
	type plain RadiusProfileOverview
	return core.EncodeObject(plain(m), m.Extra)
}

// RadiusProfileOverviewPage is an API object.
type RadiusProfileOverviewPage struct {
	Count      int64                   `json:"count"`
	Data       []RadiusProfileOverview `json:"data"`
	Limit      int64                   `json:"limit"`
	Offset     int64                   `json:"offset"`
	TotalCount int64                   `json:"totalCount"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *RadiusProfileOverviewPage) UnmarshalJSON(data []byte) error {
	type plain RadiusProfileOverviewPage
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m RadiusProfileOverviewPage) MarshalJSON() ([]byte, error) {
	type plain RadiusProfileOverviewPage
	return core.EncodeObject(plain(m), m.Extra)
}

// RouterAdvertisementConfiguration is an API object.
type RouterAdvertisementConfiguration struct {
	Priority RouterAdvertisementConfigurationPriority `json:"priority"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *RouterAdvertisementConfiguration) UnmarshalJSON(data []byte) error {
	type plain RouterAdvertisementConfiguration
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m RouterAdvertisementConfiguration) MarshalJSON() ([]byte, error) {
	type plain RouterAdvertisementConfiguration
	return core.EncodeObject(plain(m), m.Extra)
}

// RouterAdvertisementConfigurationPriority lists the known values. Newer values are kept as they are.
type RouterAdvertisementConfigurationPriority string

const (
	RouterAdvertisementConfigurationPriorityLow    RouterAdvertisementConfigurationPriority = "LOW"
	RouterAdvertisementConfigurationPriorityMedium RouterAdvertisementConfigurationPriority = "MEDIUM"
	RouterAdvertisementConfigurationPriorityHigh   RouterAdvertisementConfigurationPriority = "HIGH"
)

// SingleIPAddressSelector is an API object.
type SingleIPAddressSelector struct {
	Type  string `json:"type"`
	Value string `json:"value"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *SingleIPAddressSelector) UnmarshalJSON(data []byte) error {
	type plain SingleIPAddressSelector
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m SingleIPAddressSelector) MarshalJSON() ([]byte, error) {
	type plain SingleIPAddressSelector
	if m.Type == "" {
		m.Type = "IP_ADDRESS"
	}
	return core.EncodeObject(plain(m), m.Extra)
}

// SiteOverview is an API object.
type SiteOverview struct {
	ID                string `json:"id"`
	InternalReference string `json:"internalReference"`
	Name              string `json:"name"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *SiteOverview) UnmarshalJSON(data []byte) error {
	type plain SiteOverview
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m SiteOverview) MarshalJSON() ([]byte, error) {
	type plain SiteOverview
	return core.EncodeObject(plain(m), m.Extra)
}

// SiteOverviewPage is an API object.
type SiteOverviewPage struct {
	Count      int64          `json:"count"`
	Data       []SiteOverview `json:"data"`
	Limit      int64          `json:"limit"`
	Offset     int64          `json:"offset"`
	TotalCount int64          `json:"totalCount"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *SiteOverviewPage) UnmarshalJSON(data []byte) error {
	type plain SiteOverviewPage
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m SiteOverviewPage) MarshalJSON() ([]byte, error) {
	type plain SiteOverviewPage
	return core.EncodeObject(plain(m), m.Extra)
}

// SiteToSiteIpsecTunnelOverview is an API object.
type SiteToSiteIpsecTunnelOverview struct {
	ID       string                      `json:"id"`
	Metadata SiteToSiteVpnTunnelMetadata `json:"metadata"`
	Name     string                      `json:"name"`
	Type     string                      `json:"type"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *SiteToSiteIpsecTunnelOverview) UnmarshalJSON(data []byte) error {
	type plain SiteToSiteIpsecTunnelOverview
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m SiteToSiteIpsecTunnelOverview) MarshalJSON() ([]byte, error) {
	type plain SiteToSiteIpsecTunnelOverview
	if m.Type == "" {
		m.Type = "IPSEC"
	}
	return core.EncodeObject(plain(m), m.Extra)
}

// SiteToSiteOpenVpnTunnelOverview is an API object.
type SiteToSiteOpenVpnTunnelOverview struct {
	ID       string                      `json:"id"`
	Metadata SiteToSiteVpnTunnelMetadata `json:"metadata"`
	Name     string                      `json:"name"`
	Type     string                      `json:"type"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *SiteToSiteOpenVpnTunnelOverview) UnmarshalJSON(data []byte) error {
	type plain SiteToSiteOpenVpnTunnelOverview
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m SiteToSiteOpenVpnTunnelOverview) MarshalJSON() ([]byte, error) {
	type plain SiteToSiteOpenVpnTunnelOverview
	if m.Type == "" {
		m.Type = "OPENVPN"
	}
	return core.EncodeObject(plain(m), m.Extra)
}

// SiteToSiteVpnTunnelMetadata holds one of its variants. Only Raw is set when the type is newer than this SDK.
type SiteToSiteVpnTunnelMetadata struct {
	IntegrationDerivedSiteToSiteTunnelMetadata *IntegrationDerivedSiteToSiteTunnelMetadata
	UserDefinedEntityMetadata                  *UserDefinedEntityMetadata
	Raw                                        json.RawMessage
}

func (m *SiteToSiteVpnTunnelMetadata) UnmarshalJSON(data []byte) error {
	*m = SiteToSiteVpnTunnelMetadata{Raw: append(json.RawMessage(nil), data...)}
	switch core.Tag(data, "origin") {
	case "DERIVED":
		return json.Unmarshal(data, &m.IntegrationDerivedSiteToSiteTunnelMetadata)
	case "USER_DEFINED":
		return json.Unmarshal(data, &m.UserDefinedEntityMetadata)
	}
	return nil
}

func (m SiteToSiteVpnTunnelMetadata) MarshalJSON() ([]byte, error) {
	switch {
	case m.IntegrationDerivedSiteToSiteTunnelMetadata != nil:
		return json.Marshal(m.IntegrationDerivedSiteToSiteTunnelMetadata)
	case m.UserDefinedEntityMetadata != nil:
		return json.Marshal(m.UserDefinedEntityMetadata)
	case m.Raw != nil:
		return m.Raw, nil
	}
	return []byte("null"), nil
}

// SiteToSiteVpnTunnelOverview holds one of its variants. Only Raw is set when the type is newer than this SDK.
type SiteToSiteVpnTunnelOverview struct {
	SiteToSiteIpsecTunnelOverview     *SiteToSiteIpsecTunnelOverview
	SiteToSiteOpenVpnTunnelOverview   *SiteToSiteOpenVpnTunnelOverview
	SiteToSiteWireguardTunnelOverview *SiteToSiteWireguardTunnelOverview
	Raw                               json.RawMessage
}

func (m *SiteToSiteVpnTunnelOverview) UnmarshalJSON(data []byte) error {
	*m = SiteToSiteVpnTunnelOverview{Raw: append(json.RawMessage(nil), data...)}
	switch core.Tag(data, "type") {
	case "IPSEC":
		return json.Unmarshal(data, &m.SiteToSiteIpsecTunnelOverview)
	case "OPENVPN":
		return json.Unmarshal(data, &m.SiteToSiteOpenVpnTunnelOverview)
	case "WIREGUARD":
		return json.Unmarshal(data, &m.SiteToSiteWireguardTunnelOverview)
	}
	return nil
}

func (m SiteToSiteVpnTunnelOverview) MarshalJSON() ([]byte, error) {
	switch {
	case m.SiteToSiteIpsecTunnelOverview != nil:
		return json.Marshal(m.SiteToSiteIpsecTunnelOverview)
	case m.SiteToSiteOpenVpnTunnelOverview != nil:
		return json.Marshal(m.SiteToSiteOpenVpnTunnelOverview)
	case m.SiteToSiteWireguardTunnelOverview != nil:
		return json.Marshal(m.SiteToSiteWireguardTunnelOverview)
	case m.Raw != nil:
		return m.Raw, nil
	}
	return []byte("null"), nil
}

// SiteToSiteVpnTunnelOverviewPage is an API object.
type SiteToSiteVpnTunnelOverviewPage struct {
	Count      int64                         `json:"count"`
	Data       []SiteToSiteVpnTunnelOverview `json:"data"`
	Limit      int64                         `json:"limit"`
	Offset     int64                         `json:"offset"`
	TotalCount int64                         `json:"totalCount"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *SiteToSiteVpnTunnelOverviewPage) UnmarshalJSON(data []byte) error {
	type plain SiteToSiteVpnTunnelOverviewPage
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m SiteToSiteVpnTunnelOverviewPage) MarshalJSON() ([]byte, error) {
	type plain SiteToSiteVpnTunnelOverviewPage
	return core.EncodeObject(plain(m), m.Extra)
}

// SiteToSiteWireguardTunnelOverview is an API object.
type SiteToSiteWireguardTunnelOverview struct {
	ID       string                      `json:"id"`
	Metadata SiteToSiteVpnTunnelMetadata `json:"metadata"`
	Name     string                      `json:"name"`
	Type     string                      `json:"type"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *SiteToSiteWireguardTunnelOverview) UnmarshalJSON(data []byte) error {
	type plain SiteToSiteWireguardTunnelOverview
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m SiteToSiteWireguardTunnelOverview) MarshalJSON() ([]byte, error) {
	type plain SiteToSiteWireguardTunnelOverview
	if m.Type == "" {
		m.Type = "WIREGUARD"
	}
	return core.EncodeObject(plain(m), m.Extra)
}

// StandardWifiBroadcastCreateUpdate is an API object.
type StandardWifiBroadcastCreateUpdate struct {
	AdvertiseDeviceName                 bool                                      `json:"advertiseDeviceName"`
	ArpProxyEnabled                     bool                                      `json:"arpProxyEnabled"`
	BandSteeringEnabled                 *bool                                     `json:"bandSteeringEnabled,omitzero"`
	BasicDataRateKbpsByFrequencyGHz     *WifiBasicDataRateConfiguration           `json:"basicDataRateKbpsByFrequencyGHz,omitzero"`
	BlackoutScheduleConfiguration       *IntegrationBlackoutScheduleConfiguration `json:"blackoutScheduleConfiguration,omitzero"`
	BroadcastingDeviceFilter            *BroadcastingDeviceFilter                 `json:"broadcastingDeviceFilter,omitzero"`
	BroadcastingFrequenciesGHz          []float64                                 `json:"broadcastingFrequenciesGHz"`
	BssTransitionEnabled                bool                                      `json:"bssTransitionEnabled"`
	Channel2GLockedTo6                  bool                                      `json:"channel2gLockedTo6"`
	ClientFilteringPolicy               *WifiClientFilteringPolicy                `json:"clientFilteringPolicy,omitzero"`
	ClientIsolationEnabled              bool                                      `json:"clientIsolationEnabled"`
	DnsAssistanceConfiguration          *DnsAssistanceConfiguration               `json:"dnsAssistanceConfiguration,omitzero"`
	DtimPeriod2GLockedTo3               bool                                      `json:"dtimPeriod2gLockedTo3"`
	DtimPeriodByFrequencyGHzOverride    *WifiDtimPeriodConfiguration              `json:"dtimPeriodByFrequencyGHzOverride,omitzero"`
	Enabled                             bool                                      `json:"enabled"`
	HandoffSuggestionsConfiguration     *WifiHandoffSuggestionsConfiguration      `json:"handoffSuggestionsConfiguration,omitzero"`
	HideName                            bool                                      `json:"hideName"`
	HotspotConfiguration                *WifiHotspotConfiguration                 `json:"hotspotConfiguration,omitzero"`
	MdnsProxyConfiguration              *MDnsFilteringConfiguration               `json:"mdnsProxyConfiguration,omitzero"`
	MloEnabled                          *bool                                     `json:"mloEnabled,omitzero"`
	MulticastFilteringPolicy            *MulticastFilteringPolicy                 `json:"multicastFilteringPolicy,omitzero"`
	MulticastToUnicastConversionEnabled bool                                      `json:"multicastToUnicastConversionEnabled"`
	Name                                string                                    `json:"name"`
	Network                             *WifiNetworkReference                     `json:"network,omitzero"`
	SecurityConfiguration               WifiSecurityConfigurationDetailObject     `json:"securityConfiguration"`
	Type                                string                                    `json:"type"`
	UapsdEnabled                        bool                                      `json:"uapsdEnabled"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *StandardWifiBroadcastCreateUpdate) UnmarshalJSON(data []byte) error {
	type plain StandardWifiBroadcastCreateUpdate
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m StandardWifiBroadcastCreateUpdate) MarshalJSON() ([]byte, error) {
	type plain StandardWifiBroadcastCreateUpdate
	if m.Type == "" {
		m.Type = "STANDARD"
	}
	return core.EncodeObject(plain(m), m.Extra)
}

// StandardWifiBroadcastDetail is an API object.
type StandardWifiBroadcastDetail struct {
	AdvertiseDeviceName                 bool                                      `json:"advertiseDeviceName"`
	ArpProxyEnabled                     bool                                      `json:"arpProxyEnabled"`
	BandSteeringEnabled                 *bool                                     `json:"bandSteeringEnabled,omitzero"`
	BasicDataRateKbpsByFrequencyGHz     *WifiBasicDataRateConfiguration           `json:"basicDataRateKbpsByFrequencyGHz,omitzero"`
	BlackoutScheduleConfiguration       *IntegrationBlackoutScheduleConfiguration `json:"blackoutScheduleConfiguration,omitzero"`
	BroadcastingDeviceFilter            *BroadcastingDeviceFilter                 `json:"broadcastingDeviceFilter,omitzero"`
	BroadcastingFrequenciesGHz          []float64                                 `json:"broadcastingFrequenciesGHz"`
	BssTransitionEnabled                bool                                      `json:"bssTransitionEnabled"`
	Channel2GLockedTo6                  bool                                      `json:"channel2gLockedTo6"`
	ClientFilteringPolicy               *WifiClientFilteringPolicy                `json:"clientFilteringPolicy,omitzero"`
	ClientIsolationEnabled              bool                                      `json:"clientIsolationEnabled"`
	DnsAssistanceConfiguration          *DnsAssistanceConfiguration               `json:"dnsAssistanceConfiguration,omitzero"`
	DtimPeriod2GLockedTo3               bool                                      `json:"dtimPeriod2gLockedTo3"`
	DtimPeriodByFrequencyGHzOverride    *WifiDtimPeriodConfiguration              `json:"dtimPeriodByFrequencyGHzOverride,omitzero"`
	Enabled                             bool                                      `json:"enabled"`
	HandoffSuggestionsConfiguration     *WifiHandoffSuggestionsConfiguration      `json:"handoffSuggestionsConfiguration,omitzero"`
	HideName                            bool                                      `json:"hideName"`
	HotspotConfiguration                *WifiHotspotConfiguration                 `json:"hotspotConfiguration,omitzero"`
	ID                                  string                                    `json:"id"`
	MdnsProxyConfiguration              *MDnsFilteringConfiguration               `json:"mdnsProxyConfiguration,omitzero"`
	Metadata                            UserOrDerivedOrOrchestratedEntityMetadata `json:"metadata"`
	MloEnabled                          *bool                                     `json:"mloEnabled,omitzero"`
	MulticastFilteringPolicy            *MulticastFilteringPolicy                 `json:"multicastFilteringPolicy,omitzero"`
	MulticastToUnicastConversionEnabled bool                                      `json:"multicastToUnicastConversionEnabled"`
	Name                                string                                    `json:"name"`
	Network                             *WifiNetworkReference                     `json:"network,omitzero"`
	SecurityConfiguration               WifiSecurityConfigurationDetailObject     `json:"securityConfiguration"`
	Type                                string                                    `json:"type"`
	UapsdEnabled                        bool                                      `json:"uapsdEnabled"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *StandardWifiBroadcastDetail) UnmarshalJSON(data []byte) error {
	type plain StandardWifiBroadcastDetail
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m StandardWifiBroadcastDetail) MarshalJSON() ([]byte, error) {
	type plain StandardWifiBroadcastDetail
	if m.Type == "" {
		m.Type = "STANDARD"
	}
	return core.EncodeObject(plain(m), m.Extra)
}

// StandardWifiBroadcastOverview is an API object.
type StandardWifiBroadcastOverview struct {
	BroadcastingDeviceFilter   *BroadcastingDeviceFilter                 `json:"broadcastingDeviceFilter,omitzero"`
	BroadcastingFrequenciesGHz []float64                                 `json:"broadcastingFrequenciesGHz"`
	Enabled                    bool                                      `json:"enabled"`
	HotspotConfiguration       *WifiHotspotConfigurationOverview         `json:"hotspotConfiguration,omitzero"`
	ID                         string                                    `json:"id"`
	Metadata                   UserOrDerivedOrOrchestratedEntityMetadata `json:"metadata"`
	Name                       string                                    `json:"name"`
	Network                    *WifiNetworkReference                     `json:"network,omitzero"`
	SecurityConfiguration      WifiSecurityConfigurationOverview         `json:"securityConfiguration"`
	Type                       string                                    `json:"type"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *StandardWifiBroadcastOverview) UnmarshalJSON(data []byte) error {
	type plain StandardWifiBroadcastOverview
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m StandardWifiBroadcastOverview) MarshalJSON() ([]byte, error) {
	type plain StandardWifiBroadcastOverview
	if m.Type == "" {
		m.Type = "STANDARD"
	}
	return core.EncodeObject(plain(m), m.Extra)
}

// SubnetIpv4Matching is an API object.
type SubnetIpv4Matching struct {
	Type  string `json:"type"`
	Value string `json:"value"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *SubnetIpv4Matching) UnmarshalJSON(data []byte) error {
	type plain SubnetIpv4Matching
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m SubnetIpv4Matching) MarshalJSON() ([]byte, error) {
	type plain SubnetIpv4Matching
	if m.Type == "" {
		m.Type = "SUBNET"
	}
	return core.EncodeObject(plain(m), m.Extra)
}

// SubnetIpv6Matching is an API object.
type SubnetIpv6Matching struct {
	Type  string `json:"type"`
	Value string `json:"value"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *SubnetIpv6Matching) UnmarshalJSON(data []byte) error {
	type plain SubnetIpv6Matching
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m SubnetIpv6Matching) MarshalJSON() ([]byte, error) {
	type plain SubnetIpv6Matching
	if m.Type == "" {
		m.Type = "SUBNET"
	}
	return core.EncodeObject(plain(m), m.Extra)
}

// SwitchManagedIpv4Configuration is an API object.
type SwitchManagedIpv4Configuration struct {
	AdditionalHostIPSubnets []string                            `json:"additionalHostIpSubnets,omitzero"`
	AutoScaleEnabled        bool                                `json:"autoScaleEnabled"`
	DhcpConfiguration       *SwitchManagedIpv4DhcpConfiguration `json:"dhcpConfiguration,omitzero"`
	HostIPAddress           string                              `json:"hostIpAddress"`
	PrefixLength            int64                               `json:"prefixLength"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *SwitchManagedIpv4Configuration) UnmarshalJSON(data []byte) error {
	type plain SwitchManagedIpv4Configuration
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m SwitchManagedIpv4Configuration) MarshalJSON() ([]byte, error) {
	type plain SwitchManagedIpv4Configuration
	return core.EncodeObject(plain(m), m.Extra)
}

// SwitchManagedIpv4DhcpConfiguration holds one of its variants. Only Raw is set when the type is newer than this SDK.
type SwitchManagedIpv4DhcpConfiguration struct {
	Ipv4DhcpRelayConfiguration  *Ipv4DhcpRelayConfiguration
	Ipv4DhcpServerConfiguration *Ipv4DhcpServerConfiguration
	Raw                         json.RawMessage
}

func (m *SwitchManagedIpv4DhcpConfiguration) UnmarshalJSON(data []byte) error {
	*m = SwitchManagedIpv4DhcpConfiguration{Raw: append(json.RawMessage(nil), data...)}
	switch core.Tag(data, "mode") {
	case "RELAY":
		return json.Unmarshal(data, &m.Ipv4DhcpRelayConfiguration)
	case "SERVER":
		return json.Unmarshal(data, &m.Ipv4DhcpServerConfiguration)
	}
	return nil
}

func (m SwitchManagedIpv4DhcpConfiguration) MarshalJSON() ([]byte, error) {
	switch {
	case m.Ipv4DhcpRelayConfiguration != nil:
		return json.Marshal(m.Ipv4DhcpRelayConfiguration)
	case m.Ipv4DhcpServerConfiguration != nil:
		return json.Marshal(m.Ipv4DhcpServerConfiguration)
	case m.Raw != nil:
		return m.Raw, nil
	}
	return []byte("null"), nil
}

// SwitchManagedNetworkCreateUpdate is an API object.
type SwitchManagedNetworkCreateUpdate struct {
	CellularBackupEnabled bool                           `json:"cellularBackupEnabled"`
	DeviceID              string                         `json:"deviceId"`
	DhcpGuarding          *NetworkDhcpGuarding           `json:"dhcpGuarding,omitzero"`
	Enabled               bool                           `json:"enabled"`
	Ipv4Configuration     SwitchManagedIpv4Configuration `json:"ipv4Configuration"`
	IsolationEnabled      bool                           `json:"isolationEnabled"`
	Management            string                         `json:"management"`
	Name                  string                         `json:"name"`
	VlanID                int64                          `json:"vlanId"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *SwitchManagedNetworkCreateUpdate) UnmarshalJSON(data []byte) error {
	type plain SwitchManagedNetworkCreateUpdate
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m SwitchManagedNetworkCreateUpdate) MarshalJSON() ([]byte, error) {
	type plain SwitchManagedNetworkCreateUpdate
	if m.Management == "" {
		m.Management = "SWITCH"
	}
	return core.EncodeObject(plain(m), m.Extra)
}

// SwitchManagedNetworkDetails is an API object.
type SwitchManagedNetworkDetails struct {
	CellularBackupEnabled bool                                            `json:"cellularBackupEnabled"`
	Default               bool                                            `json:"default"`
	DeviceID              string                                          `json:"deviceId"`
	DhcpGuarding          *NetworkDhcpGuarding                            `json:"dhcpGuarding,omitzero"`
	Enabled               bool                                            `json:"enabled"`
	ID                    string                                          `json:"id"`
	Ipv4Configuration     SwitchManagedIpv4Configuration                  `json:"ipv4Configuration"`
	IsolationEnabled      bool                                            `json:"isolationEnabled"`
	Management            string                                          `json:"management"`
	Metadata              UserOrSystemDefinedOrOrchestratedEntityMetadata `json:"metadata"`
	Name                  string                                          `json:"name"`
	VlanID                int64                                           `json:"vlanId"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *SwitchManagedNetworkDetails) UnmarshalJSON(data []byte) error {
	type plain SwitchManagedNetworkDetails
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m SwitchManagedNetworkDetails) MarshalJSON() ([]byte, error) {
	type plain SwitchManagedNetworkDetails
	if m.Management == "" {
		m.Management = "SWITCH"
	}
	return core.EncodeObject(plain(m), m.Extra)
}

// SwitchManagedNetworkOverview is an API object.
type SwitchManagedNetworkOverview struct {
	Default    bool                                            `json:"default"`
	DeviceID   string                                          `json:"deviceId"`
	Enabled    bool                                            `json:"enabled"`
	ID         string                                          `json:"id"`
	Management string                                          `json:"management"`
	Metadata   UserOrSystemDefinedOrOrchestratedEntityMetadata `json:"metadata"`
	Name       string                                          `json:"name"`
	VlanID     int64                                           `json:"vlanId"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *SwitchManagedNetworkOverview) UnmarshalJSON(data []byte) error {
	type plain SwitchManagedNetworkOverview
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m SwitchManagedNetworkOverview) MarshalJSON() ([]byte, error) {
	type plain SwitchManagedNetworkOverview
	if m.Management == "" {
		m.Management = "SWITCH"
	}
	return core.EncodeObject(plain(m), m.Extra)
}

// SwitchStack is an API object.
type SwitchStack struct {
	DeviceID *string                   `json:"deviceId,omitzero"`
	ID       string                    `json:"id"`
	Lags     []SwitchStackLagLocal     `json:"lags"`
	Metadata UserDefinedEntityMetadata `json:"metadata"`
	Name     string                    `json:"name"`
	Units    []SwitchStackUnit         `json:"units"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *SwitchStack) UnmarshalJSON(data []byte) error {
	type plain SwitchStack
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m SwitchStack) MarshalJSON() ([]byte, error) {
	type plain SwitchStack
	return core.EncodeObject(plain(m), m.Extra)
}

// SwitchStackDtoPage is an API object.
type SwitchStackDtoPage struct {
	Count      int64         `json:"count"`
	Data       []SwitchStack `json:"data"`
	Limit      int64         `json:"limit"`
	Offset     int64         `json:"offset"`
	TotalCount int64         `json:"totalCount"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *SwitchStackDtoPage) UnmarshalJSON(data []byte) error {
	type plain SwitchStackDtoPage
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m SwitchStackDtoPage) MarshalJSON() ([]byte, error) {
	type plain SwitchStackDtoPage
	return core.EncodeObject(plain(m), m.Extra)
}

// SwitchStackLagGlobal is an API object.
type SwitchStackLagGlobal struct {
	ID            string                    `json:"id"`
	Members       []SwitchStackLagMember    `json:"members"`
	Metadata      UserDefinedEntityMetadata `json:"metadata"`
	SwitchStackID string                    `json:"switchStackId"`
	Type          string                    `json:"type"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *SwitchStackLagGlobal) UnmarshalJSON(data []byte) error {
	type plain SwitchStackLagGlobal
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m SwitchStackLagGlobal) MarshalJSON() ([]byte, error) {
	type plain SwitchStackLagGlobal
	if m.Type == "" {
		m.Type = "SWITCH_STACK"
	}
	return core.EncodeObject(plain(m), m.Extra)
}

// SwitchStackLagLocal is an API object.
type SwitchStackLagLocal struct {
	ID       string                    `json:"id"`
	Members  []SwitchStackLagMember    `json:"members"`
	Metadata UserDefinedEntityMetadata `json:"metadata"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *SwitchStackLagLocal) UnmarshalJSON(data []byte) error {
	type plain SwitchStackLagLocal
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m SwitchStackLagLocal) MarshalJSON() ([]byte, error) {
	type plain SwitchStackLagLocal
	return core.EncodeObject(plain(m), m.Extra)
}

// SwitchStackLagMember is an API object.
type SwitchStackLagMember struct {
	PortIdxs       []int64 `json:"portIdxs"`
	UnitID         int64   `json:"unitId"`
	UnitMacAddress string  `json:"unitMacAddress"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *SwitchStackLagMember) UnmarshalJSON(data []byte) error {
	type plain SwitchStackLagMember
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m SwitchStackLagMember) MarshalJSON() ([]byte, error) {
	type plain SwitchStackLagMember
	return core.EncodeObject(plain(m), m.Extra)
}

// SwitchStackUnit is an API object.
type SwitchStackUnit struct {
	ID         int64                `json:"id"`
	MacAddress string               `json:"macAddress"`
	Order      *int64               `json:"order,omitzero"`
	Role       *SwitchStackUnitRole `json:"role,omitzero"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *SwitchStackUnit) UnmarshalJSON(data []byte) error {
	type plain SwitchStackUnit
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m SwitchStackUnit) MarshalJSON() ([]byte, error) {
	type plain SwitchStackUnit
	return core.EncodeObject(plain(m), m.Extra)
}

// SwitchStackUnitRole lists the known values. Newer values are kept as they are.
type SwitchStackUnitRole string

const (
	SwitchStackUnitRoleActiveController SwitchStackUnitRole = "ACTIVE_CONTROLLER"
	SwitchStackUnitRoleBackupController SwitchStackUnitRole = "BACKUP_CONTROLLER"
	SwitchStackUnitRoleMember           SwitchStackUnitRole = "MEMBER"
)

// SwitchingFeatureOverview is an API object.
type SwitchingFeatureOverview struct {
	Lags []LocalLagLocal `json:"lags"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *SwitchingFeatureOverview) UnmarshalJSON(data []byte) error {
	type plain SwitchingFeatureOverview
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m SwitchingFeatureOverview) MarshalJSON() ([]byte, error) {
	type plain SwitchingFeatureOverview
	return core.EncodeObject(plain(m), m.Extra)
}

// SystemDefinedEntityMetadata is an API object.
type SystemDefinedEntityMetadata struct {
	Origin string `json:"origin"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *SystemDefinedEntityMetadata) UnmarshalJSON(data []byte) error {
	type plain SystemDefinedEntityMetadata
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m SystemDefinedEntityMetadata) MarshalJSON() ([]byte, error) {
	type plain SystemDefinedEntityMetadata
	if m.Origin == "" {
		m.Origin = "SYSTEM_DEFINED"
	}
	return core.EncodeObject(plain(m), m.Extra)
}

// TeleportClientAccessDetails holds one of its variants. Only Raw is set when the type is newer than this SDK.
type TeleportClientAccessDetails struct {
	DefaultClientAccessDetails *DefaultClientAccessDetails
	Raw                        json.RawMessage
}

func (m *TeleportClientAccessDetails) UnmarshalJSON(data []byte) error {
	*m = TeleportClientAccessDetails{Raw: append(json.RawMessage(nil), data...)}
	switch core.Tag(data, "type") {
	case "DEFAULT":
		return json.Unmarshal(data, &m.DefaultClientAccessDetails)
	}
	return nil
}

func (m TeleportClientAccessDetails) MarshalJSON() ([]byte, error) {
	switch {
	case m.DefaultClientAccessDetails != nil:
		return json.Marshal(m.DefaultClientAccessDetails)
	case m.Raw != nil:
		return m.Raw, nil
	}
	return []byte("null"), nil
}

// TeleportClientAccessOverview holds one of its variants. Only Raw is set when the type is newer than this SDK.
type TeleportClientAccessOverview struct {
	DefaultClientAccessOverview *DefaultClientAccessOverview
	Raw                         json.RawMessage
}

func (m *TeleportClientAccessOverview) UnmarshalJSON(data []byte) error {
	*m = TeleportClientAccessOverview{Raw: append(json.RawMessage(nil), data...)}
	switch core.Tag(data, "type") {
	case "DEFAULT":
		return json.Unmarshal(data, &m.DefaultClientAccessOverview)
	}
	return nil
}

func (m TeleportClientAccessOverview) MarshalJSON() ([]byte, error) {
	switch {
	case m.DefaultClientAccessOverview != nil:
		return json.Marshal(m.DefaultClientAccessOverview)
	case m.Raw != nil:
		return m.Raw, nil
	}
	return []byte("null"), nil
}

// TeleportClientConnectionDetails is an API object.
type TeleportClientConnectionDetails struct {
	Access      TeleportClientAccessDetails `json:"access"`
	ConnectedAt *string                     `json:"connectedAt,omitzero"`
	ID          string                      `json:"id"`
	IPAddress   *string                     `json:"ipAddress,omitzero"`
	Name        string                      `json:"name"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *TeleportClientConnectionDetails) UnmarshalJSON(data []byte) error {
	type plain TeleportClientConnectionDetails
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m TeleportClientConnectionDetails) MarshalJSON() ([]byte, error) {
	type plain TeleportClientConnectionDetails
	return core.EncodeObject(plain(m), m.Extra)
}

// TeleportClientConnectionOverview is an API object.
type TeleportClientConnectionOverview struct {
	Access      TeleportClientAccessOverview `json:"access"`
	ConnectedAt *string                      `json:"connectedAt,omitzero"`
	ID          string                       `json:"id"`
	IPAddress   *string                      `json:"ipAddress,omitzero"`
	Name        string                       `json:"name"`
	Type        string                       `json:"type"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *TeleportClientConnectionOverview) UnmarshalJSON(data []byte) error {
	type plain TeleportClientConnectionOverview
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m TeleportClientConnectionOverview) MarshalJSON() ([]byte, error) {
	type plain TeleportClientConnectionOverview
	if m.Type == "" {
		m.Type = "TELEPORT"
	}
	return core.EncodeObject(plain(m), m.Extra)
}

// TrafficMatchingList holds one of its variants. Only Raw is set when the type is newer than this SDK.
type TrafficMatchingList struct {
	IPV4TrafficMatchingList *IPV4TrafficMatchingList
	IPV6TrafficMatchingList *IPV6TrafficMatchingList
	PortTrafficMatchingList *PortTrafficMatchingList
	Raw                     json.RawMessage
}

func (m *TrafficMatchingList) UnmarshalJSON(data []byte) error {
	*m = TrafficMatchingList{Raw: append(json.RawMessage(nil), data...)}
	switch core.Tag(data, "type") {
	case "IPV4_ADDRESSES":
		return json.Unmarshal(data, &m.IPV4TrafficMatchingList)
	case "IPV6_ADDRESSES":
		return json.Unmarshal(data, &m.IPV6TrafficMatchingList)
	case "PORTS":
		return json.Unmarshal(data, &m.PortTrafficMatchingList)
	}
	return nil
}

func (m TrafficMatchingList) MarshalJSON() ([]byte, error) {
	switch {
	case m.IPV4TrafficMatchingList != nil:
		return json.Marshal(m.IPV4TrafficMatchingList)
	case m.IPV6TrafficMatchingList != nil:
		return json.Marshal(m.IPV6TrafficMatchingList)
	case m.PortTrafficMatchingList != nil:
		return json.Marshal(m.PortTrafficMatchingList)
	case m.Raw != nil:
		return m.Raw, nil
	}
	return []byte("null"), nil
}

// TrafficMatchingListsPage is an API object.
type TrafficMatchingListsPage struct {
	Count      int64                 `json:"count"`
	Data       []TrafficMatchingList `json:"data"`
	Limit      int64                 `json:"limit"`
	Offset     int64                 `json:"offset"`
	TotalCount int64                 `json:"totalCount"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *TrafficMatchingListsPage) UnmarshalJSON(data []byte) error {
	type plain TrafficMatchingListsPage
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m TrafficMatchingListsPage) MarshalJSON() ([]byte, error) {
	type plain TrafficMatchingListsPage
	return core.EncodeObject(plain(m), m.Extra)
}

// UidVpnServerOverview is an API object.
type UidVpnServerOverview struct {
	Enabled  bool                               `json:"enabled"`
	ID       string                             `json:"id"`
	Metadata UserDefinedOrDerivedEntityMetadata `json:"metadata"`
	Name     string                             `json:"name"`
	Type     string                             `json:"type"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *UidVpnServerOverview) UnmarshalJSON(data []byte) error {
	type plain UidVpnServerOverview
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m UidVpnServerOverview) MarshalJSON() ([]byte, error) {
	type plain UidVpnServerOverview
	if m.Type == "" {
		m.Type = "UID"
	}
	return core.EncodeObject(plain(m), m.Extra)
}

// UnmanagedNetworkCreateUpdate is an API object.
type UnmanagedNetworkCreateUpdate struct {
	DhcpGuarding *NetworkDhcpGuarding `json:"dhcpGuarding,omitzero"`
	Enabled      bool                 `json:"enabled"`
	Management   string               `json:"management"`
	Name         string               `json:"name"`
	VlanID       int64                `json:"vlanId"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *UnmanagedNetworkCreateUpdate) UnmarshalJSON(data []byte) error {
	type plain UnmanagedNetworkCreateUpdate
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m UnmanagedNetworkCreateUpdate) MarshalJSON() ([]byte, error) {
	type plain UnmanagedNetworkCreateUpdate
	if m.Management == "" {
		m.Management = "UNMANAGED"
	}
	return core.EncodeObject(plain(m), m.Extra)
}

// UnmanagedNetworkDetails is an API object.
type UnmanagedNetworkDetails struct {
	Default      bool                                            `json:"default"`
	DhcpGuarding *NetworkDhcpGuarding                            `json:"dhcpGuarding,omitzero"`
	Enabled      bool                                            `json:"enabled"`
	ID           string                                          `json:"id"`
	Management   string                                          `json:"management"`
	Metadata     UserOrSystemDefinedOrOrchestratedEntityMetadata `json:"metadata"`
	Name         string                                          `json:"name"`
	VlanID       int64                                           `json:"vlanId"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *UnmanagedNetworkDetails) UnmarshalJSON(data []byte) error {
	type plain UnmanagedNetworkDetails
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m UnmanagedNetworkDetails) MarshalJSON() ([]byte, error) {
	type plain UnmanagedNetworkDetails
	if m.Management == "" {
		m.Management = "UNMANAGED"
	}
	return core.EncodeObject(plain(m), m.Extra)
}

// UnmanagedNetworkOverview is an API object.
type UnmanagedNetworkOverview struct {
	Default    bool                                            `json:"default"`
	Enabled    bool                                            `json:"enabled"`
	ID         string                                          `json:"id"`
	Management string                                          `json:"management"`
	Metadata   UserOrSystemDefinedOrOrchestratedEntityMetadata `json:"metadata"`
	Name       string                                          `json:"name"`
	VlanID     int64                                           `json:"vlanId"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *UnmanagedNetworkOverview) UnmarshalJSON(data []byte) error {
	type plain UnmanagedNetworkOverview
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m UnmanagedNetworkOverview) MarshalJSON() ([]byte, error) {
	type plain UnmanagedNetworkOverview
	if m.Management == "" {
		m.Management = "UNMANAGED"
	}
	return core.EncodeObject(plain(m), m.Extra)
}

// UserDefinedEntityMetadata is an API object.
type UserDefinedEntityMetadata struct {
	Origin string `json:"origin"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *UserDefinedEntityMetadata) UnmarshalJSON(data []byte) error {
	type plain UserDefinedEntityMetadata
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m UserDefinedEntityMetadata) MarshalJSON() ([]byte, error) {
	type plain UserDefinedEntityMetadata
	if m.Origin == "" {
		m.Origin = "USER_DEFINED"
	}
	return core.EncodeObject(plain(m), m.Extra)
}

// UserDefinedOrDerivedEntityMetadata holds one of its variants. Only Raw is set when the type is newer than this SDK.
type UserDefinedOrDerivedEntityMetadata struct {
	DerivedEntityMetadata     *DerivedEntityMetadata
	UserDefinedEntityMetadata *UserDefinedEntityMetadata
	Raw                       json.RawMessage
}

func (m *UserDefinedOrDerivedEntityMetadata) UnmarshalJSON(data []byte) error {
	*m = UserDefinedOrDerivedEntityMetadata{Raw: append(json.RawMessage(nil), data...)}
	switch core.Tag(data, "origin") {
	case "DERIVED":
		return json.Unmarshal(data, &m.DerivedEntityMetadata)
	case "USER_DEFINED":
		return json.Unmarshal(data, &m.UserDefinedEntityMetadata)
	}
	return nil
}

func (m UserDefinedOrDerivedEntityMetadata) MarshalJSON() ([]byte, error) {
	switch {
	case m.DerivedEntityMetadata != nil:
		return json.Marshal(m.DerivedEntityMetadata)
	case m.UserDefinedEntityMetadata != nil:
		return json.Marshal(m.UserDefinedEntityMetadata)
	case m.Raw != nil:
		return m.Raw, nil
	}
	return []byte("null"), nil
}

// UserOrDerivedOrOrchestratedEntityMetadata holds one of its variants. Only Raw is set when the type is newer than this SDK.
type UserOrDerivedOrOrchestratedEntityMetadata struct {
	DerivedEntityMetadata      *DerivedEntityMetadata
	OrchestratedEntityMetadata *OrchestratedEntityMetadata
	UserDefinedEntityMetadata  *UserDefinedEntityMetadata
	Raw                        json.RawMessage
}

func (m *UserOrDerivedOrOrchestratedEntityMetadata) UnmarshalJSON(data []byte) error {
	*m = UserOrDerivedOrOrchestratedEntityMetadata{Raw: append(json.RawMessage(nil), data...)}
	switch core.Tag(data, "origin") {
	case "DERIVED":
		return json.Unmarshal(data, &m.DerivedEntityMetadata)
	case "ORCHESTRATED":
		return json.Unmarshal(data, &m.OrchestratedEntityMetadata)
	case "USER_DEFINED":
		return json.Unmarshal(data, &m.UserDefinedEntityMetadata)
	}
	return nil
}

func (m UserOrDerivedOrOrchestratedEntityMetadata) MarshalJSON() ([]byte, error) {
	switch {
	case m.DerivedEntityMetadata != nil:
		return json.Marshal(m.DerivedEntityMetadata)
	case m.OrchestratedEntityMetadata != nil:
		return json.Marshal(m.OrchestratedEntityMetadata)
	case m.UserDefinedEntityMetadata != nil:
		return json.Marshal(m.UserDefinedEntityMetadata)
	case m.Raw != nil:
		return m.Raw, nil
	}
	return []byte("null"), nil
}

// UserOrOrchestratedEntityMetadata holds one of its variants. Only Raw is set when the type is newer than this SDK.
type UserOrOrchestratedEntityMetadata struct {
	OrchestratedEntityMetadata *OrchestratedEntityMetadata
	UserDefinedEntityMetadata  *UserDefinedEntityMetadata
	Raw                        json.RawMessage
}

func (m *UserOrOrchestratedEntityMetadata) UnmarshalJSON(data []byte) error {
	*m = UserOrOrchestratedEntityMetadata{Raw: append(json.RawMessage(nil), data...)}
	switch core.Tag(data, "origin") {
	case "ORCHESTRATED":
		return json.Unmarshal(data, &m.OrchestratedEntityMetadata)
	case "USER_DEFINED":
		return json.Unmarshal(data, &m.UserDefinedEntityMetadata)
	}
	return nil
}

func (m UserOrOrchestratedEntityMetadata) MarshalJSON() ([]byte, error) {
	switch {
	case m.OrchestratedEntityMetadata != nil:
		return json.Marshal(m.OrchestratedEntityMetadata)
	case m.UserDefinedEntityMetadata != nil:
		return json.Marshal(m.UserDefinedEntityMetadata)
	case m.Raw != nil:
		return m.Raw, nil
	}
	return []byte("null"), nil
}

// UserOrSystemDefinedEntityMetadata holds one of its variants. Only Raw is set when the type is newer than this SDK.
type UserOrSystemDefinedEntityMetadata struct {
	SystemDefinedEntityMetadata *SystemDefinedEntityMetadata
	UserDefinedEntityMetadata   *UserDefinedEntityMetadata
	Raw                         json.RawMessage
}

func (m *UserOrSystemDefinedEntityMetadata) UnmarshalJSON(data []byte) error {
	*m = UserOrSystemDefinedEntityMetadata{Raw: append(json.RawMessage(nil), data...)}
	switch core.Tag(data, "origin") {
	case "SYSTEM_DEFINED":
		return json.Unmarshal(data, &m.SystemDefinedEntityMetadata)
	case "USER_DEFINED":
		return json.Unmarshal(data, &m.UserDefinedEntityMetadata)
	}
	return nil
}

func (m UserOrSystemDefinedEntityMetadata) MarshalJSON() ([]byte, error) {
	switch {
	case m.SystemDefinedEntityMetadata != nil:
		return json.Marshal(m.SystemDefinedEntityMetadata)
	case m.UserDefinedEntityMetadata != nil:
		return json.Marshal(m.UserDefinedEntityMetadata)
	case m.Raw != nil:
		return m.Raw, nil
	}
	return []byte("null"), nil
}

// UserOrSystemDefinedOrDerivedEntityMetadata holds one of its variants. Only Raw is set when the type is newer than this SDK.
type UserOrSystemDefinedOrDerivedEntityMetadata struct {
	DerivedEntityMetadata       *DerivedEntityMetadata
	SystemDefinedEntityMetadata *SystemDefinedEntityMetadata
	UserDefinedEntityMetadata   *UserDefinedEntityMetadata
	Raw                         json.RawMessage
}

func (m *UserOrSystemDefinedOrDerivedEntityMetadata) UnmarshalJSON(data []byte) error {
	*m = UserOrSystemDefinedOrDerivedEntityMetadata{Raw: append(json.RawMessage(nil), data...)}
	switch core.Tag(data, "origin") {
	case "DERIVED":
		return json.Unmarshal(data, &m.DerivedEntityMetadata)
	case "SYSTEM_DEFINED":
		return json.Unmarshal(data, &m.SystemDefinedEntityMetadata)
	case "USER_DEFINED":
		return json.Unmarshal(data, &m.UserDefinedEntityMetadata)
	}
	return nil
}

func (m UserOrSystemDefinedOrDerivedEntityMetadata) MarshalJSON() ([]byte, error) {
	switch {
	case m.DerivedEntityMetadata != nil:
		return json.Marshal(m.DerivedEntityMetadata)
	case m.SystemDefinedEntityMetadata != nil:
		return json.Marshal(m.SystemDefinedEntityMetadata)
	case m.UserDefinedEntityMetadata != nil:
		return json.Marshal(m.UserDefinedEntityMetadata)
	case m.Raw != nil:
		return m.Raw, nil
	}
	return []byte("null"), nil
}

// UserOrSystemDefinedOrOrchestratedEntityMetadata holds one of its variants. Only Raw is set when the type is newer than this SDK.
type UserOrSystemDefinedOrOrchestratedEntityMetadata struct {
	OrchestratedEntityMetadata  *OrchestratedEntityMetadata
	SystemDefinedEntityMetadata *SystemDefinedEntityMetadata
	UserDefinedEntityMetadata   *UserDefinedEntityMetadata
	Raw                         json.RawMessage
}

func (m *UserOrSystemDefinedOrOrchestratedEntityMetadata) UnmarshalJSON(data []byte) error {
	*m = UserOrSystemDefinedOrOrchestratedEntityMetadata{Raw: append(json.RawMessage(nil), data...)}
	switch core.Tag(data, "origin") {
	case "ORCHESTRATED":
		return json.Unmarshal(data, &m.OrchestratedEntityMetadata)
	case "SYSTEM_DEFINED":
		return json.Unmarshal(data, &m.SystemDefinedEntityMetadata)
	case "USER_DEFINED":
		return json.Unmarshal(data, &m.UserDefinedEntityMetadata)
	}
	return nil
}

func (m UserOrSystemDefinedOrOrchestratedEntityMetadata) MarshalJSON() ([]byte, error) {
	switch {
	case m.OrchestratedEntityMetadata != nil:
		return json.Marshal(m.OrchestratedEntityMetadata)
	case m.SystemDefinedEntityMetadata != nil:
		return json.Marshal(m.SystemDefinedEntityMetadata)
	case m.UserDefinedEntityMetadata != nil:
		return json.Marshal(m.UserDefinedEntityMetadata)
	case m.Raw != nil:
		return m.Raw, nil
	}
	return []byte("null"), nil
}

// VoucherCreationResult is an API object.
type VoucherCreationResult struct {
	Vouchers []HotspotVoucherDetails `json:"vouchers,omitzero"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *VoucherCreationResult) UnmarshalJSON(data []byte) error {
	type plain VoucherCreationResult
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m VoucherCreationResult) MarshalJSON() ([]byte, error) {
	type plain VoucherCreationResult
	return core.EncodeObject(plain(m), m.Extra)
}

// VoucherDeletionResults is an API object.
type VoucherDeletionResults struct {
	VouchersDeleted *int64 `json:"vouchersDeleted,omitzero"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *VoucherDeletionResults) UnmarshalJSON(data []byte) error {
	type plain VoucherDeletionResults
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m VoucherDeletionResults) MarshalJSON() ([]byte, error) {
	type plain VoucherDeletionResults
	return core.EncodeObject(plain(m), m.Extra)
}

// VpnClientAccessDetails holds one of its variants. Only Raw is set when the type is newer than this SDK.
type VpnClientAccessDetails struct {
	DefaultClientAccessDetails *DefaultClientAccessDetails
	Raw                        json.RawMessage
}

func (m *VpnClientAccessDetails) UnmarshalJSON(data []byte) error {
	*m = VpnClientAccessDetails{Raw: append(json.RawMessage(nil), data...)}
	switch core.Tag(data, "type") {
	case "DEFAULT":
		return json.Unmarshal(data, &m.DefaultClientAccessDetails)
	}
	return nil
}

func (m VpnClientAccessDetails) MarshalJSON() ([]byte, error) {
	switch {
	case m.DefaultClientAccessDetails != nil:
		return json.Marshal(m.DefaultClientAccessDetails)
	case m.Raw != nil:
		return m.Raw, nil
	}
	return []byte("null"), nil
}

// VpnClientAccessOverview holds one of its variants. Only Raw is set when the type is newer than this SDK.
type VpnClientAccessOverview struct {
	DefaultClientAccessOverview *DefaultClientAccessOverview
	Raw                         json.RawMessage
}

func (m *VpnClientAccessOverview) UnmarshalJSON(data []byte) error {
	*m = VpnClientAccessOverview{Raw: append(json.RawMessage(nil), data...)}
	switch core.Tag(data, "type") {
	case "DEFAULT":
		return json.Unmarshal(data, &m.DefaultClientAccessOverview)
	}
	return nil
}

func (m VpnClientAccessOverview) MarshalJSON() ([]byte, error) {
	switch {
	case m.DefaultClientAccessOverview != nil:
		return json.Marshal(m.DefaultClientAccessOverview)
	case m.Raw != nil:
		return m.Raw, nil
	}
	return []byte("null"), nil
}

// VpnClientConnectionDetails is an API object.
type VpnClientConnectionDetails struct {
	Access      VpnClientAccessDetails `json:"access"`
	ConnectedAt *string                `json:"connectedAt,omitzero"`
	ID          string                 `json:"id"`
	IPAddress   *string                `json:"ipAddress,omitzero"`
	Name        string                 `json:"name"`
	Type        string                 `json:"type"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *VpnClientConnectionDetails) UnmarshalJSON(data []byte) error {
	type plain VpnClientConnectionDetails
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m VpnClientConnectionDetails) MarshalJSON() ([]byte, error) {
	type plain VpnClientConnectionDetails
	if m.Type == "" {
		m.Type = "VPN"
	}
	return core.EncodeObject(plain(m), m.Extra)
}

// VpnClientConnectionOverview is an API object.
type VpnClientConnectionOverview struct {
	Access      VpnClientAccessOverview `json:"access"`
	ConnectedAt *string                 `json:"connectedAt,omitzero"`
	ID          string                  `json:"id"`
	IPAddress   *string                 `json:"ipAddress,omitzero"`
	Name        string                  `json:"name"`
	Type        string                  `json:"type"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *VpnClientConnectionOverview) UnmarshalJSON(data []byte) error {
	type plain VpnClientConnectionOverview
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m VpnClientConnectionOverview) MarshalJSON() ([]byte, error) {
	type plain VpnClientConnectionOverview
	if m.Type == "" {
		m.Type = "VPN"
	}
	return core.EncodeObject(plain(m), m.Extra)
}

// VpnServerOverview holds one of its variants. Only Raw is set when the type is newer than this SDK.
type VpnServerOverview struct {
	L2TpServerOverview      *L2TpServerOverview
	OpenVpnServerOverview   *OpenVpnServerOverview
	PptpServerOverview      *PptpServerOverview
	UidVpnServerOverview    *UidVpnServerOverview
	WireguardServerOverview *WireguardServerOverview
	Raw                     json.RawMessage
}

func (m *VpnServerOverview) UnmarshalJSON(data []byte) error {
	*m = VpnServerOverview{Raw: append(json.RawMessage(nil), data...)}
	switch core.Tag(data, "type") {
	case "L2TP":
		return json.Unmarshal(data, &m.L2TpServerOverview)
	case "OPENVPN":
		return json.Unmarshal(data, &m.OpenVpnServerOverview)
	case "PPTP":
		return json.Unmarshal(data, &m.PptpServerOverview)
	case "UID":
		return json.Unmarshal(data, &m.UidVpnServerOverview)
	case "WIREGUARD":
		return json.Unmarshal(data, &m.WireguardServerOverview)
	}
	return nil
}

func (m VpnServerOverview) MarshalJSON() ([]byte, error) {
	switch {
	case m.L2TpServerOverview != nil:
		return json.Marshal(m.L2TpServerOverview)
	case m.OpenVpnServerOverview != nil:
		return json.Marshal(m.OpenVpnServerOverview)
	case m.PptpServerOverview != nil:
		return json.Marshal(m.PptpServerOverview)
	case m.UidVpnServerOverview != nil:
		return json.Marshal(m.UidVpnServerOverview)
	case m.WireguardServerOverview != nil:
		return json.Marshal(m.WireguardServerOverview)
	case m.Raw != nil:
		return m.Raw, nil
	}
	return []byte("null"), nil
}

// VpnServerOverviewPage is an API object.
type VpnServerOverviewPage struct {
	Count      int64               `json:"count"`
	Data       []VpnServerOverview `json:"data"`
	Limit      int64               `json:"limit"`
	Offset     int64               `json:"offset"`
	TotalCount int64               `json:"totalCount"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *VpnServerOverviewPage) UnmarshalJSON(data []byte) error {
	type plain VpnServerOverviewPage
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m VpnServerOverviewPage) MarshalJSON() ([]byte, error) {
	type plain VpnServerOverviewPage
	return core.EncodeObject(plain(m), m.Extra)
}

// WanNatOutboundConfiguration holds one of its variants. Only Raw is set when the type is newer than this SDK.
type WanNatOutboundConfiguration struct {
	NatOutboundAutoConfiguration   *NatOutboundAutoConfiguration
	NatOutboundStaticConfiguration *NatOutboundStaticConfiguration
	Raw                            json.RawMessage
}

func (m *WanNatOutboundConfiguration) UnmarshalJSON(data []byte) error {
	*m = WanNatOutboundConfiguration{Raw: append(json.RawMessage(nil), data...)}
	switch core.Tag(data, "type") {
	case "AUTO":
		return json.Unmarshal(data, &m.NatOutboundAutoConfiguration)
	case "STATIC":
		return json.Unmarshal(data, &m.NatOutboundStaticConfiguration)
	}
	return nil
}

func (m WanNatOutboundConfiguration) MarshalJSON() ([]byte, error) {
	switch {
	case m.NatOutboundAutoConfiguration != nil:
		return json.Marshal(m.NatOutboundAutoConfiguration)
	case m.NatOutboundStaticConfiguration != nil:
		return json.Marshal(m.NatOutboundStaticConfiguration)
	case m.Raw != nil:
		return m.Raw, nil
	}
	return []byte("null"), nil
}

// WanOverview is an API object.
type WanOverview struct {
	ID   string `json:"id"`
	Name string `json:"name"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *WanOverview) UnmarshalJSON(data []byte) error {
	type plain WanOverview
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m WanOverview) MarshalJSON() ([]byte, error) {
	type plain WanOverview
	return core.EncodeObject(plain(m), m.Extra)
}

// WanOverviewPage is an API object.
type WanOverviewPage struct {
	Count      int64         `json:"count"`
	Data       []WanOverview `json:"data"`
	Limit      int64         `json:"limit"`
	Offset     int64         `json:"offset"`
	TotalCount int64         `json:"totalCount"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *WanOverviewPage) UnmarshalJSON(data []byte) error {
	type plain WanOverviewPage
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m WanOverviewPage) MarshalJSON() ([]byte, error) {
	type plain WanOverviewPage
	return core.EncodeObject(plain(m), m.Extra)
}

// WifiBasicDataRateConfiguration is an API object.
type WifiBasicDataRateConfiguration struct {
	N24 WifiBasicDataRateConfigurationN2N4 `json:"2.4"`
	N5  WifiBasicDataRateConfigurationN5   `json:"5"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *WifiBasicDataRateConfiguration) UnmarshalJSON(data []byte) error {
	type plain WifiBasicDataRateConfiguration
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m WifiBasicDataRateConfiguration) MarshalJSON() ([]byte, error) {
	type plain WifiBasicDataRateConfiguration
	return core.EncodeObject(plain(m), m.Extra)
}

// WifiBasicDataRateConfigurationN2N4 lists the known values. Newer values are kept as they are.
type WifiBasicDataRateConfigurationN2N4 string

const (
	WifiBasicDataRateConfigurationN2N4N1000  WifiBasicDataRateConfigurationN2N4 = "1000"
	WifiBasicDataRateConfigurationN2N4N2000  WifiBasicDataRateConfigurationN2N4 = "2000"
	WifiBasicDataRateConfigurationN2N4N5500  WifiBasicDataRateConfigurationN2N4 = "5500"
	WifiBasicDataRateConfigurationN2N4N6000  WifiBasicDataRateConfigurationN2N4 = "6000"
	WifiBasicDataRateConfigurationN2N4N9000  WifiBasicDataRateConfigurationN2N4 = "9000"
	WifiBasicDataRateConfigurationN2N4N11000 WifiBasicDataRateConfigurationN2N4 = "11000"
	WifiBasicDataRateConfigurationN2N4N12000 WifiBasicDataRateConfigurationN2N4 = "12000"
	WifiBasicDataRateConfigurationN2N4N24000 WifiBasicDataRateConfigurationN2N4 = "24000"
)

// WifiBasicDataRateConfigurationN5 lists the known values. Newer values are kept as they are.
type WifiBasicDataRateConfigurationN5 string

const (
	WifiBasicDataRateConfigurationN5N6000  WifiBasicDataRateConfigurationN5 = "6000"
	WifiBasicDataRateConfigurationN5N9000  WifiBasicDataRateConfigurationN5 = "9000"
	WifiBasicDataRateConfigurationN5N12000 WifiBasicDataRateConfigurationN5 = "12000"
	WifiBasicDataRateConfigurationN5N24000 WifiBasicDataRateConfigurationN5 = "24000"
)

// WifiBlackoutScheduleConfigurationPerAllDay is an API object.
type WifiBlackoutScheduleConfigurationPerAllDay struct {
	Day  BlackoutScheduleConfigurationPerDayDay `json:"day"`
	Type string                                 `json:"type"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *WifiBlackoutScheduleConfigurationPerAllDay) UnmarshalJSON(data []byte) error {
	type plain WifiBlackoutScheduleConfigurationPerAllDay
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m WifiBlackoutScheduleConfigurationPerAllDay) MarshalJSON() ([]byte, error) {
	type plain WifiBlackoutScheduleConfigurationPerAllDay
	if m.Type == "" {
		m.Type = "ALL_DAY"
	}
	return core.EncodeObject(plain(m), m.Extra)
}

// WifiBlackoutScheduleConfigurationPerDayWithTimeRange is an API object.
type WifiBlackoutScheduleConfigurationPerDayWithTimeRange struct {
	Day        BlackoutScheduleConfigurationPerDayDay       `json:"day"`
	TimeRanges []WifiBlackoutScheduleConfigurationTimeRange `json:"timeRanges"`
	Type       string                                       `json:"type"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *WifiBlackoutScheduleConfigurationPerDayWithTimeRange) UnmarshalJSON(data []byte) error {
	type plain WifiBlackoutScheduleConfigurationPerDayWithTimeRange
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m WifiBlackoutScheduleConfigurationPerDayWithTimeRange) MarshalJSON() ([]byte, error) {
	type plain WifiBlackoutScheduleConfigurationPerDayWithTimeRange
	if m.Type == "" {
		m.Type = "TIME_RANGE"
	}
	return core.EncodeObject(plain(m), m.Extra)
}

// WifiBlackoutScheduleConfigurationTimeRange is an API object.
type WifiBlackoutScheduleConfigurationTimeRange struct {
	EndTime   string `json:"endTime"`
	StartTime string `json:"startTime"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *WifiBlackoutScheduleConfigurationTimeRange) UnmarshalJSON(data []byte) error {
	type plain WifiBlackoutScheduleConfigurationTimeRange
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m WifiBlackoutScheduleConfigurationTimeRange) MarshalJSON() ([]byte, error) {
	type plain WifiBlackoutScheduleConfigurationTimeRange
	return core.EncodeObject(plain(m), m.Extra)
}

// WifiBroadcastCreateOrUpdate holds one of its variants. Only Raw is set when the type is newer than this SDK.
type WifiBroadcastCreateOrUpdate struct {
	IotOptimizedWifiBroadcastCreateUpdate *IotOptimizedWifiBroadcastCreateUpdate
	StandardWifiBroadcastCreateUpdate     *StandardWifiBroadcastCreateUpdate
	Raw                                   json.RawMessage
}

func (m *WifiBroadcastCreateOrUpdate) UnmarshalJSON(data []byte) error {
	*m = WifiBroadcastCreateOrUpdate{Raw: append(json.RawMessage(nil), data...)}
	switch core.Tag(data, "type") {
	case "IOT_OPTIMIZED":
		return json.Unmarshal(data, &m.IotOptimizedWifiBroadcastCreateUpdate)
	case "STANDARD":
		return json.Unmarshal(data, &m.StandardWifiBroadcastCreateUpdate)
	}
	return nil
}

func (m WifiBroadcastCreateOrUpdate) MarshalJSON() ([]byte, error) {
	switch {
	case m.IotOptimizedWifiBroadcastCreateUpdate != nil:
		return json.Marshal(m.IotOptimizedWifiBroadcastCreateUpdate)
	case m.StandardWifiBroadcastCreateUpdate != nil:
		return json.Marshal(m.StandardWifiBroadcastCreateUpdate)
	case m.Raw != nil:
		return m.Raw, nil
	}
	return []byte("null"), nil
}

// WifiBroadcastDetails holds one of its variants. Only Raw is set when the type is newer than this SDK.
type WifiBroadcastDetails struct {
	IotOptimizedWifiBroadcastDetail *IotOptimizedWifiBroadcastDetail
	StandardWifiBroadcastDetail     *StandardWifiBroadcastDetail
	Raw                             json.RawMessage
}

func (m *WifiBroadcastDetails) UnmarshalJSON(data []byte) error {
	*m = WifiBroadcastDetails{Raw: append(json.RawMessage(nil), data...)}
	switch core.Tag(data, "type") {
	case "IOT_OPTIMIZED":
		return json.Unmarshal(data, &m.IotOptimizedWifiBroadcastDetail)
	case "STANDARD":
		return json.Unmarshal(data, &m.StandardWifiBroadcastDetail)
	}
	return nil
}

func (m WifiBroadcastDetails) MarshalJSON() ([]byte, error) {
	switch {
	case m.IotOptimizedWifiBroadcastDetail != nil:
		return json.Marshal(m.IotOptimizedWifiBroadcastDetail)
	case m.StandardWifiBroadcastDetail != nil:
		return json.Marshal(m.StandardWifiBroadcastDetail)
	case m.Raw != nil:
		return m.Raw, nil
	}
	return []byte("null"), nil
}

// WifiBroadcastOverview holds one of its variants. Only Raw is set when the type is newer than this SDK.
type WifiBroadcastOverview struct {
	IotOptimizedWifiBroadcastOverview *IotOptimizedWifiBroadcastOverview
	StandardWifiBroadcastOverview     *StandardWifiBroadcastOverview
	Raw                               json.RawMessage
}

func (m *WifiBroadcastOverview) UnmarshalJSON(data []byte) error {
	*m = WifiBroadcastOverview{Raw: append(json.RawMessage(nil), data...)}
	switch core.Tag(data, "type") {
	case "IOT_OPTIMIZED":
		return json.Unmarshal(data, &m.IotOptimizedWifiBroadcastOverview)
	case "STANDARD":
		return json.Unmarshal(data, &m.StandardWifiBroadcastOverview)
	}
	return nil
}

func (m WifiBroadcastOverview) MarshalJSON() ([]byte, error) {
	switch {
	case m.IotOptimizedWifiBroadcastOverview != nil:
		return json.Marshal(m.IotOptimizedWifiBroadcastOverview)
	case m.StandardWifiBroadcastOverview != nil:
		return json.Marshal(m.StandardWifiBroadcastOverview)
	case m.Raw != nil:
		return m.Raw, nil
	}
	return []byte("null"), nil
}

// WifiBroadcastPage is an API object.
type WifiBroadcastPage struct {
	Count      int64                   `json:"count"`
	Data       []WifiBroadcastOverview `json:"data"`
	Limit      int64                   `json:"limit"`
	Offset     int64                   `json:"offset"`
	TotalCount int64                   `json:"totalCount"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *WifiBroadcastPage) UnmarshalJSON(data []byte) error {
	type plain WifiBroadcastPage
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m WifiBroadcastPage) MarshalJSON() ([]byte, error) {
	type plain WifiBroadcastPage
	return core.EncodeObject(plain(m), m.Extra)
}

// WifiCaptivePortalConfigurationDetail is an API object.
type WifiCaptivePortalConfigurationDetail struct {
	Type string `json:"type"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *WifiCaptivePortalConfigurationDetail) UnmarshalJSON(data []byte) error {
	type plain WifiCaptivePortalConfigurationDetail
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m WifiCaptivePortalConfigurationDetail) MarshalJSON() ([]byte, error) {
	type plain WifiCaptivePortalConfigurationDetail
	if m.Type == "" {
		m.Type = "CAPTIVE_PORTAL"
	}
	return core.EncodeObject(plain(m), m.Extra)
}

// WifiClientFilteringPolicy is an API object.
type WifiClientFilteringPolicy struct {
	Action           WifiClientFilteringPolicyAction `json:"action"`
	MacAddressFilter []string                        `json:"macAddressFilter"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *WifiClientFilteringPolicy) UnmarshalJSON(data []byte) error {
	type plain WifiClientFilteringPolicy
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m WifiClientFilteringPolicy) MarshalJSON() ([]byte, error) {
	type plain WifiClientFilteringPolicy
	return core.EncodeObject(plain(m), m.Extra)
}

// WifiClientFilteringPolicyAction lists the known values. Newer values are kept as they are.
type WifiClientFilteringPolicyAction string

const (
	WifiClientFilteringPolicyActionAllow WifiClientFilteringPolicyAction = "ALLOW"
	WifiClientFilteringPolicyActionBlock WifiClientFilteringPolicyAction = "BLOCK"
)

// WifiDerivedNasID is an API object.
type WifiDerivedNasID struct {
	Source WifiDerivedNasIDSource `json:"source"`
	Type   string                 `json:"type"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *WifiDerivedNasID) UnmarshalJSON(data []byte) error {
	type plain WifiDerivedNasID
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m WifiDerivedNasID) MarshalJSON() ([]byte, error) {
	type plain WifiDerivedNasID
	if m.Type == "" {
		m.Type = "DERIVED"
	}
	return core.EncodeObject(plain(m), m.Extra)
}

// WifiDerivedNasIDSource lists the known values. Newer values are kept as they are.
type WifiDerivedNasIDSource string

const (
	WifiDerivedNasIDSourceDeviceMacAddress WifiDerivedNasIDSource = "DEVICE_MAC_ADDRESS"
	WifiDerivedNasIDSourceDeviceName       WifiDerivedNasIDSource = "DEVICE_NAME"
	WifiDerivedNasIDSourceSiteName         WifiDerivedNasIDSource = "SITE_NAME"
	WifiDerivedNasIDSourceBssid            WifiDerivedNasIDSource = "BSSID"
)

// WifiDeviceTagsFilter is an API object.
type WifiDeviceTagsFilter struct {
	DeviceTagIDs []string `json:"deviceTagIds"`
	Type         string   `json:"type"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *WifiDeviceTagsFilter) UnmarshalJSON(data []byte) error {
	type plain WifiDeviceTagsFilter
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m WifiDeviceTagsFilter) MarshalJSON() ([]byte, error) {
	type plain WifiDeviceTagsFilter
	if m.Type == "" {
		m.Type = "DEVICE_TAGS"
	}
	return core.EncodeObject(plain(m), m.Extra)
}

// WifiDevicesFilter is an API object.
type WifiDevicesFilter struct {
	DeviceIDs []string `json:"deviceIds"`
	Type      string   `json:"type"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *WifiDevicesFilter) UnmarshalJSON(data []byte) error {
	type plain WifiDevicesFilter
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m WifiDevicesFilter) MarshalJSON() ([]byte, error) {
	type plain WifiDevicesFilter
	if m.Type == "" {
		m.Type = "DEVICES"
	}
	return core.EncodeObject(plain(m), m.Extra)
}

// WifiDnsAssistanceAutoConfiguration is an API object.
type WifiDnsAssistanceAutoConfiguration struct {
	Mode string `json:"mode"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *WifiDnsAssistanceAutoConfiguration) UnmarshalJSON(data []byte) error {
	type plain WifiDnsAssistanceAutoConfiguration
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m WifiDnsAssistanceAutoConfiguration) MarshalJSON() ([]byte, error) {
	type plain WifiDnsAssistanceAutoConfiguration
	if m.Mode == "" {
		m.Mode = "AUTO"
	}
	return core.EncodeObject(plain(m), m.Extra)
}

// WifiDnsAssistanceManualConfiguration is an API object.
type WifiDnsAssistanceManualConfiguration struct {
	Mode    string   `json:"mode"`
	Servers []string `json:"servers"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *WifiDnsAssistanceManualConfiguration) UnmarshalJSON(data []byte) error {
	type plain WifiDnsAssistanceManualConfiguration
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m WifiDnsAssistanceManualConfiguration) MarshalJSON() ([]byte, error) {
	type plain WifiDnsAssistanceManualConfiguration
	if m.Mode == "" {
		m.Mode = "MANUAL"
	}
	return core.EncodeObject(plain(m), m.Extra)
}

// WifiDtimPeriodConfiguration is an API object.
type WifiDtimPeriodConfiguration struct {
	N24 int64 `json:"2.4"`
	N5  int64 `json:"5"`
	N6  int64 `json:"6"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *WifiDtimPeriodConfiguration) UnmarshalJSON(data []byte) error {
	type plain WifiDtimPeriodConfiguration
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m WifiDtimPeriodConfiguration) MarshalJSON() ([]byte, error) {
	type plain WifiDtimPeriodConfiguration
	return core.EncodeObject(plain(m), m.Extra)
}

// WifiEnterpriseRadiusConfiguration is an API object.
type WifiEnterpriseRadiusConfiguration struct {
	MacAuthenticationConfiguration *WifiRadiusMacAuthenticationConfiguration `json:"macAuthenticationConfiguration,omitzero"`
	NasID                          WifiRadiusNasIDConfiguration              `json:"nasId"`
	ProfileID                      string                                    `json:"profileId"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *WifiEnterpriseRadiusConfiguration) UnmarshalJSON(data []byte) error {
	type plain WifiEnterpriseRadiusConfiguration
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m WifiEnterpriseRadiusConfiguration) MarshalJSON() ([]byte, error) {
	type plain WifiEnterpriseRadiusConfiguration
	return core.EncodeObject(plain(m), m.Extra)
}

// WifiHandoffSuggestionsConfiguration is an API object.
type WifiHandoffSuggestionsConfiguration struct {
	Band5GHzRssiThreshold *int64 `json:"band5GHzRssiThreshold,omitzero"`
	Band6GHzRssiThreshold *int64 `json:"band6GHzRssiThreshold,omitzero"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *WifiHandoffSuggestionsConfiguration) UnmarshalJSON(data []byte) error {
	type plain WifiHandoffSuggestionsConfiguration
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m WifiHandoffSuggestionsConfiguration) MarshalJSON() ([]byte, error) {
	type plain WifiHandoffSuggestionsConfiguration
	return core.EncodeObject(plain(m), m.Extra)
}

// WifiHotspotConfiguration holds one of its variants. Only Raw is set when the type is newer than this SDK.
type WifiHotspotConfiguration struct {
	WifiCaptivePortalConfigurationDetail *WifiCaptivePortalConfigurationDetail
	WifiPasspointConfigurationDetail     *WifiPasspointConfigurationDetail
	Raw                                  json.RawMessage
}

func (m *WifiHotspotConfiguration) UnmarshalJSON(data []byte) error {
	*m = WifiHotspotConfiguration{Raw: append(json.RawMessage(nil), data...)}
	switch core.Tag(data, "type") {
	case "CAPTIVE_PORTAL":
		return json.Unmarshal(data, &m.WifiCaptivePortalConfigurationDetail)
	case "PASSPOINT":
		return json.Unmarshal(data, &m.WifiPasspointConfigurationDetail)
	}
	return nil
}

func (m WifiHotspotConfiguration) MarshalJSON() ([]byte, error) {
	switch {
	case m.WifiCaptivePortalConfigurationDetail != nil:
		return json.Marshal(m.WifiCaptivePortalConfigurationDetail)
	case m.WifiPasspointConfigurationDetail != nil:
		return json.Marshal(m.WifiPasspointConfigurationDetail)
	case m.Raw != nil:
		return m.Raw, nil
	}
	return []byte("null"), nil
}

// WifiHotspotConfigurationOverview is an API object.
type WifiHotspotConfigurationOverview struct {
	Type WifiHotspotConfigurationOverviewType `json:"type"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *WifiHotspotConfigurationOverview) UnmarshalJSON(data []byte) error {
	type plain WifiHotspotConfigurationOverview
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m WifiHotspotConfigurationOverview) MarshalJSON() ([]byte, error) {
	type plain WifiHotspotConfigurationOverview
	return core.EncodeObject(plain(m), m.Extra)
}

// WifiHotspotConfigurationOverviewType lists the known values. Newer values are kept as they are.
type WifiHotspotConfigurationOverviewType string

const (
	WifiHotspotConfigurationOverviewTypeCaptivePortal WifiHotspotConfigurationOverviewType = "CAPTIVE_PORTAL"
	WifiHotspotConfigurationOverviewTypePasspoint     WifiHotspotConfigurationOverviewType = "PASSPOINT"
)

// WifiMdnsProxyAllowPolicy is an API object.
type WifiMdnsProxyAllowPolicy struct {
	Action             string                    `json:"action"`
	BridgingNetworkIDs []string                  `json:"bridgingNetworkIds,omitzero"`
	DeviceFilter       *BroadcastingDeviceFilter `json:"deviceFilter,omitzero"`
	ServiceFilter      []MDnsService             `json:"serviceFilter,omitzero"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *WifiMdnsProxyAllowPolicy) UnmarshalJSON(data []byte) error {
	type plain WifiMdnsProxyAllowPolicy
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m WifiMdnsProxyAllowPolicy) MarshalJSON() ([]byte, error) {
	type plain WifiMdnsProxyAllowPolicy
	if m.Action == "" {
		m.Action = "ALLOW"
	}
	return core.EncodeObject(plain(m), m.Extra)
}

// WifiMdnsProxyAutoConfiguration is an API object.
type WifiMdnsProxyAutoConfiguration struct {
	Mode string `json:"mode"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *WifiMdnsProxyAutoConfiguration) UnmarshalJSON(data []byte) error {
	type plain WifiMdnsProxyAutoConfiguration
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m WifiMdnsProxyAutoConfiguration) MarshalJSON() ([]byte, error) {
	type plain WifiMdnsProxyAutoConfiguration
	if m.Mode == "" {
		m.Mode = "AUTO"
	}
	return core.EncodeObject(plain(m), m.Extra)
}

// WifiMdnsProxyBlockPolicy is an API object.
type WifiMdnsProxyBlockPolicy struct {
	Action       string                    `json:"action"`
	DeviceFilter *BroadcastingDeviceFilter `json:"deviceFilter,omitzero"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *WifiMdnsProxyBlockPolicy) UnmarshalJSON(data []byte) error {
	type plain WifiMdnsProxyBlockPolicy
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m WifiMdnsProxyBlockPolicy) MarshalJSON() ([]byte, error) {
	type plain WifiMdnsProxyBlockPolicy
	if m.Action == "" {
		m.Action = "BLOCK"
	}
	return core.EncodeObject(plain(m), m.Extra)
}

// WifiMdnsProxyCustomConfiguration is an API object.
type WifiMdnsProxyCustomConfiguration struct {
	Mode     string            `json:"mode"`
	Policies []MDnsProxyPolicy `json:"policies"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *WifiMdnsProxyCustomConfiguration) UnmarshalJSON(data []byte) error {
	type plain WifiMdnsProxyCustomConfiguration
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m WifiMdnsProxyCustomConfiguration) MarshalJSON() ([]byte, error) {
	type plain WifiMdnsProxyCustomConfiguration
	if m.Mode == "" {
		m.Mode = "CUSTOM"
	}
	return core.EncodeObject(plain(m), m.Extra)
}

// WifiMdnsProxyCustomService is an API object.
type WifiMdnsProxyCustomService struct {
	Name       string `json:"name"`
	Type       string `json:"type"`
	TypeDomain string `json:"typeDomain"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *WifiMdnsProxyCustomService) UnmarshalJSON(data []byte) error {
	type plain WifiMdnsProxyCustomService
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m WifiMdnsProxyCustomService) MarshalJSON() ([]byte, error) {
	type plain WifiMdnsProxyCustomService
	if m.Type == "" {
		m.Type = "CUSTOM"
	}
	return core.EncodeObject(plain(m), m.Extra)
}

// WifiMdnsProxyPredefinedService is an API object.
type WifiMdnsProxyPredefinedService struct {
	Name WifiMdnsProxyPredefinedServiceName `json:"name"`
	Type string                             `json:"type"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *WifiMdnsProxyPredefinedService) UnmarshalJSON(data []byte) error {
	type plain WifiMdnsProxyPredefinedService
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m WifiMdnsProxyPredefinedService) MarshalJSON() ([]byte, error) {
	type plain WifiMdnsProxyPredefinedService
	if m.Type == "" {
		m.Type = "PREDEFINED"
	}
	return core.EncodeObject(plain(m), m.Extra)
}

// WifiMdnsProxyPredefinedServiceName lists the known values. Newer values are kept as they are.
type WifiMdnsProxyPredefinedServiceName string

const (
	WifiMdnsProxyPredefinedServiceNameAmazonDevices           WifiMdnsProxyPredefinedServiceName = "AMAZON_DEVICES"
	WifiMdnsProxyPredefinedServiceNameAndroidTvRemote         WifiMdnsProxyPredefinedServiceName = "ANDROID_TV_REMOTE"
	WifiMdnsProxyPredefinedServiceNameAppleAirDrop            WifiMdnsProxyPredefinedServiceName = "APPLE_AIR_DROP"
	WifiMdnsProxyPredefinedServiceNameAppleAirPlay            WifiMdnsProxyPredefinedServiceName = "APPLE_AIR_PLAY"
	WifiMdnsProxyPredefinedServiceNameAppleFileSharing        WifiMdnsProxyPredefinedServiceName = "APPLE_FILE_SHARING"
	WifiMdnsProxyPredefinedServiceNameAppleIchat              WifiMdnsProxyPredefinedServiceName = "APPLE_ICHAT"
	WifiMdnsProxyPredefinedServiceNameAppleItunes             WifiMdnsProxyPredefinedServiceName = "APPLE_ITUNES"
	WifiMdnsProxyPredefinedServiceNameAqara                   WifiMdnsProxyPredefinedServiceName = "AQARA"
	WifiMdnsProxyPredefinedServiceNameBose                    WifiMdnsProxyPredefinedServiceName = "BOSE"
	WifiMdnsProxyPredefinedServiceNameDnsServiceDiscovery     WifiMdnsProxyPredefinedServiceName = "DNS_SERVICE_DISCOVERY"
	WifiMdnsProxyPredefinedServiceNameFtpServers              WifiMdnsProxyPredefinedServiceName = "FTP_SERVERS"
	WifiMdnsProxyPredefinedServiceNameGoogleChromecast        WifiMdnsProxyPredefinedServiceName = "GOOGLE_CHROMECAST"
	WifiMdnsProxyPredefinedServiceNameHomekit                 WifiMdnsProxyPredefinedServiceName = "HOMEKIT"
	WifiMdnsProxyPredefinedServiceNameMatterNetwork           WifiMdnsProxyPredefinedServiceName = "MATTER_NETWORK"
	WifiMdnsProxyPredefinedServiceNamePhilipsHue              WifiMdnsProxyPredefinedServiceName = "PHILIPS_HUE"
	WifiMdnsProxyPredefinedServiceNamePrinters                WifiMdnsProxyPredefinedServiceName = "PRINTERS"
	WifiMdnsProxyPredefinedServiceNameRoku                    WifiMdnsProxyPredefinedServiceName = "ROKU"
	WifiMdnsProxyPredefinedServiceNameScanners                WifiMdnsProxyPredefinedServiceName = "SCANNERS"
	WifiMdnsProxyPredefinedServiceNameShelly                  WifiMdnsProxyPredefinedServiceName = "SHELLY"
	WifiMdnsProxyPredefinedServiceNameSonos                   WifiMdnsProxyPredefinedServiceName = "SONOS"
	WifiMdnsProxyPredefinedServiceNameSpotifyConnect          WifiMdnsProxyPredefinedServiceName = "SPOTIFY_CONNECT"
	WifiMdnsProxyPredefinedServiceNameSshServers              WifiMdnsProxyPredefinedServiceName = "SSH_SERVERS"
	WifiMdnsProxyPredefinedServiceNameTimeCapsule             WifiMdnsProxyPredefinedServiceName = "TIME_CAPSULE"
	WifiMdnsProxyPredefinedServiceNameWebServers              WifiMdnsProxyPredefinedServiceName = "WEB_SERVERS"
	WifiMdnsProxyPredefinedServiceNameWindowsFileSharingSamba WifiMdnsProxyPredefinedServiceName = "WINDOWS_FILE_SHARING_SAMBA"
)

// WifiMulticastFilteringAllowPolicy is an API object.
type WifiMulticastFilteringAllowPolicy struct {
	Action                 string   `json:"action"`
	SourceMacAddressFilter []string `json:"sourceMacAddressFilter"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *WifiMulticastFilteringAllowPolicy) UnmarshalJSON(data []byte) error {
	type plain WifiMulticastFilteringAllowPolicy
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m WifiMulticastFilteringAllowPolicy) MarshalJSON() ([]byte, error) {
	type plain WifiMulticastFilteringAllowPolicy
	if m.Action == "" {
		m.Action = "ALLOW"
	}
	return core.EncodeObject(plain(m), m.Extra)
}

// WifiMulticastFilteringBlockPolicy is an API object.
type WifiMulticastFilteringBlockPolicy struct {
	Action string `json:"action"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *WifiMulticastFilteringBlockPolicy) UnmarshalJSON(data []byte) error {
	type plain WifiMulticastFilteringBlockPolicy
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m WifiMulticastFilteringBlockPolicy) MarshalJSON() ([]byte, error) {
	type plain WifiMulticastFilteringBlockPolicy
	if m.Action == "" {
		m.Action = "BLOCK"
	}
	return core.EncodeObject(plain(m), m.Extra)
}

// WifiNativeNetwork is an API object.
type WifiNativeNetwork struct {
	Type string `json:"type"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *WifiNativeNetwork) UnmarshalJSON(data []byte) error {
	type plain WifiNativeNetwork
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m WifiNativeNetwork) MarshalJSON() ([]byte, error) {
	type plain WifiNativeNetwork
	if m.Type == "" {
		m.Type = "NATIVE"
	}
	return core.EncodeObject(plain(m), m.Extra)
}

// WifiNetworkReference holds one of its variants. Only Raw is set when the type is newer than this SDK.
type WifiNetworkReference struct {
	WifiNativeNetwork   *WifiNativeNetwork
	WifiSpecificNetwork *WifiSpecificNetwork
	Raw                 json.RawMessage
}

func (m *WifiNetworkReference) UnmarshalJSON(data []byte) error {
	*m = WifiNetworkReference{Raw: append(json.RawMessage(nil), data...)}
	switch core.Tag(data, "type") {
	case "NATIVE":
		return json.Unmarshal(data, &m.WifiNativeNetwork)
	case "SPECIFIC":
		return json.Unmarshal(data, &m.WifiSpecificNetwork)
	}
	return nil
}

func (m WifiNetworkReference) MarshalJSON() ([]byte, error) {
	switch {
	case m.WifiNativeNetwork != nil:
		return json.Marshal(m.WifiNativeNetwork)
	case m.WifiSpecificNetwork != nil:
		return json.Marshal(m.WifiSpecificNetwork)
	case m.Raw != nil:
		return m.Raw, nil
	}
	return []byte("null"), nil
}

// WifiNonEnterpriseRadiusConfiguration is an API object.
type WifiNonEnterpriseRadiusConfiguration struct {
	MacAuthenticationConfiguration WifiRadiusMacAuthenticationConfiguration `json:"macAuthenticationConfiguration"`
	NasID                          WifiRadiusNasIDConfiguration             `json:"nasId"`
	ProfileID                      string                                   `json:"profileId"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *WifiNonEnterpriseRadiusConfiguration) UnmarshalJSON(data []byte) error {
	type plain WifiNonEnterpriseRadiusConfiguration
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m WifiNonEnterpriseRadiusConfiguration) MarshalJSON() ([]byte, error) {
	type plain WifiNonEnterpriseRadiusConfiguration
	return core.EncodeObject(plain(m), m.Extra)
}

// WifiOpenSecurityConfigurationDetail is an API object.
type WifiOpenSecurityConfigurationDetail struct {
	Encryption          *WifiOpenSecurityConfigurationDetailEncryption `json:"encryption,omitzero"`
	RadiusConfiguration *WifiNonEnterpriseRadiusConfiguration          `json:"radiusConfiguration,omitzero"`
	Type                string                                         `json:"type"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *WifiOpenSecurityConfigurationDetail) UnmarshalJSON(data []byte) error {
	type plain WifiOpenSecurityConfigurationDetail
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m WifiOpenSecurityConfigurationDetail) MarshalJSON() ([]byte, error) {
	type plain WifiOpenSecurityConfigurationDetail
	if m.Type == "" {
		m.Type = "OPEN"
	}
	return core.EncodeObject(plain(m), m.Extra)
}

// WifiOpenSecurityConfigurationDetailEncryption lists the known values. Newer values are kept as they are.
type WifiOpenSecurityConfigurationDetailEncryption string

const (
	WifiOpenSecurityConfigurationDetailEncryptionEnhancedOpen               WifiOpenSecurityConfigurationDetailEncryption = "ENHANCED_OPEN"
	WifiOpenSecurityConfigurationDetailEncryptionEnhancedOpenWithTransition WifiOpenSecurityConfigurationDetailEncryption = "ENHANCED_OPEN_WITH_TRANSITION"
)

// WifiOpenSecurityConfigurationOverview is an API object.
type WifiOpenSecurityConfigurationOverview struct {
	Type string `json:"type"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *WifiOpenSecurityConfigurationOverview) UnmarshalJSON(data []byte) error {
	type plain WifiOpenSecurityConfigurationOverview
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m WifiOpenSecurityConfigurationOverview) MarshalJSON() ([]byte, error) {
	type plain WifiOpenSecurityConfigurationOverview
	if m.Type == "" {
		m.Type = "OPEN"
	}
	return core.EncodeObject(plain(m), m.Extra)
}

// WifiPasspointConfigurationDetail is an API object.
type WifiPasspointConfigurationDetail struct {
	Type string `json:"type"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *WifiPasspointConfigurationDetail) UnmarshalJSON(data []byte) error {
	type plain WifiPasspointConfigurationDetail
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m WifiPasspointConfigurationDetail) MarshalJSON() ([]byte, error) {
	type plain WifiPasspointConfigurationDetail
	if m.Type == "" {
		m.Type = "PASSPOINT"
	}
	return core.EncodeObject(plain(m), m.Extra)
}

// WifiPresharedKey is an API object.
type WifiPresharedKey struct {
	Network    WifiNetworkReference `json:"network"`
	Passphrase string               `json:"passphrase"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *WifiPresharedKey) UnmarshalJSON(data []byte) error {
	type plain WifiPresharedKey
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m WifiPresharedKey) MarshalJSON() ([]byte, error) {
	type plain WifiPresharedKey
	return core.EncodeObject(plain(m), m.Extra)
}

// WifiRadiusMacAuthenticationConfiguration is an API object.
type WifiRadiusMacAuthenticationConfiguration struct {
	MacAddressFormat WifiRadiusMacAuthenticationConfigurationMacAddressFormat `json:"macAddressFormat"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *WifiRadiusMacAuthenticationConfiguration) UnmarshalJSON(data []byte) error {
	type plain WifiRadiusMacAuthenticationConfiguration
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m WifiRadiusMacAuthenticationConfiguration) MarshalJSON() ([]byte, error) {
	type plain WifiRadiusMacAuthenticationConfiguration
	return core.EncodeObject(plain(m), m.Extra)
}

// WifiRadiusMacAuthenticationConfigurationMacAddressFormat lists the known values. Newer values are kept as they are.
type WifiRadiusMacAuthenticationConfigurationMacAddressFormat string

const (
	WifiRadiusMacAuthenticationConfigurationMacAddressFormatUppercaseNotSeparated   WifiRadiusMacAuthenticationConfigurationMacAddressFormat = "UPPERCASE_NOT_SEPARATED"
	WifiRadiusMacAuthenticationConfigurationMacAddressFormatUppercaseDashSeparated  WifiRadiusMacAuthenticationConfigurationMacAddressFormat = "UPPERCASE_DASH_SEPARATED"
	WifiRadiusMacAuthenticationConfigurationMacAddressFormatUppercaseColonSeparated WifiRadiusMacAuthenticationConfigurationMacAddressFormat = "UPPERCASE_COLON_SEPARATED"
	WifiRadiusMacAuthenticationConfigurationMacAddressFormatLowercaseNotSeparated   WifiRadiusMacAuthenticationConfigurationMacAddressFormat = "LOWERCASE_NOT_SEPARATED"
	WifiRadiusMacAuthenticationConfigurationMacAddressFormatLowercaseColonSeparated WifiRadiusMacAuthenticationConfigurationMacAddressFormat = "LOWERCASE_COLON_SEPARATED"
	WifiRadiusMacAuthenticationConfigurationMacAddressFormatLowercaseDashSeparated  WifiRadiusMacAuthenticationConfigurationMacAddressFormat = "LOWERCASE_DASH_SEPARATED"
)

// WifiRadiusNasIDConfiguration holds one of its variants. Only Raw is set when the type is newer than this SDK.
type WifiRadiusNasIDConfiguration struct {
	WifiDerivedNasID     *WifiDerivedNasID
	WifiUserDefinedNasID *WifiUserDefinedNasID
	Raw                  json.RawMessage
}

func (m *WifiRadiusNasIDConfiguration) UnmarshalJSON(data []byte) error {
	*m = WifiRadiusNasIDConfiguration{Raw: append(json.RawMessage(nil), data...)}
	switch core.Tag(data, "type") {
	case "DERIVED":
		return json.Unmarshal(data, &m.WifiDerivedNasID)
	case "USER_DEFINED":
		return json.Unmarshal(data, &m.WifiUserDefinedNasID)
	}
	return nil
}

func (m WifiRadiusNasIDConfiguration) MarshalJSON() ([]byte, error) {
	switch {
	case m.WifiDerivedNasID != nil:
		return json.Marshal(m.WifiDerivedNasID)
	case m.WifiUserDefinedNasID != nil:
		return json.Marshal(m.WifiUserDefinedNasID)
	case m.Raw != nil:
		return m.Raw, nil
	}
	return []byte("null"), nil
}

// WifiSaeConfiguration is an API object.
type WifiSaeConfiguration struct {
	AnticloggingThresholdSeconds int64 `json:"anticloggingThresholdSeconds"`
	SyncTimeSeconds              int64 `json:"syncTimeSeconds"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *WifiSaeConfiguration) UnmarshalJSON(data []byte) error {
	type plain WifiSaeConfiguration
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m WifiSaeConfiguration) MarshalJSON() ([]byte, error) {
	type plain WifiSaeConfiguration
	return core.EncodeObject(plain(m), m.Extra)
}

// WifiSecurityConfigurationDetailObject holds one of its variants. Only Raw is set when the type is newer than this SDK.
type WifiSecurityConfigurationDetailObject struct {
	WifiOpenSecurityConfigurationDetail               *WifiOpenSecurityConfigurationDetail
	WifiWpa2EnterpriseSecurityConfigurationDetail     *WifiWpa2EnterpriseSecurityConfigurationDetail
	WifiWpa2PersonalSecurityConfigurationDetail       *WifiWpa2PersonalSecurityConfigurationDetail
	WifiWpa2Wpa3EnterpriseSecurityConfigurationDetail *WifiWpa2Wpa3EnterpriseSecurityConfigurationDetail
	WifiWpa2Wpa3PersonalSecurityConfigurationDetail   *WifiWpa2Wpa3PersonalSecurityConfigurationDetail
	WifiWpa3EnterpriseSecurityConfigurationDetail     *WifiWpa3EnterpriseSecurityConfigurationDetail
	WifiWpa3PersonalSecurityConfigurationDetail       *WifiWpa3PersonalSecurityConfigurationDetail
	Raw                                               json.RawMessage
}

func (m *WifiSecurityConfigurationDetailObject) UnmarshalJSON(data []byte) error {
	*m = WifiSecurityConfigurationDetailObject{Raw: append(json.RawMessage(nil), data...)}
	switch core.Tag(data, "type") {
	case "OPEN":
		return json.Unmarshal(data, &m.WifiOpenSecurityConfigurationDetail)
	case "WPA2_ENTERPRISE":
		return json.Unmarshal(data, &m.WifiWpa2EnterpriseSecurityConfigurationDetail)
	case "WPA2_PERSONAL":
		return json.Unmarshal(data, &m.WifiWpa2PersonalSecurityConfigurationDetail)
	case "WPA2_WPA3_ENTERPRISE":
		return json.Unmarshal(data, &m.WifiWpa2Wpa3EnterpriseSecurityConfigurationDetail)
	case "WPA2_WPA3_PERSONAL":
		return json.Unmarshal(data, &m.WifiWpa2Wpa3PersonalSecurityConfigurationDetail)
	case "WPA3_ENTERPRISE":
		return json.Unmarshal(data, &m.WifiWpa3EnterpriseSecurityConfigurationDetail)
	case "WPA3_PERSONAL":
		return json.Unmarshal(data, &m.WifiWpa3PersonalSecurityConfigurationDetail)
	}
	return nil
}

func (m WifiSecurityConfigurationDetailObject) MarshalJSON() ([]byte, error) {
	switch {
	case m.WifiOpenSecurityConfigurationDetail != nil:
		return json.Marshal(m.WifiOpenSecurityConfigurationDetail)
	case m.WifiWpa2EnterpriseSecurityConfigurationDetail != nil:
		return json.Marshal(m.WifiWpa2EnterpriseSecurityConfigurationDetail)
	case m.WifiWpa2PersonalSecurityConfigurationDetail != nil:
		return json.Marshal(m.WifiWpa2PersonalSecurityConfigurationDetail)
	case m.WifiWpa2Wpa3EnterpriseSecurityConfigurationDetail != nil:
		return json.Marshal(m.WifiWpa2Wpa3EnterpriseSecurityConfigurationDetail)
	case m.WifiWpa2Wpa3PersonalSecurityConfigurationDetail != nil:
		return json.Marshal(m.WifiWpa2Wpa3PersonalSecurityConfigurationDetail)
	case m.WifiWpa3EnterpriseSecurityConfigurationDetail != nil:
		return json.Marshal(m.WifiWpa3EnterpriseSecurityConfigurationDetail)
	case m.WifiWpa3PersonalSecurityConfigurationDetail != nil:
		return json.Marshal(m.WifiWpa3PersonalSecurityConfigurationDetail)
	case m.Raw != nil:
		return m.Raw, nil
	}
	return []byte("null"), nil
}

// WifiSecurityConfigurationOverview holds one of its variants. Only Raw is set when the type is newer than this SDK.
type WifiSecurityConfigurationOverview struct {
	WifiOpenSecurityConfigurationOverview               *WifiOpenSecurityConfigurationOverview
	WifiWpa2EnterpriseSecurityConfigurationOverview     *WifiWpa2EnterpriseSecurityConfigurationOverview
	WifiWpa2PersonalSecurityConfigurationOverview       *WifiWpa2PersonalSecurityConfigurationOverview
	WifiWpa2Wpa3EnterpriseSecurityConfigurationOverview *WifiWpa2Wpa3EnterpriseSecurityConfigurationOverview
	WifiWpa2Wpa3PersonalSecurityConfigurationOverview   *WifiWpa2Wpa3PersonalSecurityConfigurationOverview
	WifiWpa3EnterpriseSecurityConfigurationOverview     *WifiWpa3EnterpriseSecurityConfigurationOverview
	WifiWpa3PersonalSecurityConfigurationOverview       *WifiWpa3PersonalSecurityConfigurationOverview
	Raw                                                 json.RawMessage
}

func (m *WifiSecurityConfigurationOverview) UnmarshalJSON(data []byte) error {
	*m = WifiSecurityConfigurationOverview{Raw: append(json.RawMessage(nil), data...)}
	switch core.Tag(data, "type") {
	case "OPEN":
		return json.Unmarshal(data, &m.WifiOpenSecurityConfigurationOverview)
	case "WPA2_ENTERPRISE":
		return json.Unmarshal(data, &m.WifiWpa2EnterpriseSecurityConfigurationOverview)
	case "WPA2_PERSONAL":
		return json.Unmarshal(data, &m.WifiWpa2PersonalSecurityConfigurationOverview)
	case "WPA2_WPA3_ENTERPRISE":
		return json.Unmarshal(data, &m.WifiWpa2Wpa3EnterpriseSecurityConfigurationOverview)
	case "WPA2_WPA3_PERSONAL":
		return json.Unmarshal(data, &m.WifiWpa2Wpa3PersonalSecurityConfigurationOverview)
	case "WPA3_ENTERPRISE":
		return json.Unmarshal(data, &m.WifiWpa3EnterpriseSecurityConfigurationOverview)
	case "WPA3_PERSONAL":
		return json.Unmarshal(data, &m.WifiWpa3PersonalSecurityConfigurationOverview)
	}
	return nil
}

func (m WifiSecurityConfigurationOverview) MarshalJSON() ([]byte, error) {
	switch {
	case m.WifiOpenSecurityConfigurationOverview != nil:
		return json.Marshal(m.WifiOpenSecurityConfigurationOverview)
	case m.WifiWpa2EnterpriseSecurityConfigurationOverview != nil:
		return json.Marshal(m.WifiWpa2EnterpriseSecurityConfigurationOverview)
	case m.WifiWpa2PersonalSecurityConfigurationOverview != nil:
		return json.Marshal(m.WifiWpa2PersonalSecurityConfigurationOverview)
	case m.WifiWpa2Wpa3EnterpriseSecurityConfigurationOverview != nil:
		return json.Marshal(m.WifiWpa2Wpa3EnterpriseSecurityConfigurationOverview)
	case m.WifiWpa2Wpa3PersonalSecurityConfigurationOverview != nil:
		return json.Marshal(m.WifiWpa2Wpa3PersonalSecurityConfigurationOverview)
	case m.WifiWpa3EnterpriseSecurityConfigurationOverview != nil:
		return json.Marshal(m.WifiWpa3EnterpriseSecurityConfigurationOverview)
	case m.WifiWpa3PersonalSecurityConfigurationOverview != nil:
		return json.Marshal(m.WifiWpa3PersonalSecurityConfigurationOverview)
	case m.Raw != nil:
		return m.Raw, nil
	}
	return []byte("null"), nil
}

// WifiSpecificNetwork is an API object.
type WifiSpecificNetwork struct {
	NetworkID string `json:"networkId"`
	Type      string `json:"type"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *WifiSpecificNetwork) UnmarshalJSON(data []byte) error {
	type plain WifiSpecificNetwork
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m WifiSpecificNetwork) MarshalJSON() ([]byte, error) {
	type plain WifiSpecificNetwork
	if m.Type == "" {
		m.Type = "SPECIFIC"
	}
	return core.EncodeObject(plain(m), m.Extra)
}

// WifiUserDefinedNasID is an API object.
type WifiUserDefinedNasID struct {
	Type  string `json:"type"`
	Value string `json:"value"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *WifiUserDefinedNasID) UnmarshalJSON(data []byte) error {
	type plain WifiUserDefinedNasID
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m WifiUserDefinedNasID) MarshalJSON() ([]byte, error) {
	type plain WifiUserDefinedNasID
	if m.Type == "" {
		m.Type = "USER_DEFINED"
	}
	return core.EncodeObject(plain(m), m.Extra)
}

// WifiWpa2EnterpriseSecurityConfigurationDetail is an API object.
type WifiWpa2EnterpriseSecurityConfigurationDetail struct {
	CoaEnabled                bool                                                  `json:"coaEnabled"`
	FastRoamingEnabled        *bool                                                 `json:"fastRoamingEnabled,omitzero"`
	GroupRekeyIntervalSeconds *int64                                                `json:"groupRekeyIntervalSeconds,omitzero"`
	PmfMode                   *WifiWpa2EnterpriseSecurityConfigurationDetailPmfMode `json:"pmfMode,omitzero"`
	RadiusConfiguration       WifiEnterpriseRadiusConfiguration                     `json:"radiusConfiguration"`
	Type                      string                                                `json:"type"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *WifiWpa2EnterpriseSecurityConfigurationDetail) UnmarshalJSON(data []byte) error {
	type plain WifiWpa2EnterpriseSecurityConfigurationDetail
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m WifiWpa2EnterpriseSecurityConfigurationDetail) MarshalJSON() ([]byte, error) {
	type plain WifiWpa2EnterpriseSecurityConfigurationDetail
	if m.Type == "" {
		m.Type = "WPA2_ENTERPRISE"
	}
	return core.EncodeObject(plain(m), m.Extra)
}

// WifiWpa2EnterpriseSecurityConfigurationDetailPmfMode lists the known values. Newer values are kept as they are.
type WifiWpa2EnterpriseSecurityConfigurationDetailPmfMode string

const (
	WifiWpa2EnterpriseSecurityConfigurationDetailPmfModeRequired WifiWpa2EnterpriseSecurityConfigurationDetailPmfMode = "REQUIRED"
	WifiWpa2EnterpriseSecurityConfigurationDetailPmfModeOptional WifiWpa2EnterpriseSecurityConfigurationDetailPmfMode = "OPTIONAL"
)

// WifiWpa2EnterpriseSecurityConfigurationOverview is an API object.
type WifiWpa2EnterpriseSecurityConfigurationOverview struct {
	Type string `json:"type"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *WifiWpa2EnterpriseSecurityConfigurationOverview) UnmarshalJSON(data []byte) error {
	type plain WifiWpa2EnterpriseSecurityConfigurationOverview
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m WifiWpa2EnterpriseSecurityConfigurationOverview) MarshalJSON() ([]byte, error) {
	type plain WifiWpa2EnterpriseSecurityConfigurationOverview
	if m.Type == "" {
		m.Type = "WPA2_ENTERPRISE"
	}
	return core.EncodeObject(plain(m), m.Extra)
}

// WifiWpa2PersonalSecurityConfigurationDetail is an API object.
type WifiWpa2PersonalSecurityConfigurationDetail struct {
	FastRoamingEnabled        *bool                                               `json:"fastRoamingEnabled,omitzero"`
	GroupRekeyIntervalSeconds *int64                                              `json:"groupRekeyIntervalSeconds,omitzero"`
	Passphrase                *string                                             `json:"passphrase,omitzero"`
	PmfMode                   *WifiWpa2PersonalSecurityConfigurationDetailPmfMode `json:"pmfMode,omitzero"`
	PresharedKeys             []WifiPresharedKey                                  `json:"presharedKeys,omitzero"`
	RadiusConfiguration       *WifiNonEnterpriseRadiusConfiguration               `json:"radiusConfiguration,omitzero"`
	Type                      string                                              `json:"type"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *WifiWpa2PersonalSecurityConfigurationDetail) UnmarshalJSON(data []byte) error {
	type plain WifiWpa2PersonalSecurityConfigurationDetail
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m WifiWpa2PersonalSecurityConfigurationDetail) MarshalJSON() ([]byte, error) {
	type plain WifiWpa2PersonalSecurityConfigurationDetail
	if m.Type == "" {
		m.Type = "WPA2_PERSONAL"
	}
	return core.EncodeObject(plain(m), m.Extra)
}

// WifiWpa2PersonalSecurityConfigurationDetailPmfMode lists the known values. Newer values are kept as they are.
type WifiWpa2PersonalSecurityConfigurationDetailPmfMode string

const (
	WifiWpa2PersonalSecurityConfigurationDetailPmfModeRequired WifiWpa2PersonalSecurityConfigurationDetailPmfMode = "REQUIRED"
	WifiWpa2PersonalSecurityConfigurationDetailPmfModeOptional WifiWpa2PersonalSecurityConfigurationDetailPmfMode = "OPTIONAL"
)

// WifiWpa2PersonalSecurityConfigurationOverview is an API object.
type WifiWpa2PersonalSecurityConfigurationOverview struct {
	PresharedKeyNetworkIDs []WifiNetworkReference `json:"presharedKeyNetworkIds,omitzero"`
	Type                   string                 `json:"type"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *WifiWpa2PersonalSecurityConfigurationOverview) UnmarshalJSON(data []byte) error {
	type plain WifiWpa2PersonalSecurityConfigurationOverview
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m WifiWpa2PersonalSecurityConfigurationOverview) MarshalJSON() ([]byte, error) {
	type plain WifiWpa2PersonalSecurityConfigurationOverview
	if m.Type == "" {
		m.Type = "WPA2_PERSONAL"
	}
	return core.EncodeObject(plain(m), m.Extra)
}

// WifiWpa2Wpa3EnterpriseSecurityConfigurationDetail is an API object.
type WifiWpa2Wpa3EnterpriseSecurityConfigurationDetail struct {
	CoaEnabled                bool                                                     `json:"coaEnabled"`
	FastRoamingEnabled        *bool                                                    `json:"fastRoamingEnabled,omitzero"`
	GroupRekeyIntervalSeconds *int64                                                   `json:"groupRekeyIntervalSeconds,omitzero"`
	PmfMode                   WifiWpa2Wpa3EnterpriseSecurityConfigurationDetailPmfMode `json:"pmfMode"`
	RadiusConfiguration       WifiEnterpriseRadiusConfiguration                        `json:"radiusConfiguration"`
	Type                      string                                                   `json:"type"`
	Wpa3FastRoamingEnabled    bool                                                     `json:"wpa3FastRoamingEnabled"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *WifiWpa2Wpa3EnterpriseSecurityConfigurationDetail) UnmarshalJSON(data []byte) error {
	type plain WifiWpa2Wpa3EnterpriseSecurityConfigurationDetail
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m WifiWpa2Wpa3EnterpriseSecurityConfigurationDetail) MarshalJSON() ([]byte, error) {
	type plain WifiWpa2Wpa3EnterpriseSecurityConfigurationDetail
	if m.Type == "" {
		m.Type = "WPA2_WPA3_ENTERPRISE"
	}
	return core.EncodeObject(plain(m), m.Extra)
}

// WifiWpa2Wpa3EnterpriseSecurityConfigurationDetailPmfMode lists the known values. Newer values are kept as they are.
type WifiWpa2Wpa3EnterpriseSecurityConfigurationDetailPmfMode string

const (
	WifiWpa2Wpa3EnterpriseSecurityConfigurationDetailPmfModeRequired WifiWpa2Wpa3EnterpriseSecurityConfigurationDetailPmfMode = "REQUIRED"
	WifiWpa2Wpa3EnterpriseSecurityConfigurationDetailPmfModeOptional WifiWpa2Wpa3EnterpriseSecurityConfigurationDetailPmfMode = "OPTIONAL"
)

// WifiWpa2Wpa3EnterpriseSecurityConfigurationOverview is an API object.
type WifiWpa2Wpa3EnterpriseSecurityConfigurationOverview struct {
	Type string `json:"type"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *WifiWpa2Wpa3EnterpriseSecurityConfigurationOverview) UnmarshalJSON(data []byte) error {
	type plain WifiWpa2Wpa3EnterpriseSecurityConfigurationOverview
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m WifiWpa2Wpa3EnterpriseSecurityConfigurationOverview) MarshalJSON() ([]byte, error) {
	type plain WifiWpa2Wpa3EnterpriseSecurityConfigurationOverview
	if m.Type == "" {
		m.Type = "WPA2_WPA3_ENTERPRISE"
	}
	return core.EncodeObject(plain(m), m.Extra)
}

// WifiWpa2Wpa3PersonalSecurityConfigurationDetail is an API object.
type WifiWpa2Wpa3PersonalSecurityConfigurationDetail struct {
	FastRoamingEnabled        *bool                                                  `json:"fastRoamingEnabled,omitzero"`
	GroupRekeyIntervalSeconds *int64                                                 `json:"groupRekeyIntervalSeconds,omitzero"`
	Passphrase                string                                                 `json:"passphrase"`
	PmfMode                   WifiWpa2Wpa3PersonalSecurityConfigurationDetailPmfMode `json:"pmfMode"`
	RadiusConfiguration       *WifiNonEnterpriseRadiusConfiguration                  `json:"radiusConfiguration,omitzero"`
	SaeConfiguration          WifiSaeConfiguration                                   `json:"saeConfiguration"`
	Type                      string                                                 `json:"type"`
	Wpa3FastRoamingEnabled    bool                                                   `json:"wpa3FastRoamingEnabled"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *WifiWpa2Wpa3PersonalSecurityConfigurationDetail) UnmarshalJSON(data []byte) error {
	type plain WifiWpa2Wpa3PersonalSecurityConfigurationDetail
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m WifiWpa2Wpa3PersonalSecurityConfigurationDetail) MarshalJSON() ([]byte, error) {
	type plain WifiWpa2Wpa3PersonalSecurityConfigurationDetail
	if m.Type == "" {
		m.Type = "WPA2_WPA3_PERSONAL"
	}
	return core.EncodeObject(plain(m), m.Extra)
}

// WifiWpa2Wpa3PersonalSecurityConfigurationDetailPmfMode lists the known values. Newer values are kept as they are.
type WifiWpa2Wpa3PersonalSecurityConfigurationDetailPmfMode string

const (
	WifiWpa2Wpa3PersonalSecurityConfigurationDetailPmfModeRequired WifiWpa2Wpa3PersonalSecurityConfigurationDetailPmfMode = "REQUIRED"
	WifiWpa2Wpa3PersonalSecurityConfigurationDetailPmfModeOptional WifiWpa2Wpa3PersonalSecurityConfigurationDetailPmfMode = "OPTIONAL"
)

// WifiWpa2Wpa3PersonalSecurityConfigurationOverview is an API object.
type WifiWpa2Wpa3PersonalSecurityConfigurationOverview struct {
	Type string `json:"type"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *WifiWpa2Wpa3PersonalSecurityConfigurationOverview) UnmarshalJSON(data []byte) error {
	type plain WifiWpa2Wpa3PersonalSecurityConfigurationOverview
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m WifiWpa2Wpa3PersonalSecurityConfigurationOverview) MarshalJSON() ([]byte, error) {
	type plain WifiWpa2Wpa3PersonalSecurityConfigurationOverview
	if m.Type == "" {
		m.Type = "WPA2_WPA3_PERSONAL"
	}
	return core.EncodeObject(plain(m), m.Extra)
}

// WifiWpa3EnterpriseSecurityConfigurationDetail is an API object.
type WifiWpa3EnterpriseSecurityConfigurationDetail struct {
	CoaEnabled                bool                                                      `json:"coaEnabled"`
	FastRoamingEnabled        *bool                                                     `json:"fastRoamingEnabled,omitzero"`
	GroupRekeyIntervalSeconds *int64                                                    `json:"groupRekeyIntervalSeconds,omitzero"`
	RadiusConfiguration       WifiEnterpriseRadiusConfiguration                         `json:"radiusConfiguration"`
	SecurityMode              WifiWpa3EnterpriseSecurityConfigurationDetailSecurityMode `json:"securityMode"`
	Type                      string                                                    `json:"type"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *WifiWpa3EnterpriseSecurityConfigurationDetail) UnmarshalJSON(data []byte) error {
	type plain WifiWpa3EnterpriseSecurityConfigurationDetail
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m WifiWpa3EnterpriseSecurityConfigurationDetail) MarshalJSON() ([]byte, error) {
	type plain WifiWpa3EnterpriseSecurityConfigurationDetail
	if m.Type == "" {
		m.Type = "WPA3_ENTERPRISE"
	}
	return core.EncodeObject(plain(m), m.Extra)
}

// WifiWpa3EnterpriseSecurityConfigurationDetailSecurityMode lists the known values. Newer values are kept as they are.
type WifiWpa3EnterpriseSecurityConfigurationDetailSecurityMode string

const (
	WifiWpa3EnterpriseSecurityConfigurationDetailSecurityModeDefault            WifiWpa3EnterpriseSecurityConfigurationDetailSecurityMode = "DEFAULT"
	WifiWpa3EnterpriseSecurityConfigurationDetailSecurityModeHighSecurity192Bit WifiWpa3EnterpriseSecurityConfigurationDetailSecurityMode = "HIGH_SECURITY_192_BIT"
)

// WifiWpa3EnterpriseSecurityConfigurationOverview is an API object.
type WifiWpa3EnterpriseSecurityConfigurationOverview struct {
	Type string `json:"type"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *WifiWpa3EnterpriseSecurityConfigurationOverview) UnmarshalJSON(data []byte) error {
	type plain WifiWpa3EnterpriseSecurityConfigurationOverview
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m WifiWpa3EnterpriseSecurityConfigurationOverview) MarshalJSON() ([]byte, error) {
	type plain WifiWpa3EnterpriseSecurityConfigurationOverview
	if m.Type == "" {
		m.Type = "WPA3_ENTERPRISE"
	}
	return core.EncodeObject(plain(m), m.Extra)
}

// WifiWpa3PersonalSecurityConfigurationDetail is an API object.
type WifiWpa3PersonalSecurityConfigurationDetail struct {
	FastRoamingEnabled        *bool                                 `json:"fastRoamingEnabled,omitzero"`
	GroupRekeyIntervalSeconds *int64                                `json:"groupRekeyIntervalSeconds,omitzero"`
	Passphrase                string                                `json:"passphrase"`
	RadiusConfiguration       *WifiNonEnterpriseRadiusConfiguration `json:"radiusConfiguration,omitzero"`
	SaeConfiguration          WifiSaeConfiguration                  `json:"saeConfiguration"`
	Type                      string                                `json:"type"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *WifiWpa3PersonalSecurityConfigurationDetail) UnmarshalJSON(data []byte) error {
	type plain WifiWpa3PersonalSecurityConfigurationDetail
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m WifiWpa3PersonalSecurityConfigurationDetail) MarshalJSON() ([]byte, error) {
	type plain WifiWpa3PersonalSecurityConfigurationDetail
	if m.Type == "" {
		m.Type = "WPA3_PERSONAL"
	}
	return core.EncodeObject(plain(m), m.Extra)
}

// WifiWpa3PersonalSecurityConfigurationOverview is an API object.
type WifiWpa3PersonalSecurityConfigurationOverview struct {
	Type string `json:"type"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *WifiWpa3PersonalSecurityConfigurationOverview) UnmarshalJSON(data []byte) error {
	type plain WifiWpa3PersonalSecurityConfigurationOverview
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m WifiWpa3PersonalSecurityConfigurationOverview) MarshalJSON() ([]byte, error) {
	type plain WifiWpa3PersonalSecurityConfigurationOverview
	if m.Type == "" {
		m.Type = "WPA3_PERSONAL"
	}
	return core.EncodeObject(plain(m), m.Extra)
}

// WiredClientDetails is an API object.
type WiredClientDetails struct {
	Access         LocalClientAccessDetails `json:"access"`
	ConnectedAt    *string                  `json:"connectedAt,omitzero"`
	ID             string                   `json:"id"`
	IPAddress      *string                  `json:"ipAddress,omitzero"`
	MacAddress     string                   `json:"macAddress"`
	Name           string                   `json:"name"`
	Type           string                   `json:"type"`
	UplinkDeviceID string                   `json:"uplinkDeviceId"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *WiredClientDetails) UnmarshalJSON(data []byte) error {
	type plain WiredClientDetails
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m WiredClientDetails) MarshalJSON() ([]byte, error) {
	type plain WiredClientDetails
	if m.Type == "" {
		m.Type = "WIRED"
	}
	return core.EncodeObject(plain(m), m.Extra)
}

// WiredClientOverview is an API object.
type WiredClientOverview struct {
	Access         LocalClientAccessOverview `json:"access"`
	ConnectedAt    *string                   `json:"connectedAt,omitzero"`
	ID             string                    `json:"id"`
	IPAddress      *string                   `json:"ipAddress,omitzero"`
	MacAddress     string                    `json:"macAddress"`
	Name           string                    `json:"name"`
	Type           string                    `json:"type"`
	UplinkDeviceID string                    `json:"uplinkDeviceId"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *WiredClientOverview) UnmarshalJSON(data []byte) error {
	type plain WiredClientOverview
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m WiredClientOverview) MarshalJSON() ([]byte, error) {
	type plain WiredClientOverview
	if m.Type == "" {
		m.Type = "WIRED"
	}
	return core.EncodeObject(plain(m), m.Extra)
}

// WireguardServerOverview is an API object.
type WireguardServerOverview struct {
	Enabled  bool                               `json:"enabled"`
	ID       string                             `json:"id"`
	Metadata UserDefinedOrDerivedEntityMetadata `json:"metadata"`
	Name     string                             `json:"name"`
	Type     string                             `json:"type"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *WireguardServerOverview) UnmarshalJSON(data []byte) error {
	type plain WireguardServerOverview
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m WireguardServerOverview) MarshalJSON() ([]byte, error) {
	type plain WireguardServerOverview
	if m.Type == "" {
		m.Type = "WIREGUARD"
	}
	return core.EncodeObject(plain(m), m.Extra)
}

// WirelessClientDetails is an API object.
type WirelessClientDetails struct {
	Access         LocalClientAccessDetails `json:"access"`
	ConnectedAt    *string                  `json:"connectedAt,omitzero"`
	ID             string                   `json:"id"`
	IPAddress      *string                  `json:"ipAddress,omitzero"`
	MacAddress     string                   `json:"macAddress"`
	Name           string                   `json:"name"`
	Type           string                   `json:"type"`
	UplinkDeviceID string                   `json:"uplinkDeviceId"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *WirelessClientDetails) UnmarshalJSON(data []byte) error {
	type plain WirelessClientDetails
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m WirelessClientDetails) MarshalJSON() ([]byte, error) {
	type plain WirelessClientDetails
	if m.Type == "" {
		m.Type = "WIRELESS"
	}
	return core.EncodeObject(plain(m), m.Extra)
}

// WirelessClientOverview is an API object.
type WirelessClientOverview struct {
	Access         LocalClientAccessOverview `json:"access"`
	ConnectedAt    *string                   `json:"connectedAt,omitzero"`
	ID             string                    `json:"id"`
	IPAddress      *string                   `json:"ipAddress,omitzero"`
	MacAddress     string                    `json:"macAddress"`
	Name           string                    `json:"name"`
	Type           string                    `json:"type"`
	UplinkDeviceID string                    `json:"uplinkDeviceId"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *WirelessClientOverview) UnmarshalJSON(data []byte) error {
	type plain WirelessClientOverview
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m WirelessClientOverview) MarshalJSON() ([]byte, error) {
	type plain WirelessClientOverview
	if m.Type == "" {
		m.Type = "WIRELESS"
	}
	return core.EncodeObject(plain(m), m.Extra)
}

// WirelessRadioOverview is an API object.
type WirelessRadioOverview struct {
	Channel         *int64                            `json:"channel,omitzero"`
	ChannelWidthMHz int64                             `json:"channelWidthMHz"`
	FrequencyGHz    float64                           `json:"frequencyGHz"`
	TxPowerMode     WirelessRadioOverviewTxPowerMode  `json:"txPowerMode"`
	WlanStandard    WirelessRadioOverviewWlanStandard `json:"wlanStandard"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *WirelessRadioOverview) UnmarshalJSON(data []byte) error {
	type plain WirelessRadioOverview
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m WirelessRadioOverview) MarshalJSON() ([]byte, error) {
	type plain WirelessRadioOverview
	return core.EncodeObject(plain(m), m.Extra)
}

// WirelessRadioOverviewTxPowerMode lists the known values. Newer values are kept as they are.
type WirelessRadioOverviewTxPowerMode string

const (
	WirelessRadioOverviewTxPowerModeAuto     WirelessRadioOverviewTxPowerMode = "AUTO"
	WirelessRadioOverviewTxPowerModeLow      WirelessRadioOverviewTxPowerMode = "LOW"
	WirelessRadioOverviewTxPowerModeMedium   WirelessRadioOverviewTxPowerMode = "MEDIUM"
	WirelessRadioOverviewTxPowerModeHigh     WirelessRadioOverviewTxPowerMode = "HIGH"
	WirelessRadioOverviewTxPowerModeCustom   WirelessRadioOverviewTxPowerMode = "CUSTOM"
	WirelessRadioOverviewTxPowerModeDisabled WirelessRadioOverviewTxPowerMode = "DISABLED"
)

// WirelessRadioOverviewWlanStandard lists the known values. Newer values are kept as they are.
type WirelessRadioOverviewWlanStandard string

const (
	WirelessRadioOverviewWlanStandardN80211a  WirelessRadioOverviewWlanStandard = "802.11a"
	WirelessRadioOverviewWlanStandardN80211b  WirelessRadioOverviewWlanStandard = "802.11b"
	WirelessRadioOverviewWlanStandardN80211g  WirelessRadioOverviewWlanStandard = "802.11g"
	WirelessRadioOverviewWlanStandardN80211n  WirelessRadioOverviewWlanStandard = "802.11n"
	WirelessRadioOverviewWlanStandardN80211ac WirelessRadioOverviewWlanStandard = "802.11ac"
	WirelessRadioOverviewWlanStandardN80211ax WirelessRadioOverviewWlanStandard = "802.11ax"
	WirelessRadioOverviewWlanStandardN80211be WirelessRadioOverviewWlanStandard = "802.11be"
	WirelessRadioOverviewWlanStandardN80211ah WirelessRadioOverviewWlanStandard = "802.11ah"
)

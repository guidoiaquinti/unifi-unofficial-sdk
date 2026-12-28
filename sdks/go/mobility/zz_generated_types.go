// Code generated from the official UniFi Mobility API v1.0.0. DO NOT EDIT.

package mobility

import (
	"github.com/guidoiaquinti/unifi-unofficial-sdk/sdks/go/core"
)

// APIVersion is the contract version this package was generated from.
const APIVersion = "v1.0.0"

// AdminListResponse is an API object.
type AdminListResponse struct {
	Data           []AdminSummary `json:"data"`
	HTTPStatusCode int64          `json:"httpStatusCode"`
	Limit          *int64         `json:"limit,omitzero"`
	Offset         *int64         `json:"offset,omitzero"`
	Total          *int64         `json:"total,omitzero"`
	TraceID        string         `json:"traceId"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *AdminListResponse) UnmarshalJSON(data []byte) error {
	type plain AdminListResponse
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m AdminListResponse) MarshalJSON() ([]byte, error) {
	type plain AdminListResponse
	return core.EncodeObject(plain(m), m.Extra)
}

// AdminPermission is an API object.
type AdminPermission struct {
	Umr *AdminPermissionUmr `json:"umr,omitzero"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *AdminPermission) UnmarshalJSON(data []byte) error {
	type plain AdminPermission
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m AdminPermission) MarshalJSON() ([]byte, error) {
	type plain AdminPermission
	return core.EncodeObject(plain(m), m.Extra)
}

// AdminPermissionUmr lists the known values. Newer values are kept as they are.
type AdminPermissionUmr string

const (
	AdminPermissionUmrAll      AdminPermissionUmr = "ALL"
	AdminPermissionUmrViewOnly AdminPermissionUmr = "VIEW_ONLY"
	AdminPermissionUmrNone     AdminPermissionUmr = "NONE"
)

// AdminSummary is an API object.
type AdminSummary struct {
	Email       string             `json:"email"`
	IsOwner     bool               `json:"is_owner"`
	Name        string             `json:"name"`
	Permissions *AdminPermission   `json:"permissions,omitzero"`
	Status      AdminSummaryStatus `json:"status"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *AdminSummary) UnmarshalJSON(data []byte) error {
	type plain AdminSummary
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m AdminSummary) MarshalJSON() ([]byte, error) {
	type plain AdminSummary
	return core.EncodeObject(plain(m), m.Extra)
}

// AdminSummaryStatus lists the known values. Newer values are kept as they are.
type AdminSummaryStatus string

const (
	AdminSummaryStatusActive   AdminSummaryStatus = "ACTIVE"
	AdminSummaryStatusPending  AdminSummaryStatus = "PENDING"
	AdminSummaryStatusInactive AdminSummaryStatus = "INACTIVE"
	AdminSummaryStatusDeclined AdminSummaryStatus = "DECLINED"
)

// DeviceClient is an API object.
type DeviceClient struct {
	ConnectionStatus DeviceClientConnectionStatus `json:"connection_status"`
	IPAddress        string                       `json:"ip_address"`
	IsBlocked        bool                         `json:"is_blocked"`
	Mac              string                       `json:"mac"`
	Name             string                       `json:"name"`
	Type             DeviceClientType             `json:"type"`
	WifiExperience   *int64                       `json:"wifi_experience,omitzero"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *DeviceClient) UnmarshalJSON(data []byte) error {
	type plain DeviceClient
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m DeviceClient) MarshalJSON() ([]byte, error) {
	type plain DeviceClient
	return core.EncodeObject(plain(m), m.Extra)
}

// DeviceClientConnectionStatus lists the known values. Newer values are kept as they are.
type DeviceClientConnectionStatus string

const (
	DeviceClientConnectionStatusOnline  DeviceClientConnectionStatus = "ONLINE"
	DeviceClientConnectionStatusOffline DeviceClientConnectionStatus = "OFFLINE"
	DeviceClientConnectionStatusBlocked DeviceClientConnectionStatus = "BLOCKED"
)

// DeviceClientListResponse is an API object.
type DeviceClientListResponse struct {
	Data           []DeviceClient `json:"data"`
	HTTPStatusCode int64          `json:"httpStatusCode"`
	Limit          *int64         `json:"limit,omitzero"`
	Offset         *int64         `json:"offset,omitzero"`
	Total          *int64         `json:"total,omitzero"`
	TraceID        string         `json:"traceId"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *DeviceClientListResponse) UnmarshalJSON(data []byte) error {
	type plain DeviceClientListResponse
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m DeviceClientListResponse) MarshalJSON() ([]byte, error) {
	type plain DeviceClientListResponse
	return core.EncodeObject(plain(m), m.Extra)
}

// DeviceClientType lists the known values. Newer values are kept as they are.
type DeviceClientType string

const (
	DeviceClientTypeWired    DeviceClientType = "WIRED"
	DeviceClientTypeWireless DeviceClientType = "WIRELESS"
)

// DeviceDetail is an API object.
type DeviceDetail struct {
	CellularDataLimitBytes *int64                          `json:"cellular_data_limit_bytes,omitzero"`
	CellularDataUsageBytes *int64                          `json:"cellular_data_usage_bytes,omitzero"`
	ClientCount            *int64                          `json:"client_count,omitzero"`
	DdnsProfileNames       []string                        `json:"ddns_profile_names,omitzero"`
	DeviceMode             *DeviceDetailDeviceMode         `json:"device_mode,omitzero"`
	EnabledWans            []DeviceDetailEnabledWan        `json:"enabled_wans,omitzero"`
	FirewallRuleNames      []string                        `json:"firewall_rule_names,omitzero"`
	FirmwareVersion        string                          `json:"firmware_version"`
	HostAddress            *string                         `json:"host_address,omitzero"`
	ID                     string                          `json:"id"`
	Isp                    *string                         `json:"isp,omitzero"`
	Location               *DeviceLocation                 `json:"location,omitzero"`
	LteSignalLevel         *DeviceDetailLteSignalLevel     `json:"lte_signal_level,omitzero"`
	MacAddress             string                          `json:"mac_address"`
	MemoryUsagePercent     *int64                          `json:"memory_usage_percent,omitzero"`
	Model                  DeviceSummaryModel              `json:"model"`
	Name                   string                          `json:"name"`
	PoePassthrough         *bool                           `json:"poe_passthrough,omitzero"`
	RoutingRuleNames       []string                        `json:"routing_rule_names,omitzero"`
	State                  DeviceSummaryState              `json:"state"`
	SubscriptionPlan       *DeviceDetailSubscriptionPlan   `json:"subscription_plan,omitzero"`
	SubscriptionStatus     *DeviceDetailSubscriptionStatus `json:"subscription_status,omitzero"`
	TxPowerLevel           *DeviceDetailTxPowerLevel       `json:"tx_power_level,omitzero"`
	UptimeSeconds          *int64                          `json:"uptime_seconds,omitzero"`
	VpnProfileName         *string                         `json:"vpn_profile_name,omitzero"`
	VpnStatus              *DeviceDetailVpnStatus          `json:"vpn_status,omitzero"`
	WanIP                  *string                         `json:"wan_ip,omitzero"`
	WanSource              *DeviceDetailWanSource          `json:"wan_source,omitzero"`
	WifiEnabled            *bool                           `json:"wifi_enabled,omitzero"`
	WifiSsid               *string                         `json:"wifi_ssid,omitzero"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *DeviceDetail) UnmarshalJSON(data []byte) error {
	type plain DeviceDetail
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m DeviceDetail) MarshalJSON() ([]byte, error) {
	type plain DeviceDetail
	return core.EncodeObject(plain(m), m.Extra)
}

// DeviceDetailDeviceMode lists the known values. Newer values are kept as they are.
type DeviceDetailDeviceMode string

const (
	DeviceDetailDeviceModeRouter    DeviceDetailDeviceMode = "ROUTER"
	DeviceDetailDeviceModeWanbridge DeviceDetailDeviceMode = "WANBRIDGE"
	DeviceDetailDeviceModeLtepass   DeviceDetailDeviceMode = "LTEPASS"
)

// DeviceDetailEnabledWan lists the known values. Newer values are kept as they are.
type DeviceDetailEnabledWan string

const (
	DeviceDetailEnabledWanLte     DeviceDetailEnabledWan = "LTE"
	DeviceDetailEnabledWanWan     DeviceDetailEnabledWan = "WAN"
	DeviceDetailEnabledWanWifiwan DeviceDetailEnabledWan = "WIFIWAN"
)

// DeviceDetailLteSignalLevel lists the known values. Newer values are kept as they are.
type DeviceDetailLteSignalLevel string

const (
	DeviceDetailLteSignalLevelNoSignal DeviceDetailLteSignalLevel = "NO_SIGNAL"
	DeviceDetailLteSignalLevelPoor     DeviceDetailLteSignalLevel = "POOR"
	DeviceDetailLteSignalLevelFair     DeviceDetailLteSignalLevel = "FAIR"
	DeviceDetailLteSignalLevelStrong   DeviceDetailLteSignalLevel = "STRONG"
	DeviceDetailLteSignalLevelEmpty    DeviceDetailLteSignalLevel = ""
)

// DeviceDetailResponse is an API object.
type DeviceDetailResponse struct {
	Data           DeviceDetail `json:"data"`
	HTTPStatusCode int64        `json:"httpStatusCode"`
	TraceID        string       `json:"traceId"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *DeviceDetailResponse) UnmarshalJSON(data []byte) error {
	type plain DeviceDetailResponse
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m DeviceDetailResponse) MarshalJSON() ([]byte, error) {
	type plain DeviceDetailResponse
	return core.EncodeObject(plain(m), m.Extra)
}

// DeviceDetailSubscriptionPlan lists the known values. Newer values are kept as they are.
type DeviceDetailSubscriptionPlan string

const (
	DeviceDetailSubscriptionPlanFreeTrial DeviceDetailSubscriptionPlan = "FREE_TRIAL"
	DeviceDetailSubscriptionPlanN1Gb      DeviceDetailSubscriptionPlan = "1GB"
	DeviceDetailSubscriptionPlanN5Gb      DeviceDetailSubscriptionPlan = "5GB"
	DeviceDetailSubscriptionPlanN20Gb     DeviceDetailSubscriptionPlan = "20GB"
	DeviceDetailSubscriptionPlanN2Gb      DeviceDetailSubscriptionPlan = "2GB"
	DeviceDetailSubscriptionPlanCloud     DeviceDetailSubscriptionPlan = "CLOUD"
	DeviceDetailSubscriptionPlanEmpty     DeviceDetailSubscriptionPlan = ""
)

// DeviceDetailSubscriptionStatus lists the known values. Newer values are kept as they are.
type DeviceDetailSubscriptionStatus string

const (
	DeviceDetailSubscriptionStatusActive   DeviceDetailSubscriptionStatus = "ACTIVE"
	DeviceDetailSubscriptionStatusInactive DeviceDetailSubscriptionStatus = "INACTIVE"
	DeviceDetailSubscriptionStatusPending  DeviceDetailSubscriptionStatus = "PENDING"
	DeviceDetailSubscriptionStatusFailed   DeviceDetailSubscriptionStatus = "FAILED"
)

// DeviceDetailTxPowerLevel lists the known values. Newer values are kept as they are.
type DeviceDetailTxPowerLevel string

const (
	DeviceDetailTxPowerLevelHigh   DeviceDetailTxPowerLevel = "HIGH"
	DeviceDetailTxPowerLevelMedium DeviceDetailTxPowerLevel = "MEDIUM"
	DeviceDetailTxPowerLevelLow    DeviceDetailTxPowerLevel = "LOW"
	DeviceDetailTxPowerLevelEmpty  DeviceDetailTxPowerLevel = ""
)

// DeviceDetailVpnStatus lists the known values. Newer values are kept as they are.
type DeviceDetailVpnStatus string

const (
	DeviceDetailVpnStatusConnecting   DeviceDetailVpnStatus = "CONNECTING"
	DeviceDetailVpnStatusConnected    DeviceDetailVpnStatus = "CONNECTED"
	DeviceDetailVpnStatusDisconnected DeviceDetailVpnStatus = "DISCONNECTED"
	DeviceDetailVpnStatusFailed       DeviceDetailVpnStatus = "FAILED"
	DeviceDetailVpnStatusEmpty        DeviceDetailVpnStatus = ""
)

// DeviceDetailWanSource lists the known values. Newer values are kept as they are.
type DeviceDetailWanSource string

const (
	DeviceDetailWanSourceLte     DeviceDetailWanSource = "LTE"
	DeviceDetailWanSourceWan     DeviceDetailWanSource = "WAN"
	DeviceDetailWanSourceWifiwan DeviceDetailWanSource = "WIFIWAN"
	DeviceDetailWanSourceEmpty   DeviceDetailWanSource = ""
)

// DeviceListResponse is an API object.
type DeviceListResponse struct {
	Data           []DeviceSummary `json:"data"`
	HTTPStatusCode int64           `json:"httpStatusCode"`
	Limit          *int64          `json:"limit,omitzero"`
	Offset         *int64          `json:"offset,omitzero"`
	Total          *int64          `json:"total,omitzero"`
	TraceID        string          `json:"traceId"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *DeviceListResponse) UnmarshalJSON(data []byte) error {
	type plain DeviceListResponse
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m DeviceListResponse) MarshalJSON() ([]byte, error) {
	type plain DeviceListResponse
	return core.EncodeObject(plain(m), m.Extra)
}

// DeviceLocation is an API object.
type DeviceLocation struct {
	LastUpdated int64   `json:"last_updated"`
	Latitude    float64 `json:"latitude"`
	Longitude   float64 `json:"longitude"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *DeviceLocation) UnmarshalJSON(data []byte) error {
	type plain DeviceLocation
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m DeviceLocation) MarshalJSON() ([]byte, error) {
	type plain DeviceLocation
	return core.EncodeObject(plain(m), m.Extra)
}

// DeviceSummary is an API object.
type DeviceSummary struct {
	FirmwareVersion string             `json:"firmware_version"`
	ID              string             `json:"id"`
	MacAddress      string             `json:"mac_address"`
	Model           DeviceSummaryModel `json:"model"`
	Name            string             `json:"name"`
	State           DeviceSummaryState `json:"state"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *DeviceSummary) UnmarshalJSON(data []byte) error {
	type plain DeviceSummary
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m DeviceSummary) MarshalJSON() ([]byte, error) {
	type plain DeviceSummary
	return core.EncodeObject(plain(m), m.Extra)
}

// DeviceSummaryModel lists the known values. Newer values are kept as they are.
type DeviceSummaryModel string

const (
	DeviceSummaryModelUmr           DeviceSummaryModel = "UMR"
	DeviceSummaryModelUmrIndustrial DeviceSummaryModel = "UMR Industrial"
	DeviceSummaryModelUmrUltra      DeviceSummaryModel = "UMR Ultra"
)

// DeviceSummaryState lists the known values. Newer values are kept as they are.
type DeviceSummaryState string

const (
	DeviceSummaryStateConnected       DeviceSummaryState = "CONNECTED"
	DeviceSummaryStateDisconnected    DeviceSummaryState = "DISCONNECTED"
	DeviceSummaryStateAdopting        DeviceSummaryState = "ADOPTING"
	DeviceSummaryStateAdoptingTimeout DeviceSummaryState = "ADOPTING_TIMEOUT"
	DeviceSummaryStateDownloading     DeviceSummaryState = "DOWNLOADING"
	DeviceSummaryStateUpgrading       DeviceSummaryState = "UPGRADING"
	DeviceSummaryStateRestarting      DeviceSummaryState = "RESTARTING"
	DeviceSummaryStateFactoryReset    DeviceSummaryState = "FACTORY_RESET"
	DeviceSummaryStateGettingReady    DeviceSummaryState = "GETTING_READY"
	DeviceSummaryStateRestoring       DeviceSummaryState = "RESTORING"
	DeviceSummaryStateNull            DeviceSummaryState = "NULL"
	DeviceSummaryStateDeleting        DeviceSummaryState = "DELETING"
)

// UpdateDeviceNameReq is an API object.
type UpdateDeviceNameReq struct {
	Name string `json:"name"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *UpdateDeviceNameReq) UnmarshalJSON(data []byte) error {
	type plain UpdateDeviceNameReq
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m UpdateDeviceNameReq) MarshalJSON() ([]byte, error) {
	type plain UpdateDeviceNameReq
	return core.EncodeObject(plain(m), m.Extra)
}

// UpdateNetworkReq is an API object.
type UpdateNetworkReq struct {
	DhcpLeaseTime  *int64                    `json:"dhcp_lease_time,omitzero"`
	DhcpMode       *UpdateNetworkReqDhcpMode `json:"dhcp_mode,omitzero"`
	DhcpRangeStart *string                   `json:"dhcp_range_start,omitzero"`
	DhcpRangeStop  *string                   `json:"dhcp_range_stop,omitzero"`
	HostAddress    *string                   `json:"host_address,omitzero"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *UpdateNetworkReq) UnmarshalJSON(data []byte) error {
	type plain UpdateNetworkReq
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m UpdateNetworkReq) MarshalJSON() ([]byte, error) {
	type plain UpdateNetworkReq
	return core.EncodeObject(plain(m), m.Extra)
}

// UpdateNetworkReqDhcpMode lists the known values. Newer values are kept as they are.
type UpdateNetworkReqDhcpMode string

const (
	UpdateNetworkReqDhcpModeDhcp UpdateNetworkReqDhcpMode = "dhcp"
	UpdateNetworkReqDhcpModeNone UpdateNetworkReqDhcpMode = "none"
)

// UpdateWirelessReq is an API object.
type UpdateWirelessReq struct {
	Password string `json:"password"`
	Ssid     string `json:"ssid"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *UpdateWirelessReq) UnmarshalJSON(data []byte) error {
	type plain UpdateWirelessReq
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m UpdateWirelessReq) MarshalJSON() ([]byte, error) {
	type plain UpdateWirelessReq
	return core.EncodeObject(plain(m), m.Extra)
}

// WorkspaceListResponse is an API object.
type WorkspaceListResponse struct {
	Data           []WorkspaceSummary `json:"data"`
	HTTPStatusCode int64              `json:"httpStatusCode"`
	Limit          *int64             `json:"limit,omitzero"`
	Offset         *int64             `json:"offset,omitzero"`
	Total          *int64             `json:"total,omitzero"`
	TraceID        string             `json:"traceId"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *WorkspaceListResponse) UnmarshalJSON(data []byte) error {
	type plain WorkspaceListResponse
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m WorkspaceListResponse) MarshalJSON() ([]byte, error) {
	type plain WorkspaceListResponse
	return core.EncodeObject(plain(m), m.Extra)
}

// WorkspaceSummary is an API object.
type WorkspaceSummary struct {
	IsOwner       bool                   `json:"is_owner"`
	Status        WorkspaceSummaryStatus `json:"status"`
	WorkspaceID   string                 `json:"workspace_id"`
	WorkspaceName string                 `json:"workspace_name"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *WorkspaceSummary) UnmarshalJSON(data []byte) error {
	type plain WorkspaceSummary
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m WorkspaceSummary) MarshalJSON() ([]byte, error) {
	type plain WorkspaceSummary
	return core.EncodeObject(plain(m), m.Extra)
}

// WorkspaceSummaryStatus lists the known values. Newer values are kept as they are.
type WorkspaceSummaryStatus string

const (
	WorkspaceSummaryStatusActive   WorkspaceSummaryStatus = "ACTIVE"
	WorkspaceSummaryStatusPending  WorkspaceSummaryStatus = "PENDING"
	WorkspaceSummaryStatusInactive WorkspaceSummaryStatus = "INACTIVE"
	WorkspaceSummaryStatusDeclined WorkspaceSummaryStatus = "DECLINED"
)

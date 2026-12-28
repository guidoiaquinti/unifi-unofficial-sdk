// Code generated from the official UniFi Site Manager API v1.0.0. DO NOT EDIT.

package sitemanager

import (
	"encoding/json"
	"github.com/guidoiaquinti/unifi-unofficial-sdk/sdks/go/core"
)

// APIVersion is the contract version this package was generated from.
const APIVersion = "v1.0.0"

// Device is an API object.
type Device struct {
	AdoptionTime    *string         `json:"adoptionTime,omitzero"`
	FirmwareStatus  *string         `json:"firmwareStatus,omitzero"`
	ID              *string         `json:"id,omitzero"`
	IP              *string         `json:"ip,omitzero"`
	IsConsole       *bool           `json:"isConsole,omitzero"`
	IsManaged       *bool           `json:"isManaged,omitzero"`
	Mac             *string         `json:"mac,omitzero"`
	Model           *string         `json:"model,omitzero"`
	Name            *string         `json:"name,omitzero"`
	Note            *string         `json:"note,omitzero"`
	ProductLine     *string         `json:"productLine,omitzero"`
	Shortname       *string         `json:"shortname,omitzero"`
	StartupTime     *string         `json:"startupTime,omitzero"`
	Status          *string         `json:"status,omitzero"`
	Uidb            json.RawMessage `json:"uidb,omitzero"`
	UpdateAvailable *string         `json:"updateAvailable,omitzero"`
	Version         *string         `json:"version,omitzero"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *Device) UnmarshalJSON(data []byte) error {
	type plain Device
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m Device) MarshalJSON() ([]byte, error) {
	type plain Device
	return core.EncodeObject(plain(m), m.Extra)
}

// Host is an API object.
type Host struct {
	HardwareID                *string         `json:"hardwareId,omitzero"`
	ID                        *string         `json:"id,omitzero"`
	IPAddress                 *string         `json:"ipAddress,omitzero"`
	IsBlocked                 *bool           `json:"isBlocked,omitzero"`
	LastConnectionStateChange *string         `json:"lastConnectionStateChange,omitzero"`
	LatestBackupTime          *string         `json:"latestBackupTime,omitzero"`
	Owner                     *bool           `json:"owner,omitzero"`
	RegistrationTime          *string         `json:"registrationTime,omitzero"`
	ReportedState             json.RawMessage `json:"reportedState,omitzero"`
	Type                      *string         `json:"type,omitzero"`
	UserData                  json.RawMessage `json:"userData,omitzero"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *Host) UnmarshalJSON(data []byte) error {
	type plain Host
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m Host) MarshalJSON() ([]byte, error) {
	type plain Host
	return core.EncodeObject(plain(m), m.Extra)
}

// HostDevices is an API object.
type HostDevices struct {
	Devices   []*Device `json:"devices,omitzero"`
	HostID    *string   `json:"hostId,omitzero"`
	HostName  *string   `json:"hostName,omitzero"`
	UpdatedAt *string   `json:"updatedAt,omitzero"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *HostDevices) UnmarshalJSON(data []byte) error {
	type plain HostDevices
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m HostDevices) MarshalJSON() ([]byte, error) {
	type plain HostDevices
	return core.EncodeObject(plain(m), m.Extra)
}

// HostDevicesPage is an API object.
type HostDevicesPage struct {
	Code           json.RawMessage `json:"code,omitzero"`
	Data           []*HostDevices  `json:"data,omitzero"`
	HTTPStatusCode *int64          `json:"httpStatusCode,omitzero"`
	NextToken      *string         `json:"nextToken,omitzero"`
	TraceID        *string         `json:"traceId,omitzero"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *HostDevicesPage) UnmarshalJSON(data []byte) error {
	type plain HostDevicesPage
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m HostDevicesPage) MarshalJSON() ([]byte, error) {
	type plain HostDevicesPage
	return core.EncodeObject(plain(m), m.Extra)
}

// HostPage is an API object.
type HostPage struct {
	Code           json.RawMessage `json:"code,omitzero"`
	Data           []Host          `json:"data,omitzero"`
	HTTPStatusCode *int64          `json:"httpStatusCode,omitzero"`
	NextToken      *string         `json:"nextToken,omitzero"`
	TraceID        *string         `json:"traceId,omitzero"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *HostPage) UnmarshalJSON(data []byte) error {
	type plain HostPage
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m HostPage) MarshalJSON() ([]byte, error) {
	type plain HostPage
	return core.EncodeObject(plain(m), m.Extra)
}

// HostResponse is an API object.
type HostResponse struct {
	Data           *Host   `json:"data,omitzero"`
	HTTPStatusCode *int64  `json:"httpStatusCode,omitzero"`
	TraceID        *string `json:"traceId,omitzero"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *HostResponse) UnmarshalJSON(data []byte) error {
	type plain HostResponse
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m HostResponse) MarshalJSON() ([]byte, error) {
	type plain HostResponse
	return core.EncodeObject(plain(m), m.Extra)
}

// IspMetrics is an API object.
type IspMetrics struct {
	HostID     *string             `json:"hostId,omitzero"`
	MetricType *string             `json:"metricType,omitzero"`
	Periods    []*IspMetricsPeriod `json:"periods,omitzero"`
	SiteID     *string             `json:"siteId,omitzero"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *IspMetrics) UnmarshalJSON(data []byte) error {
	type plain IspMetrics
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m IspMetrics) MarshalJSON() ([]byte, error) {
	type plain IspMetrics
	return core.EncodeObject(plain(m), m.Extra)
}

// IspMetricsPeriod is an API object.
type IspMetricsPeriod struct {
	Data       *IspMetricsPeriodData `json:"data,omitzero"`
	MetricTime *string               `json:"metricTime,omitzero"`
	Version    *string               `json:"version,omitzero"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *IspMetricsPeriod) UnmarshalJSON(data []byte) error {
	type plain IspMetricsPeriod
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m IspMetricsPeriod) MarshalJSON() ([]byte, error) {
	type plain IspMetricsPeriod
	return core.EncodeObject(plain(m), m.Extra)
}

// IspMetricsPeriodData is an API object.
type IspMetricsPeriodData struct {
	Wan *IspMetricsPeriodDataWan `json:"wan,omitzero"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *IspMetricsPeriodData) UnmarshalJSON(data []byte) error {
	type plain IspMetricsPeriodData
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m IspMetricsPeriodData) MarshalJSON() ([]byte, error) {
	type plain IspMetricsPeriodData
	return core.EncodeObject(plain(m), m.Extra)
}

// IspMetricsPeriodDataWan is an API object.
type IspMetricsPeriodDataWan struct {
	AvgLatency   *int64  `json:"avgLatency,omitzero"`
	DownloadKbps *int64  `json:"download_kbps,omitzero"`
	Downtime     *int64  `json:"downtime,omitzero"`
	IspAsn       *string `json:"ispAsn,omitzero"`
	IspName      *string `json:"ispName,omitzero"`
	MaxLatency   *int64  `json:"maxLatency,omitzero"`
	PacketLoss   *int64  `json:"packetLoss,omitzero"`
	UploadKbps   *int64  `json:"upload_kbps,omitzero"`
	Uptime       *int64  `json:"uptime,omitzero"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *IspMetricsPeriodDataWan) UnmarshalJSON(data []byte) error {
	type plain IspMetricsPeriodDataWan
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m IspMetricsPeriodDataWan) MarshalJSON() ([]byte, error) {
	type plain IspMetricsPeriodDataWan
	return core.EncodeObject(plain(m), m.Extra)
}

// IspMetricsQuery is an API object.
type IspMetricsQuery struct {
	Sites []*IspMetricsQuerySite `json:"sites,omitzero"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *IspMetricsQuery) UnmarshalJSON(data []byte) error {
	type plain IspMetricsQuery
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m IspMetricsQuery) MarshalJSON() ([]byte, error) {
	type plain IspMetricsQuery
	return core.EncodeObject(plain(m), m.Extra)
}

// IspMetricsQueryResponse is an API object.
type IspMetricsQueryResponse struct {
	Data           *IspMetricsQueryResult `json:"data,omitzero"`
	HTTPStatusCode *int64                 `json:"httpStatusCode,omitzero"`
	TraceID        *string                `json:"traceId,omitzero"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *IspMetricsQueryResponse) UnmarshalJSON(data []byte) error {
	type plain IspMetricsQueryResponse
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m IspMetricsQueryResponse) MarshalJSON() ([]byte, error) {
	type plain IspMetricsQueryResponse
	return core.EncodeObject(plain(m), m.Extra)
}

// IspMetricsQueryResult is an API object.
type IspMetricsQueryResult struct {
	Message *string       `json:"message,omitzero"`
	Metrics []*IspMetrics `json:"metrics,omitzero"`
	Status  *string       `json:"status,omitzero"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *IspMetricsQueryResult) UnmarshalJSON(data []byte) error {
	type plain IspMetricsQueryResult
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m IspMetricsQueryResult) MarshalJSON() ([]byte, error) {
	type plain IspMetricsQueryResult
	return core.EncodeObject(plain(m), m.Extra)
}

// IspMetricsQuerySite is an API object.
type IspMetricsQuerySite struct {
	BeginTimestamp *string `json:"beginTimestamp,omitzero"`
	EndTimestamp   *string `json:"endTimestamp,omitzero"`
	HostID         string  `json:"hostId"`
	SiteID         string  `json:"siteId"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *IspMetricsQuerySite) UnmarshalJSON(data []byte) error {
	type plain IspMetricsQuerySite
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m IspMetricsQuerySite) MarshalJSON() ([]byte, error) {
	type plain IspMetricsQuerySite
	return core.EncodeObject(plain(m), m.Extra)
}

// IspMetricsResponse is an API object.
type IspMetricsResponse struct {
	Data           []*IspMetrics `json:"data,omitzero"`
	HTTPStatusCode *int64        `json:"httpStatusCode,omitzero"`
	TraceID        *string       `json:"traceId,omitzero"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *IspMetricsResponse) UnmarshalJSON(data []byte) error {
	type plain IspMetricsResponse
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m IspMetricsResponse) MarshalJSON() ([]byte, error) {
	type plain IspMetricsResponse
	return core.EncodeObject(plain(m), m.Extra)
}

// SdWanConfig is an API object.
type SdWanConfig struct {
	Hubs     []SdWanConfigHub     `json:"hubs,omitzero"`
	ID       *string              `json:"id,omitzero"`
	Name     *string              `json:"name,omitzero"`
	Settings *SdWanConfigSettings `json:"settings,omitzero"`
	Spokes   []SdWanConfigSpoke   `json:"spokes,omitzero"`
	Type     *SdWanConfigType     `json:"type,omitzero"`
	Variant  *SdWanConfigVariant  `json:"variant,omitzero"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *SdWanConfig) UnmarshalJSON(data []byte) error {
	type plain SdWanConfig
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m SdWanConfig) MarshalJSON() ([]byte, error) {
	type plain SdWanConfig
	return core.EncodeObject(plain(m), m.Extra)
}

// SdWanConfigHub is an API object.
type SdWanConfigHub struct {
	HostID      *string  `json:"hostId,omitzero"`
	ID          *string  `json:"id,omitzero"`
	NetworkIDs  []string `json:"networkIds,omitzero"`
	PrimaryWan  *string  `json:"primaryWan,omitzero"`
	Routes      []string `json:"routes,omitzero"`
	SiteID      *string  `json:"siteId,omitzero"`
	WanFailover *bool    `json:"wanFailover,omitzero"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *SdWanConfigHub) UnmarshalJSON(data []byte) error {
	type plain SdWanConfigHub
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m SdWanConfigHub) MarshalJSON() ([]byte, error) {
	type plain SdWanConfigHub
	return core.EncodeObject(plain(m), m.Extra)
}

// SdWanConfigListResponse is an API object.
type SdWanConfigListResponse struct {
	Data           []SdWanConfigSummary `json:"data,omitzero"`
	HTTPStatusCode *int64               `json:"httpStatusCode,omitzero"`
	TraceID        *string              `json:"traceId,omitzero"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *SdWanConfigListResponse) UnmarshalJSON(data []byte) error {
	type plain SdWanConfigListResponse
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m SdWanConfigListResponse) MarshalJSON() ([]byte, error) {
	type plain SdWanConfigListResponse
	return core.EncodeObject(plain(m), m.Extra)
}

// SdWanConfigResponse is an API object.
type SdWanConfigResponse struct {
	Data           *SdWanConfig `json:"data,omitzero"`
	HTTPStatusCode *int64       `json:"httpStatusCode,omitzero"`
	TraceID        *string      `json:"traceId,omitzero"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *SdWanConfigResponse) UnmarshalJSON(data []byte) error {
	type plain SdWanConfigResponse
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m SdWanConfigResponse) MarshalJSON() ([]byte, error) {
	type plain SdWanConfigResponse
	return core.EncodeObject(plain(m), m.Extra)
}

// SdWanConfigSettings is an API object.
type SdWanConfigSettings struct {
	HubsInterconnect             *bool                                           `json:"hubsInterconnect,omitzero"`
	SpokeStandardSettingsEnabled *bool                                           `json:"spokeStandardSettingsEnabled,omitzero"`
	SpokeStandardSettingsValues  *SdWanConfigSettingsSpokeStandardSettingsValues `json:"spokeStandardSettingsValues,omitzero"`
	SpokeToHubRouting            *SdWanConfigSettingsSpokeToHubRouting           `json:"spokeToHubRouting,omitzero"`
	SpokeToHubTunnelsMode        *SdWanConfigSettingsSpokeToHubTunnelsMode       `json:"spokeToHubTunnelsMode,omitzero"`
	SpokesAutoScaleAndNatEnabled *bool                                           `json:"spokesAutoScaleAndNatEnabled,omitzero"`
	SpokesAutoScaleAndNatRange   *string                                         `json:"spokesAutoScaleAndNatRange,omitzero"`
	SpokesIsolate                *bool                                           `json:"spokesIsolate,omitzero"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *SdWanConfigSettings) UnmarshalJSON(data []byte) error {
	type plain SdWanConfigSettings
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m SdWanConfigSettings) MarshalJSON() ([]byte, error) {
	type plain SdWanConfigSettings
	return core.EncodeObject(plain(m), m.Extra)
}

// SdWanConfigSettingsSpokeStandardSettingsValues is an API object.
type SdWanConfigSettingsSpokeStandardSettingsValues struct {
	PrimaryWan  *string `json:"primaryWan,omitzero"`
	WanFailover *bool   `json:"wanFailover,omitzero"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *SdWanConfigSettingsSpokeStandardSettingsValues) UnmarshalJSON(data []byte) error {
	type plain SdWanConfigSettingsSpokeStandardSettingsValues
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m SdWanConfigSettingsSpokeStandardSettingsValues) MarshalJSON() ([]byte, error) {
	type plain SdWanConfigSettingsSpokeStandardSettingsValues
	return core.EncodeObject(plain(m), m.Extra)
}

// SdWanConfigSettingsSpokeToHubRouting lists the known values. Newer values are kept as they are.
type SdWanConfigSettingsSpokeToHubRouting string

const (
	SdWanConfigSettingsSpokeToHubRoutingCustom SdWanConfigSettingsSpokeToHubRouting = "custom"
	SdWanConfigSettingsSpokeToHubRoutingGeo    SdWanConfigSettingsSpokeToHubRouting = "geo"
)

// SdWanConfigSettingsSpokeToHubTunnelsMode lists the known values. Newer values are kept as they are.
type SdWanConfigSettingsSpokeToHubTunnelsMode string

const (
	SdWanConfigSettingsSpokeToHubTunnelsModeMaxResiliency SdWanConfigSettingsSpokeToHubTunnelsMode = "maxResiliency"
	SdWanConfigSettingsSpokeToHubTunnelsModeRedundant     SdWanConfigSettingsSpokeToHubTunnelsMode = "redundant"
	SdWanConfigSettingsSpokeToHubTunnelsModeScalable      SdWanConfigSettingsSpokeToHubTunnelsMode = "scalable"
)

// SdWanConfigSpoke is an API object.
type SdWanConfigSpoke struct {
	HostID       *string  `json:"hostId,omitzero"`
	HubsPriority []string `json:"hubsPriority,omitzero"`
	ID           *string  `json:"id,omitzero"`
	NetworkIDs   []string `json:"networkIds,omitzero"`
	PrimaryWan   *string  `json:"primaryWan,omitzero"`
	Routes       []string `json:"routes,omitzero"`
	SiteID       *string  `json:"siteId,omitzero"`
	WanFailover  *bool    `json:"wanFailover,omitzero"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *SdWanConfigSpoke) UnmarshalJSON(data []byte) error {
	type plain SdWanConfigSpoke
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m SdWanConfigSpoke) MarshalJSON() ([]byte, error) {
	type plain SdWanConfigSpoke
	return core.EncodeObject(plain(m), m.Extra)
}

// SdWanConfigStatus is an API object.
type SdWanConfigStatus struct {
	Errors          []map[string]json.RawMessage     `json:"errors,omitzero"`
	Fingerprint     *string                          `json:"fingerprint,omitzero"`
	GenerateStatus  *SdWanConfigStatusGenerateStatus `json:"generateStatus,omitzero"`
	Hubs            []SdWanConfigStatusHub           `json:"hubs,omitzero"`
	ID              *string                          `json:"id,omitzero"`
	LastGeneratedAt *int64                           `json:"lastGeneratedAt,omitzero"`
	Spokes          []SdWanConfigStatusSpoke         `json:"spokes,omitzero"`
	UpdatedAt       *int64                           `json:"updatedAt,omitzero"`
	Warnings        []map[string]json.RawMessage     `json:"warnings,omitzero"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *SdWanConfigStatus) UnmarshalJSON(data []byte) error {
	type plain SdWanConfigStatus
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m SdWanConfigStatus) MarshalJSON() ([]byte, error) {
	type plain SdWanConfigStatus
	return core.EncodeObject(plain(m), m.Extra)
}

// SdWanConfigStatusGenerateStatus lists the known values. Newer values are kept as they are.
type SdWanConfigStatusGenerateStatus string

const (
	SdWanConfigStatusGenerateStatusOk             SdWanConfigStatusGenerateStatus = "OK"
	SdWanConfigStatusGenerateStatusGenerating     SdWanConfigStatusGenerateStatus = "GENERATING"
	SdWanConfigStatusGenerateStatusGenerateFailed SdWanConfigStatusGenerateStatus = "GENERATE_FAILED"
)

// SdWanConfigStatusHub is an API object.
type SdWanConfigStatusHub struct {
	ApplyStatus                        *SdWanConfigStatusHubApplyStatus        `json:"applyStatus,omitzero"`
	Errors                             []map[string]json.RawMessage            `json:"errors,omitzero"`
	HostID                             *string                                 `json:"hostId,omitzero"`
	ID                                 *string                                 `json:"id,omitzero"`
	Name                               *string                                 `json:"name,omitzero"`
	Networks                           []SdWanConfigStatusHubNetwork           `json:"networks,omitzero"`
	NumberOfTunnelsUsedByOtherFeatures *int64                                  `json:"numberOfTunnelsUsedByOtherFeatures,omitzero"`
	PrimaryWanStatus                   *SdWanConfigStatusHubPrimaryWanStatus   `json:"primaryWanStatus,omitzero"`
	Routes                             []SdWanConfigStatusHubRoute             `json:"routes,omitzero"`
	SecondaryWanStatus                 *SdWanConfigStatusHubSecondaryWanStatus `json:"secondaryWanStatus,omitzero"`
	SiteID                             *string                                 `json:"siteId,omitzero"`
	Warnings                           []map[string]json.RawMessage            `json:"warnings,omitzero"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *SdWanConfigStatusHub) UnmarshalJSON(data []byte) error {
	type plain SdWanConfigStatusHub
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m SdWanConfigStatusHub) MarshalJSON() ([]byte, error) {
	type plain SdWanConfigStatusHub
	return core.EncodeObject(plain(m), m.Extra)
}

// SdWanConfigStatusHubApplyStatus lists the known values. Newer values are kept as they are.
type SdWanConfigStatusHubApplyStatus string

const (
	SdWanConfigStatusHubApplyStatusOk           SdWanConfigStatusHubApplyStatus = "ok"
	SdWanConfigStatusHubApplyStatusCreating     SdWanConfigStatusHubApplyStatus = "creating"
	SdWanConfigStatusHubApplyStatusUpdating     SdWanConfigStatusHubApplyStatus = "updating"
	SdWanConfigStatusHubApplyStatusRemoving     SdWanConfigStatusHubApplyStatus = "removing"
	SdWanConfigStatusHubApplyStatusCreateFailed SdWanConfigStatusHubApplyStatus = "createFailed"
	SdWanConfigStatusHubApplyStatusUpdateFailed SdWanConfigStatusHubApplyStatus = "updateFailed"
	SdWanConfigStatusHubApplyStatusRemoveFailed SdWanConfigStatusHubApplyStatus = "removeFailed"
)

// SdWanConfigStatusHubNetwork is an API object.
type SdWanConfigStatusHubNetwork struct {
	Errors    []map[string]json.RawMessage `json:"errors,omitzero"`
	Name      *string                      `json:"name,omitzero"`
	NetworkID *string                      `json:"networkId,omitzero"`
	Warnings  []map[string]json.RawMessage `json:"warnings,omitzero"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *SdWanConfigStatusHubNetwork) UnmarshalJSON(data []byte) error {
	type plain SdWanConfigStatusHubNetwork
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m SdWanConfigStatusHubNetwork) MarshalJSON() ([]byte, error) {
	type plain SdWanConfigStatusHubNetwork
	return core.EncodeObject(plain(m), m.Extra)
}

// SdWanConfigStatusHubPrimaryWanStatus is an API object.
type SdWanConfigStatusHubPrimaryWanStatus struct {
	InternetIssues []map[string]json.RawMessage `json:"internetIssues,omitzero"`
	IP             *string                      `json:"ip,omitzero"`
	Latency        *float64                     `json:"latency,omitzero"`
	WanID          *string                      `json:"wanId,omitzero"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *SdWanConfigStatusHubPrimaryWanStatus) UnmarshalJSON(data []byte) error {
	type plain SdWanConfigStatusHubPrimaryWanStatus
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m SdWanConfigStatusHubPrimaryWanStatus) MarshalJSON() ([]byte, error) {
	type plain SdWanConfigStatusHubPrimaryWanStatus
	return core.EncodeObject(plain(m), m.Extra)
}

// SdWanConfigStatusHubRoute is an API object.
type SdWanConfigStatusHubRoute struct {
	Errors     []map[string]json.RawMessage `json:"errors,omitzero"`
	RouteValue *string                      `json:"routeValue,omitzero"`
	Warnings   []map[string]json.RawMessage `json:"warnings,omitzero"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *SdWanConfigStatusHubRoute) UnmarshalJSON(data []byte) error {
	type plain SdWanConfigStatusHubRoute
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m SdWanConfigStatusHubRoute) MarshalJSON() ([]byte, error) {
	type plain SdWanConfigStatusHubRoute
	return core.EncodeObject(plain(m), m.Extra)
}

// SdWanConfigStatusHubSecondaryWanStatus is an API object.
type SdWanConfigStatusHubSecondaryWanStatus struct {
	InternetIssues []map[string]json.RawMessage `json:"internetIssues,omitzero"`
	IP             *string                      `json:"ip,omitzero"`
	Latency        *float64                     `json:"latency,omitzero"`
	WanID          *string                      `json:"wanId,omitzero"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *SdWanConfigStatusHubSecondaryWanStatus) UnmarshalJSON(data []byte) error {
	type plain SdWanConfigStatusHubSecondaryWanStatus
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m SdWanConfigStatusHubSecondaryWanStatus) MarshalJSON() ([]byte, error) {
	type plain SdWanConfigStatusHubSecondaryWanStatus
	return core.EncodeObject(plain(m), m.Extra)
}

// SdWanConfigStatusResponse is an API object.
type SdWanConfigStatusResponse struct {
	Data           *SdWanConfigStatus `json:"data,omitzero"`
	HTTPStatusCode *int64             `json:"httpStatusCode,omitzero"`
	TraceID        *string            `json:"traceId,omitzero"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *SdWanConfigStatusResponse) UnmarshalJSON(data []byte) error {
	type plain SdWanConfigStatusResponse
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m SdWanConfigStatusResponse) MarshalJSON() ([]byte, error) {
	type plain SdWanConfigStatusResponse
	return core.EncodeObject(plain(m), m.Extra)
}

// SdWanConfigStatusSpoke is an API object.
type SdWanConfigStatusSpoke struct {
	ApplyStatus                        *SdWanConfigStatusSpokeApplyStatus        `json:"applyStatus,omitzero"`
	Connections                        []SdWanConfigStatusSpokeConnection        `json:"connections,omitzero"`
	Errors                             []map[string]json.RawMessage              `json:"errors,omitzero"`
	HostID                             *string                                   `json:"hostId,omitzero"`
	ID                                 *string                                   `json:"id,omitzero"`
	Name                               *string                                   `json:"name,omitzero"`
	Networks                           []SdWanConfigStatusSpokeNetwork           `json:"networks,omitzero"`
	NumberOfTunnelsUsedByOtherFeatures *int64                                    `json:"numberOfTunnelsUsedByOtherFeatures,omitzero"`
	PrimaryWanStatus                   *SdWanConfigStatusSpokePrimaryWanStatus   `json:"primaryWanStatus,omitzero"`
	Routes                             []SdWanConfigStatusSpokeRoute             `json:"routes,omitzero"`
	SecondaryWanStatus                 *SdWanConfigStatusSpokeSecondaryWanStatus `json:"secondaryWanStatus,omitzero"`
	SiteID                             *string                                   `json:"siteId,omitzero"`
	Warnings                           []map[string]json.RawMessage              `json:"warnings,omitzero"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *SdWanConfigStatusSpoke) UnmarshalJSON(data []byte) error {
	type plain SdWanConfigStatusSpoke
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m SdWanConfigStatusSpoke) MarshalJSON() ([]byte, error) {
	type plain SdWanConfigStatusSpoke
	return core.EncodeObject(plain(m), m.Extra)
}

// SdWanConfigStatusSpokeApplyStatus lists the known values. Newer values are kept as they are.
type SdWanConfigStatusSpokeApplyStatus string

const (
	SdWanConfigStatusSpokeApplyStatusOk           SdWanConfigStatusSpokeApplyStatus = "ok"
	SdWanConfigStatusSpokeApplyStatusCreating     SdWanConfigStatusSpokeApplyStatus = "creating"
	SdWanConfigStatusSpokeApplyStatusUpdating     SdWanConfigStatusSpokeApplyStatus = "updating"
	SdWanConfigStatusSpokeApplyStatusRemoving     SdWanConfigStatusSpokeApplyStatus = "removing"
	SdWanConfigStatusSpokeApplyStatusCreateFailed SdWanConfigStatusSpokeApplyStatus = "createFailed"
	SdWanConfigStatusSpokeApplyStatusUpdateFailed SdWanConfigStatusSpokeApplyStatus = "updateFailed"
	SdWanConfigStatusSpokeApplyStatusRemoveFailed SdWanConfigStatusSpokeApplyStatus = "removeFailed"
)

// SdWanConfigStatusSpokeConnection is an API object.
type SdWanConfigStatusSpokeConnection struct {
	HubID   *string                                  `json:"hubId,omitzero"`
	Tunnels []SdWanConfigStatusSpokeConnectionTunnel `json:"tunnels,omitzero"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *SdWanConfigStatusSpokeConnection) UnmarshalJSON(data []byte) error {
	type plain SdWanConfigStatusSpokeConnection
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m SdWanConfigStatusSpokeConnection) MarshalJSON() ([]byte, error) {
	type plain SdWanConfigStatusSpokeConnection
	return core.EncodeObject(plain(m), m.Extra)
}

// SdWanConfigStatusSpokeConnectionTunnel is an API object.
type SdWanConfigStatusSpokeConnectionTunnel struct {
	HubWanID   *string                                       `json:"hubWanId,omitzero"`
	SpokeWanID *string                                       `json:"spokeWanId,omitzero"`
	Status     *SdWanConfigStatusSpokeConnectionTunnelStatus `json:"status,omitzero"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *SdWanConfigStatusSpokeConnectionTunnel) UnmarshalJSON(data []byte) error {
	type plain SdWanConfigStatusSpokeConnectionTunnel
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m SdWanConfigStatusSpokeConnectionTunnel) MarshalJSON() ([]byte, error) {
	type plain SdWanConfigStatusSpokeConnectionTunnel
	return core.EncodeObject(plain(m), m.Extra)
}

// SdWanConfigStatusSpokeConnectionTunnelStatus lists the known values. Newer values are kept as they are.
type SdWanConfigStatusSpokeConnectionTunnelStatus string

const (
	SdWanConfigStatusSpokeConnectionTunnelStatusConnected    SdWanConfigStatusSpokeConnectionTunnelStatus = "connected"
	SdWanConfigStatusSpokeConnectionTunnelStatusDisconnected SdWanConfigStatusSpokeConnectionTunnelStatus = "disconnected"
	SdWanConfigStatusSpokeConnectionTunnelStatusPending      SdWanConfigStatusSpokeConnectionTunnelStatus = "pending"
)

// SdWanConfigStatusSpokeNetwork is an API object.
type SdWanConfigStatusSpokeNetwork struct {
	Errors    []map[string]json.RawMessage `json:"errors,omitzero"`
	Name      *string                      `json:"name,omitzero"`
	NetworkID *string                      `json:"networkId,omitzero"`
	Warnings  []map[string]json.RawMessage `json:"warnings,omitzero"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *SdWanConfigStatusSpokeNetwork) UnmarshalJSON(data []byte) error {
	type plain SdWanConfigStatusSpokeNetwork
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m SdWanConfigStatusSpokeNetwork) MarshalJSON() ([]byte, error) {
	type plain SdWanConfigStatusSpokeNetwork
	return core.EncodeObject(plain(m), m.Extra)
}

// SdWanConfigStatusSpokePrimaryWanStatus is an API object.
type SdWanConfigStatusSpokePrimaryWanStatus struct {
	InternetIssues []map[string]json.RawMessage `json:"internetIssues,omitzero"`
	IP             *string                      `json:"ip,omitzero"`
	Latency        *float64                     `json:"latency,omitzero"`
	WanID          *string                      `json:"wanId,omitzero"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *SdWanConfigStatusSpokePrimaryWanStatus) UnmarshalJSON(data []byte) error {
	type plain SdWanConfigStatusSpokePrimaryWanStatus
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m SdWanConfigStatusSpokePrimaryWanStatus) MarshalJSON() ([]byte, error) {
	type plain SdWanConfigStatusSpokePrimaryWanStatus
	return core.EncodeObject(plain(m), m.Extra)
}

// SdWanConfigStatusSpokeRoute is an API object.
type SdWanConfigStatusSpokeRoute struct {
	Errors     []map[string]json.RawMessage `json:"errors,omitzero"`
	RouteValue *string                      `json:"routeValue,omitzero"`
	Warnings   []map[string]json.RawMessage `json:"warnings,omitzero"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *SdWanConfigStatusSpokeRoute) UnmarshalJSON(data []byte) error {
	type plain SdWanConfigStatusSpokeRoute
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m SdWanConfigStatusSpokeRoute) MarshalJSON() ([]byte, error) {
	type plain SdWanConfigStatusSpokeRoute
	return core.EncodeObject(plain(m), m.Extra)
}

// SdWanConfigStatusSpokeSecondaryWanStatus is an API object.
type SdWanConfigStatusSpokeSecondaryWanStatus struct {
	InternetIssues []map[string]json.RawMessage `json:"internetIssues,omitzero"`
	IP             *string                      `json:"ip,omitzero"`
	Latency        *float64                     `json:"latency,omitzero"`
	WanID          *string                      `json:"wanId,omitzero"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *SdWanConfigStatusSpokeSecondaryWanStatus) UnmarshalJSON(data []byte) error {
	type plain SdWanConfigStatusSpokeSecondaryWanStatus
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m SdWanConfigStatusSpokeSecondaryWanStatus) MarshalJSON() ([]byte, error) {
	type plain SdWanConfigStatusSpokeSecondaryWanStatus
	return core.EncodeObject(plain(m), m.Extra)
}

// SdWanConfigSummary is an API object.
type SdWanConfigSummary struct {
	ID   *string          `json:"id,omitzero"`
	Name *string          `json:"name,omitzero"`
	Type *SdWanConfigType `json:"type,omitzero"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *SdWanConfigSummary) UnmarshalJSON(data []byte) error {
	type plain SdWanConfigSummary
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m SdWanConfigSummary) MarshalJSON() ([]byte, error) {
	type plain SdWanConfigSummary
	return core.EncodeObject(plain(m), m.Extra)
}

// SdWanConfigType lists the known values. Newer values are kept as they are.
type SdWanConfigType string

const (
	SdWanConfigTypeSdwanHbsp SdWanConfigType = "sdwan-hbsp"
)

// SdWanConfigVariant lists the known values. Newer values are kept as they are.
type SdWanConfigVariant string

const (
	SdWanConfigVariantDistributed SdWanConfigVariant = "distributed"
	SdWanConfigVariantFailover    SdWanConfigVariant = "failover"
	SdWanConfigVariantSingle      SdWanConfigVariant = "single"
)

// Site is an API object.
type Site struct {
	HostID     *string         `json:"hostId,omitzero"`
	IsOwner    *bool           `json:"isOwner,omitzero"`
	Meta       json.RawMessage `json:"meta,omitzero"`
	Permission *string         `json:"permission,omitzero"`
	SiteID     *string         `json:"siteId,omitzero"`
	Statistics json.RawMessage `json:"statistics,omitzero"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *Site) UnmarshalJSON(data []byte) error {
	type plain Site
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m Site) MarshalJSON() ([]byte, error) {
	type plain Site
	return core.EncodeObject(plain(m), m.Extra)
}

// SitePage is an API object.
type SitePage struct {
	Code           json.RawMessage `json:"code,omitzero"`
	Data           []*Site         `json:"data,omitzero"`
	HTTPStatusCode *int64          `json:"httpStatusCode,omitzero"`
	NextToken      *string         `json:"nextToken,omitzero"`
	TraceID        *string         `json:"traceId,omitzero"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *SitePage) UnmarshalJSON(data []byte) error {
	type plain SitePage
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m SitePage) MarshalJSON() ([]byte, error) {
	type plain SitePage
	return core.EncodeObject(plain(m), m.Extra)
}

// Whoami is an API object.
type Whoami struct {
	Grants    *WhoamiGrants    `json:"grants,omitzero"`
	Key       *WhoamiKey       `json:"key,omitzero"`
	KeyGrants []WhoamiKeyGrant `json:"keyGrants,omitzero"`
	Principal *WhoamiPrincipal `json:"principal,omitzero"`
	Reach     []WhoamiReach    `json:"reach,omitzero"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *Whoami) UnmarshalJSON(data []byte) error {
	type plain Whoami
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m Whoami) MarshalJSON() ([]byte, error) {
	type plain Whoami
	return core.EncodeObject(plain(m), m.Extra)
}

// WhoamiGrants is an API object.
type WhoamiGrants struct {
	AppScope         []string                      `json:"appScope,omitzero"`
	Hosts            *WhoamiGrantsHosts            `json:"hosts,omitzero"`
	Scope            []string                      `json:"scope,omitzero"`
	SubscriberGroups *WhoamiGrantsSubscriberGroups `json:"subscriberGroups,omitzero"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *WhoamiGrants) UnmarshalJSON(data []byte) error {
	type plain WhoamiGrants
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m WhoamiGrants) MarshalJSON() ([]byte, error) {
	type plain WhoamiGrants
	return core.EncodeObject(plain(m), m.Extra)
}

// WhoamiGrantsHosts is an API object.
type WhoamiGrantsHosts struct {
	Count    *int64 `json:"count,omitzero"`
	Wildcard *bool  `json:"wildcard,omitzero"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *WhoamiGrantsHosts) UnmarshalJSON(data []byte) error {
	type plain WhoamiGrantsHosts
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m WhoamiGrantsHosts) MarshalJSON() ([]byte, error) {
	type plain WhoamiGrantsHosts
	return core.EncodeObject(plain(m), m.Extra)
}

// WhoamiGrantsSubscriberGroups is an API object.
type WhoamiGrantsSubscriberGroups struct {
	Count    *int64 `json:"count,omitzero"`
	Wildcard *bool  `json:"wildcard,omitzero"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *WhoamiGrantsSubscriberGroups) UnmarshalJSON(data []byte) error {
	type plain WhoamiGrantsSubscriberGroups
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m WhoamiGrantsSubscriberGroups) MarshalJSON() ([]byte, error) {
	type plain WhoamiGrantsSubscriberGroups
	return core.EncodeObject(plain(m), m.Extra)
}

// WhoamiKey is an API object.
type WhoamiKey struct {
	ExpiresAt *string        `json:"expiresAt,omitzero"`
	ID        *string        `json:"id,omitzero"`
	Type      *WhoamiKeyType `json:"type,omitzero"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *WhoamiKey) UnmarshalJSON(data []byte) error {
	type plain WhoamiKey
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m WhoamiKey) MarshalJSON() ([]byte, error) {
	type plain WhoamiKey
	return core.EncodeObject(plain(m), m.Extra)
}

// WhoamiKeyGrant is an API object.
type WhoamiKeyGrant struct {
	Access           *WhoamiKeyGrantAccess           `json:"access,omitzero"`
	Apps             []string                        `json:"apps,omitzero"`
	Hosts            *WhoamiKeyGrantHosts            `json:"hosts,omitzero"`
	Scope            []string                        `json:"scope,omitzero"`
	SubscriberGroups *WhoamiKeyGrantSubscriberGroups `json:"subscriberGroups,omitzero"`
	Surface          *WhoamiKeyGrantSurface          `json:"surface,omitzero"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *WhoamiKeyGrant) UnmarshalJSON(data []byte) error {
	type plain WhoamiKeyGrant
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m WhoamiKeyGrant) MarshalJSON() ([]byte, error) {
	type plain WhoamiKeyGrant
	return core.EncodeObject(plain(m), m.Extra)
}

// WhoamiKeyGrantAccess lists the known values. Newer values are kept as they are.
type WhoamiKeyGrantAccess string

const (
	WhoamiKeyGrantAccessRead WhoamiKeyGrantAccess = "read"
	WhoamiKeyGrantAccessFull WhoamiKeyGrantAccess = "full"
)

// WhoamiKeyGrantHosts is an API object.
type WhoamiKeyGrantHosts struct {
	Count    *int64 `json:"count,omitzero"`
	Wildcard *bool  `json:"wildcard,omitzero"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *WhoamiKeyGrantHosts) UnmarshalJSON(data []byte) error {
	type plain WhoamiKeyGrantHosts
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m WhoamiKeyGrantHosts) MarshalJSON() ([]byte, error) {
	type plain WhoamiKeyGrantHosts
	return core.EncodeObject(plain(m), m.Extra)
}

// WhoamiKeyGrantSubscriberGroups is an API object.
type WhoamiKeyGrantSubscriberGroups struct {
	Count    *int64 `json:"count,omitzero"`
	Wildcard *bool  `json:"wildcard,omitzero"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *WhoamiKeyGrantSubscriberGroups) UnmarshalJSON(data []byte) error {
	type plain WhoamiKeyGrantSubscriberGroups
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m WhoamiKeyGrantSubscriberGroups) MarshalJSON() ([]byte, error) {
	type plain WhoamiKeyGrantSubscriberGroups
	return core.EncodeObject(plain(m), m.Extra)
}

// WhoamiKeyGrantSurface lists the known values. Newer values are kept as they are.
type WhoamiKeyGrantSurface string

const (
	WhoamiKeyGrantSurfaceSiteManager WhoamiKeyGrantSurface = "site-manager"
	WhoamiKeyGrantSurfaceConnector   WhoamiKeyGrantSurface = "connector"
	WhoamiKeyGrantSurfaceMobility    WhoamiKeyGrantSurface = "mobility"
	WhoamiKeyGrantSurfaceCarrier     WhoamiKeyGrantSurface = "carrier"
)

// WhoamiKeyType lists the known values. Newer values are kept as they are.
type WhoamiKeyType string

const (
	WhoamiKeyTypeSiteManager WhoamiKeyType = "SITE_MANAGER"
	WhoamiKeyTypeOrg         WhoamiKeyType = "ORG"
	WhoamiKeyTypeMobility    WhoamiKeyType = "MOBILITY"
	WhoamiKeyTypeIsp         WhoamiKeyType = "ISP"
)

// WhoamiPrincipal is an API object.
type WhoamiPrincipal struct {
	OrgID  *string `json:"orgId,omitzero"`
	UserID *string `json:"userId,omitzero"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *WhoamiPrincipal) UnmarshalJSON(data []byte) error {
	type plain WhoamiPrincipal
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m WhoamiPrincipal) MarshalJSON() ([]byte, error) {
	type plain WhoamiPrincipal
	return core.EncodeObject(plain(m), m.Extra)
}

// WhoamiReach is an API object.
type WhoamiReach struct {
	Allowed      *bool               `json:"allowed,omitzero"`
	Applications []string            `json:"applications,omitzero"`
	Reason       *string             `json:"reason,omitzero"`
	Surface      *WhoamiReachSurface `json:"surface,omitzero"`
	Verbs        []string            `json:"verbs,omitzero"`
	Writes       *bool               `json:"writes,omitzero"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *WhoamiReach) UnmarshalJSON(data []byte) error {
	type plain WhoamiReach
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m WhoamiReach) MarshalJSON() ([]byte, error) {
	type plain WhoamiReach
	return core.EncodeObject(plain(m), m.Extra)
}

// WhoamiReachSurface lists the known values. Newer values are kept as they are.
type WhoamiReachSurface string

const (
	WhoamiReachSurfaceSiteManager WhoamiReachSurface = "site-manager"
	WhoamiReachSurfaceConnector   WhoamiReachSurface = "connector"
	WhoamiReachSurfaceMobility    WhoamiReachSurface = "mobility"
	WhoamiReachSurfaceCarrier     WhoamiReachSurface = "carrier"
)

// WhoamiResponse is an API object.
type WhoamiResponse struct {
	Data           *Whoami `json:"data,omitzero"`
	HTTPStatusCode *int64  `json:"httpStatusCode,omitzero"`
	TraceID        *string `json:"traceId,omitzero"`

	// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.
	Extra core.Extra `json:"-"`
}

func (m *WhoamiResponse) UnmarshalJSON(data []byte) error {
	type plain WhoamiResponse
	return core.DecodeObject(data, (*plain)(m), &m.Extra)
}

func (m WhoamiResponse) MarshalJSON() ([]byte, error) {
	type plain WhoamiResponse
	return core.EncodeObject(plain(m), m.Extra)
}

// Code generated from the official UniFi Mobility API v1.0.0. DO NOT EDIT.

use serde::{Deserialize, Serialize};
use serde_json::{Map, Value};

/// The contract version this module was generated from.
pub const API_VERSION: &str = "v1.0.0";

/// AdminListResponse object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct AdminListResponse {
    #[serde(rename = "data", default, deserialize_with = "crate::core::or_default")]
    pub data: Vec<AdminSummary>,
    #[serde(
        rename = "httpStatusCode",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub http_status_code: i64,
    #[serde(rename = "limit", default, skip_serializing_if = "Option::is_none")]
    pub limit: Option<i64>,
    #[serde(rename = "offset", default, skip_serializing_if = "Option::is_none")]
    pub offset: Option<i64>,
    #[serde(rename = "total", default, skip_serializing_if = "Option::is_none")]
    pub total: Option<i64>,
    #[serde(
        rename = "traceId",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub trace_id: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// AdminPermission object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct AdminPermission {
    #[serde(rename = "umr", default, skip_serializing_if = "Option::is_none")]
    pub umr: Option<AdminPermissionUmr>,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

crate::core::open_enum! {
    /// Known values. Newer ones are kept in `Unknown`.
    pub enum AdminPermissionUmr {
        All = "ALL",
        ViewOnly = "VIEW_ONLY",
        None = "NONE",
    }
}

/// AdminSummary object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct AdminSummary {
    #[serde(
        rename = "email",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub email: String,
    #[serde(
        rename = "is_owner",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub is_owner: bool,
    #[serde(rename = "name", default, deserialize_with = "crate::core::or_default")]
    pub name: String,
    #[serde(rename = "permissions", default)]
    pub permissions: Option<AdminPermission>,
    #[serde(
        rename = "status",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub status: AdminSummaryStatus,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

crate::core::open_enum! {
    /// Known values. Newer ones are kept in `Unknown`.
    pub enum AdminSummaryStatus {
        Active = "ACTIVE",
        Pending = "PENDING",
        Inactive = "INACTIVE",
        Declined = "DECLINED",
    }
}

/// DeviceClient object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct DeviceClient {
    #[serde(
        rename = "connection_status",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub connection_status: DeviceClientConnectionStatus,
    #[serde(
        rename = "ip_address",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub ip_address: String,
    #[serde(
        rename = "is_blocked",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub is_blocked: bool,
    #[serde(rename = "mac", default, deserialize_with = "crate::core::or_default")]
    pub mac: String,
    #[serde(rename = "name", default, deserialize_with = "crate::core::or_default")]
    pub name: String,
    #[serde(rename = "type", default, deserialize_with = "crate::core::or_default")]
    pub r#type: DeviceClientType,
    #[serde(
        rename = "wifi_experience",
        default,
        skip_serializing_if = "Option::is_none",
        deserialize_with = "crate::core::present"
    )]
    pub wifi_experience: Option<Option<i64>>,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

crate::core::open_enum! {
    /// Known values. Newer ones are kept in `Unknown`.
    pub enum DeviceClientConnectionStatus {
        Online = "ONLINE",
        Offline = "OFFLINE",
        Blocked = "BLOCKED",
    }
}

/// DeviceClientListResponse object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct DeviceClientListResponse {
    #[serde(rename = "data", default, deserialize_with = "crate::core::or_default")]
    pub data: Vec<DeviceClient>,
    #[serde(
        rename = "httpStatusCode",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub http_status_code: i64,
    #[serde(rename = "limit", default, skip_serializing_if = "Option::is_none")]
    pub limit: Option<i64>,
    #[serde(rename = "offset", default, skip_serializing_if = "Option::is_none")]
    pub offset: Option<i64>,
    #[serde(rename = "total", default, skip_serializing_if = "Option::is_none")]
    pub total: Option<i64>,
    #[serde(
        rename = "traceId",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub trace_id: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

crate::core::open_enum! {
    /// Known values. Newer ones are kept in `Unknown`.
    pub enum DeviceClientType {
        Wired = "WIRED",
        Wireless = "WIRELESS",
    }
}

/// DeviceDetail object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct DeviceDetail {
    #[serde(
        rename = "cellular_data_limit_bytes",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub cellular_data_limit_bytes: Option<i64>,
    #[serde(
        rename = "cellular_data_usage_bytes",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub cellular_data_usage_bytes: Option<i64>,
    #[serde(
        rename = "client_count",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub client_count: Option<i64>,
    #[serde(
        rename = "ddns_profile_names",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub ddns_profile_names: Option<Vec<String>>,
    #[serde(
        rename = "device_mode",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub device_mode: Option<DeviceDetailDeviceMode>,
    #[serde(
        rename = "enabled_wans",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub enabled_wans: Option<Vec<DeviceDetailEnabledWan>>,
    #[serde(
        rename = "firewall_rule_names",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub firewall_rule_names: Option<Vec<String>>,
    #[serde(
        rename = "firmware_version",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub firmware_version: String,
    #[serde(
        rename = "host_address",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub host_address: Option<String>,
    #[serde(rename = "id", default, deserialize_with = "crate::core::or_default")]
    pub id: String,
    #[serde(rename = "isp", default, skip_serializing_if = "Option::is_none")]
    pub isp: Option<String>,
    #[serde(rename = "location", default, skip_serializing_if = "Option::is_none")]
    pub location: Option<DeviceLocation>,
    #[serde(
        rename = "lte_signal_level",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub lte_signal_level: Option<DeviceDetailLteSignalLevel>,
    #[serde(
        rename = "mac_address",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub mac_address: String,
    #[serde(
        rename = "memory_usage_percent",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub memory_usage_percent: Option<i64>,
    #[serde(
        rename = "model",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub model: DeviceSummaryModel,
    #[serde(rename = "name", default, deserialize_with = "crate::core::or_default")]
    pub name: String,
    #[serde(
        rename = "poe_passthrough",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub poe_passthrough: Option<bool>,
    #[serde(
        rename = "routing_rule_names",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub routing_rule_names: Option<Vec<String>>,
    #[serde(
        rename = "state",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub state: DeviceSummaryState,
    #[serde(
        rename = "subscription_plan",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub subscription_plan: Option<DeviceDetailSubscriptionPlan>,
    #[serde(
        rename = "subscription_status",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub subscription_status: Option<DeviceDetailSubscriptionStatus>,
    #[serde(
        rename = "tx_power_level",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub tx_power_level: Option<DeviceDetailTxPowerLevel>,
    #[serde(
        rename = "uptime_seconds",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub uptime_seconds: Option<i64>,
    #[serde(
        rename = "vpn_profile_name",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub vpn_profile_name: Option<String>,
    #[serde(
        rename = "vpn_status",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub vpn_status: Option<DeviceDetailVpnStatus>,
    #[serde(rename = "wan_ip", default, skip_serializing_if = "Option::is_none")]
    pub wan_ip: Option<String>,
    #[serde(
        rename = "wan_source",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub wan_source: Option<DeviceDetailWanSource>,
    #[serde(
        rename = "wifi_enabled",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub wifi_enabled: Option<bool>,
    #[serde(rename = "wifi_ssid", default, skip_serializing_if = "Option::is_none")]
    pub wifi_ssid: Option<String>,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

crate::core::open_enum! {
    /// Known values. Newer ones are kept in `Unknown`.
    pub enum DeviceDetailDeviceMode {
        Router = "ROUTER",
        Wanbridge = "WANBRIDGE",
        Ltepass = "LTEPASS",
    }
}

crate::core::open_enum! {
    /// Known values. Newer ones are kept in `Unknown`.
    pub enum DeviceDetailEnabledWan {
        Lte = "LTE",
        Wan = "WAN",
        Wifiwan = "WIFIWAN",
    }
}

crate::core::open_enum! {
    /// Known values. Newer ones are kept in `Unknown`.
    pub enum DeviceDetailLteSignalLevel {
        NoSignal = "NO_SIGNAL",
        Poor = "POOR",
        Fair = "FAIR",
        Strong = "STRONG",
        Empty = "",
    }
}

/// DeviceDetailResponse object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct DeviceDetailResponse {
    #[serde(rename = "data", default, deserialize_with = "crate::core::or_default")]
    pub data: DeviceDetail,
    #[serde(
        rename = "httpStatusCode",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub http_status_code: i64,
    #[serde(
        rename = "traceId",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub trace_id: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

crate::core::open_enum! {
    /// Known values. Newer ones are kept in `Unknown`.
    pub enum DeviceDetailSubscriptionPlan {
        FreeTrial = "FREE_TRIAL",
        N1Gb = "1GB",
        N5Gb = "5GB",
        N20Gb = "20GB",
        N2Gb = "2GB",
        Cloud = "CLOUD",
        Empty = "",
    }
}

crate::core::open_enum! {
    /// Known values. Newer ones are kept in `Unknown`.
    pub enum DeviceDetailSubscriptionStatus {
        Active = "ACTIVE",
        Inactive = "INACTIVE",
        Pending = "PENDING",
        Failed = "FAILED",
    }
}

crate::core::open_enum! {
    /// Known values. Newer ones are kept in `Unknown`.
    pub enum DeviceDetailTxPowerLevel {
        High = "HIGH",
        Medium = "MEDIUM",
        Low = "LOW",
        Empty = "",
    }
}

crate::core::open_enum! {
    /// Known values. Newer ones are kept in `Unknown`.
    pub enum DeviceDetailVpnStatus {
        Connecting = "CONNECTING",
        Connected = "CONNECTED",
        Disconnected = "DISCONNECTED",
        Failed = "FAILED",
        Empty = "",
    }
}

crate::core::open_enum! {
    /// Known values. Newer ones are kept in `Unknown`.
    pub enum DeviceDetailWanSource {
        Lte = "LTE",
        Wan = "WAN",
        Wifiwan = "WIFIWAN",
        Empty = "",
    }
}

/// DeviceListResponse object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct DeviceListResponse {
    #[serde(rename = "data", default, deserialize_with = "crate::core::or_default")]
    pub data: Vec<DeviceSummary>,
    #[serde(
        rename = "httpStatusCode",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub http_status_code: i64,
    #[serde(rename = "limit", default, skip_serializing_if = "Option::is_none")]
    pub limit: Option<i64>,
    #[serde(rename = "offset", default, skip_serializing_if = "Option::is_none")]
    pub offset: Option<i64>,
    #[serde(rename = "total", default, skip_serializing_if = "Option::is_none")]
    pub total: Option<i64>,
    #[serde(
        rename = "traceId",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub trace_id: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// DeviceLocation object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct DeviceLocation {
    #[serde(
        rename = "last_updated",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub last_updated: i64,
    #[serde(
        rename = "latitude",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub latitude: f64,
    #[serde(
        rename = "longitude",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub longitude: f64,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// DeviceSummary object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct DeviceSummary {
    #[serde(
        rename = "firmware_version",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub firmware_version: String,
    #[serde(rename = "id", default, deserialize_with = "crate::core::or_default")]
    pub id: String,
    #[serde(
        rename = "mac_address",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub mac_address: String,
    #[serde(
        rename = "model",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub model: DeviceSummaryModel,
    #[serde(rename = "name", default, deserialize_with = "crate::core::or_default")]
    pub name: String,
    #[serde(
        rename = "state",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub state: DeviceSummaryState,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

crate::core::open_enum! {
    /// Known values. Newer ones are kept in `Unknown`.
    pub enum DeviceSummaryModel {
        Umr = "UMR",
        UmrIndustrial = "UMR Industrial",
        UmrUltra = "UMR Ultra",
    }
}

crate::core::open_enum! {
    /// Known values. Newer ones are kept in `Unknown`.
    pub enum DeviceSummaryState {
        Connected = "CONNECTED",
        Disconnected = "DISCONNECTED",
        Adopting = "ADOPTING",
        AdoptingTimeout = "ADOPTING_TIMEOUT",
        Downloading = "DOWNLOADING",
        Upgrading = "UPGRADING",
        Restarting = "RESTARTING",
        FactoryReset = "FACTORY_RESET",
        GettingReady = "GETTING_READY",
        Restoring = "RESTORING",
        Null = "NULL",
        Deleting = "DELETING",
    }
}

/// UpdateDeviceNameReq object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct UpdateDeviceNameReq {
    #[serde(rename = "name", default, deserialize_with = "crate::core::or_default")]
    pub name: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// UpdateNetworkReq object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct UpdateNetworkReq {
    #[serde(
        rename = "dhcp_lease_time",
        default,
        skip_serializing_if = "Option::is_none",
        deserialize_with = "crate::core::present"
    )]
    pub dhcp_lease_time: Option<Option<i64>>,
    #[serde(
        rename = "dhcp_mode",
        default,
        skip_serializing_if = "Option::is_none",
        deserialize_with = "crate::core::present"
    )]
    pub dhcp_mode: Option<Option<UpdateNetworkReqDhcpMode>>,
    #[serde(
        rename = "dhcp_range_start",
        default,
        skip_serializing_if = "Option::is_none",
        deserialize_with = "crate::core::present"
    )]
    pub dhcp_range_start: Option<Option<String>>,
    #[serde(
        rename = "dhcp_range_stop",
        default,
        skip_serializing_if = "Option::is_none",
        deserialize_with = "crate::core::present"
    )]
    pub dhcp_range_stop: Option<Option<String>>,
    #[serde(
        rename = "host_address",
        default,
        skip_serializing_if = "Option::is_none",
        deserialize_with = "crate::core::present"
    )]
    pub host_address: Option<Option<String>>,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

crate::core::open_enum! {
    /// Known values. Newer ones are kept in `Unknown`.
    pub enum UpdateNetworkReqDhcpMode {
        Dhcp = "dhcp",
        None = "none",
    }
}

/// UpdateWirelessReq object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct UpdateWirelessReq {
    #[serde(
        rename = "password",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub password: String,
    #[serde(rename = "ssid", default, deserialize_with = "crate::core::or_default")]
    pub ssid: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// WorkspaceListResponse object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct WorkspaceListResponse {
    #[serde(rename = "data", default, deserialize_with = "crate::core::or_default")]
    pub data: Vec<WorkspaceSummary>,
    #[serde(
        rename = "httpStatusCode",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub http_status_code: i64,
    #[serde(rename = "limit", default, skip_serializing_if = "Option::is_none")]
    pub limit: Option<i64>,
    #[serde(rename = "offset", default, skip_serializing_if = "Option::is_none")]
    pub offset: Option<i64>,
    #[serde(rename = "total", default, skip_serializing_if = "Option::is_none")]
    pub total: Option<i64>,
    #[serde(
        rename = "traceId",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub trace_id: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// WorkspaceSummary object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct WorkspaceSummary {
    #[serde(
        rename = "is_owner",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub is_owner: bool,
    #[serde(
        rename = "status",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub status: WorkspaceSummaryStatus,
    #[serde(
        rename = "workspace_id",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub workspace_id: String,
    #[serde(
        rename = "workspace_name",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub workspace_name: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

crate::core::open_enum! {
    /// Known values. Newer ones are kept in `Unknown`.
    pub enum WorkspaceSummaryStatus {
        Active = "ACTIVE",
        Pending = "PENDING",
        Inactive = "INACTIVE",
        Declined = "DECLINED",
    }
}

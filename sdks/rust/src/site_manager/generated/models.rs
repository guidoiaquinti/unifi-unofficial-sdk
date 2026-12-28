// Code generated from the official UniFi Site Manager API v1.0.0. DO NOT EDIT.

use std::collections::BTreeMap;

use serde::{Deserialize, Serialize};
use serde_json::{Map, Value};

/// The contract version this module was generated from.
pub const API_VERSION: &str = "v1.0.0";

/// Device object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct Device {
    #[serde(
        rename = "adoptionTime",
        default,
        skip_serializing_if = "Option::is_none",
        deserialize_with = "crate::core::present"
    )]
    pub adoption_time: Option<Option<String>>,
    #[serde(
        rename = "firmwareStatus",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub firmware_status: Option<String>,
    #[serde(rename = "id", default, skip_serializing_if = "Option::is_none")]
    pub id: Option<String>,
    #[serde(rename = "ip", default, skip_serializing_if = "Option::is_none")]
    pub ip: Option<String>,
    #[serde(
        rename = "isConsole",
        default,
        skip_serializing_if = "Option::is_none",
        deserialize_with = "crate::core::present"
    )]
    pub is_console: Option<Option<bool>>,
    #[serde(
        rename = "isManaged",
        default,
        skip_serializing_if = "Option::is_none",
        deserialize_with = "crate::core::present"
    )]
    pub is_managed: Option<Option<bool>>,
    #[serde(rename = "mac", default, skip_serializing_if = "Option::is_none")]
    pub mac: Option<String>,
    #[serde(rename = "model", default, skip_serializing_if = "Option::is_none")]
    pub model: Option<String>,
    #[serde(rename = "name", default, skip_serializing_if = "Option::is_none")]
    pub name: Option<String>,
    #[serde(
        rename = "note",
        default,
        skip_serializing_if = "Option::is_none",
        deserialize_with = "crate::core::present"
    )]
    pub note: Option<Option<String>>,
    #[serde(
        rename = "productLine",
        default,
        skip_serializing_if = "Option::is_none",
        deserialize_with = "crate::core::present"
    )]
    pub product_line: Option<Option<String>>,
    #[serde(rename = "shortname", default, skip_serializing_if = "Option::is_none")]
    pub shortname: Option<String>,
    #[serde(
        rename = "startupTime",
        default,
        skip_serializing_if = "Option::is_none",
        deserialize_with = "crate::core::present"
    )]
    pub startup_time: Option<Option<String>>,
    #[serde(rename = "status", default, skip_serializing_if = "Option::is_none")]
    pub status: Option<String>,
    #[serde(
        rename = "uidb",
        default,
        skip_serializing_if = "Option::is_none",
        deserialize_with = "crate::core::present"
    )]
    pub uidb: Option<Value>,
    #[serde(
        rename = "updateAvailable",
        default,
        skip_serializing_if = "Option::is_none",
        deserialize_with = "crate::core::present"
    )]
    pub update_available: Option<Option<String>>,
    #[serde(rename = "version", default, skip_serializing_if = "Option::is_none")]
    pub version: Option<String>,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// Host object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct Host {
    #[serde(
        rename = "hardwareId",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub hardware_id: Option<String>,
    #[serde(rename = "id", default, skip_serializing_if = "Option::is_none")]
    pub id: Option<String>,
    #[serde(rename = "ipAddress", default, skip_serializing_if = "Option::is_none")]
    pub ip_address: Option<String>,
    #[serde(rename = "isBlocked", default, skip_serializing_if = "Option::is_none")]
    pub is_blocked: Option<bool>,
    #[serde(
        rename = "lastConnectionStateChange",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub last_connection_state_change: Option<String>,
    #[serde(
        rename = "latestBackupTime",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub latest_backup_time: Option<String>,
    #[serde(rename = "owner", default, skip_serializing_if = "Option::is_none")]
    pub owner: Option<bool>,
    #[serde(
        rename = "registrationTime",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub registration_time: Option<String>,
    #[serde(
        rename = "reportedState",
        default,
        skip_serializing_if = "Option::is_none",
        deserialize_with = "crate::core::present"
    )]
    pub reported_state: Option<Value>,
    #[serde(rename = "type", default, skip_serializing_if = "Option::is_none")]
    pub r#type: Option<String>,
    #[serde(
        rename = "userData",
        default,
        skip_serializing_if = "Option::is_none",
        deserialize_with = "crate::core::present"
    )]
    pub user_data: Option<Value>,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// HostDevices object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct HostDevices {
    #[serde(rename = "devices", default, skip_serializing_if = "Option::is_none")]
    pub devices: Option<Vec<Option<Device>>>,
    #[serde(rename = "hostId", default, skip_serializing_if = "Option::is_none")]
    pub host_id: Option<String>,
    #[serde(rename = "hostName", default, skip_serializing_if = "Option::is_none")]
    pub host_name: Option<String>,
    #[serde(rename = "updatedAt", default, skip_serializing_if = "Option::is_none")]
    pub updated_at: Option<String>,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// HostDevicesPage object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct HostDevicesPage {
    #[serde(
        rename = "code",
        default,
        skip_serializing_if = "Option::is_none",
        deserialize_with = "crate::core::present"
    )]
    pub code: Option<Value>,
    #[serde(rename = "data", default, skip_serializing_if = "Option::is_none")]
    pub data: Option<Vec<Option<HostDevices>>>,
    #[serde(
        rename = "httpStatusCode",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub http_status_code: Option<i64>,
    #[serde(rename = "nextToken", default, skip_serializing_if = "Option::is_none")]
    pub next_token: Option<String>,
    #[serde(rename = "traceId", default, skip_serializing_if = "Option::is_none")]
    pub trace_id: Option<String>,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// HostPage object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct HostPage {
    #[serde(
        rename = "code",
        default,
        skip_serializing_if = "Option::is_none",
        deserialize_with = "crate::core::present"
    )]
    pub code: Option<Value>,
    #[serde(rename = "data", default, skip_serializing_if = "Option::is_none")]
    pub data: Option<Vec<Host>>,
    #[serde(
        rename = "httpStatusCode",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub http_status_code: Option<i64>,
    #[serde(rename = "nextToken", default, skip_serializing_if = "Option::is_none")]
    pub next_token: Option<String>,
    #[serde(rename = "traceId", default, skip_serializing_if = "Option::is_none")]
    pub trace_id: Option<String>,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// HostResponse object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct HostResponse {
    #[serde(rename = "data", default, skip_serializing_if = "Option::is_none")]
    pub data: Option<Host>,
    #[serde(
        rename = "httpStatusCode",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub http_status_code: Option<i64>,
    #[serde(rename = "traceId", default, skip_serializing_if = "Option::is_none")]
    pub trace_id: Option<String>,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// IspMetrics object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct IspMetrics {
    #[serde(rename = "hostId", default, skip_serializing_if = "Option::is_none")]
    pub host_id: Option<String>,
    #[serde(
        rename = "metricType",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub metric_type: Option<String>,
    #[serde(rename = "periods", default, skip_serializing_if = "Option::is_none")]
    pub periods: Option<Vec<Option<IspMetricsPeriod>>>,
    #[serde(rename = "siteId", default, skip_serializing_if = "Option::is_none")]
    pub site_id: Option<String>,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// IspMetricsPeriod object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct IspMetricsPeriod {
    #[serde(rename = "data", default, skip_serializing_if = "Option::is_none")]
    pub data: Option<IspMetricsPeriodData>,
    #[serde(
        rename = "metricTime",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub metric_time: Option<String>,
    #[serde(rename = "version", default, skip_serializing_if = "Option::is_none")]
    pub version: Option<String>,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// IspMetricsPeriodData object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct IspMetricsPeriodData {
    #[serde(rename = "wan", default, skip_serializing_if = "Option::is_none")]
    pub wan: Option<IspMetricsPeriodDataWan>,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// IspMetricsPeriodDataWan object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct IspMetricsPeriodDataWan {
    #[serde(
        rename = "avgLatency",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub avg_latency: Option<i64>,
    #[serde(
        rename = "download_kbps",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub download_kbps: Option<i64>,
    #[serde(rename = "downtime", default, skip_serializing_if = "Option::is_none")]
    pub downtime: Option<i64>,
    #[serde(rename = "ispAsn", default, skip_serializing_if = "Option::is_none")]
    pub isp_asn: Option<String>,
    #[serde(rename = "ispName", default, skip_serializing_if = "Option::is_none")]
    pub isp_name: Option<String>,
    #[serde(
        rename = "maxLatency",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub max_latency: Option<i64>,
    #[serde(
        rename = "packetLoss",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub packet_loss: Option<i64>,
    #[serde(
        rename = "upload_kbps",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub upload_kbps: Option<i64>,
    #[serde(rename = "uptime", default, skip_serializing_if = "Option::is_none")]
    pub uptime: Option<i64>,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// IspMetricsQuery object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct IspMetricsQuery {
    #[serde(rename = "sites", default, skip_serializing_if = "Option::is_none")]
    pub sites: Option<Vec<Option<IspMetricsQuerySite>>>,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// IspMetricsQueryResponse object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct IspMetricsQueryResponse {
    #[serde(
        rename = "data",
        default,
        skip_serializing_if = "Option::is_none",
        deserialize_with = "crate::core::present"
    )]
    pub data: Option<Option<IspMetricsQueryResult>>,
    #[serde(
        rename = "httpStatusCode",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub http_status_code: Option<i64>,
    #[serde(rename = "traceId", default, skip_serializing_if = "Option::is_none")]
    pub trace_id: Option<String>,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// IspMetricsQueryResult object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct IspMetricsQueryResult {
    #[serde(
        rename = "message",
        default,
        skip_serializing_if = "Option::is_none",
        deserialize_with = "crate::core::present"
    )]
    pub message: Option<Option<String>>,
    #[serde(rename = "metrics", default, skip_serializing_if = "Option::is_none")]
    pub metrics: Option<Vec<Option<IspMetrics>>>,
    #[serde(
        rename = "status",
        default,
        skip_serializing_if = "Option::is_none",
        deserialize_with = "crate::core::present"
    )]
    pub status: Option<Option<String>>,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// IspMetricsQuerySite object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct IspMetricsQuerySite {
    #[serde(
        rename = "beginTimestamp",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub begin_timestamp: Option<String>,
    #[serde(
        rename = "endTimestamp",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub end_timestamp: Option<String>,
    #[serde(
        rename = "hostId",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub host_id: String,
    #[serde(
        rename = "siteId",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub site_id: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// IspMetricsResponse object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct IspMetricsResponse {
    #[serde(rename = "data", default, skip_serializing_if = "Option::is_none")]
    pub data: Option<Vec<Option<IspMetrics>>>,
    #[serde(
        rename = "httpStatusCode",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub http_status_code: Option<i64>,
    #[serde(rename = "traceId", default, skip_serializing_if = "Option::is_none")]
    pub trace_id: Option<String>,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// SdWanConfig object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct SdWanConfig {
    #[serde(rename = "hubs", default, skip_serializing_if = "Option::is_none")]
    pub hubs: Option<Vec<SdWanConfigHub>>,
    #[serde(rename = "id", default, skip_serializing_if = "Option::is_none")]
    pub id: Option<String>,
    #[serde(rename = "name", default, skip_serializing_if = "Option::is_none")]
    pub name: Option<String>,
    #[serde(rename = "settings", default, skip_serializing_if = "Option::is_none")]
    pub settings: Option<SdWanConfigSettings>,
    #[serde(rename = "spokes", default, skip_serializing_if = "Option::is_none")]
    pub spokes: Option<Vec<SdWanConfigSpoke>>,
    #[serde(rename = "type", default, skip_serializing_if = "Option::is_none")]
    pub r#type: Option<SdWanConfigType>,
    #[serde(rename = "variant", default, skip_serializing_if = "Option::is_none")]
    pub variant: Option<SdWanConfigVariant>,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// SdWanConfigHub object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct SdWanConfigHub {
    #[serde(rename = "hostId", default, skip_serializing_if = "Option::is_none")]
    pub host_id: Option<String>,
    #[serde(rename = "id", default, skip_serializing_if = "Option::is_none")]
    pub id: Option<String>,
    #[serde(
        rename = "networkIds",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub network_ids: Option<Vec<String>>,
    #[serde(
        rename = "primaryWan",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub primary_wan: Option<String>,
    #[serde(rename = "routes", default, skip_serializing_if = "Option::is_none")]
    pub routes: Option<Vec<String>>,
    #[serde(rename = "siteId", default, skip_serializing_if = "Option::is_none")]
    pub site_id: Option<String>,
    #[serde(
        rename = "wanFailover",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub wan_failover: Option<bool>,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// SdWanConfigListResponse object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct SdWanConfigListResponse {
    #[serde(rename = "data", default, skip_serializing_if = "Option::is_none")]
    pub data: Option<Vec<SdWanConfigSummary>>,
    #[serde(
        rename = "httpStatusCode",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub http_status_code: Option<i64>,
    #[serde(rename = "traceId", default, skip_serializing_if = "Option::is_none")]
    pub trace_id: Option<String>,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// SdWanConfigResponse object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct SdWanConfigResponse {
    #[serde(
        rename = "data",
        default,
        skip_serializing_if = "Option::is_none",
        deserialize_with = "crate::core::present"
    )]
    pub data: Option<Option<SdWanConfig>>,
    #[serde(
        rename = "httpStatusCode",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub http_status_code: Option<i64>,
    #[serde(rename = "traceId", default, skip_serializing_if = "Option::is_none")]
    pub trace_id: Option<String>,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// SdWanConfigSettings object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct SdWanConfigSettings {
    #[serde(
        rename = "hubsInterconnect",
        default,
        skip_serializing_if = "Option::is_none",
        deserialize_with = "crate::core::present"
    )]
    pub hubs_interconnect: Option<Option<bool>>,
    #[serde(
        rename = "spokeStandardSettingsEnabled",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub spoke_standard_settings_enabled: Option<bool>,
    #[serde(
        rename = "spokeStandardSettingsValues",
        default,
        skip_serializing_if = "Option::is_none",
        deserialize_with = "crate::core::present"
    )]
    pub spoke_standard_settings_values:
        Option<Option<SdWanConfigSettingsSpokeStandardSettingsValues>>,
    #[serde(
        rename = "spokeToHubRouting",
        default,
        skip_serializing_if = "Option::is_none",
        deserialize_with = "crate::core::present"
    )]
    pub spoke_to_hub_routing: Option<Option<SdWanConfigSettingsSpokeToHubRouting>>,
    #[serde(
        rename = "spokeToHubTunnelsMode",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub spoke_to_hub_tunnels_mode: Option<SdWanConfigSettingsSpokeToHubTunnelsMode>,
    #[serde(
        rename = "spokesAutoScaleAndNatEnabled",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub spokes_auto_scale_and_nat_enabled: Option<bool>,
    #[serde(
        rename = "spokesAutoScaleAndNatRange",
        default,
        skip_serializing_if = "Option::is_none",
        deserialize_with = "crate::core::present"
    )]
    pub spokes_auto_scale_and_nat_range: Option<Option<String>>,
    #[serde(
        rename = "spokesIsolate",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub spokes_isolate: Option<bool>,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// SdWanConfigSettingsSpokeStandardSettingsValues object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct SdWanConfigSettingsSpokeStandardSettingsValues {
    #[serde(
        rename = "primaryWan",
        default,
        skip_serializing_if = "Option::is_none",
        deserialize_with = "crate::core::present"
    )]
    pub primary_wan: Option<Option<String>>,
    #[serde(
        rename = "wanFailover",
        default,
        skip_serializing_if = "Option::is_none",
        deserialize_with = "crate::core::present"
    )]
    pub wan_failover: Option<Option<bool>>,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

crate::core::open_enum! {
    /// Known values. Newer ones are kept in `Unknown`.
    pub enum SdWanConfigSettingsSpokeToHubRouting {
        Custom = "custom",
        Geo = "geo",
    }
}

crate::core::open_enum! {
    /// Known values. Newer ones are kept in `Unknown`.
    pub enum SdWanConfigSettingsSpokeToHubTunnelsMode {
        MaxResiliency = "maxResiliency",
        Redundant = "redundant",
        Scalable = "scalable",
    }
}

/// SdWanConfigSpoke object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct SdWanConfigSpoke {
    #[serde(rename = "hostId", default, skip_serializing_if = "Option::is_none")]
    pub host_id: Option<String>,
    #[serde(
        rename = "hubsPriority",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub hubs_priority: Option<Vec<String>>,
    #[serde(rename = "id", default, skip_serializing_if = "Option::is_none")]
    pub id: Option<String>,
    #[serde(
        rename = "networkIds",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub network_ids: Option<Vec<String>>,
    #[serde(
        rename = "primaryWan",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub primary_wan: Option<String>,
    #[serde(rename = "routes", default, skip_serializing_if = "Option::is_none")]
    pub routes: Option<Vec<String>>,
    #[serde(rename = "siteId", default, skip_serializing_if = "Option::is_none")]
    pub site_id: Option<String>,
    #[serde(
        rename = "wanFailover",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub wan_failover: Option<bool>,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// SdWanConfigStatus object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct SdWanConfigStatus {
    #[serde(rename = "errors", default, skip_serializing_if = "Option::is_none")]
    pub errors: Option<Vec<BTreeMap<String, Value>>>,
    #[serde(
        rename = "fingerprint",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub fingerprint: Option<String>,
    #[serde(
        rename = "generateStatus",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub generate_status: Option<SdWanConfigStatusGenerateStatus>,
    #[serde(rename = "hubs", default, skip_serializing_if = "Option::is_none")]
    pub hubs: Option<Vec<SdWanConfigStatusHub>>,
    #[serde(rename = "id", default, skip_serializing_if = "Option::is_none")]
    pub id: Option<String>,
    #[serde(
        rename = "lastGeneratedAt",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub last_generated_at: Option<i64>,
    #[serde(rename = "spokes", default, skip_serializing_if = "Option::is_none")]
    pub spokes: Option<Vec<SdWanConfigStatusSpoke>>,
    #[serde(rename = "updatedAt", default, skip_serializing_if = "Option::is_none")]
    pub updated_at: Option<i64>,
    #[serde(rename = "warnings", default, skip_serializing_if = "Option::is_none")]
    pub warnings: Option<Vec<BTreeMap<String, Value>>>,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

crate::core::open_enum! {
    /// Known values. Newer ones are kept in `Unknown`.
    pub enum SdWanConfigStatusGenerateStatus {
        Ok = "OK",
        Generating = "GENERATING",
        GenerateFailed = "GENERATE_FAILED",
    }
}

/// SdWanConfigStatusHub object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct SdWanConfigStatusHub {
    #[serde(
        rename = "applyStatus",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub apply_status: Option<SdWanConfigStatusHubApplyStatus>,
    #[serde(rename = "errors", default, skip_serializing_if = "Option::is_none")]
    pub errors: Option<Vec<BTreeMap<String, Value>>>,
    #[serde(rename = "hostId", default, skip_serializing_if = "Option::is_none")]
    pub host_id: Option<String>,
    #[serde(rename = "id", default, skip_serializing_if = "Option::is_none")]
    pub id: Option<String>,
    #[serde(rename = "name", default, skip_serializing_if = "Option::is_none")]
    pub name: Option<String>,
    #[serde(rename = "networks", default, skip_serializing_if = "Option::is_none")]
    pub networks: Option<Vec<SdWanConfigStatusHubNetwork>>,
    #[serde(
        rename = "numberOfTunnelsUsedByOtherFeatures",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub number_of_tunnels_used_by_other_features: Option<i64>,
    #[serde(
        rename = "primaryWanStatus",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub primary_wan_status: Option<SdWanConfigStatusHubPrimaryWanStatus>,
    #[serde(rename = "routes", default, skip_serializing_if = "Option::is_none")]
    pub routes: Option<Vec<SdWanConfigStatusHubRoute>>,
    #[serde(
        rename = "secondaryWanStatus",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub secondary_wan_status: Option<SdWanConfigStatusHubSecondaryWanStatus>,
    #[serde(rename = "siteId", default, skip_serializing_if = "Option::is_none")]
    pub site_id: Option<String>,
    #[serde(rename = "warnings", default, skip_serializing_if = "Option::is_none")]
    pub warnings: Option<Vec<BTreeMap<String, Value>>>,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

crate::core::open_enum! {
    /// Known values. Newer ones are kept in `Unknown`.
    pub enum SdWanConfigStatusHubApplyStatus {
        Ok = "ok",
        Creating = "creating",
        Updating = "updating",
        Removing = "removing",
        CreateFailed = "createFailed",
        UpdateFailed = "updateFailed",
        RemoveFailed = "removeFailed",
    }
}

/// SdWanConfigStatusHubNetwork object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct SdWanConfigStatusHubNetwork {
    #[serde(rename = "errors", default, skip_serializing_if = "Option::is_none")]
    pub errors: Option<Vec<BTreeMap<String, Value>>>,
    #[serde(rename = "name", default, skip_serializing_if = "Option::is_none")]
    pub name: Option<String>,
    #[serde(rename = "networkId", default, skip_serializing_if = "Option::is_none")]
    pub network_id: Option<String>,
    #[serde(rename = "warnings", default, skip_serializing_if = "Option::is_none")]
    pub warnings: Option<Vec<BTreeMap<String, Value>>>,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// SdWanConfigStatusHubPrimaryWanStatus object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct SdWanConfigStatusHubPrimaryWanStatus {
    #[serde(
        rename = "internetIssues",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub internet_issues: Option<Vec<BTreeMap<String, Value>>>,
    #[serde(rename = "ip", default, skip_serializing_if = "Option::is_none")]
    pub ip: Option<String>,
    #[serde(
        rename = "latency",
        default,
        skip_serializing_if = "Option::is_none",
        deserialize_with = "crate::core::present"
    )]
    pub latency: Option<Option<f64>>,
    #[serde(rename = "wanId", default, skip_serializing_if = "Option::is_none")]
    pub wan_id: Option<String>,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// SdWanConfigStatusHubRoute object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct SdWanConfigStatusHubRoute {
    #[serde(rename = "errors", default, skip_serializing_if = "Option::is_none")]
    pub errors: Option<Vec<BTreeMap<String, Value>>>,
    #[serde(
        rename = "routeValue",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub route_value: Option<String>,
    #[serde(rename = "warnings", default, skip_serializing_if = "Option::is_none")]
    pub warnings: Option<Vec<BTreeMap<String, Value>>>,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// SdWanConfigStatusHubSecondaryWanStatus object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct SdWanConfigStatusHubSecondaryWanStatus {
    #[serde(
        rename = "internetIssues",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub internet_issues: Option<Vec<BTreeMap<String, Value>>>,
    #[serde(rename = "ip", default, skip_serializing_if = "Option::is_none")]
    pub ip: Option<String>,
    #[serde(
        rename = "latency",
        default,
        skip_serializing_if = "Option::is_none",
        deserialize_with = "crate::core::present"
    )]
    pub latency: Option<Option<f64>>,
    #[serde(rename = "wanId", default, skip_serializing_if = "Option::is_none")]
    pub wan_id: Option<String>,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// SdWanConfigStatusResponse object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct SdWanConfigStatusResponse {
    #[serde(
        rename = "data",
        default,
        skip_serializing_if = "Option::is_none",
        deserialize_with = "crate::core::present"
    )]
    pub data: Option<Option<SdWanConfigStatus>>,
    #[serde(
        rename = "httpStatusCode",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub http_status_code: Option<i64>,
    #[serde(rename = "traceId", default, skip_serializing_if = "Option::is_none")]
    pub trace_id: Option<String>,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// SdWanConfigStatusSpoke object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct SdWanConfigStatusSpoke {
    #[serde(
        rename = "applyStatus",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub apply_status: Option<SdWanConfigStatusSpokeApplyStatus>,
    #[serde(
        rename = "connections",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub connections: Option<Vec<SdWanConfigStatusSpokeConnection>>,
    #[serde(rename = "errors", default, skip_serializing_if = "Option::is_none")]
    pub errors: Option<Vec<BTreeMap<String, Value>>>,
    #[serde(rename = "hostId", default, skip_serializing_if = "Option::is_none")]
    pub host_id: Option<String>,
    #[serde(rename = "id", default, skip_serializing_if = "Option::is_none")]
    pub id: Option<String>,
    #[serde(rename = "name", default, skip_serializing_if = "Option::is_none")]
    pub name: Option<String>,
    #[serde(rename = "networks", default, skip_serializing_if = "Option::is_none")]
    pub networks: Option<Vec<SdWanConfigStatusSpokeNetwork>>,
    #[serde(
        rename = "numberOfTunnelsUsedByOtherFeatures",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub number_of_tunnels_used_by_other_features: Option<i64>,
    #[serde(
        rename = "primaryWanStatus",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub primary_wan_status: Option<SdWanConfigStatusSpokePrimaryWanStatus>,
    #[serde(rename = "routes", default, skip_serializing_if = "Option::is_none")]
    pub routes: Option<Vec<SdWanConfigStatusSpokeRoute>>,
    #[serde(
        rename = "secondaryWanStatus",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub secondary_wan_status: Option<SdWanConfigStatusSpokeSecondaryWanStatus>,
    #[serde(rename = "siteId", default, skip_serializing_if = "Option::is_none")]
    pub site_id: Option<String>,
    #[serde(rename = "warnings", default, skip_serializing_if = "Option::is_none")]
    pub warnings: Option<Vec<BTreeMap<String, Value>>>,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

crate::core::open_enum! {
    /// Known values. Newer ones are kept in `Unknown`.
    pub enum SdWanConfigStatusSpokeApplyStatus {
        Ok = "ok",
        Creating = "creating",
        Updating = "updating",
        Removing = "removing",
        CreateFailed = "createFailed",
        UpdateFailed = "updateFailed",
        RemoveFailed = "removeFailed",
    }
}

/// SdWanConfigStatusSpokeConnection object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct SdWanConfigStatusSpokeConnection {
    #[serde(rename = "hubId", default, skip_serializing_if = "Option::is_none")]
    pub hub_id: Option<String>,
    #[serde(rename = "tunnels", default, skip_serializing_if = "Option::is_none")]
    pub tunnels: Option<Vec<SdWanConfigStatusSpokeConnectionTunnel>>,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// SdWanConfigStatusSpokeConnectionTunnel object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct SdWanConfigStatusSpokeConnectionTunnel {
    #[serde(rename = "hubWanId", default, skip_serializing_if = "Option::is_none")]
    pub hub_wan_id: Option<String>,
    #[serde(
        rename = "spokeWanId",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub spoke_wan_id: Option<String>,
    #[serde(rename = "status", default, skip_serializing_if = "Option::is_none")]
    pub status: Option<SdWanConfigStatusSpokeConnectionTunnelStatus>,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

crate::core::open_enum! {
    /// Known values. Newer ones are kept in `Unknown`.
    pub enum SdWanConfigStatusSpokeConnectionTunnelStatus {
        Connected = "connected",
        Disconnected = "disconnected",
        Pending = "pending",
    }
}

/// SdWanConfigStatusSpokeNetwork object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct SdWanConfigStatusSpokeNetwork {
    #[serde(rename = "errors", default, skip_serializing_if = "Option::is_none")]
    pub errors: Option<Vec<BTreeMap<String, Value>>>,
    #[serde(rename = "name", default, skip_serializing_if = "Option::is_none")]
    pub name: Option<String>,
    #[serde(rename = "networkId", default, skip_serializing_if = "Option::is_none")]
    pub network_id: Option<String>,
    #[serde(rename = "warnings", default, skip_serializing_if = "Option::is_none")]
    pub warnings: Option<Vec<BTreeMap<String, Value>>>,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// SdWanConfigStatusSpokePrimaryWanStatus object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct SdWanConfigStatusSpokePrimaryWanStatus {
    #[serde(
        rename = "internetIssues",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub internet_issues: Option<Vec<BTreeMap<String, Value>>>,
    #[serde(rename = "ip", default, skip_serializing_if = "Option::is_none")]
    pub ip: Option<String>,
    #[serde(
        rename = "latency",
        default,
        skip_serializing_if = "Option::is_none",
        deserialize_with = "crate::core::present"
    )]
    pub latency: Option<Option<f64>>,
    #[serde(rename = "wanId", default, skip_serializing_if = "Option::is_none")]
    pub wan_id: Option<String>,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// SdWanConfigStatusSpokeRoute object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct SdWanConfigStatusSpokeRoute {
    #[serde(rename = "errors", default, skip_serializing_if = "Option::is_none")]
    pub errors: Option<Vec<BTreeMap<String, Value>>>,
    #[serde(
        rename = "routeValue",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub route_value: Option<String>,
    #[serde(rename = "warnings", default, skip_serializing_if = "Option::is_none")]
    pub warnings: Option<Vec<BTreeMap<String, Value>>>,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// SdWanConfigStatusSpokeSecondaryWanStatus object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct SdWanConfigStatusSpokeSecondaryWanStatus {
    #[serde(
        rename = "internetIssues",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub internet_issues: Option<Vec<BTreeMap<String, Value>>>,
    #[serde(rename = "ip", default, skip_serializing_if = "Option::is_none")]
    pub ip: Option<String>,
    #[serde(
        rename = "latency",
        default,
        skip_serializing_if = "Option::is_none",
        deserialize_with = "crate::core::present"
    )]
    pub latency: Option<Option<f64>>,
    #[serde(rename = "wanId", default, skip_serializing_if = "Option::is_none")]
    pub wan_id: Option<String>,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// SdWanConfigSummary object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct SdWanConfigSummary {
    #[serde(rename = "id", default, skip_serializing_if = "Option::is_none")]
    pub id: Option<String>,
    #[serde(rename = "name", default, skip_serializing_if = "Option::is_none")]
    pub name: Option<String>,
    #[serde(rename = "type", default, skip_serializing_if = "Option::is_none")]
    pub r#type: Option<SdWanConfigType>,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

crate::core::open_enum! {
    /// Known values. Newer ones are kept in `Unknown`.
    pub enum SdWanConfigType {
        SdwanHbsp = "sdwan-hbsp",
    }
}

crate::core::open_enum! {
    /// Known values. Newer ones are kept in `Unknown`.
    pub enum SdWanConfigVariant {
        Distributed = "distributed",
        Failover = "failover",
        Single = "single",
    }
}

/// Site object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct Site {
    #[serde(rename = "hostId", default, skip_serializing_if = "Option::is_none")]
    pub host_id: Option<String>,
    #[serde(rename = "isOwner", default, skip_serializing_if = "Option::is_none")]
    pub is_owner: Option<bool>,
    #[serde(
        rename = "meta",
        default,
        skip_serializing_if = "Option::is_none",
        deserialize_with = "crate::core::present"
    )]
    pub meta: Option<Value>,
    #[serde(
        rename = "permission",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub permission: Option<String>,
    #[serde(rename = "siteId", default, skip_serializing_if = "Option::is_none")]
    pub site_id: Option<String>,
    #[serde(
        rename = "statistics",
        default,
        skip_serializing_if = "Option::is_none",
        deserialize_with = "crate::core::present"
    )]
    pub statistics: Option<Value>,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// SitePage object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct SitePage {
    #[serde(
        rename = "code",
        default,
        skip_serializing_if = "Option::is_none",
        deserialize_with = "crate::core::present"
    )]
    pub code: Option<Value>,
    #[serde(rename = "data", default, skip_serializing_if = "Option::is_none")]
    pub data: Option<Vec<Option<Site>>>,
    #[serde(
        rename = "httpStatusCode",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub http_status_code: Option<i64>,
    #[serde(rename = "nextToken", default, skip_serializing_if = "Option::is_none")]
    pub next_token: Option<String>,
    #[serde(rename = "traceId", default, skip_serializing_if = "Option::is_none")]
    pub trace_id: Option<String>,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// Whoami object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct Whoami {
    #[serde(rename = "grants", default, skip_serializing_if = "Option::is_none")]
    pub grants: Option<WhoamiGrants>,
    #[serde(rename = "key", default, skip_serializing_if = "Option::is_none")]
    pub key: Option<WhoamiKey>,
    #[serde(rename = "keyGrants", default, skip_serializing_if = "Option::is_none")]
    pub key_grants: Option<Vec<WhoamiKeyGrant>>,
    #[serde(rename = "principal", default, skip_serializing_if = "Option::is_none")]
    pub principal: Option<WhoamiPrincipal>,
    #[serde(rename = "reach", default, skip_serializing_if = "Option::is_none")]
    pub reach: Option<Vec<WhoamiReach>>,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// WhoamiGrants object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct WhoamiGrants {
    #[serde(rename = "appScope", default, skip_serializing_if = "Option::is_none")]
    pub app_scope: Option<Vec<String>>,
    #[serde(rename = "hosts", default, skip_serializing_if = "Option::is_none")]
    pub hosts: Option<WhoamiGrantsHosts>,
    #[serde(rename = "scope", default, skip_serializing_if = "Option::is_none")]
    pub scope: Option<Vec<String>>,
    #[serde(
        rename = "subscriberGroups",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub subscriber_groups: Option<WhoamiGrantsSubscriberGroups>,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// WhoamiGrantsHosts object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct WhoamiGrantsHosts {
    #[serde(rename = "count", default, skip_serializing_if = "Option::is_none")]
    pub count: Option<i64>,
    #[serde(rename = "wildcard", default, skip_serializing_if = "Option::is_none")]
    pub wildcard: Option<bool>,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// WhoamiGrantsSubscriberGroups object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct WhoamiGrantsSubscriberGroups {
    #[serde(rename = "count", default, skip_serializing_if = "Option::is_none")]
    pub count: Option<i64>,
    #[serde(rename = "wildcard", default, skip_serializing_if = "Option::is_none")]
    pub wildcard: Option<bool>,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// WhoamiKey object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct WhoamiKey {
    #[serde(
        rename = "expiresAt",
        default,
        skip_serializing_if = "Option::is_none",
        deserialize_with = "crate::core::present"
    )]
    pub expires_at: Option<Option<String>>,
    #[serde(rename = "id", default, skip_serializing_if = "Option::is_none")]
    pub id: Option<String>,
    #[serde(rename = "type", default, skip_serializing_if = "Option::is_none")]
    pub r#type: Option<WhoamiKeyType>,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// WhoamiKeyGrant object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct WhoamiKeyGrant {
    #[serde(rename = "access", default, skip_serializing_if = "Option::is_none")]
    pub access: Option<WhoamiKeyGrantAccess>,
    #[serde(rename = "apps", default, skip_serializing_if = "Option::is_none")]
    pub apps: Option<Vec<String>>,
    #[serde(
        rename = "hosts",
        default,
        skip_serializing_if = "Option::is_none",
        deserialize_with = "crate::core::present"
    )]
    pub hosts: Option<Option<WhoamiKeyGrantHosts>>,
    #[serde(rename = "scope", default, skip_serializing_if = "Option::is_none")]
    pub scope: Option<Vec<String>>,
    #[serde(
        rename = "subscriberGroups",
        default,
        skip_serializing_if = "Option::is_none",
        deserialize_with = "crate::core::present"
    )]
    pub subscriber_groups: Option<Option<WhoamiKeyGrantSubscriberGroups>>,
    #[serde(rename = "surface", default, skip_serializing_if = "Option::is_none")]
    pub surface: Option<WhoamiKeyGrantSurface>,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

crate::core::open_enum! {
    /// Known values. Newer ones are kept in `Unknown`.
    pub enum WhoamiKeyGrantAccess {
        Read = "read",
        Full = "full",
    }
}

/// WhoamiKeyGrantHosts object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct WhoamiKeyGrantHosts {
    #[serde(rename = "count", default, skip_serializing_if = "Option::is_none")]
    pub count: Option<i64>,
    #[serde(rename = "wildcard", default, skip_serializing_if = "Option::is_none")]
    pub wildcard: Option<bool>,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// WhoamiKeyGrantSubscriberGroups object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct WhoamiKeyGrantSubscriberGroups {
    #[serde(rename = "count", default, skip_serializing_if = "Option::is_none")]
    pub count: Option<i64>,
    #[serde(rename = "wildcard", default, skip_serializing_if = "Option::is_none")]
    pub wildcard: Option<bool>,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

crate::core::open_enum! {
    /// Known values. Newer ones are kept in `Unknown`.
    pub enum WhoamiKeyGrantSurface {
        SiteManager = "site-manager",
        Connector = "connector",
        Mobility = "mobility",
        Carrier = "carrier",
    }
}

crate::core::open_enum! {
    /// Known values. Newer ones are kept in `Unknown`.
    pub enum WhoamiKeyType {
        SiteManager = "SITE_MANAGER",
        Org = "ORG",
        Mobility = "MOBILITY",
        Isp = "ISP",
    }
}

/// WhoamiPrincipal object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct WhoamiPrincipal {
    #[serde(
        rename = "orgId",
        default,
        skip_serializing_if = "Option::is_none",
        deserialize_with = "crate::core::present"
    )]
    pub org_id: Option<Option<String>>,
    #[serde(
        rename = "userId",
        default,
        skip_serializing_if = "Option::is_none",
        deserialize_with = "crate::core::present"
    )]
    pub user_id: Option<Option<String>>,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// WhoamiReach object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct WhoamiReach {
    #[serde(rename = "allowed", default, skip_serializing_if = "Option::is_none")]
    pub allowed: Option<bool>,
    #[serde(
        rename = "applications",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub applications: Option<Vec<String>>,
    #[serde(rename = "reason", default, skip_serializing_if = "Option::is_none")]
    pub reason: Option<String>,
    #[serde(rename = "surface", default, skip_serializing_if = "Option::is_none")]
    pub surface: Option<WhoamiReachSurface>,
    #[serde(rename = "verbs", default, skip_serializing_if = "Option::is_none")]
    pub verbs: Option<Vec<String>>,
    #[serde(
        rename = "writes",
        default,
        skip_serializing_if = "Option::is_none",
        deserialize_with = "crate::core::present"
    )]
    pub writes: Option<Option<bool>>,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

crate::core::open_enum! {
    /// Known values. Newer ones are kept in `Unknown`.
    pub enum WhoamiReachSurface {
        SiteManager = "site-manager",
        Connector = "connector",
        Mobility = "mobility",
        Carrier = "carrier",
    }
}

/// WhoamiResponse object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct WhoamiResponse {
    #[serde(rename = "data", default, skip_serializing_if = "Option::is_none")]
    pub data: Option<Whoami>,
    #[serde(
        rename = "httpStatusCode",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub http_status_code: Option<i64>,
    #[serde(rename = "traceId", default, skip_serializing_if = "Option::is_none")]
    pub trace_id: Option<String>,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

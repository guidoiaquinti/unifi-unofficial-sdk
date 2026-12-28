// Code generated from the official UniFi Network API v11.1.65. DO NOT EDIT.

use serde::{Deserialize, Serialize};
use serde_json::{Map, Value};

/// The contract version this module was generated from.
pub const API_VERSION: &str = "v11.1.65";

crate::core::tagged_union! {
    /// One of several types. Newer ones are kept in `Unknown`.
    pub enum AclRule by "type" {
        IpAclRule = "IPV4",
        MacAclRule = "MAC",
    }
}

crate::core::tagged_union! {
    /// One of several types. Newer ones are kept in `Unknown`.
    pub enum AclRuleDeviceFilter by "type" {
        AclRuleDevicesFilter = "DEVICES",
    }
}

/// AclRuleDevicesFilter object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct AclRuleDevicesFilter {
    #[serde(
        rename = "deviceIds",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub device_ids: Vec<String>,
    #[serde(rename = "type", default, deserialize_with = "crate::core::or_default")]
    pub r#type: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

impl Default for AclRuleDevicesFilter {
    fn default() -> Self {
        Self {
            device_ids: Default::default(),
            r#type: "DEVICES".into(),
            extra: Map::new(),
        }
    }
}

crate::core::tagged_union! {
    /// One of several types. Newer ones are kept in `Unknown`.
    pub enum AclRuleObject by "type" {
        IpAclRule = "IPV4",
        MacAclRule = "MAC",
    }
}

crate::core::open_enum! {
    /// Known values. Newer ones are kept in `Unknown`.
    pub enum AclRuleObjectAction {
        Allow = "ALLOW",
        Block = "BLOCK",
    }
}

/// AclRuleOrdering object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct AclRuleOrdering {
    #[serde(
        rename = "orderedAclRuleIds",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub ordered_acl_rule_ids: Vec<String>,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// AclRulePage object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct AclRulePage {
    #[serde(
        rename = "count",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub count: i64,
    #[serde(rename = "data", default, deserialize_with = "crate::core::or_default")]
    pub data: Vec<AclRuleObject>,
    #[serde(
        rename = "limit",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub limit: i64,
    #[serde(
        rename = "offset",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub offset: i64,
    #[serde(
        rename = "totalCount",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub total_count: i64,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

crate::core::tagged_union! {
    /// One of several types. Newer ones are kept in `Unknown`.
    pub enum AclRuleUpdate by "type" {
        IpAclRuleCreateUpdate = "IPV4",
        MacAclRuleCreateUpdate = "MAC",
    }
}

crate::core::open_enum! {
    /// Known values. Newer ones are kept in `Unknown`.
    pub enum AclRuleUpdateAction {
        Allow = "ALLOW",
        Block = "BLOCK",
    }
}

/// AddressIpv4Matching object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct AddressIpv4Matching {
    #[serde(rename = "type", default, deserialize_with = "crate::core::or_default")]
    pub r#type: String,
    #[serde(
        rename = "value",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub value: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

impl Default for AddressIpv4Matching {
    fn default() -> Self {
        Self {
            r#type: "IP_ADDRESS".into(),
            value: Default::default(),
            extra: Map::new(),
        }
    }
}

/// AddressIpv6Matching object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct AddressIpv6Matching {
    #[serde(rename = "type", default, deserialize_with = "crate::core::or_default")]
    pub r#type: String,
    #[serde(
        rename = "value",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub value: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

impl Default for AddressIpv6Matching {
    fn default() -> Self {
        Self {
            r#type: "IP_ADDRESS".into(),
            value: Default::default(),
            extra: Map::new(),
        }
    }
}

/// AddressRangeIpv4Matching object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct AddressRangeIpv4Matching {
    #[serde(
        rename = "start",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub start: String,
    #[serde(rename = "stop", default, deserialize_with = "crate::core::or_default")]
    pub stop: String,
    #[serde(rename = "type", default, deserialize_with = "crate::core::or_default")]
    pub r#type: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

impl Default for AddressRangeIpv4Matching {
    fn default() -> Self {
        Self {
            start: Default::default(),
            stop: Default::default(),
            r#type: "IP_ADDRESS_RANGE".into(),
            extra: Map::new(),
        }
    }
}

/// AdoptedDeviceDetails object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct AdoptedDeviceDetails {
    #[serde(rename = "adoptedAt", default, skip_serializing_if = "Option::is_none")]
    pub adopted_at: Option<String>,
    #[serde(
        rename = "configurationId",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub configuration_id: String,
    #[serde(
        rename = "features",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub features: DeviceFeatures,
    #[serde(
        rename = "firmwareUpdatable",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub firmware_updatable: bool,
    #[serde(
        rename = "firmwareVersion",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub firmware_version: Option<String>,
    #[serde(rename = "id", default, deserialize_with = "crate::core::or_default")]
    pub id: String,
    #[serde(
        rename = "interfaces",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub interfaces: DevicePhysicalInterfaces,
    #[serde(
        rename = "ipAddress",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub ip_address: String,
    #[serde(
        rename = "macAddress",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub mac_address: String,
    #[serde(
        rename = "model",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub model: String,
    #[serde(rename = "name", default, deserialize_with = "crate::core::or_default")]
    pub name: String,
    #[serde(
        rename = "provisionedAt",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub provisioned_at: Option<String>,
    #[serde(
        rename = "state",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub state: AdoptedDeviceDetailsState,
    #[serde(
        rename = "supported",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub supported: bool,
    #[serde(rename = "uplink", default, skip_serializing_if = "Option::is_none")]
    pub uplink: Option<DeviceUplinkInterfaceOverview>,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

crate::core::open_enum! {
    /// Known values. Newer ones are kept in `Unknown`.
    pub enum AdoptedDeviceDetailsState {
        Online = "ONLINE",
        Offline = "OFFLINE",
        PendingAdoption = "PENDING_ADOPTION",
        Updating = "UPDATING",
        GettingReady = "GETTING_READY",
        Adopting = "ADOPTING",
        Deleting = "DELETING",
        ConnectionInterrupted = "CONNECTION_INTERRUPTED",
        Isolated = "ISOLATED",
        U5GIncorrectTopology = "U5G_INCORRECT_TOPOLOGY",
    }
}

/// AdoptedDeviceOverview object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct AdoptedDeviceOverview {
    #[serde(
        rename = "features",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub features: Vec<AdoptedDeviceOverviewFeature>,
    #[serde(
        rename = "firmwareUpdatable",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub firmware_updatable: bool,
    #[serde(
        rename = "firmwareVersion",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub firmware_version: Option<String>,
    #[serde(rename = "id", default, deserialize_with = "crate::core::or_default")]
    pub id: String,
    #[serde(
        rename = "interfaces",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub interfaces: Vec<AdoptedDeviceOverviewInterface>,
    #[serde(
        rename = "ipAddress",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub ip_address: String,
    #[serde(
        rename = "macAddress",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub mac_address: String,
    #[serde(
        rename = "model",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub model: String,
    #[serde(rename = "name", default, deserialize_with = "crate::core::or_default")]
    pub name: String,
    #[serde(
        rename = "state",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub state: AdoptedDeviceOverviewState,
    #[serde(
        rename = "supported",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub supported: bool,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

crate::core::open_enum! {
    /// Known values. Newer ones are kept in `Unknown`.
    pub enum AdoptedDeviceOverviewFeature {
        Switching = "switching",
        AccessPoint = "accessPoint",
        Gateway = "gateway",
    }
}

crate::core::open_enum! {
    /// Known values. Newer ones are kept in `Unknown`.
    pub enum AdoptedDeviceOverviewInterface {
        Ports = "ports",
        Radios = "radios",
    }
}

/// AdoptedDeviceOverviewPage object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct AdoptedDeviceOverviewPage {
    #[serde(
        rename = "count",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub count: i64,
    #[serde(rename = "data", default, deserialize_with = "crate::core::or_default")]
    pub data: Vec<AdoptedDeviceOverview>,
    #[serde(
        rename = "limit",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub limit: i64,
    #[serde(
        rename = "offset",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub offset: i64,
    #[serde(
        rename = "totalCount",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub total_count: i64,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

crate::core::open_enum! {
    /// Known values. Newer ones are kept in `Unknown`.
    pub enum AdoptedDeviceOverviewState {
        Online = "ONLINE",
        Offline = "OFFLINE",
        PendingAdoption = "PENDING_ADOPTION",
        Updating = "UPDATING",
        GettingReady = "GETTING_READY",
        Adopting = "ADOPTING",
        Deleting = "DELETING",
        ConnectionInterrupted = "CONNECTION_INTERRUPTED",
        Isolated = "ISOLATED",
        U5GIncorrectTopology = "U5G_INCORRECT_TOPOLOGY",
    }
}

/// ApplicationInfo object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct ApplicationInfo {
    #[serde(
        rename = "applicationVersion",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub application_version: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

crate::core::tagged_union! {
    /// One of several types. Newer ones are kept in `Unknown`.
    pub enum BlackoutScheduleConfigurationPerDay by "type" {
        WifiBlackoutScheduleConfigurationPerAllDay = "ALL_DAY",
        WifiBlackoutScheduleConfigurationPerDayWithTimeRange = "TIME_RANGE",
    }
}

crate::core::open_enum! {
    /// Known values. Newer ones are kept in `Unknown`.
    pub enum BlackoutScheduleConfigurationPerDayDay {
        Sun = "SUN",
        Mon = "MON",
        Tue = "TUE",
        Wed = "WED",
        Thu = "THU",
        Fri = "FRI",
        Sat = "SAT",
    }
}

crate::core::tagged_union! {
    /// One of several types. Newer ones are kept in `Unknown`.
    pub enum BroadcastingDeviceFilter by "type" {
        WifiDeviceTagsFilter = "DEVICE_TAGS",
        WifiDevicesFilter = "DEVICES",
    }
}

crate::core::tagged_union! {
    /// One of several types. Newer ones are kept in `Unknown`.
    pub enum ClientActionRequest by "action" {
        GuestAccessAuthorizationRequest = "AUTHORIZE_GUEST_ACCESS",
        GuestAccessUnauthorizationRequest = "UNAUTHORIZE_GUEST_ACCESS",
    }
}

crate::core::tagged_union! {
    /// One of several types. Newer ones are kept in `Unknown`.
    pub enum ClientActionResponse by "action" {
        GuestAccessAuthorizationResponse = "AUTHORIZE_GUEST_ACCESS",
        GuestAccessUnauthorizationResponse = "UNAUTHORIZE_GUEST_ACCESS",
    }
}

crate::core::tagged_union! {
    /// One of several types. Newer ones are kept in `Unknown`.
    pub enum ClientDetails by "type" {
        TeleportClientConnectionDetails = "TELEPORT",
        VpnClientConnectionDetails = "VPN",
        WiredClientDetails = "WIRED",
        WirelessClientDetails = "WIRELESS",
    }
}

crate::core::tagged_union! {
    /// One of several types. Newer ones are kept in `Unknown`.
    pub enum ClientOverview by "type" {
        TeleportClientConnectionOverview = "TELEPORT",
        VpnClientConnectionOverview = "VPN",
        WiredClientOverview = "WIRED",
        WirelessClientOverview = "WIRELESS",
    }
}

/// ClientOverviewPage object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct ClientOverviewPage {
    #[serde(
        rename = "count",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub count: i64,
    #[serde(rename = "data", default, deserialize_with = "crate::core::or_default")]
    pub data: Vec<ClientOverview>,
    #[serde(
        rename = "limit",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub limit: i64,
    #[serde(
        rename = "offset",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub offset: i64,
    #[serde(
        rename = "totalCount",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub total_count: i64,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// CountryDefinition object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct CountryDefinition {
    #[serde(rename = "code", default, deserialize_with = "crate::core::or_default")]
    pub code: String,
    #[serde(rename = "name", default, deserialize_with = "crate::core::or_default")]
    pub name: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// CountryDefinitionPage object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct CountryDefinitionPage {
    #[serde(
        rename = "count",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub count: i64,
    #[serde(rename = "data", default, deserialize_with = "crate::core::or_default")]
    pub data: Vec<CountryDefinition>,
    #[serde(
        rename = "limit",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub limit: i64,
    #[serde(
        rename = "offset",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub offset: i64,
    #[serde(
        rename = "totalCount",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub total_count: i64,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

crate::core::tagged_union! {
    /// One of several types. Newer ones are kept in `Unknown`.
    pub enum CreateOrUpdateDnsPolicy by "type" {
        DnsARecordCreateUpdate = "A_RECORD",
        DnsAaaaRecordCreateUpdate = "AAAA_RECORD",
        DnsCnameRecordCreateUpdate = "CNAME_RECORD",
        DnsForwardDomainPolicyCreateUpdate = "FORWARD_DOMAIN",
        DnsMxRecordCreateUpdate = "MX_RECORD",
        DnsSrvRecordCreateUpdate = "SRV_RECORD",
        DnsTxtRecordCreateUpdate = "TXT_RECORD",
    }
}

/// CreateOrUpdateFirewallPolicy object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct CreateOrUpdateFirewallPolicy {
    #[serde(
        rename = "action",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub action: FirewallPolicyAction,
    #[serde(
        rename = "connectionStateFilter",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub connection_state_filter: Option<Vec<CreateOrUpdateFirewallPolicyConnectionStateFilter>>,
    #[serde(
        rename = "description",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub description: Option<String>,
    #[serde(
        rename = "destination",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub destination: FirewallPolicyDestination,
    #[serde(
        rename = "enabled",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub enabled: bool,
    #[serde(
        rename = "ipProtocolScope",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub ip_protocol_scope: FirewallPolicyIpProtocolScope,
    #[serde(
        rename = "ipsecFilter",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub ipsec_filter: Option<CreateOrUpdateFirewallPolicyIpsecFilter>,
    #[serde(
        rename = "loggingEnabled",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub logging_enabled: bool,
    #[serde(rename = "name", default, deserialize_with = "crate::core::or_default")]
    pub name: String,
    #[serde(
        rename = "reportFlowEnabled",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub report_flow_enabled: Option<bool>,
    #[serde(rename = "schedule", default, skip_serializing_if = "Option::is_none")]
    pub schedule: Option<FirewallSchedule>,
    #[serde(
        rename = "source",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub source: FirewallPolicySource,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

crate::core::open_enum! {
    /// Known values. Newer ones are kept in `Unknown`.
    pub enum CreateOrUpdateFirewallPolicyConnectionStateFilter {
        New = "NEW",
        Invalid = "INVALID",
        Established = "ESTABLISHED",
        Related = "RELATED",
    }
}

crate::core::open_enum! {
    /// Known values. Newer ones are kept in `Unknown`.
    pub enum CreateOrUpdateFirewallPolicyIpsecFilter {
        MatchEncrypted = "MATCH_ENCRYPTED",
        MatchNotEncrypted = "MATCH_NOT_ENCRYPTED",
    }
}

/// CreateOrUpdateFirewallZone object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct CreateOrUpdateFirewallZone {
    #[serde(rename = "name", default, deserialize_with = "crate::core::or_default")]
    pub name: String,
    #[serde(
        rename = "networkIds",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub network_ids: Vec<String>,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

crate::core::tagged_union! {
    /// One of several types. Newer ones are kept in `Unknown`.
    pub enum CreateOrUpdateNetwork by "management" {
        GatewayManagedNetworkCreateUpdate = "GATEWAY",
        SwitchManagedNetworkCreateUpdate = "SWITCH",
        UnmanagedNetworkCreateUpdate = "UNMANAGED",
    }
}

crate::core::tagged_union! {
    /// One of several types. Newer ones are kept in `Unknown`.
    pub enum CreateOrUpdateTrafficMatchingList by "type" {
        IpV4TrafficMatchingListCreateUpdate = "IPV4_ADDRESSES",
        IpV6TrafficMatchingListCreateUpdate = "IPV6_ADDRESSES",
        PortTrafficMatchingListCreateUpdate = "PORTS",
    }
}

/// DefaultClientAccessDetails object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct DefaultClientAccessDetails {
    #[serde(rename = "type", default, deserialize_with = "crate::core::or_default")]
    pub r#type: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

impl Default for DefaultClientAccessDetails {
    fn default() -> Self {
        Self {
            r#type: "DEFAULT".into(),
            extra: Map::new(),
        }
    }
}

/// DefaultClientAccessOverview object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct DefaultClientAccessOverview {
    #[serde(rename = "type", default, deserialize_with = "crate::core::or_default")]
    pub r#type: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

impl Default for DefaultClientAccessOverview {
    fn default() -> Self {
        Self {
            r#type: "DEFAULT".into(),
            extra: Map::new(),
        }
    }
}

/// DerivedEntityMetadata object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct DerivedEntityMetadata {
    #[serde(
        rename = "origin",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub origin: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

impl Default for DerivedEntityMetadata {
    fn default() -> Self {
        Self {
            origin: "DERIVED".into(),
            extra: Map::new(),
        }
    }
}

crate::core::tagged_union! {
    /// One of several types. Newer ones are kept in `Unknown`.
    pub enum DeviceActionRequest by "action" {
        DeviceRestartRequest = "RESTART",
    }
}

/// DeviceAdoptionRequest object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct DeviceAdoptionRequest {
    #[serde(
        rename = "ignoreDeviceLimit",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub ignore_device_limit: bool,
    #[serde(
        rename = "macAddress",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub mac_address: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// DeviceFeatures object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct DeviceFeatures {
    #[serde(
        rename = "accessPoint",
        default,
        skip_serializing_if = "Option::is_none",
        deserialize_with = "crate::core::present"
    )]
    pub access_point: Option<Value>,
    #[serde(rename = "switching", default, skip_serializing_if = "Option::is_none")]
    pub switching: Option<SwitchingFeatureOverview>,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// DevicePendingAdoption object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct DevicePendingAdoption {
    #[serde(
        rename = "adoptionTargetSiteIds",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub adoption_target_site_ids: Vec<String>,
    #[serde(
        rename = "features",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub features: Vec<DevicePendingAdoptionFeature>,
    #[serde(
        rename = "firmwareUpdatable",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub firmware_updatable: bool,
    #[serde(
        rename = "firmwareVersion",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub firmware_version: Option<String>,
    #[serde(
        rename = "ipAddress",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub ip_address: String,
    #[serde(
        rename = "macAddress",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub mac_address: String,
    #[serde(
        rename = "model",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub model: String,
    #[serde(
        rename = "state",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub state: DevicePendingAdoptionState,
    #[serde(
        rename = "supported",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub supported: bool,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

crate::core::open_enum! {
    /// Known values. Newer ones are kept in `Unknown`.
    pub enum DevicePendingAdoptionFeature {
        Switching = "switching",
        AccessPoint = "accessPoint",
        Gateway = "gateway",
    }
}

/// DevicePendingAdoptionPage object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct DevicePendingAdoptionPage {
    #[serde(
        rename = "count",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub count: i64,
    #[serde(rename = "data", default, deserialize_with = "crate::core::or_default")]
    pub data: Vec<DevicePendingAdoption>,
    #[serde(
        rename = "limit",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub limit: i64,
    #[serde(
        rename = "offset",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub offset: i64,
    #[serde(
        rename = "totalCount",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub total_count: i64,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

crate::core::open_enum! {
    /// Known values. Newer ones are kept in `Unknown`.
    pub enum DevicePendingAdoptionState {
        Online = "ONLINE",
        Offline = "OFFLINE",
        PendingAdoption = "PENDING_ADOPTION",
        Updating = "UPDATING",
        GettingReady = "GETTING_READY",
        Adopting = "ADOPTING",
        Deleting = "DELETING",
        ConnectionInterrupted = "CONNECTION_INTERRUPTED",
        Isolated = "ISOLATED",
        U5GIncorrectTopology = "U5G_INCORRECT_TOPOLOGY",
    }
}

/// DevicePhysicalInterfaces object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct DevicePhysicalInterfaces {
    #[serde(rename = "ports", default, skip_serializing_if = "Option::is_none")]
    pub ports: Option<Vec<PortOverview>>,
    #[serde(rename = "radios", default, skip_serializing_if = "Option::is_none")]
    pub radios: Option<Vec<WirelessRadioOverview>>,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// DeviceRestartRequest object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct DeviceRestartRequest {
    #[serde(
        rename = "action",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub action: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

impl Default for DeviceRestartRequest {
    fn default() -> Self {
        Self {
            action: "RESTART".into(),
            extra: Map::new(),
        }
    }
}

/// DeviceTag object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct DeviceTag {
    #[serde(
        rename = "deviceIds",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub device_ids: Vec<String>,
    #[serde(rename = "id", default, deserialize_with = "crate::core::or_default")]
    pub id: String,
    #[serde(
        rename = "metadata",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub metadata: UserOrOrchestratedEntityMetadata,
    #[serde(rename = "name", default, deserialize_with = "crate::core::or_default")]
    pub name: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// DeviceTagPage object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct DeviceTagPage {
    #[serde(
        rename = "count",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub count: i64,
    #[serde(rename = "data", default, deserialize_with = "crate::core::or_default")]
    pub data: Vec<DeviceTag>,
    #[serde(
        rename = "limit",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub limit: i64,
    #[serde(
        rename = "offset",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub offset: i64,
    #[serde(
        rename = "totalCount",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub total_count: i64,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// DeviceUplinkInterfaceOverview object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct DeviceUplinkInterfaceOverview {
    #[serde(
        rename = "deviceId",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub device_id: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// DhcpConfigurationForIpv6Network object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct DhcpConfigurationForIpv6Network {
    #[serde(
        rename = "ipAddressSuffixRange",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub ip_address_suffix_range: Ipv6AddressSuffixRangeSelector,
    #[serde(
        rename = "leaseTimeSeconds",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub lease_time_seconds: i64,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// DnsARecord object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct DnsARecord {
    #[serde(
        rename = "domain",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub domain: String,
    #[serde(
        rename = "enabled",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub enabled: bool,
    #[serde(rename = "id", default, deserialize_with = "crate::core::or_default")]
    pub id: String,
    #[serde(
        rename = "ipv4Address",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub ipv4_address: String,
    #[serde(
        rename = "metadata",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub metadata: UserDefinedEntityMetadata,
    #[serde(
        rename = "ttlSeconds",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub ttl_seconds: i64,
    #[serde(rename = "type", default, deserialize_with = "crate::core::or_default")]
    pub r#type: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

impl Default for DnsARecord {
    fn default() -> Self {
        Self {
            domain: Default::default(),
            enabled: Default::default(),
            id: Default::default(),
            ipv4_address: Default::default(),
            metadata: Default::default(),
            ttl_seconds: Default::default(),
            r#type: "A_RECORD".into(),
            extra: Map::new(),
        }
    }
}

/// DnsARecordCreateUpdate object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct DnsARecordCreateUpdate {
    #[serde(
        rename = "domain",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub domain: String,
    #[serde(
        rename = "enabled",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub enabled: bool,
    #[serde(
        rename = "ipv4Address",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub ipv4_address: String,
    #[serde(
        rename = "ttlSeconds",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub ttl_seconds: i64,
    #[serde(rename = "type", default, deserialize_with = "crate::core::or_default")]
    pub r#type: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

impl Default for DnsARecordCreateUpdate {
    fn default() -> Self {
        Self {
            domain: Default::default(),
            enabled: Default::default(),
            ipv4_address: Default::default(),
            ttl_seconds: Default::default(),
            r#type: "A_RECORD".into(),
            extra: Map::new(),
        }
    }
}

/// DnsAaaaRecord object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct DnsAaaaRecord {
    #[serde(
        rename = "domain",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub domain: String,
    #[serde(
        rename = "enabled",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub enabled: bool,
    #[serde(rename = "id", default, deserialize_with = "crate::core::or_default")]
    pub id: String,
    #[serde(
        rename = "ipv6Address",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub ipv6_address: String,
    #[serde(
        rename = "metadata",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub metadata: UserDefinedEntityMetadata,
    #[serde(
        rename = "ttlSeconds",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub ttl_seconds: i64,
    #[serde(rename = "type", default, deserialize_with = "crate::core::or_default")]
    pub r#type: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

impl Default for DnsAaaaRecord {
    fn default() -> Self {
        Self {
            domain: Default::default(),
            enabled: Default::default(),
            id: Default::default(),
            ipv6_address: Default::default(),
            metadata: Default::default(),
            ttl_seconds: Default::default(),
            r#type: "AAAA_RECORD".into(),
            extra: Map::new(),
        }
    }
}

/// DnsAaaaRecordCreateUpdate object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct DnsAaaaRecordCreateUpdate {
    #[serde(
        rename = "domain",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub domain: String,
    #[serde(
        rename = "enabled",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub enabled: bool,
    #[serde(
        rename = "ipv6Address",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub ipv6_address: String,
    #[serde(
        rename = "ttlSeconds",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub ttl_seconds: i64,
    #[serde(rename = "type", default, deserialize_with = "crate::core::or_default")]
    pub r#type: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

impl Default for DnsAaaaRecordCreateUpdate {
    fn default() -> Self {
        Self {
            domain: Default::default(),
            enabled: Default::default(),
            ipv6_address: Default::default(),
            ttl_seconds: Default::default(),
            r#type: "AAAA_RECORD".into(),
            extra: Map::new(),
        }
    }
}

crate::core::tagged_union! {
    /// One of several types. Newer ones are kept in `Unknown`.
    pub enum DnsAssistanceConfiguration by "mode" {
        WifiDnsAssistanceAutoConfiguration = "AUTO",
        WifiDnsAssistanceManualConfiguration = "MANUAL",
    }
}

/// DnsCnameRecord object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct DnsCnameRecord {
    #[serde(
        rename = "domain",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub domain: String,
    #[serde(
        rename = "enabled",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub enabled: bool,
    #[serde(rename = "id", default, deserialize_with = "crate::core::or_default")]
    pub id: String,
    #[serde(
        rename = "metadata",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub metadata: UserDefinedEntityMetadata,
    #[serde(
        rename = "targetDomain",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub target_domain: String,
    #[serde(
        rename = "ttlSeconds",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub ttl_seconds: i64,
    #[serde(rename = "type", default, deserialize_with = "crate::core::or_default")]
    pub r#type: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

impl Default for DnsCnameRecord {
    fn default() -> Self {
        Self {
            domain: Default::default(),
            enabled: Default::default(),
            id: Default::default(),
            metadata: Default::default(),
            target_domain: Default::default(),
            ttl_seconds: Default::default(),
            r#type: "CNAME_RECORD".into(),
            extra: Map::new(),
        }
    }
}

/// DnsCnameRecordCreateUpdate object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct DnsCnameRecordCreateUpdate {
    #[serde(
        rename = "domain",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub domain: String,
    #[serde(
        rename = "enabled",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub enabled: bool,
    #[serde(
        rename = "targetDomain",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub target_domain: String,
    #[serde(
        rename = "ttlSeconds",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub ttl_seconds: i64,
    #[serde(rename = "type", default, deserialize_with = "crate::core::or_default")]
    pub r#type: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

impl Default for DnsCnameRecordCreateUpdate {
    fn default() -> Self {
        Self {
            domain: Default::default(),
            enabled: Default::default(),
            target_domain: Default::default(),
            ttl_seconds: Default::default(),
            r#type: "CNAME_RECORD".into(),
            extra: Map::new(),
        }
    }
}

/// DnsForwardDomainPolicy object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct DnsForwardDomainPolicy {
    #[serde(
        rename = "domain",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub domain: String,
    #[serde(
        rename = "enabled",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub enabled: bool,
    #[serde(rename = "id", default, deserialize_with = "crate::core::or_default")]
    pub id: String,
    #[serde(
        rename = "ipAddress",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub ip_address: String,
    #[serde(
        rename = "metadata",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub metadata: UserDefinedEntityMetadata,
    #[serde(rename = "type", default, deserialize_with = "crate::core::or_default")]
    pub r#type: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

impl Default for DnsForwardDomainPolicy {
    fn default() -> Self {
        Self {
            domain: Default::default(),
            enabled: Default::default(),
            id: Default::default(),
            ip_address: Default::default(),
            metadata: Default::default(),
            r#type: "FORWARD_DOMAIN".into(),
            extra: Map::new(),
        }
    }
}

/// DnsForwardDomainPolicyCreateUpdate object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct DnsForwardDomainPolicyCreateUpdate {
    #[serde(
        rename = "domain",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub domain: String,
    #[serde(
        rename = "enabled",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub enabled: bool,
    #[serde(
        rename = "ipAddress",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub ip_address: String,
    #[serde(rename = "type", default, deserialize_with = "crate::core::or_default")]
    pub r#type: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

impl Default for DnsForwardDomainPolicyCreateUpdate {
    fn default() -> Self {
        Self {
            domain: Default::default(),
            enabled: Default::default(),
            ip_address: Default::default(),
            r#type: "FORWARD_DOMAIN".into(),
            extra: Map::new(),
        }
    }
}

/// DnsMxRecord object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct DnsMxRecord {
    #[serde(
        rename = "domain",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub domain: String,
    #[serde(
        rename = "enabled",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub enabled: bool,
    #[serde(rename = "id", default, deserialize_with = "crate::core::or_default")]
    pub id: String,
    #[serde(
        rename = "mailServerDomain",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub mail_server_domain: String,
    #[serde(
        rename = "metadata",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub metadata: UserDefinedEntityMetadata,
    #[serde(
        rename = "priority",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub priority: i64,
    #[serde(rename = "type", default, deserialize_with = "crate::core::or_default")]
    pub r#type: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

impl Default for DnsMxRecord {
    fn default() -> Self {
        Self {
            domain: Default::default(),
            enabled: Default::default(),
            id: Default::default(),
            mail_server_domain: Default::default(),
            metadata: Default::default(),
            priority: Default::default(),
            r#type: "MX_RECORD".into(),
            extra: Map::new(),
        }
    }
}

/// DnsMxRecordCreateUpdate object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct DnsMxRecordCreateUpdate {
    #[serde(
        rename = "domain",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub domain: String,
    #[serde(
        rename = "enabled",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub enabled: bool,
    #[serde(
        rename = "mailServerDomain",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub mail_server_domain: String,
    #[serde(
        rename = "priority",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub priority: i64,
    #[serde(rename = "type", default, deserialize_with = "crate::core::or_default")]
    pub r#type: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

impl Default for DnsMxRecordCreateUpdate {
    fn default() -> Self {
        Self {
            domain: Default::default(),
            enabled: Default::default(),
            mail_server_domain: Default::default(),
            priority: Default::default(),
            r#type: "MX_RECORD".into(),
            extra: Map::new(),
        }
    }
}

crate::core::tagged_union! {
    /// One of several types. Newer ones are kept in `Unknown`.
    pub enum DnsPolicy by "type" {
        DnsARecord = "A_RECORD",
        DnsAaaaRecord = "AAAA_RECORD",
        DnsCnameRecord = "CNAME_RECORD",
        DnsForwardDomainPolicy = "FORWARD_DOMAIN",
        DnsMxRecord = "MX_RECORD",
        DnsSrvRecord = "SRV_RECORD",
        DnsTxtRecord = "TXT_RECORD",
    }
}

/// DnsPolicyPage object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct DnsPolicyPage {
    #[serde(
        rename = "count",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub count: i64,
    #[serde(rename = "data", default, deserialize_with = "crate::core::or_default")]
    pub data: Vec<DnsPolicy>,
    #[serde(
        rename = "limit",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub limit: i64,
    #[serde(
        rename = "offset",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub offset: i64,
    #[serde(
        rename = "totalCount",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub total_count: i64,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// DnsSrvRecord object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct DnsSrvRecord {
    #[serde(
        rename = "domain",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub domain: String,
    #[serde(
        rename = "enabled",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub enabled: bool,
    #[serde(rename = "id", default, deserialize_with = "crate::core::or_default")]
    pub id: String,
    #[serde(
        rename = "metadata",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub metadata: UserDefinedEntityMetadata,
    #[serde(rename = "port", default, deserialize_with = "crate::core::or_default")]
    pub port: i64,
    #[serde(
        rename = "priority",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub priority: i64,
    #[serde(
        rename = "protocol",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub protocol: String,
    #[serde(
        rename = "serverDomain",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub server_domain: String,
    #[serde(
        rename = "service",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub service: String,
    #[serde(rename = "type", default, deserialize_with = "crate::core::or_default")]
    pub r#type: String,
    #[serde(
        rename = "weight",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub weight: i64,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

impl Default for DnsSrvRecord {
    fn default() -> Self {
        Self {
            domain: Default::default(),
            enabled: Default::default(),
            id: Default::default(),
            metadata: Default::default(),
            port: Default::default(),
            priority: Default::default(),
            protocol: Default::default(),
            server_domain: Default::default(),
            service: Default::default(),
            r#type: "SRV_RECORD".into(),
            weight: Default::default(),
            extra: Map::new(),
        }
    }
}

/// DnsSrvRecordCreateUpdate object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct DnsSrvRecordCreateUpdate {
    #[serde(
        rename = "domain",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub domain: String,
    #[serde(
        rename = "enabled",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub enabled: bool,
    #[serde(rename = "port", default, deserialize_with = "crate::core::or_default")]
    pub port: i64,
    #[serde(
        rename = "priority",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub priority: i64,
    #[serde(
        rename = "protocol",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub protocol: String,
    #[serde(
        rename = "serverDomain",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub server_domain: String,
    #[serde(
        rename = "service",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub service: String,
    #[serde(rename = "type", default, deserialize_with = "crate::core::or_default")]
    pub r#type: String,
    #[serde(
        rename = "weight",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub weight: i64,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

impl Default for DnsSrvRecordCreateUpdate {
    fn default() -> Self {
        Self {
            domain: Default::default(),
            enabled: Default::default(),
            port: Default::default(),
            priority: Default::default(),
            protocol: Default::default(),
            server_domain: Default::default(),
            service: Default::default(),
            r#type: "SRV_RECORD".into(),
            weight: Default::default(),
            extra: Map::new(),
        }
    }
}

/// DnsTxtRecord object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct DnsTxtRecord {
    #[serde(
        rename = "domain",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub domain: String,
    #[serde(
        rename = "enabled",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub enabled: bool,
    #[serde(rename = "id", default, deserialize_with = "crate::core::or_default")]
    pub id: String,
    #[serde(
        rename = "metadata",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub metadata: UserDefinedEntityMetadata,
    #[serde(rename = "text", default, deserialize_with = "crate::core::or_default")]
    pub text: String,
    #[serde(rename = "type", default, deserialize_with = "crate::core::or_default")]
    pub r#type: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

impl Default for DnsTxtRecord {
    fn default() -> Self {
        Self {
            domain: Default::default(),
            enabled: Default::default(),
            id: Default::default(),
            metadata: Default::default(),
            text: Default::default(),
            r#type: "TXT_RECORD".into(),
            extra: Map::new(),
        }
    }
}

/// DnsTxtRecordCreateUpdate object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct DnsTxtRecordCreateUpdate {
    #[serde(
        rename = "domain",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub domain: String,
    #[serde(
        rename = "enabled",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub enabled: bool,
    #[serde(rename = "text", default, deserialize_with = "crate::core::or_default")]
    pub text: String,
    #[serde(rename = "type", default, deserialize_with = "crate::core::or_default")]
    pub r#type: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

impl Default for DnsTxtRecordCreateUpdate {
    fn default() -> Self {
        Self {
            domain: Default::default(),
            enabled: Default::default(),
            text: Default::default(),
            r#type: "TXT_RECORD".into(),
            extra: Map::new(),
        }
    }
}

/// DpiApplication object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct DpiApplication {
    #[serde(rename = "id", default, deserialize_with = "crate::core::or_default")]
    pub id: i64,
    #[serde(rename = "name", default, deserialize_with = "crate::core::or_default")]
    pub name: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// DpiApplicationPage object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct DpiApplicationPage {
    #[serde(
        rename = "count",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub count: i64,
    #[serde(rename = "data", default, deserialize_with = "crate::core::or_default")]
    pub data: Vec<DpiApplication>,
    #[serde(
        rename = "limit",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub limit: i64,
    #[serde(
        rename = "offset",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub offset: i64,
    #[serde(
        rename = "totalCount",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub total_count: i64,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// DpiCategory object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct DpiCategory {
    #[serde(rename = "id", default, deserialize_with = "crate::core::or_default")]
    pub id: i64,
    #[serde(rename = "name", default, deserialize_with = "crate::core::or_default")]
    pub name: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// DpiCategoryPage object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct DpiCategoryPage {
    #[serde(
        rename = "count",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub count: i64,
    #[serde(rename = "data", default, deserialize_with = "crate::core::or_default")]
    pub data: Vec<DpiCategory>,
    #[serde(
        rename = "limit",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub limit: i64,
    #[serde(
        rename = "offset",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub offset: i64,
    #[serde(
        rename = "totalCount",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub total_count: i64,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// FirewallPolicy object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct FirewallPolicy {
    #[serde(
        rename = "action",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub action: FirewallPolicyAction,
    #[serde(
        rename = "connectionStateFilter",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub connection_state_filter: Option<Vec<FirewallPolicyConnectionStateFilter>>,
    #[serde(
        rename = "description",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub description: Option<String>,
    #[serde(
        rename = "destination",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub destination: FirewallPolicyDestination,
    #[serde(
        rename = "enabled",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub enabled: bool,
    #[serde(rename = "id", default, deserialize_with = "crate::core::or_default")]
    pub id: String,
    #[serde(
        rename = "index",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub index: i64,
    #[serde(
        rename = "ipProtocolScope",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub ip_protocol_scope: FirewallPolicyIpProtocolScope,
    #[serde(
        rename = "ipsecFilter",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub ipsec_filter: Option<FirewallPolicyIpsecFilter>,
    #[serde(
        rename = "loggingEnabled",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub logging_enabled: bool,
    #[serde(
        rename = "metadata",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub metadata: UserOrSystemDefinedOrDerivedEntityMetadata,
    #[serde(rename = "name", default, deserialize_with = "crate::core::or_default")]
    pub name: String,
    #[serde(
        rename = "reportFlowEnabled",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub report_flow_enabled: bool,
    #[serde(rename = "schedule", default, skip_serializing_if = "Option::is_none")]
    pub schedule: Option<FirewallSchedule>,
    #[serde(
        rename = "source",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub source: FirewallPolicySource,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

crate::core::tagged_union! {
    /// One of several types. Newer ones are kept in `Unknown`.
    pub enum FirewallPolicyAction by "type" {
        FirewallPolicyActionAllow = "ALLOW",
        FirewallPolicyActionBlock = "BLOCK",
        FirewallPolicyActionReject = "REJECT",
    }
}

/// FirewallPolicyActionAllow object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct FirewallPolicyActionAllow {
    #[serde(
        rename = "allowReturnTraffic",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub allow_return_traffic: bool,
    #[serde(rename = "type", default, deserialize_with = "crate::core::or_default")]
    pub r#type: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

impl Default for FirewallPolicyActionAllow {
    fn default() -> Self {
        Self {
            allow_return_traffic: Default::default(),
            r#type: "ALLOW".into(),
            extra: Map::new(),
        }
    }
}

/// FirewallPolicyActionBlock object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct FirewallPolicyActionBlock {
    #[serde(rename = "type", default, deserialize_with = "crate::core::or_default")]
    pub r#type: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

impl Default for FirewallPolicyActionBlock {
    fn default() -> Self {
        Self {
            r#type: "BLOCK".into(),
            extra: Map::new(),
        }
    }
}

/// FirewallPolicyActionReject object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct FirewallPolicyActionReject {
    #[serde(rename = "type", default, deserialize_with = "crate::core::or_default")]
    pub r#type: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

impl Default for FirewallPolicyActionReject {
    fn default() -> Self {
        Self {
            r#type: "REJECT".into(),
            extra: Map::new(),
        }
    }
}

/// FirewallPolicyApplicationCategoryFilter object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct FirewallPolicyApplicationCategoryFilter {
    #[serde(
        rename = "applicationCategoryIds",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub application_category_ids: Vec<i64>,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// FirewallPolicyApplicationFilter object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct FirewallPolicyApplicationFilter {
    #[serde(
        rename = "applicationIds",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub application_ids: Vec<i64>,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

crate::core::open_enum! {
    /// Known values. Newer ones are kept in `Unknown`.
    pub enum FirewallPolicyConnectionStateFilter {
        New = "NEW",
        Invalid = "INVALID",
        Established = "ESTABLISHED",
        Related = "RELATED",
    }
}

/// FirewallPolicyDestination object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct FirewallPolicyDestination {
    #[serde(
        rename = "trafficFilter",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub traffic_filter: Option<FirewallPolicyDestinationTrafficFilter>,
    #[serde(
        rename = "zoneId",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub zone_id: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// FirewallPolicyDestinationApplicationCategoryFilter object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct FirewallPolicyDestinationApplicationCategoryFilter {
    #[serde(
        rename = "applicationCategoryFilter",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub application_category_filter: FirewallPolicyApplicationCategoryFilter,
    #[serde(
        rename = "portFilter",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub port_filter: Option<FirewallPolicyPortFilter>,
    #[serde(rename = "type", default, deserialize_with = "crate::core::or_default")]
    pub r#type: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

impl Default for FirewallPolicyDestinationApplicationCategoryFilter {
    fn default() -> Self {
        Self {
            application_category_filter: Default::default(),
            port_filter: Default::default(),
            r#type: "APPLICATION_CATEGORY".into(),
            extra: Map::new(),
        }
    }
}

/// FirewallPolicyDestinationApplicationFilter object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct FirewallPolicyDestinationApplicationFilter {
    #[serde(
        rename = "applicationFilter",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub application_filter: FirewallPolicyApplicationFilter,
    #[serde(
        rename = "portFilter",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub port_filter: Option<FirewallPolicyPortFilter>,
    #[serde(rename = "type", default, deserialize_with = "crate::core::or_default")]
    pub r#type: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

impl Default for FirewallPolicyDestinationApplicationFilter {
    fn default() -> Self {
        Self {
            application_filter: Default::default(),
            port_filter: Default::default(),
            r#type: "APPLICATION".into(),
            extra: Map::new(),
        }
    }
}

/// FirewallPolicyDestinationDomainFilter object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct FirewallPolicyDestinationDomainFilter {
    #[serde(
        rename = "domainFilter",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub domain_filter: FirewallPolicyDomainFilter,
    #[serde(
        rename = "portFilter",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub port_filter: Option<FirewallPolicyPortFilter>,
    #[serde(rename = "type", default, deserialize_with = "crate::core::or_default")]
    pub r#type: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

impl Default for FirewallPolicyDestinationDomainFilter {
    fn default() -> Self {
        Self {
            domain_filter: Default::default(),
            port_filter: Default::default(),
            r#type: "DOMAIN".into(),
            extra: Map::new(),
        }
    }
}

/// FirewallPolicyDestinationIpAddressFilter object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct FirewallPolicyDestinationIpAddressFilter {
    #[serde(
        rename = "ipAddressFilter",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub ip_address_filter: FirewallPolicyIpAddressFilter,
    #[serde(
        rename = "portFilter",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub port_filter: Option<FirewallPolicyPortFilter>,
    #[serde(rename = "type", default, deserialize_with = "crate::core::or_default")]
    pub r#type: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

impl Default for FirewallPolicyDestinationIpAddressFilter {
    fn default() -> Self {
        Self {
            ip_address_filter: Default::default(),
            port_filter: Default::default(),
            r#type: "IP_ADDRESS".into(),
            extra: Map::new(),
        }
    }
}

/// FirewallPolicyDestinationIpv6IidFilter object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct FirewallPolicyDestinationIpv6IidFilter {
    #[serde(
        rename = "ipv6IidFilter",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub ipv6_iid_filter: FirewallPolicyIpv6InterfaceIdentifierFilter,
    #[serde(
        rename = "portFilter",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub port_filter: Option<FirewallPolicyPortFilter>,
    #[serde(rename = "type", default, deserialize_with = "crate::core::or_default")]
    pub r#type: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

impl Default for FirewallPolicyDestinationIpv6IidFilter {
    fn default() -> Self {
        Self {
            ipv6_iid_filter: Default::default(),
            port_filter: Default::default(),
            r#type: "IPV6_IID".into(),
            extra: Map::new(),
        }
    }
}

/// FirewallPolicyDestinationNetworkFilter object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct FirewallPolicyDestinationNetworkFilter {
    #[serde(
        rename = "networkFilter",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub network_filter: FirewallPolicyNetworkFilter,
    #[serde(
        rename = "portFilter",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub port_filter: Option<FirewallPolicyPortFilter>,
    #[serde(rename = "type", default, deserialize_with = "crate::core::or_default")]
    pub r#type: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

impl Default for FirewallPolicyDestinationNetworkFilter {
    fn default() -> Self {
        Self {
            network_filter: Default::default(),
            port_filter: Default::default(),
            r#type: "NETWORK".into(),
            extra: Map::new(),
        }
    }
}

/// FirewallPolicyDestinationPortFilter object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct FirewallPolicyDestinationPortFilter {
    #[serde(
        rename = "portFilter",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub port_filter: FirewallPolicyPortFilter,
    #[serde(rename = "type", default, deserialize_with = "crate::core::or_default")]
    pub r#type: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

impl Default for FirewallPolicyDestinationPortFilter {
    fn default() -> Self {
        Self {
            port_filter: Default::default(),
            r#type: "PORT".into(),
            extra: Map::new(),
        }
    }
}

/// FirewallPolicyDestinationRegionFilter object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct FirewallPolicyDestinationRegionFilter {
    #[serde(
        rename = "portFilter",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub port_filter: Option<FirewallPolicyPortFilter>,
    #[serde(
        rename = "regionFilter",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub region_filter: FirewallPolicyRegionFilter,
    #[serde(rename = "type", default, deserialize_with = "crate::core::or_default")]
    pub r#type: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

impl Default for FirewallPolicyDestinationRegionFilter {
    fn default() -> Self {
        Self {
            port_filter: Default::default(),
            region_filter: Default::default(),
            r#type: "REGION".into(),
            extra: Map::new(),
        }
    }
}

/// FirewallPolicyDestinationSiteToSiteVpnTunnelFilter object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct FirewallPolicyDestinationSiteToSiteVpnTunnelFilter {
    #[serde(
        rename = "portFilter",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub port_filter: Option<FirewallPolicyPortFilter>,
    #[serde(
        rename = "siteToSiteVpnTunnelFilter",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub site_to_site_vpn_tunnel_filter: FirewallPolicySiteToSiteVpnTunnelFilter,
    #[serde(rename = "type", default, deserialize_with = "crate::core::or_default")]
    pub r#type: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

impl Default for FirewallPolicyDestinationSiteToSiteVpnTunnelFilter {
    fn default() -> Self {
        Self {
            port_filter: Default::default(),
            site_to_site_vpn_tunnel_filter: Default::default(),
            r#type: "SITE_TO_SITE_VPN_TUNNEL".into(),
            extra: Map::new(),
        }
    }
}

crate::core::tagged_union! {
    /// One of several types. Newer ones are kept in `Unknown`.
    pub enum FirewallPolicyDestinationTrafficFilter by "type" {
        FirewallPolicyDestinationApplicationCategoryFilter = "APPLICATION_CATEGORY",
        FirewallPolicyDestinationApplicationFilter = "APPLICATION",
        FirewallPolicyDestinationDomainFilter = "DOMAIN",
        FirewallPolicyDestinationIpAddressFilter = "IP_ADDRESS",
        FirewallPolicyDestinationIpv6IidFilter = "IPV6_IID",
        FirewallPolicyDestinationNetworkFilter = "NETWORK",
        FirewallPolicyDestinationPortFilter = "PORT",
        FirewallPolicyDestinationRegionFilter = "REGION",
        FirewallPolicyDestinationSiteToSiteVpnTunnelFilter = "SITE_TO_SITE_VPN_TUNNEL",
        FirewallPolicyDestinationVpnServerFilter = "VPN_SERVER",
    }
}

/// FirewallPolicyDestinationVpnServerFilter object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct FirewallPolicyDestinationVpnServerFilter {
    #[serde(
        rename = "portFilter",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub port_filter: Option<FirewallPolicyPortFilter>,
    #[serde(rename = "type", default, deserialize_with = "crate::core::or_default")]
    pub r#type: String,
    #[serde(
        rename = "vpnServerFilter",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub vpn_server_filter: FirewallPolicyVpnServerFilter,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

impl Default for FirewallPolicyDestinationVpnServerFilter {
    fn default() -> Self {
        Self {
            port_filter: Default::default(),
            r#type: "VPN_SERVER".into(),
            vpn_server_filter: Default::default(),
            extra: Map::new(),
        }
    }
}

crate::core::tagged_union! {
    /// One of several types. Newer ones are kept in `Unknown`.
    pub enum FirewallPolicyDomainFilter by "type" {
        FirewallPolicySpecificDomainFilter = "DOMAINS",
    }
}

crate::core::tagged_union! {
    /// One of several types. Newer ones are kept in `Unknown`.
    pub enum FirewallPolicyIpAddressFilter by "type" {
        FirewallPolicyIpAddressTrafficMatchingListFilter = "TRAFFIC_MATCHING_LIST",
        FirewallPolicySpecificIpAddressFilter = "IP_ADDRESSES",
    }
}

/// FirewallPolicyIpAddressTrafficMatchingListFilter object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct FirewallPolicyIpAddressTrafficMatchingListFilter {
    #[serde(
        rename = "matchOpposite",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub match_opposite: bool,
    #[serde(
        rename = "trafficMatchingListId",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub traffic_matching_list_id: String,
    #[serde(rename = "type", default, deserialize_with = "crate::core::or_default")]
    pub r#type: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

impl Default for FirewallPolicyIpAddressTrafficMatchingListFilter {
    fn default() -> Self {
        Self {
            match_opposite: Default::default(),
            traffic_matching_list_id: Default::default(),
            r#type: "TRAFFIC_MATCHING_LIST".into(),
            extra: Map::new(),
        }
    }
}

/// FirewallPolicyIpMatchingIpAddress object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct FirewallPolicyIpMatchingIpAddress {
    #[serde(rename = "type", default, deserialize_with = "crate::core::or_default")]
    pub r#type: String,
    #[serde(
        rename = "value",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub value: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

impl Default for FirewallPolicyIpMatchingIpAddress {
    fn default() -> Self {
        Self {
            r#type: "IP_ADDRESS".into(),
            value: Default::default(),
            extra: Map::new(),
        }
    }
}

/// FirewallPolicyIpMatchingRange object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct FirewallPolicyIpMatchingRange {
    #[serde(
        rename = "start",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub start: String,
    #[serde(rename = "stop", default, deserialize_with = "crate::core::or_default")]
    pub stop: String,
    #[serde(rename = "type", default, deserialize_with = "crate::core::or_default")]
    pub r#type: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

impl Default for FirewallPolicyIpMatchingRange {
    fn default() -> Self {
        Self {
            start: Default::default(),
            stop: Default::default(),
            r#type: "IP_ADDRESS_RANGE".into(),
            extra: Map::new(),
        }
    }
}

/// FirewallPolicyIpMatchingSubnet object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct FirewallPolicyIpMatchingSubnet {
    #[serde(rename = "type", default, deserialize_with = "crate::core::or_default")]
    pub r#type: String,
    #[serde(
        rename = "value",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub value: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

impl Default for FirewallPolicyIpMatchingSubnet {
    fn default() -> Self {
        Self {
            r#type: "SUBNET".into(),
            value: Default::default(),
            extra: Map::new(),
        }
    }
}

crate::core::tagged_union! {
    /// One of several types. Newer ones are kept in `Unknown`.
    pub enum FirewallPolicyIpProtocolScope by "ipVersion" {
        FirewallPolicyIpv4AndIpv6ProtocolScope = "IPV4_AND_IPV6",
        FirewallPolicyIpv4ProtocolScope = "IPV4",
        FirewallPolicyIpv6ProtocolScope = "IPV6",
    }
}

crate::core::open_enum! {
    /// Known values. Newer ones are kept in `Unknown`.
    pub enum FirewallPolicyIpsecFilter {
        MatchEncrypted = "MATCH_ENCRYPTED",
        MatchNotEncrypted = "MATCH_NOT_ENCRYPTED",
    }
}

crate::core::tagged_union! {
    /// One of several types. Newer ones are kept in `Unknown`.
    pub enum FirewallPolicyIpv4AndIpv6NamedProtocol by "name" {
        FirewallPolicyIpv4AndIpv6NamedProtocolDefault = "AH" | "DCCP" | "EIGRP" | "ESP" | "GRE" | "IPCOMP" | "ISIS" | "L2TP" | "MANET" | "MOBILITY_HEADER" | "MPLS_IN_IP" | "OSPF" | "PIM" | "RSVP" | "SCTP" | "SHIM6" | "TCP" | "UDP" | "VRRP",
    }
}

/// FirewallPolicyIpv4AndIpv6NamedProtocolDefault object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct FirewallPolicyIpv4AndIpv6NamedProtocolDefault {
    #[serde(rename = "name", default, deserialize_with = "crate::core::or_default")]
    pub name: FirewallPolicyIpv4AndIpv6NamedProtocolName,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// FirewallPolicyIpv4AndIpv6NamedProtocolFilter object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct FirewallPolicyIpv4AndIpv6NamedProtocolFilter {
    #[serde(
        rename = "matchOpposite",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub match_opposite: bool,
    #[serde(
        rename = "protocol",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub protocol: FirewallPolicyIpv4AndIpv6NamedProtocol,
    #[serde(rename = "type", default, deserialize_with = "crate::core::or_default")]
    pub r#type: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

impl Default for FirewallPolicyIpv4AndIpv6NamedProtocolFilter {
    fn default() -> Self {
        Self {
            match_opposite: Default::default(),
            protocol: Default::default(),
            r#type: "NAMED_PROTOCOL".into(),
            extra: Map::new(),
        }
    }
}

crate::core::open_enum! {
    /// Known values. Newer ones are kept in `Unknown`.
    pub enum FirewallPolicyIpv4AndIpv6NamedProtocolName {
        Ah = "ah",
        Ax25 = "ax.25",
        Dccp = "dccp",
        Ddp = "ddp",
        Egp = "egp",
        Eigrp = "eigrp",
        Encap = "encap",
        Esp = "esp",
        Etherip = "etherip",
        Fc = "fc",
        Ggp = "ggp",
        Gre = "gre",
        Hip = "hip",
        Hmp = "hmp",
        Icmp = "icmp",
        Icmpv6 = "icmpv6",
        IdprCmtp = "idpr-cmtp",
        Idrp = "idrp",
        Igmp = "igmp",
        Igp = "igp",
        Ip = "ip",
        Ipcomp = "ipcomp",
        Ipencap = "ipencap",
        Ipip = "ipip",
        Ipv6 = "ipv6",
        Ipv6Frag = "ipv6-frag",
        Ipv6Nonxt = "ipv6-nonxt",
        Ipv6Opts = "ipv6-opts",
        Ipv6Route = "ipv6-route",
        Isis = "isis",
        IsoTp4 = "iso-tp4",
        L2Tp = "l2tp",
        Manet = "manet",
        MobilityHeader = "mobility-header",
        MplsInIp = "mpls-in-ip",
        Ospf = "ospf",
        Pim = "pim",
        Pup = "pup",
        Rdp = "rdp",
        Rohc = "rohc",
        Rspf = "rspf",
        Rsvp = "rsvp",
        Sctp = "sctp",
        Shim6 = "shim6",
        Skip = "skip",
        St = "st",
        Tcp = "tcp",
        TcpUdp = "tcp_udp",
        Udp = "udp",
        Udplite = "udplite",
        Vmtp = "vmtp",
        Vrrp = "vrrp",
        Wesp = "wesp",
        XnsIdp = "xns-idp",
        Xtp = "xtp",
    }
}

crate::core::tagged_union! {
    /// One of several types. Newer ones are kept in `Unknown`.
    pub enum FirewallPolicyIpv4AndIpv6Protocol by "type" {
        FirewallPolicyIpv4AndIpv6NamedProtocolFilter = "NAMED_PROTOCOL",
        FirewallPolicyIpv4AndIpv6ProtocolNumber = "PROTOCOL_NUMBER",
        FirewallPolicyIpv4AndIpv6ProtocolPresetFilter = "PRESET",
    }
}

/// FirewallPolicyIpv4AndIpv6ProtocolNumber object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct FirewallPolicyIpv4AndIpv6ProtocolNumber {
    #[serde(
        rename = "matchOpposite",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub match_opposite: bool,
    #[serde(
        rename = "protocolNumber",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub protocol_number: i64,
    #[serde(rename = "type", default, deserialize_with = "crate::core::or_default")]
    pub r#type: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

impl Default for FirewallPolicyIpv4AndIpv6ProtocolNumber {
    fn default() -> Self {
        Self {
            match_opposite: Default::default(),
            protocol_number: Default::default(),
            r#type: "PROTOCOL_NUMBER".into(),
            extra: Map::new(),
        }
    }
}

crate::core::tagged_union! {
    /// One of several types. Newer ones are kept in `Unknown`.
    pub enum FirewallPolicyIpv4AndIpv6ProtocolPreset by "name" {
        FirewallPolicyIpv4AndIpv6ProtocolPresetTcpUdp = "TCP_UDP",
    }
}

/// FirewallPolicyIpv4AndIpv6ProtocolPresetFilter object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct FirewallPolicyIpv4AndIpv6ProtocolPresetFilter {
    #[serde(
        rename = "preset",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub preset: FirewallPolicyIpv4AndIpv6ProtocolPreset,
    #[serde(rename = "type", default, deserialize_with = "crate::core::or_default")]
    pub r#type: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

impl Default for FirewallPolicyIpv4AndIpv6ProtocolPresetFilter {
    fn default() -> Self {
        Self {
            preset: Default::default(),
            r#type: "PRESET".into(),
            extra: Map::new(),
        }
    }
}

/// FirewallPolicyIpv4AndIpv6ProtocolPresetTcpUdp object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct FirewallPolicyIpv4AndIpv6ProtocolPresetTcpUdp {
    #[serde(rename = "name", default, deserialize_with = "crate::core::or_default")]
    pub name: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

impl Default for FirewallPolicyIpv4AndIpv6ProtocolPresetTcpUdp {
    fn default() -> Self {
        Self {
            name: "TCP_UDP".into(),
            extra: Map::new(),
        }
    }
}

/// FirewallPolicyIpv4AndIpv6ProtocolScope object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct FirewallPolicyIpv4AndIpv6ProtocolScope {
    #[serde(
        rename = "ipVersion",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub ip_version: String,
    #[serde(
        rename = "protocolFilter",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub protocol_filter: Option<FirewallPolicyIpv4AndIpv6Protocol>,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

impl Default for FirewallPolicyIpv4AndIpv6ProtocolScope {
    fn default() -> Self {
        Self {
            ip_version: "IPV4_AND_IPV6".into(),
            protocol_filter: Default::default(),
            extra: Map::new(),
        }
    }
}

crate::core::tagged_union! {
    /// One of several types. Newer ones are kept in `Unknown`.
    pub enum FirewallPolicyIpv4NamedProtocol by "name" {
        FirewallPolicyIpv4NamedProtocolDefault = "AH" | "AX_25" | "DCCP" | "DDP" | "EGP" | "EIGRP" | "ENCAP" | "ESP" | "ETHERIP" | "FC" | "GGP" | "GRE" | "HIP" | "HMP" | "IDPR_CMTP" | "IDRP" | "IGMP" | "IGP" | "IP" | "IPCOMP" | "IPENCAP" | "IPIP" | "ISIS" | "ISO_TP4" | "L2TP" | "MANET" | "MOBILITY_HEADER" | "MPLS_IN_IP" | "OSPF" | "PIM" | "PUP" | "RDP" | "ROHC" | "RSPF" | "RSVP" | "SCTP" | "SHIM6" | "SKIP" | "ST" | "TCP" | "UDP" | "UDPLITE" | "VMTP" | "VRRP" | "WESP" | "XNS_IDP" | "XTP",
        FirewallPolicyIpv4NamedProtocolIcmp = "ICMP",
    }
}

/// FirewallPolicyIpv4NamedProtocolDefault object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct FirewallPolicyIpv4NamedProtocolDefault {
    #[serde(rename = "name", default, skip_serializing_if = "Option::is_none")]
    pub name: Option<FirewallPolicyIpv4NamedProtocolName>,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// FirewallPolicyIpv4NamedProtocolFilter object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct FirewallPolicyIpv4NamedProtocolFilter {
    #[serde(
        rename = "matchOpposite",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub match_opposite: bool,
    #[serde(
        rename = "protocol",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub protocol: FirewallPolicyIpv4NamedProtocol,
    #[serde(rename = "type", default, deserialize_with = "crate::core::or_default")]
    pub r#type: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

impl Default for FirewallPolicyIpv4NamedProtocolFilter {
    fn default() -> Self {
        Self {
            match_opposite: Default::default(),
            protocol: Default::default(),
            r#type: "NAMED_PROTOCOL".into(),
            extra: Map::new(),
        }
    }
}

/// FirewallPolicyIpv4NamedProtocolIcmp object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct FirewallPolicyIpv4NamedProtocolIcmp {
    #[serde(rename = "name", default, skip_serializing_if = "Option::is_none")]
    pub name: Option<FirewallPolicyIpv4NamedProtocolName>,
    #[serde(
        rename = "typenameFilter",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub typename_filter: Option<FirewallPolicyIpv4NamedProtocolIcmpTypenameFilter>,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

impl Default for FirewallPolicyIpv4NamedProtocolIcmp {
    fn default() -> Self {
        Self {
            name: Some("ICMP".into()),
            typename_filter: Default::default(),
            extra: Map::new(),
        }
    }
}

crate::core::open_enum! {
    /// Known values. Newer ones are kept in `Unknown`.
    pub enum FirewallPolicyIpv4NamedProtocolIcmpTypenameFilter {
        AddressMaskReply = "ADDRESS_MASK_REPLY",
        AddressMaskRequest = "ADDRESS_MASK_REQUEST",
        CommunicationProhibited = "COMMUNICATION_PROHIBITED",
        DestinationUnreachable = "DESTINATION_UNREACHABLE",
        EchoReply = "ECHO_REPLY",
        EchoRequest = "ECHO_REQUEST",
        FragmentationNeeded = "FRAGMENTATION_NEEDED",
        HostPrecedenceViolation = "HOST_PRECEDENCE_VIOLATION",
        HostProhibited = "HOST_PROHIBITED",
        HostRedirect = "HOST_REDIRECT",
        HostUnknown = "HOST_UNKNOWN",
        HostUnreachable = "HOST_UNREACHABLE",
        IpHeaderBad = "IP_HEADER_BAD",
        NetworkProhibited = "NETWORK_PROHIBITED",
        NetworkRedirect = "NETWORK_REDIRECT",
        NetworkUnknown = "NETWORK_UNKNOWN",
        NetworkUnreachable = "NETWORK_UNREACHABLE",
        ParameterProblem = "PARAMETER_PROBLEM",
        PortUnreachable = "PORT_UNREACHABLE",
        PrecedenceCutoff = "PRECEDENCE_CUTOFF",
        ProtocolUnreachable = "PROTOCOL_UNREACHABLE",
        Redirect = "REDIRECT",
        RequiredOptionMissing = "REQUIRED_OPTION_MISSING",
        RouterAdvertisement = "ROUTER_ADVERTISEMENT",
        RouterSolicitation = "ROUTER_SOLICITATION",
        SourceQuench = "SOURCE_QUENCH",
        SourceRouteFailed = "SOURCE_ROUTE_FAILED",
        TimeExceeded = "TIME_EXCEEDED",
        TimestampReply = "TIMESTAMP_REPLY",
        TimestampRequest = "TIMESTAMP_REQUEST",
        TosHostRedirect = "TOS_HOST_REDIRECT",
        TosHostUnreachable = "TOS_HOST_UNREACHABLE",
        TosNetworkRedirect = "TOS_NETWORK_REDIRECT",
        TosNetworkUnreachable = "TOS_NETWORK_UNREACHABLE",
        TtlZeroDuringReassembly = "TTL_ZERO_DURING_REASSEMBLY",
        TtlZeroDuringTransit = "TTL_ZERO_DURING_TRANSIT",
    }
}

crate::core::open_enum! {
    /// Known values. Newer ones are kept in `Unknown`.
    pub enum FirewallPolicyIpv4NamedProtocolName {
        Ah = "ah",
        Ax25 = "ax.25",
        Dccp = "dccp",
        Ddp = "ddp",
        Egp = "egp",
        Eigrp = "eigrp",
        Encap = "encap",
        Esp = "esp",
        Etherip = "etherip",
        Fc = "fc",
        Ggp = "ggp",
        Gre = "gre",
        Hip = "hip",
        Hmp = "hmp",
        Icmp = "icmp",
        Icmpv6 = "icmpv6",
        IdprCmtp = "idpr-cmtp",
        Idrp = "idrp",
        Igmp = "igmp",
        Igp = "igp",
        Ip = "ip",
        Ipcomp = "ipcomp",
        Ipencap = "ipencap",
        Ipip = "ipip",
        Ipv6 = "ipv6",
        Ipv6Frag = "ipv6-frag",
        Ipv6Nonxt = "ipv6-nonxt",
        Ipv6Opts = "ipv6-opts",
        Ipv6Route = "ipv6-route",
        Isis = "isis",
        IsoTp4 = "iso-tp4",
        L2Tp = "l2tp",
        Manet = "manet",
        MobilityHeader = "mobility-header",
        MplsInIp = "mpls-in-ip",
        Ospf = "ospf",
        Pim = "pim",
        Pup = "pup",
        Rdp = "rdp",
        Rohc = "rohc",
        Rspf = "rspf",
        Rsvp = "rsvp",
        Sctp = "sctp",
        Shim6 = "shim6",
        Skip = "skip",
        St = "st",
        Tcp = "tcp",
        TcpUdp = "tcp_udp",
        Udp = "udp",
        Udplite = "udplite",
        Vmtp = "vmtp",
        Vrrp = "vrrp",
        Wesp = "wesp",
        XnsIdp = "xns-idp",
        Xtp = "xtp",
    }
}

crate::core::tagged_union! {
    /// One of several types. Newer ones are kept in `Unknown`.
    pub enum FirewallPolicyIpv4Protocol by "type" {
        FirewallPolicyIpv4NamedProtocolFilter = "NAMED_PROTOCOL",
        FirewallPolicyIpv4ProtocolNumber = "PROTOCOL_NUMBER",
        FirewallPolicyIpv4ProtocolPresetFilter = "PRESET",
    }
}

/// FirewallPolicyIpv4ProtocolNumber object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct FirewallPolicyIpv4ProtocolNumber {
    #[serde(
        rename = "matchOpposite",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub match_opposite: bool,
    #[serde(
        rename = "protocolNumber",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub protocol_number: i64,
    #[serde(rename = "type", default, deserialize_with = "crate::core::or_default")]
    pub r#type: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

impl Default for FirewallPolicyIpv4ProtocolNumber {
    fn default() -> Self {
        Self {
            match_opposite: Default::default(),
            protocol_number: Default::default(),
            r#type: "PROTOCOL_NUMBER".into(),
            extra: Map::new(),
        }
    }
}

crate::core::tagged_union! {
    /// One of several types. Newer ones are kept in `Unknown`.
    pub enum FirewallPolicyIpv4ProtocolPreset by "name" {
        FirewallPolicyIpv4ProtocolPresetTcpUdp = "TCP_UDP",
    }
}

/// FirewallPolicyIpv4ProtocolPresetFilter object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct FirewallPolicyIpv4ProtocolPresetFilter {
    #[serde(
        rename = "preset",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub preset: FirewallPolicyIpv4ProtocolPreset,
    #[serde(rename = "type", default, deserialize_with = "crate::core::or_default")]
    pub r#type: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

impl Default for FirewallPolicyIpv4ProtocolPresetFilter {
    fn default() -> Self {
        Self {
            preset: Default::default(),
            r#type: "PRESET".into(),
            extra: Map::new(),
        }
    }
}

/// FirewallPolicyIpv4ProtocolPresetTcpUdp object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct FirewallPolicyIpv4ProtocolPresetTcpUdp {
    #[serde(rename = "name", default, deserialize_with = "crate::core::or_default")]
    pub name: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

impl Default for FirewallPolicyIpv4ProtocolPresetTcpUdp {
    fn default() -> Self {
        Self {
            name: "TCP_UDP".into(),
            extra: Map::new(),
        }
    }
}

/// FirewallPolicyIpv4ProtocolScope object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct FirewallPolicyIpv4ProtocolScope {
    #[serde(
        rename = "ipVersion",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub ip_version: String,
    #[serde(
        rename = "protocolFilter",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub protocol_filter: Option<FirewallPolicyIpv4Protocol>,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

impl Default for FirewallPolicyIpv4ProtocolScope {
    fn default() -> Self {
        Self {
            ip_version: "IPV4".into(),
            protocol_filter: Default::default(),
            extra: Map::new(),
        }
    }
}

/// FirewallPolicyIpv6InterfaceIdentifierFilter object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct FirewallPolicyIpv6InterfaceIdentifierFilter {
    #[serde(
        rename = "ipv6Iid",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub ipv6_iid: String,
    #[serde(
        rename = "matchOpposite",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub match_opposite: bool,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

crate::core::tagged_union! {
    /// One of several types. Newer ones are kept in `Unknown`.
    pub enum FirewallPolicyIpv6NamedProtocol by "name" {
        FirewallPolicyIpv6NamedProtocolDefault = "AH" | "DCCP" | "EIGRP" | "ESP" | "GRE" | "IPCOMP" | "IPV6" | "IPV6_FRAG" | "IPV6_NONXT" | "IPV6_OPTS" | "IPV6_ROUTE" | "ISIS" | "L2TP" | "MANET" | "MOBILITY_HEADER" | "MPLS_IN_IP" | "OSPF" | "PIM" | "RSVP" | "SCTP" | "SHIM6" | "TCP" | "UDP" | "VRRP",
        FirewallPolicyIpv6NamedProtocolIcmpv6 = "ICMPV6",
    }
}

/// FirewallPolicyIpv6NamedProtocolDefault object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct FirewallPolicyIpv6NamedProtocolDefault {
    #[serde(rename = "name", default, skip_serializing_if = "Option::is_none")]
    pub name: Option<FirewallPolicyIpv6NamedProtocolName>,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// FirewallPolicyIpv6NamedProtocolFilter object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct FirewallPolicyIpv6NamedProtocolFilter {
    #[serde(
        rename = "matchOpposite",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub match_opposite: bool,
    #[serde(
        rename = "protocol",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub protocol: FirewallPolicyIpv6NamedProtocol,
    #[serde(rename = "type", default, deserialize_with = "crate::core::or_default")]
    pub r#type: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

impl Default for FirewallPolicyIpv6NamedProtocolFilter {
    fn default() -> Self {
        Self {
            match_opposite: Default::default(),
            protocol: Default::default(),
            r#type: "NAMED_PROTOCOL".into(),
            extra: Map::new(),
        }
    }
}

/// FirewallPolicyIpv6NamedProtocolIcmpv6 object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct FirewallPolicyIpv6NamedProtocolIcmpv6 {
    #[serde(rename = "name", default, skip_serializing_if = "Option::is_none")]
    pub name: Option<FirewallPolicyIpv6NamedProtocolName>,
    #[serde(
        rename = "typenameFilter",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub typename_filter: Option<FirewallPolicyIpv6NamedProtocolIcmpv6TypenameFilter>,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

impl Default for FirewallPolicyIpv6NamedProtocolIcmpv6 {
    fn default() -> Self {
        Self {
            name: Some("ICMPV6".into()),
            typename_filter: Default::default(),
            extra: Map::new(),
        }
    }
}

crate::core::open_enum! {
    /// Known values. Newer ones are kept in `Unknown`.
    pub enum FirewallPolicyIpv6NamedProtocolIcmpv6TypenameFilter {
        AddressUnreachable = "ADDRESS_UNREACHABLE",
        BadHeader = "BAD_HEADER",
        BeyondScope = "BEYOND_SCOPE",
        CommunicationProhibited = "COMMUNICATION_PROHIBITED",
        DestinationUnreachable = "DESTINATION_UNREACHABLE",
        EchoReply = "ECHO_REPLY",
        EchoRequest = "ECHO_REQUEST",
        FailedPolicy = "FAILED_POLICY",
        NeighborAdvertisement = "NEIGHBOR_ADVERTISEMENT",
        NeighborSolicitation = "NEIGHBOR_SOLICITATION",
        NoRoute = "NO_ROUTE",
        PacketTooBig = "PACKET_TOO_BIG",
        ParameterProblem = "PARAMETER_PROBLEM",
        PortUnreachable = "PORT_UNREACHABLE",
        Redirect = "REDIRECT",
        RejectRoute = "REJECT_ROUTE",
        RouterAdvertisement = "ROUTER_ADVERTISEMENT",
        RouterSolicitation = "ROUTER_SOLICITATION",
        TimeExceeded = "TIME_EXCEEDED",
        TtlZeroDuringReassembly = "TTL_ZERO_DURING_REASSEMBLY",
        TtlZeroDuringTransit = "TTL_ZERO_DURING_TRANSIT",
        UnknownHeaderType = "UNKNOWN_HEADER_TYPE",
        UnknownOption = "UNKNOWN_OPTION",
    }
}

crate::core::open_enum! {
    /// Known values. Newer ones are kept in `Unknown`.
    pub enum FirewallPolicyIpv6NamedProtocolName {
        Ah = "ah",
        Ax25 = "ax.25",
        Dccp = "dccp",
        Ddp = "ddp",
        Egp = "egp",
        Eigrp = "eigrp",
        Encap = "encap",
        Esp = "esp",
        Etherip = "etherip",
        Fc = "fc",
        Ggp = "ggp",
        Gre = "gre",
        Hip = "hip",
        Hmp = "hmp",
        Icmp = "icmp",
        Icmpv6 = "icmpv6",
        IdprCmtp = "idpr-cmtp",
        Idrp = "idrp",
        Igmp = "igmp",
        Igp = "igp",
        Ip = "ip",
        Ipcomp = "ipcomp",
        Ipencap = "ipencap",
        Ipip = "ipip",
        Ipv6 = "ipv6",
        Ipv6Frag = "ipv6-frag",
        Ipv6Nonxt = "ipv6-nonxt",
        Ipv6Opts = "ipv6-opts",
        Ipv6Route = "ipv6-route",
        Isis = "isis",
        IsoTp4 = "iso-tp4",
        L2Tp = "l2tp",
        Manet = "manet",
        MobilityHeader = "mobility-header",
        MplsInIp = "mpls-in-ip",
        Ospf = "ospf",
        Pim = "pim",
        Pup = "pup",
        Rdp = "rdp",
        Rohc = "rohc",
        Rspf = "rspf",
        Rsvp = "rsvp",
        Sctp = "sctp",
        Shim6 = "shim6",
        Skip = "skip",
        St = "st",
        Tcp = "tcp",
        TcpUdp = "tcp_udp",
        Udp = "udp",
        Udplite = "udplite",
        Vmtp = "vmtp",
        Vrrp = "vrrp",
        Wesp = "wesp",
        XnsIdp = "xns-idp",
        Xtp = "xtp",
    }
}

crate::core::tagged_union! {
    /// One of several types. Newer ones are kept in `Unknown`.
    pub enum FirewallPolicyIpv6Protocol by "type" {
        FirewallPolicyIpv4ProtocolNumber = "PROTOCOL_NUMBER",
        FirewallPolicyIpv6NamedProtocolFilter = "NAMED_PROTOCOL",
        FirewallPolicyIpv6ProtocolPresetFilter = "PRESET",
    }
}

crate::core::tagged_union! {
    /// One of several types. Newer ones are kept in `Unknown`.
    pub enum FirewallPolicyIpv6ProtocolPreset by "name" {
        FirewallPolicyIpv6ProtocolPresetTcpUdp = "TCP_UDP",
    }
}

/// FirewallPolicyIpv6ProtocolPresetFilter object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct FirewallPolicyIpv6ProtocolPresetFilter {
    #[serde(
        rename = "preset",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub preset: FirewallPolicyIpv6ProtocolPreset,
    #[serde(rename = "type", default, deserialize_with = "crate::core::or_default")]
    pub r#type: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

impl Default for FirewallPolicyIpv6ProtocolPresetFilter {
    fn default() -> Self {
        Self {
            preset: Default::default(),
            r#type: "PRESET".into(),
            extra: Map::new(),
        }
    }
}

/// FirewallPolicyIpv6ProtocolPresetTcpUdp object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct FirewallPolicyIpv6ProtocolPresetTcpUdp {
    #[serde(rename = "name", default, deserialize_with = "crate::core::or_default")]
    pub name: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

impl Default for FirewallPolicyIpv6ProtocolPresetTcpUdp {
    fn default() -> Self {
        Self {
            name: "TCP_UDP".into(),
            extra: Map::new(),
        }
    }
}

/// FirewallPolicyIpv6ProtocolScope object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct FirewallPolicyIpv6ProtocolScope {
    #[serde(
        rename = "ipVersion",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub ip_version: String,
    #[serde(
        rename = "protocolFilter",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub protocol_filter: Option<FirewallPolicyIpv6Protocol>,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

impl Default for FirewallPolicyIpv6ProtocolScope {
    fn default() -> Self {
        Self {
            ip_version: "IPV6".into(),
            protocol_filter: Default::default(),
            extra: Map::new(),
        }
    }
}

/// FirewallPolicyMacAddressFilter object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct FirewallPolicyMacAddressFilter {
    #[serde(
        rename = "macAddresses",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub mac_addresses: Vec<String>,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// FirewallPolicyNetworkFilter object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct FirewallPolicyNetworkFilter {
    #[serde(
        rename = "matchOpposite",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub match_opposite: bool,
    #[serde(
        rename = "networkIds",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub network_ids: Vec<String>,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// FirewallPolicyOrdering object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct FirewallPolicyOrdering {
    #[serde(
        rename = "orderedFirewallPolicyIds",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub ordered_firewall_policy_ids: OrderedFirewallPolicyIds,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// FirewallPolicyPage object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct FirewallPolicyPage {
    #[serde(
        rename = "count",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub count: i64,
    #[serde(rename = "data", default, deserialize_with = "crate::core::or_default")]
    pub data: Vec<FirewallPolicy>,
    #[serde(
        rename = "limit",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub limit: i64,
    #[serde(
        rename = "offset",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub offset: i64,
    #[serde(
        rename = "totalCount",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub total_count: i64,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

crate::core::tagged_union! {
    /// One of several types. Newer ones are kept in `Unknown`.
    pub enum FirewallPolicyPortFilter by "type" {
        FirewallPolicyPortReferenceFilter = "TRAFFIC_MATCHING_LIST",
        FirewallPolicyPortValueFilter = "PORTS",
    }
}

/// FirewallPolicyPortReferenceFilter object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct FirewallPolicyPortReferenceFilter {
    #[serde(
        rename = "matchOpposite",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub match_opposite: bool,
    #[serde(
        rename = "trafficMatchingListId",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub traffic_matching_list_id: String,
    #[serde(rename = "type", default, deserialize_with = "crate::core::or_default")]
    pub r#type: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

impl Default for FirewallPolicyPortReferenceFilter {
    fn default() -> Self {
        Self {
            match_opposite: Default::default(),
            traffic_matching_list_id: Default::default(),
            r#type: "TRAFFIC_MATCHING_LIST".into(),
            extra: Map::new(),
        }
    }
}

/// FirewallPolicyPortValueFilter object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct FirewallPolicyPortValueFilter {
    #[serde(
        rename = "items",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub items: Vec<PortMatching>,
    #[serde(
        rename = "matchOpposite",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub match_opposite: bool,
    #[serde(rename = "type", default, deserialize_with = "crate::core::or_default")]
    pub r#type: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

impl Default for FirewallPolicyPortValueFilter {
    fn default() -> Self {
        Self {
            items: Default::default(),
            match_opposite: Default::default(),
            r#type: "PORTS".into(),
            extra: Map::new(),
        }
    }
}

/// FirewallPolicyRegionFilter object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct FirewallPolicyRegionFilter {
    #[serde(
        rename = "regions",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub regions: Vec<FirewallPolicyRegionFilterRegion>,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

crate::core::open_enum! {
    /// Known values. Newer ones are kept in `Unknown`.
    pub enum FirewallPolicyRegionFilterRegion {
        Ad = "AD",
        Ae = "AE",
        Af = "AF",
        Ag = "AG",
        Ai = "AI",
        Al = "AL",
        Am = "AM",
        Ao = "AO",
        Aq = "AQ",
        Ar = "AR",
        As = "AS",
        At = "AT",
        Au = "AU",
        Aw = "AW",
        Ax = "AX",
        Az = "AZ",
        Ba = "BA",
        Bb = "BB",
        Bd = "BD",
        Be = "BE",
        Bf = "BF",
        Bg = "BG",
        Bh = "BH",
        Bi = "BI",
        Bj = "BJ",
        Bl = "BL",
        Bm = "BM",
        Bn = "BN",
        Bo = "BO",
        Bq = "BQ",
        Br = "BR",
        Bs = "BS",
        Bt = "BT",
        Bw = "BW",
        By = "BY",
        Bz = "BZ",
        Ca = "CA",
        Cc = "CC",
        Cd = "CD",
        Cf = "CF",
        Cg = "CG",
        Ch = "CH",
        Ci = "CI",
        Ck = "CK",
        Cl = "CL",
        Cm = "CM",
        Cn = "CN",
        Co = "CO",
        Cr = "CR",
        Cu = "CU",
        Cv = "CV",
        Cw = "CW",
        Cx = "CX",
        Cy = "CY",
        Cz = "CZ",
        De = "DE",
        Dj = "DJ",
        Dk = "DK",
        Dm = "DM",
        Do = "DO",
        Dz = "DZ",
        Ec = "EC",
        Ee = "EE",
        Eg = "EG",
        Eh = "EH",
        Er = "ER",
        Es = "ES",
        Et = "ET",
        Fi = "FI",
        Fj = "FJ",
        Fk = "FK",
        Fm = "FM",
        Fo = "FO",
        Fr = "FR",
        Ga = "GA",
        Gb = "GB",
        Gd = "GD",
        Ge = "GE",
        Gf = "GF",
        Gg = "GG",
        Gh = "GH",
        Gi = "GI",
        Gl = "GL",
        Gm = "GM",
        Gn = "GN",
        Gp = "GP",
        Gq = "GQ",
        Gr = "GR",
        Gs = "GS",
        Gt = "GT",
        Gu = "GU",
        Gw = "GW",
        Gy = "GY",
        Hk = "HK",
        Hn = "HN",
        Hr = "HR",
        Ht = "HT",
        Hu = "HU",
        Id = "ID",
        Ie = "IE",
        Il = "IL",
        Im = "IM",
        In = "IN",
        Io = "IO",
        Iq = "IQ",
        Ir = "IR",
        Is = "IS",
        It = "IT",
        Je = "JE",
        Jm = "JM",
        Jo = "JO",
        Jp = "JP",
        Ke = "KE",
        Kg = "KG",
        Kh = "KH",
        Ki = "KI",
        Km = "KM",
        Kn = "KN",
        Kp = "KP",
        Kr = "KR",
        Kw = "KW",
        Ky = "KY",
        Kz = "KZ",
        La = "LA",
        Lb = "LB",
        Lc = "LC",
        Li = "LI",
        Lk = "LK",
        Lr = "LR",
        Ls = "LS",
        Lt = "LT",
        Lu = "LU",
        Lv = "LV",
        Ly = "LY",
        Ma = "MA",
        Mc = "MC",
        Md = "MD",
        Me = "ME",
        Mf = "MF",
        Mg = "MG",
        Mh = "MH",
        Mk = "MK",
        Ml = "ML",
        Mm = "MM",
        Mn = "MN",
        Mo = "MO",
        Mp = "MP",
        Mq = "MQ",
        Mr = "MR",
        Ms = "MS",
        Mt = "MT",
        Mu = "MU",
        Mv = "MV",
        Mw = "MW",
        Mx = "MX",
        My = "MY",
        Mz = "MZ",
        Na = "NA",
        Nc = "NC",
        Ne = "NE",
        Nf = "NF",
        Ng = "NG",
        Ni = "NI",
        Nl = "NL",
        No = "NO",
        Np = "NP",
        Nr = "NR",
        Nu = "NU",
        Nz = "NZ",
        Om = "OM",
        Pa = "PA",
        Pe = "PE",
        Pf = "PF",
        Pg = "PG",
        Ph = "PH",
        Pk = "PK",
        Pl = "PL",
        Pm = "PM",
        Pn = "PN",
        Pr = "PR",
        Ps = "PS",
        Pt = "PT",
        Pw = "PW",
        Py = "PY",
        Qa = "QA",
        Re = "RE",
        Ro = "RO",
        Rs = "RS",
        Ru = "RU",
        Rw = "RW",
        Sa = "SA",
        Sb = "SB",
        Sc = "SC",
        Sd = "SD",
        Se = "SE",
        Sg = "SG",
        Sh = "SH",
        Si = "SI",
        Sj = "SJ",
        Sk = "SK",
        Sl = "SL",
        Sm = "SM",
        Sn = "SN",
        So = "SO",
        Sr = "SR",
        Ss = "SS",
        St = "ST",
        Sv = "SV",
        Sx = "SX",
        Sy = "SY",
        Sz = "SZ",
        Tc = "TC",
        Td = "TD",
        Tf = "TF",
        Tg = "TG",
        Th = "TH",
        Tj = "TJ",
        Tk = "TK",
        Tl = "TL",
        Tm = "TM",
        Tn = "TN",
        To = "TO",
        Tr = "TR",
        Tt = "TT",
        Tv = "TV",
        Tw = "TW",
        Tz = "TZ",
        Ua = "UA",
        Ug = "UG",
        Um = "UM",
        Us = "US",
        Uy = "UY",
        Uz = "UZ",
        Va = "VA",
        Vc = "VC",
        Ve = "VE",
        Vg = "VG",
        Vi = "VI",
        Vn = "VN",
        Vu = "VU",
        Wf = "WF",
        Ws = "WS",
        Xk = "XK",
        Ye = "YE",
        Yt = "YT",
        Za = "ZA",
        Zm = "ZM",
        Zw = "ZW",
    }
}

/// FirewallPolicySiteToSiteVpnTunnelFilter object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct FirewallPolicySiteToSiteVpnTunnelFilter {
    #[serde(
        rename = "siteToSiteVpnTunnelId",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub site_to_site_vpn_tunnel_id: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// FirewallPolicySource object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct FirewallPolicySource {
    #[serde(
        rename = "trafficFilter",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub traffic_filter: Option<FirewallPolicySourceTrafficFilter>,
    #[serde(
        rename = "zoneId",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub zone_id: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// FirewallPolicySourceDomainFilter object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct FirewallPolicySourceDomainFilter {
    #[serde(
        rename = "domainFilter",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub domain_filter: FirewallPolicyDomainFilter,
    #[serde(
        rename = "portFilter",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub port_filter: Option<FirewallPolicyPortFilter>,
    #[serde(rename = "type", default, deserialize_with = "crate::core::or_default")]
    pub r#type: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

impl Default for FirewallPolicySourceDomainFilter {
    fn default() -> Self {
        Self {
            domain_filter: Default::default(),
            port_filter: Default::default(),
            r#type: "DOMAIN".into(),
            extra: Map::new(),
        }
    }
}

/// FirewallPolicySourceIpAddressFilter object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct FirewallPolicySourceIpAddressFilter {
    #[serde(
        rename = "ipAddressFilter",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub ip_address_filter: FirewallPolicyIpAddressFilter,
    #[serde(
        rename = "macAddressFilter",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub mac_address_filter: Option<String>,
    #[serde(
        rename = "portFilter",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub port_filter: Option<FirewallPolicyPortFilter>,
    #[serde(rename = "type", default, deserialize_with = "crate::core::or_default")]
    pub r#type: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

impl Default for FirewallPolicySourceIpAddressFilter {
    fn default() -> Self {
        Self {
            ip_address_filter: Default::default(),
            mac_address_filter: Default::default(),
            port_filter: Default::default(),
            r#type: "IP_ADDRESS".into(),
            extra: Map::new(),
        }
    }
}

/// FirewallPolicySourceIpv6IidFilter object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct FirewallPolicySourceIpv6IidFilter {
    #[serde(
        rename = "ipv6IidFilter",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub ipv6_iid_filter: FirewallPolicyIpv6InterfaceIdentifierFilter,
    #[serde(
        rename = "macAddressFilter",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub mac_address_filter: Option<String>,
    #[serde(
        rename = "portFilter",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub port_filter: Option<FirewallPolicyPortFilter>,
    #[serde(rename = "type", default, deserialize_with = "crate::core::or_default")]
    pub r#type: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

impl Default for FirewallPolicySourceIpv6IidFilter {
    fn default() -> Self {
        Self {
            ipv6_iid_filter: Default::default(),
            mac_address_filter: Default::default(),
            port_filter: Default::default(),
            r#type: "IPV6_IID".into(),
            extra: Map::new(),
        }
    }
}

/// FirewallPolicySourceMacAddressFilter object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct FirewallPolicySourceMacAddressFilter {
    #[serde(
        rename = "macAddressFilter",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub mac_address_filter: FirewallPolicyMacAddressFilter,
    #[serde(
        rename = "portFilter",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub port_filter: Option<FirewallPolicyPortFilter>,
    #[serde(rename = "type", default, deserialize_with = "crate::core::or_default")]
    pub r#type: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

impl Default for FirewallPolicySourceMacAddressFilter {
    fn default() -> Self {
        Self {
            mac_address_filter: Default::default(),
            port_filter: Default::default(),
            r#type: "MAC_ADDRESS".into(),
            extra: Map::new(),
        }
    }
}

/// FirewallPolicySourceNetworkFilter object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct FirewallPolicySourceNetworkFilter {
    #[serde(
        rename = "macAddressFilter",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub mac_address_filter: Option<String>,
    #[serde(
        rename = "networkFilter",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub network_filter: FirewallPolicyNetworkFilter,
    #[serde(
        rename = "portFilter",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub port_filter: Option<FirewallPolicyPortFilter>,
    #[serde(rename = "type", default, deserialize_with = "crate::core::or_default")]
    pub r#type: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

impl Default for FirewallPolicySourceNetworkFilter {
    fn default() -> Self {
        Self {
            mac_address_filter: Default::default(),
            network_filter: Default::default(),
            port_filter: Default::default(),
            r#type: "NETWORK".into(),
            extra: Map::new(),
        }
    }
}

/// FirewallPolicySourcePortFilter object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct FirewallPolicySourcePortFilter {
    #[serde(
        rename = "portFilter",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub port_filter: FirewallPolicyPortFilter,
    #[serde(rename = "type", default, deserialize_with = "crate::core::or_default")]
    pub r#type: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

impl Default for FirewallPolicySourcePortFilter {
    fn default() -> Self {
        Self {
            port_filter: Default::default(),
            r#type: "PORT".into(),
            extra: Map::new(),
        }
    }
}

/// FirewallPolicySourceRegionFilter object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct FirewallPolicySourceRegionFilter {
    #[serde(
        rename = "portFilter",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub port_filter: Option<FirewallPolicyPortFilter>,
    #[serde(
        rename = "regionFilter",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub region_filter: FirewallPolicyRegionFilter,
    #[serde(rename = "type", default, deserialize_with = "crate::core::or_default")]
    pub r#type: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

impl Default for FirewallPolicySourceRegionFilter {
    fn default() -> Self {
        Self {
            port_filter: Default::default(),
            region_filter: Default::default(),
            r#type: "REGION".into(),
            extra: Map::new(),
        }
    }
}

/// FirewallPolicySourceSiteToSiteVpnTunnelFilter object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct FirewallPolicySourceSiteToSiteVpnTunnelFilter {
    #[serde(
        rename = "portFilter",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub port_filter: Option<FirewallPolicyPortFilter>,
    #[serde(
        rename = "siteToSiteVpnTunnelFilter",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub site_to_site_vpn_tunnel_filter: FirewallPolicySiteToSiteVpnTunnelFilter,
    #[serde(rename = "type", default, deserialize_with = "crate::core::or_default")]
    pub r#type: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

impl Default for FirewallPolicySourceSiteToSiteVpnTunnelFilter {
    fn default() -> Self {
        Self {
            port_filter: Default::default(),
            site_to_site_vpn_tunnel_filter: Default::default(),
            r#type: "SITE_TO_SITE_VPN_TUNNEL".into(),
            extra: Map::new(),
        }
    }
}

crate::core::tagged_union! {
    /// One of several types. Newer ones are kept in `Unknown`.
    pub enum FirewallPolicySourceTrafficFilter by "type" {
        FirewallPolicySourceDomainFilter = "DOMAIN",
        FirewallPolicySourceIpAddressFilter = "IP_ADDRESS",
        FirewallPolicySourceIpv6IidFilter = "IPV6_IID",
        FirewallPolicySourceMacAddressFilter = "MAC_ADDRESS",
        FirewallPolicySourceNetworkFilter = "NETWORK",
        FirewallPolicySourcePortFilter = "PORT",
        FirewallPolicySourceRegionFilter = "REGION",
        FirewallPolicySourceSiteToSiteVpnTunnelFilter = "SITE_TO_SITE_VPN_TUNNEL",
        FirewallPolicySourceVpnServerFilter = "VPN_SERVER",
    }
}

/// FirewallPolicySourceVpnServerFilter object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct FirewallPolicySourceVpnServerFilter {
    #[serde(
        rename = "portFilter",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub port_filter: Option<FirewallPolicyPortFilter>,
    #[serde(rename = "type", default, deserialize_with = "crate::core::or_default")]
    pub r#type: String,
    #[serde(
        rename = "vpnServerFilter",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub vpn_server_filter: FirewallPolicyVpnServerFilter,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

impl Default for FirewallPolicySourceVpnServerFilter {
    fn default() -> Self {
        Self {
            port_filter: Default::default(),
            r#type: "VPN_SERVER".into(),
            vpn_server_filter: Default::default(),
            extra: Map::new(),
        }
    }
}

/// FirewallPolicySpecificDomainFilter object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct FirewallPolicySpecificDomainFilter {
    #[serde(
        rename = "domains",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub domains: Vec<String>,
    #[serde(rename = "type", default, deserialize_with = "crate::core::or_default")]
    pub r#type: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

impl Default for FirewallPolicySpecificDomainFilter {
    fn default() -> Self {
        Self {
            domains: Default::default(),
            r#type: "DOMAINS".into(),
            extra: Map::new(),
        }
    }
}

/// FirewallPolicySpecificIpAddressFilter object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct FirewallPolicySpecificIpAddressFilter {
    #[serde(
        rename = "items",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub items: Vec<IpMatching>,
    #[serde(
        rename = "matchOpposite",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub match_opposite: bool,
    #[serde(rename = "type", default, deserialize_with = "crate::core::or_default")]
    pub r#type: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

impl Default for FirewallPolicySpecificIpAddressFilter {
    fn default() -> Self {
        Self {
            items: Default::default(),
            match_opposite: Default::default(),
            r#type: "IP_ADDRESSES".into(),
            extra: Map::new(),
        }
    }
}

/// FirewallPolicyVpnServerFilter object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct FirewallPolicyVpnServerFilter {
    #[serde(
        rename = "matchOpposite",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub match_opposite: bool,
    #[serde(
        rename = "vpnServerIds",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub vpn_server_ids: Vec<String>,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

crate::core::tagged_union! {
    /// One of several types. Newer ones are kept in `Unknown`.
    pub enum FirewallSchedule by "mode" {
        FirewallScheduleCustom = "CUSTOM",
        FirewallScheduleEveryDay = "EVERY_DAY",
        FirewallScheduleEveryWeek = "EVERY_WEEK",
        FirewallScheduleOneTimeOnly = "ONE_TIME_ONLY",
    }
}

/// FirewallScheduleCustom object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct FirewallScheduleCustom {
    #[serde(rename = "mode", default, deserialize_with = "crate::core::or_default")]
    pub mode: String,
    #[serde(
        rename = "repeatOnDays",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub repeat_on_days: Vec<FirewallScheduleCustomRepeatOnDay>,
    #[serde(
        rename = "startDate",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub start_date: String,
    #[serde(
        rename = "stopDate",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub stop_date: String,
    #[serde(
        rename = "timeFilter",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub time_filter: Option<FirewallScheduleTime>,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

impl Default for FirewallScheduleCustom {
    fn default() -> Self {
        Self {
            mode: "CUSTOM".into(),
            repeat_on_days: Default::default(),
            start_date: Default::default(),
            stop_date: Default::default(),
            time_filter: Default::default(),
            extra: Map::new(),
        }
    }
}

crate::core::open_enum! {
    /// Known values. Newer ones are kept in `Unknown`.
    pub enum FirewallScheduleCustomRepeatOnDay {
        Monday = "MONDAY",
        Tuesday = "TUESDAY",
        Wednesday = "WEDNESDAY",
        Thursday = "THURSDAY",
        Friday = "FRIDAY",
        Saturday = "SATURDAY",
        Sunday = "SUNDAY",
    }
}

/// FirewallScheduleEveryDay object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct FirewallScheduleEveryDay {
    #[serde(rename = "mode", default, deserialize_with = "crate::core::or_default")]
    pub mode: String,
    #[serde(
        rename = "timeFilter",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub time_filter: FirewallScheduleTime,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

impl Default for FirewallScheduleEveryDay {
    fn default() -> Self {
        Self {
            mode: "EVERY_DAY".into(),
            time_filter: Default::default(),
            extra: Map::new(),
        }
    }
}

/// FirewallScheduleEveryWeek object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct FirewallScheduleEveryWeek {
    #[serde(rename = "mode", default, deserialize_with = "crate::core::or_default")]
    pub mode: String,
    #[serde(
        rename = "repeatOnDays",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub repeat_on_days: Vec<FirewallScheduleEveryWeekRepeatOnDay>,
    #[serde(
        rename = "timeFilter",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub time_filter: Option<FirewallScheduleTime>,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

impl Default for FirewallScheduleEveryWeek {
    fn default() -> Self {
        Self {
            mode: "EVERY_WEEK".into(),
            repeat_on_days: Default::default(),
            time_filter: Default::default(),
            extra: Map::new(),
        }
    }
}

crate::core::open_enum! {
    /// Known values. Newer ones are kept in `Unknown`.
    pub enum FirewallScheduleEveryWeekRepeatOnDay {
        Monday = "MONDAY",
        Tuesday = "TUESDAY",
        Wednesday = "WEDNESDAY",
        Thursday = "THURSDAY",
        Friday = "FRIDAY",
        Saturday = "SATURDAY",
        Sunday = "SUNDAY",
    }
}

/// FirewallScheduleOneTimeOnly object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct FirewallScheduleOneTimeOnly {
    #[serde(rename = "date", default, deserialize_with = "crate::core::or_default")]
    pub date: String,
    #[serde(rename = "mode", default, deserialize_with = "crate::core::or_default")]
    pub mode: String,
    #[serde(
        rename = "timeFilter",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub time_filter: FirewallScheduleTime,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

impl Default for FirewallScheduleOneTimeOnly {
    fn default() -> Self {
        Self {
            date: Default::default(),
            mode: "ONE_TIME_ONLY".into(),
            time_filter: Default::default(),
            extra: Map::new(),
        }
    }
}

/// FirewallScheduleTime object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct FirewallScheduleTime {
    #[serde(
        rename = "startTime",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub start_time: String,
    #[serde(
        rename = "stopTime",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub stop_time: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// FirewallZone object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct FirewallZone {
    #[serde(rename = "id", default, deserialize_with = "crate::core::or_default")]
    pub id: String,
    #[serde(
        rename = "metadata",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub metadata: UserOrSystemDefinedEntityMetadata,
    #[serde(rename = "name", default, deserialize_with = "crate::core::or_default")]
    pub name: String,
    #[serde(
        rename = "networkIds",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub network_ids: Vec<String>,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// FirewallZonesPage object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct FirewallZonesPage {
    #[serde(
        rename = "count",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub count: i64,
    #[serde(rename = "data", default, deserialize_with = "crate::core::or_default")]
    pub data: Vec<FirewallZone>,
    #[serde(
        rename = "limit",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub limit: i64,
    #[serde(
        rename = "offset",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub offset: i64,
    #[serde(
        rename = "totalCount",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub total_count: i64,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// GatewayManagedIpv4Configuration object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct GatewayManagedIpv4Configuration {
    #[serde(
        rename = "additionalHostIpSubnets",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub additional_host_ip_subnets: Option<Vec<String>>,
    #[serde(
        rename = "autoScaleEnabled",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub auto_scale_enabled: bool,
    #[serde(
        rename = "dhcpConfiguration",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub dhcp_configuration: Option<GatewayManagedIpv4DhcpConfiguration>,
    #[serde(
        rename = "hostIpAddress",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub host_ip_address: String,
    #[serde(
        rename = "natOutboundIpAddressConfiguration",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub nat_outbound_ip_address_configuration: Option<Vec<WanNatOutboundConfiguration>>,
    #[serde(
        rename = "prefixLength",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub prefix_length: i64,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

crate::core::tagged_union! {
    /// One of several types. Newer ones are kept in `Unknown`.
    pub enum GatewayManagedIpv4DhcpConfiguration by "mode" {
        GatewayManagedIpv4DhcpServerConfiguration = "SERVER",
        Ipv4DhcpRelayConfiguration = "RELAY",
    }
}

/// GatewayManagedIpv4DhcpServerConfiguration object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct GatewayManagedIpv4DhcpServerConfiguration {
    #[serde(
        rename = "dnsServerIpAddressesOverride",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub dns_server_ip_addresses_override: Option<Vec<String>>,
    #[serde(
        rename = "domainName",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub domain_name: Option<String>,
    #[serde(
        rename = "gatewayIpAddressOverride",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub gateway_ip_address_override: Option<String>,
    #[serde(
        rename = "ipAddressRange",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub ip_address_range: IpAddressRange,
    #[serde(
        rename = "leaseTimeSeconds",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub lease_time_seconds: i64,
    #[serde(rename = "mode", default, deserialize_with = "crate::core::or_default")]
    pub mode: String,
    #[serde(
        rename = "ntpServerIpAddresses",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub ntp_server_ip_addresses: Option<Vec<String>>,
    #[serde(
        rename = "option43Value",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub option43_value: Option<String>,
    #[serde(
        rename = "pingConflictDetectionEnabled",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub ping_conflict_detection_enabled: bool,
    #[serde(
        rename = "pxeConfiguration",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub pxe_configuration: Option<PxeConfiguration>,
    #[serde(
        rename = "tftpServerAddress",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub tftp_server_address: Option<String>,
    #[serde(
        rename = "timeOffsetSeconds",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub time_offset_seconds: Option<i64>,
    #[serde(
        rename = "winsServerIpAddresses",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub wins_server_ip_addresses: Option<Vec<String>>,
    #[serde(rename = "wpadUrl", default, skip_serializing_if = "Option::is_none")]
    pub wpad_url: Option<String>,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

impl Default for GatewayManagedIpv4DhcpServerConfiguration {
    fn default() -> Self {
        Self {
            dns_server_ip_addresses_override: Default::default(),
            domain_name: Default::default(),
            gateway_ip_address_override: Default::default(),
            ip_address_range: Default::default(),
            lease_time_seconds: Default::default(),
            mode: "SERVER".into(),
            ntp_server_ip_addresses: Default::default(),
            option43_value: Default::default(),
            ping_conflict_detection_enabled: Default::default(),
            pxe_configuration: Default::default(),
            tftp_server_address: Default::default(),
            time_offset_seconds: Default::default(),
            wins_server_ip_addresses: Default::default(),
            wpad_url: Default::default(),
            extra: Map::new(),
        }
    }
}

/// GatewayManagedNetworkCreateUpdate object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct GatewayManagedNetworkCreateUpdate {
    #[serde(
        rename = "cellularBackupEnabled",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub cellular_backup_enabled: bool,
    #[serde(
        rename = "dhcpGuarding",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub dhcp_guarding: Option<NetworkDhcpGuarding>,
    #[serde(
        rename = "enabled",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub enabled: bool,
    #[serde(
        rename = "internetAccessEnabled",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub internet_access_enabled: bool,
    #[serde(
        rename = "ipv4Configuration",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub ipv4_configuration: GatewayManagedIpv4Configuration,
    #[serde(
        rename = "ipv6Configuration",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub ipv6_configuration: Option<NetworkIpv6Configuration>,
    #[serde(
        rename = "isolationEnabled",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub isolation_enabled: bool,
    #[serde(
        rename = "management",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub management: String,
    #[serde(
        rename = "mdnsForwardingEnabled",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub mdns_forwarding_enabled: Option<bool>,
    #[serde(rename = "name", default, deserialize_with = "crate::core::or_default")]
    pub name: String,
    #[serde(
        rename = "vlanId",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub vlan_id: i64,
    #[serde(rename = "zoneId", default, skip_serializing_if = "Option::is_none")]
    pub zone_id: Option<String>,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

impl Default for GatewayManagedNetworkCreateUpdate {
    fn default() -> Self {
        Self {
            cellular_backup_enabled: Default::default(),
            dhcp_guarding: Default::default(),
            enabled: Default::default(),
            internet_access_enabled: Default::default(),
            ipv4_configuration: Default::default(),
            ipv6_configuration: Default::default(),
            isolation_enabled: Default::default(),
            management: "GATEWAY".into(),
            mdns_forwarding_enabled: Default::default(),
            name: Default::default(),
            vlan_id: Default::default(),
            zone_id: Default::default(),
            extra: Map::new(),
        }
    }
}

/// GatewayManagedNetworkDetails object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct GatewayManagedNetworkDetails {
    #[serde(
        rename = "cellularBackupEnabled",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub cellular_backup_enabled: bool,
    #[serde(
        rename = "default",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub default: bool,
    #[serde(
        rename = "dhcpGuarding",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub dhcp_guarding: Option<NetworkDhcpGuarding>,
    #[serde(
        rename = "enabled",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub enabled: bool,
    #[serde(rename = "id", default, deserialize_with = "crate::core::or_default")]
    pub id: String,
    #[serde(
        rename = "internetAccessEnabled",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub internet_access_enabled: bool,
    #[serde(
        rename = "ipv4Configuration",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub ipv4_configuration: GatewayManagedIpv4Configuration,
    #[serde(
        rename = "ipv6Configuration",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub ipv6_configuration: Option<NetworkIpv6Configuration>,
    #[serde(
        rename = "isolationEnabled",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub isolation_enabled: bool,
    #[serde(
        rename = "management",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub management: String,
    #[serde(
        rename = "mdnsForwardingEnabled",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub mdns_forwarding_enabled: bool,
    #[serde(
        rename = "metadata",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub metadata: UserOrSystemDefinedOrOrchestratedEntityMetadata,
    #[serde(rename = "name", default, deserialize_with = "crate::core::or_default")]
    pub name: String,
    #[serde(
        rename = "vlanId",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub vlan_id: i64,
    #[serde(rename = "zoneId", default, skip_serializing_if = "Option::is_none")]
    pub zone_id: Option<String>,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

impl Default for GatewayManagedNetworkDetails {
    fn default() -> Self {
        Self {
            cellular_backup_enabled: Default::default(),
            default: Default::default(),
            dhcp_guarding: Default::default(),
            enabled: Default::default(),
            id: Default::default(),
            internet_access_enabled: Default::default(),
            ipv4_configuration: Default::default(),
            ipv6_configuration: Default::default(),
            isolation_enabled: Default::default(),
            management: "GATEWAY".into(),
            mdns_forwarding_enabled: Default::default(),
            metadata: Default::default(),
            name: Default::default(),
            vlan_id: Default::default(),
            zone_id: Default::default(),
            extra: Map::new(),
        }
    }
}

/// GatewayManagedNetworkOverview object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct GatewayManagedNetworkOverview {
    #[serde(
        rename = "default",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub default: bool,
    #[serde(
        rename = "enabled",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub enabled: bool,
    #[serde(rename = "id", default, deserialize_with = "crate::core::or_default")]
    pub id: String,
    #[serde(
        rename = "management",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub management: String,
    #[serde(
        rename = "metadata",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub metadata: UserOrSystemDefinedOrOrchestratedEntityMetadata,
    #[serde(rename = "name", default, deserialize_with = "crate::core::or_default")]
    pub name: String,
    #[serde(
        rename = "vlanId",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub vlan_id: i64,
    #[serde(rename = "zoneId", default, skip_serializing_if = "Option::is_none")]
    pub zone_id: Option<String>,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

impl Default for GatewayManagedNetworkOverview {
    fn default() -> Self {
        Self {
            default: Default::default(),
            enabled: Default::default(),
            id: Default::default(),
            management: "GATEWAY".into(),
            metadata: Default::default(),
            name: Default::default(),
            vlan_id: Default::default(),
            zone_id: Default::default(),
            extra: Map::new(),
        }
    }
}

/// GuestAccessAuthorizationRequest object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct GuestAccessAuthorizationRequest {
    #[serde(
        rename = "action",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub action: String,
    #[serde(
        rename = "dataUsageLimitMBytes",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub data_usage_limit_m_bytes: Option<i64>,
    #[serde(
        rename = "rxRateLimitKbps",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub rx_rate_limit_kbps: Option<i64>,
    #[serde(
        rename = "timeLimitMinutes",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub time_limit_minutes: Option<i64>,
    #[serde(
        rename = "txRateLimitKbps",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub tx_rate_limit_kbps: Option<i64>,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

impl Default for GuestAccessAuthorizationRequest {
    fn default() -> Self {
        Self {
            action: "AUTHORIZE_GUEST_ACCESS".into(),
            data_usage_limit_m_bytes: Default::default(),
            rx_rate_limit_kbps: Default::default(),
            time_limit_minutes: Default::default(),
            tx_rate_limit_kbps: Default::default(),
            extra: Map::new(),
        }
    }
}

/// GuestAccessAuthorizationResponse object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct GuestAccessAuthorizationResponse {
    #[serde(
        rename = "action",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub action: String,
    #[serde(
        rename = "grantedAuthorization",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub granted_authorization: GuestAuthorizationDetails,
    #[serde(
        rename = "revokedAuthorization",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub revoked_authorization: Option<GuestAuthorizationDetails>,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

impl Default for GuestAccessAuthorizationResponse {
    fn default() -> Self {
        Self {
            action: "AUTHORIZE_GUEST_ACCESS".into(),
            granted_authorization: Default::default(),
            revoked_authorization: Default::default(),
            extra: Map::new(),
        }
    }
}

/// GuestAccessDetails object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct GuestAccessDetails {
    #[serde(
        rename = "authorization",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub authorization: Option<GuestAuthorizationDetails>,
    #[serde(
        rename = "authorized",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub authorized: bool,
    #[serde(rename = "type", default, deserialize_with = "crate::core::or_default")]
    pub r#type: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

impl Default for GuestAccessDetails {
    fn default() -> Self {
        Self {
            authorization: Default::default(),
            authorized: Default::default(),
            r#type: "GUEST".into(),
            extra: Map::new(),
        }
    }
}

/// GuestAccessOverview object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct GuestAccessOverview {
    #[serde(
        rename = "authorized",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub authorized: bool,
    #[serde(rename = "type", default, deserialize_with = "crate::core::or_default")]
    pub r#type: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

impl Default for GuestAccessOverview {
    fn default() -> Self {
        Self {
            authorized: Default::default(),
            r#type: "GUEST".into(),
            extra: Map::new(),
        }
    }
}

/// GuestAccessUnauthorizationRequest object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct GuestAccessUnauthorizationRequest {
    #[serde(
        rename = "action",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub action: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

impl Default for GuestAccessUnauthorizationRequest {
    fn default() -> Self {
        Self {
            action: "UNAUTHORIZE_GUEST_ACCESS".into(),
            extra: Map::new(),
        }
    }
}

/// GuestAccessUnauthorizationResponse object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct GuestAccessUnauthorizationResponse {
    #[serde(
        rename = "action",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub action: String,
    #[serde(
        rename = "revokedAuthorization",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub revoked_authorization: GuestAuthorizationDetails,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

impl Default for GuestAccessUnauthorizationResponse {
    fn default() -> Self {
        Self {
            action: "UNAUTHORIZE_GUEST_ACCESS".into(),
            revoked_authorization: Default::default(),
            extra: Map::new(),
        }
    }
}

/// GuestAuthorizationDetails object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct GuestAuthorizationDetails {
    #[serde(
        rename = "authorizationMethod",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub authorization_method: GuestAuthorizationDetailsAuthorizationMethod,
    #[serde(
        rename = "authorizedAt",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub authorized_at: String,
    #[serde(
        rename = "dataUsageLimitMBytes",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub data_usage_limit_m_bytes: Option<i64>,
    #[serde(
        rename = "expiresAt",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub expires_at: String,
    #[serde(
        rename = "rxRateLimitKbps",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub rx_rate_limit_kbps: Option<i64>,
    #[serde(
        rename = "txRateLimitKbps",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub tx_rate_limit_kbps: Option<i64>,
    #[serde(rename = "usage", default, skip_serializing_if = "Option::is_none")]
    pub usage: Option<GuestAuthorizationUsageDetails>,
    #[serde(rename = "voucherId", default, skip_serializing_if = "Option::is_none")]
    pub voucher_id: Option<String>,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

crate::core::open_enum! {
    /// Known values. Newer ones are kept in `Unknown`.
    pub enum GuestAuthorizationDetailsAuthorizationMethod {
        Voucher = "VOUCHER",
        Api = "API",
        Other = "OTHER",
    }
}

/// GuestAuthorizationUsageDetails object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct GuestAuthorizationUsageDetails {
    #[serde(
        rename = "bytes",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub bytes: i64,
    #[serde(
        rename = "durationSec",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub duration_sec: i64,
    #[serde(
        rename = "rxBytes",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub rx_bytes: i64,
    #[serde(
        rename = "txBytes",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub tx_bytes: i64,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// HotspotGuest object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct HotspotGuest {
    #[serde(
        rename = "authorization",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub authorization: GuestAuthorizationDetails,
    #[serde(
        rename = "guestDetails",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub guest_details: Option<HotspotGuestDetails>,
    #[serde(rename = "id", default, deserialize_with = "crate::core::or_default")]
    pub id: String,
    #[serde(
        rename = "macAddress",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub mac_address: String,
    #[serde(
        rename = "personalWifiPassword",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub personal_wifi_password: Option<HotspotGuestPersonalWifiPassword>,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// HotspotGuestDetails object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct HotspotGuestDetails {
    #[serde(rename = "email", default, skip_serializing_if = "Option::is_none")]
    pub email: Option<String>,
    #[serde(rename = "firstName", default, skip_serializing_if = "Option::is_none")]
    pub first_name: Option<String>,
    #[serde(rename = "lastName", default, skip_serializing_if = "Option::is_none")]
    pub last_name: Option<String>,
    #[serde(
        rename = "roomNumber",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub room_number: Option<String>,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// HotspotGuestPage object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct HotspotGuestPage {
    #[serde(
        rename = "count",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub count: i64,
    #[serde(rename = "data", default, deserialize_with = "crate::core::or_default")]
    pub data: Vec<HotspotGuest>,
    #[serde(
        rename = "limit",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub limit: i64,
    #[serde(
        rename = "offset",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub offset: i64,
    #[serde(
        rename = "totalCount",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub total_count: i64,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// HotspotGuestPersonalWifiPassword object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct HotspotGuestPersonalWifiPassword {
    #[serde(
        rename = "chosenByGuest",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub chosen_by_guest: bool,
    #[serde(rename = "password", default, skip_serializing_if = "Option::is_none")]
    pub password: Option<String>,
    #[serde(rename = "ssid", default, deserialize_with = "crate::core::or_default")]
    pub ssid: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// HotspotGuestUnauthorizationResult object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct HotspotGuestUnauthorizationResult {
    #[serde(
        rename = "unauthorizedGuestDeviceCount",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub unauthorized_guest_device_count: i64,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// HotspotVoucherCreationRequest object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct HotspotVoucherCreationRequest {
    #[serde(
        rename = "authorizedGuestLimit",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub authorized_guest_limit: Option<i64>,
    #[serde(rename = "count", default, skip_serializing_if = "Option::is_none")]
    pub count: Option<i64>,
    #[serde(
        rename = "dataUsageLimitMBytes",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub data_usage_limit_m_bytes: Option<i64>,
    #[serde(rename = "name", default, deserialize_with = "crate::core::or_default")]
    pub name: String,
    #[serde(
        rename = "rxRateLimitKbps",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub rx_rate_limit_kbps: Option<i64>,
    #[serde(
        rename = "timeLimitMinutes",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub time_limit_minutes: i64,
    #[serde(
        rename = "txRateLimitKbps",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub tx_rate_limit_kbps: Option<i64>,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// HotspotVoucherDetailPage object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct HotspotVoucherDetailPage {
    #[serde(
        rename = "count",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub count: i64,
    #[serde(rename = "data", default, deserialize_with = "crate::core::or_default")]
    pub data: Vec<HotspotVoucherDetails>,
    #[serde(
        rename = "limit",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub limit: i64,
    #[serde(
        rename = "offset",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub offset: i64,
    #[serde(
        rename = "totalCount",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub total_count: i64,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// HotspotVoucherDetails object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct HotspotVoucherDetails {
    #[serde(
        rename = "activatedAt",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub activated_at: Option<String>,
    #[serde(
        rename = "authorizedGuestCount",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub authorized_guest_count: i64,
    #[serde(
        rename = "authorizedGuestLimit",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub authorized_guest_limit: Option<i64>,
    #[serde(rename = "code", default, deserialize_with = "crate::core::or_default")]
    pub code: String,
    #[serde(
        rename = "createdAt",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub created_at: String,
    #[serde(
        rename = "dataUsageLimitMBytes",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub data_usage_limit_m_bytes: Option<i64>,
    #[serde(
        rename = "expired",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub expired: bool,
    #[serde(rename = "expiresAt", default, skip_serializing_if = "Option::is_none")]
    pub expires_at: Option<String>,
    #[serde(rename = "id", default, deserialize_with = "crate::core::or_default")]
    pub id: String,
    #[serde(rename = "name", default, deserialize_with = "crate::core::or_default")]
    pub name: String,
    #[serde(
        rename = "rxRateLimitKbps",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub rx_rate_limit_kbps: Option<i64>,
    #[serde(
        rename = "timeLimitMinutes",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub time_limit_minutes: i64,
    #[serde(
        rename = "txRateLimitKbps",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub tx_rate_limit_kbps: Option<i64>,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// IntegrationBlackoutScheduleConfiguration object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct IntegrationBlackoutScheduleConfiguration {
    #[serde(rename = "days", default, deserialize_with = "crate::core::or_default")]
    pub days: Vec<BlackoutScheduleConfigurationPerDay>,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// IntegrationDerivedSiteToSiteTunnelMetadata object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct IntegrationDerivedSiteToSiteTunnelMetadata {
    #[serde(
        rename = "origin",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub origin: String,
    #[serde(
        rename = "source",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub source: IntegrationDerivedSiteToSiteTunnelMetadataSource,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

impl Default for IntegrationDerivedSiteToSiteTunnelMetadata {
    fn default() -> Self {
        Self {
            origin: "DERIVED".into(),
            source: Default::default(),
            extra: Map::new(),
        }
    }
}

crate::core::open_enum! {
    /// Known values. Newer ones are kept in `Unknown`.
    pub enum IntegrationDerivedSiteToSiteTunnelMetadataSource {
        Sdwan = "SDWAN",
    }
}

/// IotOptimizedWifiBroadcastCreateUpdate object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct IotOptimizedWifiBroadcastCreateUpdate {
    #[serde(
        rename = "basicDataRateKbpsByFrequencyGHz",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub basic_data_rate_kbps_by_frequency_g_hz: Option<WifiBasicDataRateConfiguration>,
    #[serde(
        rename = "blackoutScheduleConfiguration",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub blackout_schedule_configuration: Option<IntegrationBlackoutScheduleConfiguration>,
    #[serde(
        rename = "broadcastingDeviceFilter",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub broadcasting_device_filter: Option<BroadcastingDeviceFilter>,
    #[serde(
        rename = "channel2gLockedTo6",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub channel2_g_locked_to6: bool,
    #[serde(
        rename = "clientFilteringPolicy",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub client_filtering_policy: Option<WifiClientFilteringPolicy>,
    #[serde(
        rename = "clientIsolationEnabled",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub client_isolation_enabled: bool,
    #[serde(
        rename = "dtimPeriod2gLockedTo3",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub dtim_period2_g_locked_to3: bool,
    #[serde(
        rename = "enabled",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub enabled: bool,
    #[serde(
        rename = "hideName",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub hide_name: bool,
    #[serde(
        rename = "mdnsProxyConfiguration",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub mdns_proxy_configuration: Option<MDnsFilteringConfiguration>,
    #[serde(
        rename = "multicastFilteringPolicy",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub multicast_filtering_policy: Option<MulticastFilteringPolicy>,
    #[serde(
        rename = "multicastToUnicastConversionEnabled",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub multicast_to_unicast_conversion_enabled: bool,
    #[serde(rename = "name", default, deserialize_with = "crate::core::or_default")]
    pub name: String,
    #[serde(rename = "network", default, skip_serializing_if = "Option::is_none")]
    pub network: Option<WifiNetworkReference>,
    #[serde(
        rename = "securityConfiguration",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub security_configuration: WifiSecurityConfigurationDetailObject,
    #[serde(rename = "type", default, deserialize_with = "crate::core::or_default")]
    pub r#type: String,
    #[serde(
        rename = "uapsdEnabled",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub uapsd_enabled: bool,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

impl Default for IotOptimizedWifiBroadcastCreateUpdate {
    fn default() -> Self {
        Self {
            basic_data_rate_kbps_by_frequency_g_hz: Default::default(),
            blackout_schedule_configuration: Default::default(),
            broadcasting_device_filter: Default::default(),
            channel2_g_locked_to6: Default::default(),
            client_filtering_policy: Default::default(),
            client_isolation_enabled: Default::default(),
            dtim_period2_g_locked_to3: Default::default(),
            enabled: Default::default(),
            hide_name: Default::default(),
            mdns_proxy_configuration: Default::default(),
            multicast_filtering_policy: Default::default(),
            multicast_to_unicast_conversion_enabled: Default::default(),
            name: Default::default(),
            network: Default::default(),
            security_configuration: Default::default(),
            r#type: "IOT_OPTIMIZED".into(),
            uapsd_enabled: Default::default(),
            extra: Map::new(),
        }
    }
}

/// IotOptimizedWifiBroadcastDetail object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct IotOptimizedWifiBroadcastDetail {
    #[serde(
        rename = "basicDataRateKbpsByFrequencyGHz",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub basic_data_rate_kbps_by_frequency_g_hz: Option<WifiBasicDataRateConfiguration>,
    #[serde(
        rename = "blackoutScheduleConfiguration",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub blackout_schedule_configuration: Option<IntegrationBlackoutScheduleConfiguration>,
    #[serde(
        rename = "broadcastingDeviceFilter",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub broadcasting_device_filter: Option<BroadcastingDeviceFilter>,
    #[serde(
        rename = "channel2gLockedTo6",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub channel2_g_locked_to6: bool,
    #[serde(
        rename = "clientFilteringPolicy",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub client_filtering_policy: Option<WifiClientFilteringPolicy>,
    #[serde(
        rename = "clientIsolationEnabled",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub client_isolation_enabled: bool,
    #[serde(
        rename = "dtimPeriod2gLockedTo3",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub dtim_period2_g_locked_to3: bool,
    #[serde(
        rename = "enabled",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub enabled: bool,
    #[serde(
        rename = "hideName",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub hide_name: bool,
    #[serde(rename = "id", default, deserialize_with = "crate::core::or_default")]
    pub id: String,
    #[serde(
        rename = "mdnsProxyConfiguration",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub mdns_proxy_configuration: Option<MDnsFilteringConfiguration>,
    #[serde(
        rename = "metadata",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub metadata: UserOrDerivedOrOrchestratedEntityMetadata,
    #[serde(
        rename = "multicastFilteringPolicy",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub multicast_filtering_policy: Option<MulticastFilteringPolicy>,
    #[serde(
        rename = "multicastToUnicastConversionEnabled",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub multicast_to_unicast_conversion_enabled: bool,
    #[serde(rename = "name", default, deserialize_with = "crate::core::or_default")]
    pub name: String,
    #[serde(rename = "network", default, skip_serializing_if = "Option::is_none")]
    pub network: Option<WifiNetworkReference>,
    #[serde(
        rename = "securityConfiguration",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub security_configuration: WifiSecurityConfigurationDetailObject,
    #[serde(rename = "type", default, deserialize_with = "crate::core::or_default")]
    pub r#type: String,
    #[serde(
        rename = "uapsdEnabled",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub uapsd_enabled: bool,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

impl Default for IotOptimizedWifiBroadcastDetail {
    fn default() -> Self {
        Self {
            basic_data_rate_kbps_by_frequency_g_hz: Default::default(),
            blackout_schedule_configuration: Default::default(),
            broadcasting_device_filter: Default::default(),
            channel2_g_locked_to6: Default::default(),
            client_filtering_policy: Default::default(),
            client_isolation_enabled: Default::default(),
            dtim_period2_g_locked_to3: Default::default(),
            enabled: Default::default(),
            hide_name: Default::default(),
            id: Default::default(),
            mdns_proxy_configuration: Default::default(),
            metadata: Default::default(),
            multicast_filtering_policy: Default::default(),
            multicast_to_unicast_conversion_enabled: Default::default(),
            name: Default::default(),
            network: Default::default(),
            security_configuration: Default::default(),
            r#type: "IOT_OPTIMIZED".into(),
            uapsd_enabled: Default::default(),
            extra: Map::new(),
        }
    }
}

/// IotOptimizedWifiBroadcastOverview object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct IotOptimizedWifiBroadcastOverview {
    #[serde(
        rename = "broadcastingDeviceFilter",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub broadcasting_device_filter: Option<BroadcastingDeviceFilter>,
    #[serde(
        rename = "enabled",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub enabled: bool,
    #[serde(rename = "id", default, deserialize_with = "crate::core::or_default")]
    pub id: String,
    #[serde(
        rename = "metadata",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub metadata: UserOrDerivedOrOrchestratedEntityMetadata,
    #[serde(rename = "name", default, deserialize_with = "crate::core::or_default")]
    pub name: String,
    #[serde(rename = "network", default, skip_serializing_if = "Option::is_none")]
    pub network: Option<WifiNetworkReference>,
    #[serde(
        rename = "securityConfiguration",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub security_configuration: WifiSecurityConfigurationOverview,
    #[serde(rename = "type", default, deserialize_with = "crate::core::or_default")]
    pub r#type: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

impl Default for IotOptimizedWifiBroadcastOverview {
    fn default() -> Self {
        Self {
            broadcasting_device_filter: Default::default(),
            enabled: Default::default(),
            id: Default::default(),
            metadata: Default::default(),
            name: Default::default(),
            network: Default::default(),
            security_configuration: Default::default(),
            r#type: "IOT_OPTIMIZED".into(),
            extra: Map::new(),
        }
    }
}

/// IpAclRule object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct IpAclRule {
    #[serde(
        rename = "action",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub action: AclRuleObjectAction,
    #[serde(
        rename = "description",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub description: Option<String>,
    #[serde(
        rename = "destinationFilter",
        default,
        skip_serializing_if = "Option::is_none",
        deserialize_with = "crate::core::present"
    )]
    pub destination_filter: Option<Value>,
    #[serde(
        rename = "enabled",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub enabled: bool,
    #[serde(
        rename = "enforcingDeviceFilter",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub enforcing_device_filter: Option<AclRuleDeviceFilter>,
    #[serde(rename = "id", default, deserialize_with = "crate::core::or_default")]
    pub id: String,
    #[serde(
        rename = "index",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub index: i64,
    #[serde(
        rename = "metadata",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub metadata: UserDefinedOrDerivedEntityMetadata,
    #[serde(rename = "name", default, deserialize_with = "crate::core::or_default")]
    pub name: String,
    #[serde(
        rename = "protocolFilter",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub protocol_filter: Option<Vec<IpAclRuleProtocolFilter>>,
    #[serde(
        rename = "sourceFilter",
        default,
        skip_serializing_if = "Option::is_none",
        deserialize_with = "crate::core::present"
    )]
    pub source_filter: Option<Value>,
    #[serde(rename = "type", default, deserialize_with = "crate::core::or_default")]
    pub r#type: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

impl Default for IpAclRule {
    fn default() -> Self {
        Self {
            action: Default::default(),
            description: Default::default(),
            destination_filter: Default::default(),
            enabled: Default::default(),
            enforcing_device_filter: Default::default(),
            id: Default::default(),
            index: Default::default(),
            metadata: Default::default(),
            name: Default::default(),
            protocol_filter: Default::default(),
            source_filter: Default::default(),
            r#type: "IPV4".into(),
            extra: Map::new(),
        }
    }
}

/// IpAclRuleCreateUpdate object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct IpAclRuleCreateUpdate {
    #[serde(
        rename = "action",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub action: AclRuleUpdateAction,
    #[serde(
        rename = "description",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub description: Option<String>,
    #[serde(
        rename = "destinationFilter",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub destination_filter: Option<IpAclRuleEndpoint>,
    #[serde(
        rename = "enabled",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub enabled: bool,
    #[serde(
        rename = "enforcingDeviceFilter",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub enforcing_device_filter: Option<AclRuleDeviceFilter>,
    #[serde(rename = "index", default, skip_serializing_if = "Option::is_none")]
    pub index: Option<i64>,
    #[serde(rename = "name", default, deserialize_with = "crate::core::or_default")]
    pub name: String,
    #[serde(
        rename = "protocolFilter",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub protocol_filter: Option<Vec<IpAclRuleCreateUpdateProtocolFilter>>,
    #[serde(
        rename = "sourceFilter",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub source_filter: Option<IpAclRuleEndpoint>,
    #[serde(rename = "type", default, deserialize_with = "crate::core::or_default")]
    pub r#type: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

impl Default for IpAclRuleCreateUpdate {
    fn default() -> Self {
        Self {
            action: Default::default(),
            description: Default::default(),
            destination_filter: Default::default(),
            enabled: Default::default(),
            enforcing_device_filter: Default::default(),
            index: Default::default(),
            name: Default::default(),
            protocol_filter: Default::default(),
            source_filter: Default::default(),
            r#type: "IPV4".into(),
            extra: Map::new(),
        }
    }
}

crate::core::open_enum! {
    /// Known values. Newer ones are kept in `Unknown`.
    pub enum IpAclRuleCreateUpdateProtocolFilter {
        Tcp = "TCP",
        Udp = "UDP",
    }
}

crate::core::tagged_union! {
    /// One of several types. Newer ones are kept in `Unknown`.
    pub enum IpAclRuleEndpoint by "type" {
        IpAclRuleNetworkEndpointFilter = "NETWORKS",
        IpAclRulePortEndpointFilter = "PORTS",
        IpAclRuleSubnetEndpointFilter = "IP_ADDRESSES_OR_SUBNETS",
    }
}

/// IpAclRuleNetworkEndpointFilter object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct IpAclRuleNetworkEndpointFilter {
    #[serde(
        rename = "networkIds",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub network_ids: Vec<String>,
    #[serde(
        rename = "portFilter",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub port_filter: Option<Vec<i64>>,
    #[serde(rename = "type", default, deserialize_with = "crate::core::or_default")]
    pub r#type: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

impl Default for IpAclRuleNetworkEndpointFilter {
    fn default() -> Self {
        Self {
            network_ids: Default::default(),
            port_filter: Default::default(),
            r#type: "NETWORKS".into(),
            extra: Map::new(),
        }
    }
}

/// IpAclRulePortEndpointFilter object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct IpAclRulePortEndpointFilter {
    #[serde(
        rename = "portFilter",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub port_filter: Vec<i64>,
    #[serde(rename = "type", default, deserialize_with = "crate::core::or_default")]
    pub r#type: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

impl Default for IpAclRulePortEndpointFilter {
    fn default() -> Self {
        Self {
            port_filter: Default::default(),
            r#type: "PORTS".into(),
            extra: Map::new(),
        }
    }
}

crate::core::open_enum! {
    /// Known values. Newer ones are kept in `Unknown`.
    pub enum IpAclRuleProtocolFilter {
        Tcp = "TCP",
        Udp = "UDP",
    }
}

/// IpAclRuleSubnetEndpointFilter object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct IpAclRuleSubnetEndpointFilter {
    #[serde(
        rename = "ipAddressesOrSubnets",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub ip_addresses_or_subnets: Vec<String>,
    #[serde(
        rename = "portFilter",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub port_filter: Option<Vec<i64>>,
    #[serde(rename = "type", default, deserialize_with = "crate::core::or_default")]
    pub r#type: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

impl Default for IpAclRuleSubnetEndpointFilter {
    fn default() -> Self {
        Self {
            ip_addresses_or_subnets: Default::default(),
            port_filter: Default::default(),
            r#type: "IP_ADDRESSES_OR_SUBNETS".into(),
            extra: Map::new(),
        }
    }
}

/// IpAddressRange object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct IpAddressRange {
    #[serde(
        rename = "start",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub start: String,
    #[serde(rename = "stop", default, deserialize_with = "crate::core::or_default")]
    pub stop: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// IpAddressRangeSelector object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct IpAddressRangeSelector {
    #[serde(
        rename = "start",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub start: String,
    #[serde(rename = "stop", default, deserialize_with = "crate::core::or_default")]
    pub stop: String,
    #[serde(rename = "type", default, deserialize_with = "crate::core::or_default")]
    pub r#type: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

impl Default for IpAddressRangeSelector {
    fn default() -> Self {
        Self {
            start: Default::default(),
            stop: Default::default(),
            r#type: "IP_ADDRESS_RANGE".into(),
            extra: Map::new(),
        }
    }
}

crate::core::tagged_union! {
    /// One of several types. Newer ones are kept in `Unknown`.
    pub enum IpAddressSelector by "type" {
        IpAddressRangeSelector = "IP_ADDRESS_RANGE",
        SingleIpAddressSelector = "IP_ADDRESS",
    }
}

crate::core::tagged_union! {
    /// One of several types. Newer ones are kept in `Unknown`.
    pub enum IpMatching by "type" {
        FirewallPolicyIpMatchingIpAddress = "IP_ADDRESS",
        FirewallPolicyIpMatchingRange = "IP_ADDRESS_RANGE",
        FirewallPolicyIpMatchingSubnet = "SUBNET",
    }
}

/// IpV4TrafficMatchingList object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct IpV4TrafficMatchingList {
    #[serde(rename = "id", default, deserialize_with = "crate::core::or_default")]
    pub id: String,
    #[serde(
        rename = "items",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub items: Vec<Ipv4Matching>,
    #[serde(rename = "name", default, deserialize_with = "crate::core::or_default")]
    pub name: String,
    #[serde(rename = "type", default, deserialize_with = "crate::core::or_default")]
    pub r#type: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

impl Default for IpV4TrafficMatchingList {
    fn default() -> Self {
        Self {
            id: Default::default(),
            items: Default::default(),
            name: Default::default(),
            r#type: "IPV4_ADDRESSES".into(),
            extra: Map::new(),
        }
    }
}

/// IpV4TrafficMatchingListCreateUpdate object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct IpV4TrafficMatchingListCreateUpdate {
    #[serde(
        rename = "items",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub items: Vec<Ipv4Matching>,
    #[serde(rename = "name", default, deserialize_with = "crate::core::or_default")]
    pub name: String,
    #[serde(rename = "type", default, deserialize_with = "crate::core::or_default")]
    pub r#type: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

impl Default for IpV4TrafficMatchingListCreateUpdate {
    fn default() -> Self {
        Self {
            items: Default::default(),
            name: Default::default(),
            r#type: "IPV4_ADDRESSES".into(),
            extra: Map::new(),
        }
    }
}

/// IpV6TrafficMatchingList object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct IpV6TrafficMatchingList {
    #[serde(rename = "id", default, deserialize_with = "crate::core::or_default")]
    pub id: String,
    #[serde(
        rename = "items",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub items: Vec<Ipv6Matching>,
    #[serde(rename = "name", default, deserialize_with = "crate::core::or_default")]
    pub name: String,
    #[serde(rename = "type", default, deserialize_with = "crate::core::or_default")]
    pub r#type: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

impl Default for IpV6TrafficMatchingList {
    fn default() -> Self {
        Self {
            id: Default::default(),
            items: Default::default(),
            name: Default::default(),
            r#type: "IPV6_ADDRESSES".into(),
            extra: Map::new(),
        }
    }
}

/// IpV6TrafficMatchingListCreateUpdate object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct IpV6TrafficMatchingListCreateUpdate {
    #[serde(
        rename = "items",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub items: Vec<Ipv6Matching>,
    #[serde(rename = "name", default, deserialize_with = "crate::core::or_default")]
    pub name: String,
    #[serde(rename = "type", default, deserialize_with = "crate::core::or_default")]
    pub r#type: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

impl Default for IpV6TrafficMatchingListCreateUpdate {
    fn default() -> Self {
        Self {
            items: Default::default(),
            name: Default::default(),
            r#type: "IPV6_ADDRESSES".into(),
            extra: Map::new(),
        }
    }
}

/// Ipv4DhcpRelayConfiguration object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct Ipv4DhcpRelayConfiguration {
    #[serde(
        rename = "dhcpServerIpAddresses",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub dhcp_server_ip_addresses: Vec<String>,
    #[serde(rename = "mode", default, deserialize_with = "crate::core::or_default")]
    pub mode: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

impl Default for Ipv4DhcpRelayConfiguration {
    fn default() -> Self {
        Self {
            dhcp_server_ip_addresses: Default::default(),
            mode: "RELAY".into(),
            extra: Map::new(),
        }
    }
}

/// Ipv4DhcpServerConfiguration object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct Ipv4DhcpServerConfiguration {
    #[serde(
        rename = "dnsServerIpAddressesOverride",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub dns_server_ip_addresses_override: Option<Vec<String>>,
    #[serde(
        rename = "domainName",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub domain_name: Option<String>,
    #[serde(
        rename = "gatewayIpAddressOverride",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub gateway_ip_address_override: Option<String>,
    #[serde(
        rename = "ipAddressRange",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub ip_address_range: IpAddressRange,
    #[serde(
        rename = "leaseTimeSeconds",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub lease_time_seconds: i64,
    #[serde(rename = "mode", default, deserialize_with = "crate::core::or_default")]
    pub mode: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

impl Default for Ipv4DhcpServerConfiguration {
    fn default() -> Self {
        Self {
            dns_server_ip_addresses_override: Default::default(),
            domain_name: Default::default(),
            gateway_ip_address_override: Default::default(),
            ip_address_range: Default::default(),
            lease_time_seconds: Default::default(),
            mode: "SERVER".into(),
            extra: Map::new(),
        }
    }
}

crate::core::tagged_union! {
    /// One of several types. Newer ones are kept in `Unknown`.
    pub enum Ipv4Matching by "type" {
        AddressIpv4Matching = "IP_ADDRESS",
        AddressRangeIpv4Matching = "IP_ADDRESS_RANGE",
        SubnetIpv4Matching = "SUBNET",
    }
}

/// Ipv6AddressSuffixRangeSelector object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct Ipv6AddressSuffixRangeSelector {
    #[serde(
        rename = "start",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub start: String,
    #[serde(rename = "stop", default, deserialize_with = "crate::core::or_default")]
    pub stop: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// Ipv6ClientAddressAssignment object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct Ipv6ClientAddressAssignment {
    #[serde(
        rename = "dhcpConfiguration",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub dhcp_configuration: Option<DhcpConfigurationForIpv6Network>,
    #[serde(
        rename = "slaacEnabled",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub slaac_enabled: bool,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

crate::core::tagged_union! {
    /// One of several types. Newer ones are kept in `Unknown`.
    pub enum Ipv6Matching by "type" {
        AddressIpv6Matching = "IP_ADDRESS",
        SubnetIpv6Matching = "SUBNET",
    }
}

/// Ipv6StaticConfiguration object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct Ipv6StaticConfiguration {
    #[serde(
        rename = "additionalHostIpSubnets",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub additional_host_ip_subnets: Option<Vec<String>>,
    #[serde(
        rename = "clientAddressAssignment",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub client_address_assignment: Ipv6ClientAddressAssignment,
    #[serde(
        rename = "dnsServerIpAddressesOverride",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub dns_server_ip_addresses_override: Option<Vec<String>>,
    #[serde(
        rename = "hostIpAddress",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub host_ip_address: String,
    #[serde(
        rename = "interfaceType",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub interface_type: String,
    #[serde(
        rename = "prefixLength",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub prefix_length: i64,
    #[serde(
        rename = "routerAdvertisement",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub router_advertisement: Option<RouterAdvertisementConfiguration>,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

impl Default for Ipv6StaticConfiguration {
    fn default() -> Self {
        Self {
            additional_host_ip_subnets: Default::default(),
            client_address_assignment: Default::default(),
            dns_server_ip_addresses_override: Default::default(),
            host_ip_address: Default::default(),
            interface_type: "STATIC".into(),
            prefix_length: Default::default(),
            router_advertisement: Default::default(),
            extra: Map::new(),
        }
    }
}

/// L2TpServerOverview object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct L2TpServerOverview {
    #[serde(
        rename = "enabled",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub enabled: bool,
    #[serde(rename = "id", default, deserialize_with = "crate::core::or_default")]
    pub id: String,
    #[serde(
        rename = "metadata",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub metadata: UserDefinedOrDerivedEntityMetadata,
    #[serde(rename = "name", default, deserialize_with = "crate::core::or_default")]
    pub name: String,
    #[serde(rename = "type", default, deserialize_with = "crate::core::or_default")]
    pub r#type: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

impl Default for L2TpServerOverview {
    fn default() -> Self {
        Self {
            enabled: Default::default(),
            id: Default::default(),
            metadata: Default::default(),
            name: Default::default(),
            r#type: "L2TP".into(),
            extra: Map::new(),
        }
    }
}

crate::core::tagged_union! {
    /// One of several types. Newer ones are kept in `Unknown`.
    pub enum LagDetails by "type" {
        LocalLagGlobal = "LOCAL",
        McLagGlobal = "MULTI_CHASSIS",
        SwitchStackLagGlobal = "SWITCH_STACK",
    }
}

/// LagMember object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct LagMember {
    #[serde(
        rename = "deviceId",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub device_id: String,
    #[serde(
        rename = "portIdxs",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub port_idxs: Vec<i64>,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// LagPage object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct LagPage {
    #[serde(
        rename = "count",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub count: i64,
    #[serde(rename = "data", default, deserialize_with = "crate::core::or_default")]
    pub data: Vec<LagDetails>,
    #[serde(
        rename = "limit",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub limit: i64,
    #[serde(
        rename = "offset",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub offset: i64,
    #[serde(
        rename = "totalCount",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub total_count: i64,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// LatestStatisticsForADevice object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct LatestStatisticsForADevice {
    #[serde(
        rename = "cpuUtilizationPct",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub cpu_utilization_pct: Option<f64>,
    #[serde(
        rename = "interfaces",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub interfaces: LatestStatisticsForDeviceInterfaces,
    #[serde(
        rename = "lastHeartbeatAt",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub last_heartbeat_at: Option<String>,
    #[serde(
        rename = "loadAverage15Min",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub load_average15_min: Option<f64>,
    #[serde(
        rename = "loadAverage1Min",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub load_average1_min: Option<f64>,
    #[serde(
        rename = "loadAverage5Min",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub load_average5_min: Option<f64>,
    #[serde(
        rename = "memoryUtilizationPct",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub memory_utilization_pct: Option<f64>,
    #[serde(
        rename = "nextHeartbeatAt",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub next_heartbeat_at: Option<String>,
    #[serde(rename = "uplink", default, skip_serializing_if = "Option::is_none")]
    pub uplink: Option<LatestStatisticsForADeviceUplinkInterface>,
    #[serde(rename = "uptimeSec", default, skip_serializing_if = "Option::is_none")]
    pub uptime_sec: Option<i64>,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// LatestStatisticsForADeviceUplinkInterface object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct LatestStatisticsForADeviceUplinkInterface {
    #[serde(rename = "rxRateBps", default, skip_serializing_if = "Option::is_none")]
    pub rx_rate_bps: Option<i64>,
    #[serde(rename = "txRateBps", default, skip_serializing_if = "Option::is_none")]
    pub tx_rate_bps: Option<i64>,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// LatestStatisticsForDeviceInterfaces object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct LatestStatisticsForDeviceInterfaces {
    #[serde(rename = "radios", default, skip_serializing_if = "Option::is_none")]
    pub radios: Option<Vec<LatestStatisticsForWirelessRadio>>,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// LatestStatisticsForWirelessRadio object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct LatestStatisticsForWirelessRadio {
    #[serde(
        rename = "frequencyGHz",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub frequency_g_hz: f64,
    #[serde(
        rename = "txRetriesPct",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub tx_retries_pct: Option<f64>,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

crate::core::tagged_union! {
    /// One of several types. Newer ones are kept in `Unknown`.
    pub enum LocalClientAccessDetails by "type" {
        DefaultClientAccessDetails = "DEFAULT",
        GuestAccessDetails = "GUEST",
    }
}

crate::core::tagged_union! {
    /// One of several types. Newer ones are kept in `Unknown`.
    pub enum LocalClientAccessOverview by "type" {
        DefaultClientAccessOverview = "DEFAULT",
        GuestAccessOverview = "GUEST",
    }
}

/// LocalLagGlobal object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct LocalLagGlobal {
    #[serde(rename = "id", default, deserialize_with = "crate::core::or_default")]
    pub id: String,
    #[serde(
        rename = "members",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub members: Vec<LagMember>,
    #[serde(
        rename = "metadata",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub metadata: UserDefinedEntityMetadata,
    #[serde(rename = "type", default, deserialize_with = "crate::core::or_default")]
    pub r#type: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

impl Default for LocalLagGlobal {
    fn default() -> Self {
        Self {
            id: Default::default(),
            members: Default::default(),
            metadata: Default::default(),
            r#type: "LOCAL".into(),
            extra: Map::new(),
        }
    }
}

/// LocalLagLocal object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct LocalLagLocal {
    #[serde(rename = "id", default, deserialize_with = "crate::core::or_default")]
    pub id: String,
    #[serde(
        rename = "metadata",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub metadata: UserDefinedEntityMetadata,
    #[serde(
        rename = "portIdxs",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub port_idxs: Vec<i64>,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

crate::core::tagged_union! {
    /// One of several types. Newer ones are kept in `Unknown`.
    pub enum MDnsFilteringConfiguration by "mode" {
        WifiMdnsProxyAutoConfiguration = "AUTO",
        WifiMdnsProxyCustomConfiguration = "CUSTOM",
    }
}

crate::core::tagged_union! {
    /// One of several types. Newer ones are kept in `Unknown`.
    pub enum MDnsProxyPolicy by "action" {
        WifiMdnsProxyAllowPolicy = "ALLOW",
        WifiMdnsProxyBlockPolicy = "BLOCK",
    }
}

crate::core::tagged_union! {
    /// One of several types. Newer ones are kept in `Unknown`.
    pub enum MDnsService by "type" {
        WifiMdnsProxyCustomService = "CUSTOM",
        WifiMdnsProxyPredefinedService = "PREDEFINED",
    }
}

/// MacAclRule object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct MacAclRule {
    #[serde(
        rename = "action",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub action: AclRuleObjectAction,
    #[serde(
        rename = "description",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub description: Option<String>,
    #[serde(
        rename = "destinationFilter",
        default,
        skip_serializing_if = "Option::is_none",
        deserialize_with = "crate::core::present"
    )]
    pub destination_filter: Option<Value>,
    #[serde(
        rename = "enabled",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub enabled: bool,
    #[serde(
        rename = "enforcingDeviceFilter",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub enforcing_device_filter: Option<AclRuleDeviceFilter>,
    #[serde(rename = "id", default, deserialize_with = "crate::core::or_default")]
    pub id: String,
    #[serde(
        rename = "index",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub index: i64,
    #[serde(
        rename = "metadata",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub metadata: UserDefinedOrDerivedEntityMetadata,
    #[serde(rename = "name", default, deserialize_with = "crate::core::or_default")]
    pub name: String,
    #[serde(
        rename = "networkIdFilter",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub network_id_filter: String,
    #[serde(
        rename = "sourceFilter",
        default,
        skip_serializing_if = "Option::is_none",
        deserialize_with = "crate::core::present"
    )]
    pub source_filter: Option<Value>,
    #[serde(rename = "type", default, deserialize_with = "crate::core::or_default")]
    pub r#type: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

impl Default for MacAclRule {
    fn default() -> Self {
        Self {
            action: Default::default(),
            description: Default::default(),
            destination_filter: Default::default(),
            enabled: Default::default(),
            enforcing_device_filter: Default::default(),
            id: Default::default(),
            index: Default::default(),
            metadata: Default::default(),
            name: Default::default(),
            network_id_filter: Default::default(),
            source_filter: Default::default(),
            r#type: "MAC".into(),
            extra: Map::new(),
        }
    }
}

/// MacAclRuleCreateUpdate object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct MacAclRuleCreateUpdate {
    #[serde(
        rename = "action",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub action: AclRuleUpdateAction,
    #[serde(
        rename = "description",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub description: Option<String>,
    #[serde(
        rename = "destinationFilter",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub destination_filter: Option<MacAclRuleEndpoint>,
    #[serde(
        rename = "enabled",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub enabled: bool,
    #[serde(
        rename = "enforcingDeviceFilter",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub enforcing_device_filter: Option<AclRuleDeviceFilter>,
    #[serde(rename = "index", default, skip_serializing_if = "Option::is_none")]
    pub index: Option<i64>,
    #[serde(rename = "name", default, deserialize_with = "crate::core::or_default")]
    pub name: String,
    #[serde(
        rename = "networkIdFilter",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub network_id_filter: String,
    #[serde(
        rename = "sourceFilter",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub source_filter: Option<MacAclRuleEndpoint>,
    #[serde(rename = "type", default, deserialize_with = "crate::core::or_default")]
    pub r#type: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

impl Default for MacAclRuleCreateUpdate {
    fn default() -> Self {
        Self {
            action: Default::default(),
            description: Default::default(),
            destination_filter: Default::default(),
            enabled: Default::default(),
            enforcing_device_filter: Default::default(),
            index: Default::default(),
            name: Default::default(),
            network_id_filter: Default::default(),
            source_filter: Default::default(),
            r#type: "MAC".into(),
            extra: Map::new(),
        }
    }
}

crate::core::tagged_union! {
    /// One of several types. Newer ones are kept in `Unknown`.
    pub enum MacAclRuleEndpoint by "type" {
        MacAclRuleMacAddressEndpointFilter = "MAC_ADDRESSES",
    }
}

/// MacAclRuleMacAddressEndpointFilter object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct MacAclRuleMacAddressEndpointFilter {
    #[serde(
        rename = "macAddresses",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub mac_addresses: Vec<String>,
    #[serde(
        rename = "prefixLength",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub prefix_length: Option<i64>,
    #[serde(rename = "type", default, deserialize_with = "crate::core::or_default")]
    pub r#type: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

impl Default for MacAclRuleMacAddressEndpointFilter {
    fn default() -> Self {
        Self {
            mac_addresses: Default::default(),
            prefix_length: Default::default(),
            r#type: "MAC_ADDRESSES".into(),
            extra: Map::new(),
        }
    }
}

/// McLagDomain object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct McLagDomain {
    #[serde(rename = "id", default, deserialize_with = "crate::core::or_default")]
    pub id: String,
    #[serde(rename = "lags", default, deserialize_with = "crate::core::or_default")]
    pub lags: Vec<McLagLocal>,
    #[serde(
        rename = "metadata",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub metadata: UserDefinedEntityMetadata,
    #[serde(rename = "name", default, deserialize_with = "crate::core::or_default")]
    pub name: String,
    #[serde(
        rename = "peers",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub peers: Vec<McLagPeer>,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// McLagDomainDtoPage object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct McLagDomainDtoPage {
    #[serde(
        rename = "count",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub count: i64,
    #[serde(rename = "data", default, deserialize_with = "crate::core::or_default")]
    pub data: Vec<McLagDomain>,
    #[serde(
        rename = "limit",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub limit: i64,
    #[serde(
        rename = "offset",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub offset: i64,
    #[serde(
        rename = "totalCount",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub total_count: i64,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// McLagGlobal object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct McLagGlobal {
    #[serde(rename = "id", default, deserialize_with = "crate::core::or_default")]
    pub id: String,
    #[serde(
        rename = "mcLagDomainId",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub mc_lag_domain_id: String,
    #[serde(
        rename = "members",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub members: Vec<LagMember>,
    #[serde(
        rename = "metadata",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub metadata: UserDefinedEntityMetadata,
    #[serde(rename = "type", default, deserialize_with = "crate::core::or_default")]
    pub r#type: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

impl Default for McLagGlobal {
    fn default() -> Self {
        Self {
            id: Default::default(),
            mc_lag_domain_id: Default::default(),
            members: Default::default(),
            metadata: Default::default(),
            r#type: "MULTI_CHASSIS".into(),
            extra: Map::new(),
        }
    }
}

/// McLagLocal object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct McLagLocal {
    #[serde(rename = "id", default, deserialize_with = "crate::core::or_default")]
    pub id: String,
    #[serde(
        rename = "members",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub members: Vec<LagMember>,
    #[serde(
        rename = "metadata",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub metadata: UserDefinedEntityMetadata,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// McLagPeer object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct McLagPeer {
    #[serde(
        rename = "deviceId",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub device_id: String,
    #[serde(
        rename = "linkPortIdxs",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub link_port_idxs: Vec<i64>,
    #[serde(rename = "role", default, deserialize_with = "crate::core::or_default")]
    pub role: McLagPeerRole,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

crate::core::open_enum! {
    /// Known values. Newer ones are kept in `Unknown`.
    pub enum McLagPeerRole {
        Top = "TOP",
        Bottom = "BOTTOM",
    }
}

crate::core::tagged_union! {
    /// One of several types. Newer ones are kept in `Unknown`.
    pub enum MulticastFilteringPolicy by "action" {
        WifiMulticastFilteringAllowPolicy = "ALLOW",
        WifiMulticastFilteringBlockPolicy = "BLOCK",
    }
}

/// NatOutboundAutoConfiguration object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct NatOutboundAutoConfiguration {
    #[serde(
        rename = "ipAddressSelectionMode",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub ip_address_selection_mode: NatOutboundAutoConfigurationIpAddressSelectionMode,
    #[serde(rename = "type", default, deserialize_with = "crate::core::or_default")]
    pub r#type: String,
    #[serde(
        rename = "wanInterfaceId",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub wan_interface_id: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

impl Default for NatOutboundAutoConfiguration {
    fn default() -> Self {
        Self {
            ip_address_selection_mode: Default::default(),
            r#type: "AUTO".into(),
            wan_interface_id: Default::default(),
            extra: Map::new(),
        }
    }
}

crate::core::open_enum! {
    /// Known values. Newer ones are kept in `Unknown`.
    pub enum NatOutboundAutoConfigurationIpAddressSelectionMode {
        Main = "MAIN",
        All = "ALL",
    }
}

/// NatOutboundStaticConfiguration object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct NatOutboundStaticConfiguration {
    #[serde(
        rename = "ipAddressSelectors",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub ip_address_selectors: Vec<IpAddressSelector>,
    #[serde(rename = "type", default, deserialize_with = "crate::core::or_default")]
    pub r#type: String,
    #[serde(
        rename = "wanInterfaceId",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub wan_interface_id: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

impl Default for NatOutboundStaticConfiguration {
    fn default() -> Self {
        Self {
            ip_address_selectors: Default::default(),
            r#type: "STATIC".into(),
            wan_interface_id: Default::default(),
            extra: Map::new(),
        }
    }
}

crate::core::tagged_union! {
    /// One of several types. Newer ones are kept in `Unknown`.
    pub enum NetworkDetails by "management" {
        GatewayManagedNetworkDetails = "GATEWAY",
        SwitchManagedNetworkDetails = "SWITCH",
        UnmanagedNetworkDetails = "UNMANAGED",
    }
}

/// NetworkDhcpGuarding object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct NetworkDhcpGuarding {
    #[serde(
        rename = "trustedDhcpServerIpAddresses",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub trusted_dhcp_server_ip_addresses: Vec<String>,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

crate::core::tagged_union! {
    /// One of several types. Newer ones are kept in `Unknown`.
    pub enum NetworkIpv6Configuration by "interfaceType" {
        Ipv6StaticConfiguration = "STATIC",
        PrefixDelegationIpv6Configuration = "PREFIX_DELEGATION",
    }
}

crate::core::tagged_union! {
    /// One of several types. Newer ones are kept in `Unknown`.
    pub enum NetworkOverview by "management" {
        GatewayManagedNetworkOverview = "GATEWAY",
        SwitchManagedNetworkOverview = "SWITCH",
        UnmanagedNetworkOverview = "UNMANAGED",
    }
}

/// NetworkOverviewPage object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct NetworkOverviewPage {
    #[serde(
        rename = "count",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub count: i64,
    #[serde(rename = "data", default, deserialize_with = "crate::core::or_default")]
    pub data: Vec<NetworkOverview>,
    #[serde(
        rename = "limit",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub limit: i64,
    #[serde(
        rename = "offset",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub offset: i64,
    #[serde(
        rename = "totalCount",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub total_count: i64,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// NetworkReferenceDetail object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct NetworkReferenceDetail {
    #[serde(
        rename = "referenceId",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub reference_id: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// NetworkReferenceResource object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct NetworkReferenceResource {
    #[serde(
        rename = "referenceCount",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub reference_count: i64,
    #[serde(
        rename = "references",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub references: Option<Vec<NetworkReferenceDetail>>,
    #[serde(
        rename = "resourceType",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub resource_type: NetworkReferenceResourceResourceType,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

crate::core::open_enum! {
    /// Known values. Newer ones are kept in `Unknown`.
    pub enum NetworkReferenceResourceResourceType {
        Client = "CLIENT",
        Device = "DEVICE",
        StaticRoute = "STATIC_ROUTE",
        OspfRoute = "OSPF_ROUTE",
        NextAi = "NEXT_AI",
        Wifi = "WIFI",
        NatRule = "NAT_RULE",
        SdWan = "SD_WAN",
        Wan = "WAN",
    }
}

/// NetworkReferences object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct NetworkReferences {
    #[serde(
        rename = "referenceResources",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub reference_resources: Vec<NetworkReferenceResource>,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// NumberPortMatching object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct NumberPortMatching {
    #[serde(rename = "type", default, deserialize_with = "crate::core::or_default")]
    pub r#type: String,
    #[serde(
        rename = "value",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub value: i64,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

impl Default for NumberPortMatching {
    fn default() -> Self {
        Self {
            r#type: "PORT_NUMBER".into(),
            value: Default::default(),
            extra: Map::new(),
        }
    }
}

/// NumberRangePortMatching object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct NumberRangePortMatching {
    #[serde(
        rename = "start",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub start: i64,
    #[serde(rename = "stop", default, deserialize_with = "crate::core::or_default")]
    pub stop: i64,
    #[serde(rename = "type", default, deserialize_with = "crate::core::or_default")]
    pub r#type: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

impl Default for NumberRangePortMatching {
    fn default() -> Self {
        Self {
            start: Default::default(),
            stop: Default::default(),
            r#type: "PORT_NUMBER_RANGE".into(),
            extra: Map::new(),
        }
    }
}

/// OpenVpnServerOverview object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct OpenVpnServerOverview {
    #[serde(
        rename = "enabled",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub enabled: bool,
    #[serde(rename = "id", default, deserialize_with = "crate::core::or_default")]
    pub id: String,
    #[serde(
        rename = "metadata",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub metadata: UserDefinedOrDerivedEntityMetadata,
    #[serde(rename = "name", default, deserialize_with = "crate::core::or_default")]
    pub name: String,
    #[serde(rename = "type", default, deserialize_with = "crate::core::or_default")]
    pub r#type: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

impl Default for OpenVpnServerOverview {
    fn default() -> Self {
        Self {
            enabled: Default::default(),
            id: Default::default(),
            metadata: Default::default(),
            name: Default::default(),
            r#type: "OPENVPN".into(),
            extra: Map::new(),
        }
    }
}

/// OrchestratedEntityMetadata object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct OrchestratedEntityMetadata {
    #[serde(
        rename = "origin",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub origin: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

impl Default for OrchestratedEntityMetadata {
    fn default() -> Self {
        Self {
            origin: "ORCHESTRATED".into(),
            extra: Map::new(),
        }
    }
}

/// OrderedFirewallPolicyIds object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct OrderedFirewallPolicyIds {
    #[serde(
        rename = "afterSystemDefined",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub after_system_defined: Vec<String>,
    #[serde(
        rename = "beforeSystemDefined",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub before_system_defined: Vec<String>,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// PatchFirewallPolicy object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct PatchFirewallPolicy {
    #[serde(
        rename = "loggingEnabled",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub logging_enabled: Option<bool>,
    #[serde(
        rename = "reportFlowEnabled",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub report_flow_enabled: Option<bool>,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

crate::core::tagged_union! {
    /// One of several types. Newer ones are kept in `Unknown`.
    pub enum PortActionRequest by "action" {
        PortPoEPowerCycleRequest = "POWER_CYCLE",
    }
}

crate::core::tagged_union! {
    /// One of several types. Newer ones are kept in `Unknown`.
    pub enum PortMatching by "type" {
        NumberPortMatching = "PORT_NUMBER",
        NumberRangePortMatching = "PORT_NUMBER_RANGE",
    }
}

/// PortOverview object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct PortOverview {
    #[serde(
        rename = "connector",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub connector: PortOverviewConnector,
    #[serde(rename = "idx", default, deserialize_with = "crate::core::or_default")]
    pub idx: i64,
    #[serde(
        rename = "maxSpeedMbps",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub max_speed_mbps: i64,
    #[serde(rename = "poe", default, skip_serializing_if = "Option::is_none")]
    pub poe: Option<PortPoEOverview>,
    #[serde(rename = "speedMbps", default, skip_serializing_if = "Option::is_none")]
    pub speed_mbps: Option<i64>,
    #[serde(
        rename = "state",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub state: PortOverviewState,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

crate::core::open_enum! {
    /// Known values. Newer ones are kept in `Unknown`.
    pub enum PortOverviewConnector {
        Rj45 = "RJ45",
        Sfp = "SFP",
        Sfpplus = "SFPPLUS",
        Sfp28 = "SFP28",
        Qsfp28 = "QSFP28",
    }
}

crate::core::open_enum! {
    /// Known values. Newer ones are kept in `Unknown`.
    pub enum PortOverviewState {
        Up = "UP",
        Down = "DOWN",
        UnknownValue = "UNKNOWN",
    }
}

/// PortPoEOverview object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct PortPoEOverview {
    #[serde(
        rename = "enabled",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub enabled: bool,
    #[serde(
        rename = "standard",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub standard: PortPoEOverviewStandard,
    #[serde(
        rename = "state",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub state: PortPoEOverviewState,
    #[serde(rename = "type", default, deserialize_with = "crate::core::or_default")]
    pub r#type: PortPoEOverviewType,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

crate::core::open_enum! {
    /// Known values. Newer ones are kept in `Unknown`.
    pub enum PortPoEOverviewStandard {
        N8023af = "802.3af",
        N8023at = "802.3at",
        N8023bt = "802.3bt",
    }
}

crate::core::open_enum! {
    /// Known values. Newer ones are kept in `Unknown`.
    pub enum PortPoEOverviewState {
        Up = "UP",
        Down = "DOWN",
        Limited = "LIMITED",
        UnknownValue = "UNKNOWN",
    }
}

crate::core::open_enum! {
    /// Known values. Newer ones are kept in `Unknown`.
    pub enum PortPoEOverviewType {
        N1 = "1",
        N2 = "2",
        N3 = "3",
        N4 = "4",
    }
}

/// PortPoEPowerCycleRequest object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct PortPoEPowerCycleRequest {
    #[serde(
        rename = "action",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub action: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

impl Default for PortPoEPowerCycleRequest {
    fn default() -> Self {
        Self {
            action: "POWER_CYCLE".into(),
            extra: Map::new(),
        }
    }
}

/// PortTrafficMatchingList object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct PortTrafficMatchingList {
    #[serde(rename = "id", default, deserialize_with = "crate::core::or_default")]
    pub id: String,
    #[serde(
        rename = "items",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub items: Vec<PortMatching>,
    #[serde(rename = "name", default, deserialize_with = "crate::core::or_default")]
    pub name: String,
    #[serde(rename = "type", default, deserialize_with = "crate::core::or_default")]
    pub r#type: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

impl Default for PortTrafficMatchingList {
    fn default() -> Self {
        Self {
            id: Default::default(),
            items: Default::default(),
            name: Default::default(),
            r#type: "PORTS".into(),
            extra: Map::new(),
        }
    }
}

/// PortTrafficMatchingListCreateUpdate object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct PortTrafficMatchingListCreateUpdate {
    #[serde(
        rename = "items",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub items: Vec<PortMatching>,
    #[serde(rename = "name", default, deserialize_with = "crate::core::or_default")]
    pub name: String,
    #[serde(rename = "type", default, deserialize_with = "crate::core::or_default")]
    pub r#type: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

impl Default for PortTrafficMatchingListCreateUpdate {
    fn default() -> Self {
        Self {
            items: Default::default(),
            name: Default::default(),
            r#type: "PORTS".into(),
            extra: Map::new(),
        }
    }
}

/// PptpServerOverview object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct PptpServerOverview {
    #[serde(
        rename = "enabled",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub enabled: bool,
    #[serde(rename = "id", default, deserialize_with = "crate::core::or_default")]
    pub id: String,
    #[serde(
        rename = "metadata",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub metadata: UserDefinedOrDerivedEntityMetadata,
    #[serde(rename = "name", default, deserialize_with = "crate::core::or_default")]
    pub name: String,
    #[serde(rename = "type", default, deserialize_with = "crate::core::or_default")]
    pub r#type: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

impl Default for PptpServerOverview {
    fn default() -> Self {
        Self {
            enabled: Default::default(),
            id: Default::default(),
            metadata: Default::default(),
            name: Default::default(),
            r#type: "PPTP".into(),
            extra: Map::new(),
        }
    }
}

/// PrefixDelegationIpv6Configuration object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct PrefixDelegationIpv6Configuration {
    #[serde(
        rename = "additionalHostIpSubnets",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub additional_host_ip_subnets: Option<Vec<String>>,
    #[serde(
        rename = "clientAddressAssignment",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub client_address_assignment: Ipv6ClientAddressAssignment,
    #[serde(
        rename = "dnsServerIpAddressesOverride",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub dns_server_ip_addresses_override: Option<Vec<String>>,
    #[serde(
        rename = "interfaceType",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub interface_type: String,
    #[serde(
        rename = "prefixDelegationWanInterfaceId",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub prefix_delegation_wan_interface_id: String,
    #[serde(
        rename = "routerAdvertisement",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub router_advertisement: Option<RouterAdvertisementConfiguration>,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

impl Default for PrefixDelegationIpv6Configuration {
    fn default() -> Self {
        Self {
            additional_host_ip_subnets: Default::default(),
            client_address_assignment: Default::default(),
            dns_server_ip_addresses_override: Default::default(),
            interface_type: "PREFIX_DELEGATION".into(),
            prefix_delegation_wan_interface_id: Default::default(),
            router_advertisement: Default::default(),
            extra: Map::new(),
        }
    }
}

/// PxeConfiguration object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct PxeConfiguration {
    #[serde(
        rename = "filename",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub filename: String,
    #[serde(
        rename = "serverIpAddress",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub server_ip_address: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// RadiusProfileOverview object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct RadiusProfileOverview {
    #[serde(rename = "id", default, deserialize_with = "crate::core::or_default")]
    pub id: String,
    #[serde(
        rename = "metadata",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub metadata: UserOrSystemDefinedOrDerivedEntityMetadata,
    #[serde(rename = "name", default, deserialize_with = "crate::core::or_default")]
    pub name: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// RadiusProfileOverviewPage object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct RadiusProfileOverviewPage {
    #[serde(
        rename = "count",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub count: i64,
    #[serde(rename = "data", default, deserialize_with = "crate::core::or_default")]
    pub data: Vec<RadiusProfileOverview>,
    #[serde(
        rename = "limit",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub limit: i64,
    #[serde(
        rename = "offset",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub offset: i64,
    #[serde(
        rename = "totalCount",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub total_count: i64,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// RouterAdvertisementConfiguration object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct RouterAdvertisementConfiguration {
    #[serde(
        rename = "priority",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub priority: RouterAdvertisementConfigurationPriority,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

crate::core::open_enum! {
    /// Known values. Newer ones are kept in `Unknown`.
    pub enum RouterAdvertisementConfigurationPriority {
        Low = "LOW",
        Medium = "MEDIUM",
        High = "HIGH",
    }
}

/// SingleIpAddressSelector object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct SingleIpAddressSelector {
    #[serde(rename = "type", default, deserialize_with = "crate::core::or_default")]
    pub r#type: String,
    #[serde(
        rename = "value",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub value: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

impl Default for SingleIpAddressSelector {
    fn default() -> Self {
        Self {
            r#type: "IP_ADDRESS".into(),
            value: Default::default(),
            extra: Map::new(),
        }
    }
}

/// SiteOverview object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct SiteOverview {
    #[serde(rename = "id", default, deserialize_with = "crate::core::or_default")]
    pub id: String,
    #[serde(
        rename = "internalReference",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub internal_reference: String,
    #[serde(rename = "name", default, deserialize_with = "crate::core::or_default")]
    pub name: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// SiteOverviewPage object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct SiteOverviewPage {
    #[serde(
        rename = "count",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub count: i64,
    #[serde(rename = "data", default, deserialize_with = "crate::core::or_default")]
    pub data: Vec<SiteOverview>,
    #[serde(
        rename = "limit",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub limit: i64,
    #[serde(
        rename = "offset",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub offset: i64,
    #[serde(
        rename = "totalCount",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub total_count: i64,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// SiteToSiteIpsecTunnelOverview object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct SiteToSiteIpsecTunnelOverview {
    #[serde(rename = "id", default, deserialize_with = "crate::core::or_default")]
    pub id: String,
    #[serde(
        rename = "metadata",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub metadata: SiteToSiteVpnTunnelMetadata,
    #[serde(rename = "name", default, deserialize_with = "crate::core::or_default")]
    pub name: String,
    #[serde(rename = "type", default, deserialize_with = "crate::core::or_default")]
    pub r#type: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

impl Default for SiteToSiteIpsecTunnelOverview {
    fn default() -> Self {
        Self {
            id: Default::default(),
            metadata: Default::default(),
            name: Default::default(),
            r#type: "IPSEC".into(),
            extra: Map::new(),
        }
    }
}

/// SiteToSiteOpenVpnTunnelOverview object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct SiteToSiteOpenVpnTunnelOverview {
    #[serde(rename = "id", default, deserialize_with = "crate::core::or_default")]
    pub id: String,
    #[serde(
        rename = "metadata",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub metadata: SiteToSiteVpnTunnelMetadata,
    #[serde(rename = "name", default, deserialize_with = "crate::core::or_default")]
    pub name: String,
    #[serde(rename = "type", default, deserialize_with = "crate::core::or_default")]
    pub r#type: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

impl Default for SiteToSiteOpenVpnTunnelOverview {
    fn default() -> Self {
        Self {
            id: Default::default(),
            metadata: Default::default(),
            name: Default::default(),
            r#type: "OPENVPN".into(),
            extra: Map::new(),
        }
    }
}

crate::core::tagged_union! {
    /// One of several types. Newer ones are kept in `Unknown`.
    pub enum SiteToSiteVpnTunnelMetadata by "origin" {
        IntegrationDerivedSiteToSiteTunnelMetadata = "DERIVED",
        UserDefinedEntityMetadata = "USER_DEFINED",
    }
}

crate::core::tagged_union! {
    /// One of several types. Newer ones are kept in `Unknown`.
    pub enum SiteToSiteVpnTunnelOverview by "type" {
        SiteToSiteIpsecTunnelOverview = "IPSEC",
        SiteToSiteOpenVpnTunnelOverview = "OPENVPN",
        SiteToSiteWireguardTunnelOverview = "WIREGUARD",
    }
}

/// SiteToSiteVpnTunnelOverviewPage object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct SiteToSiteVpnTunnelOverviewPage {
    #[serde(
        rename = "count",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub count: i64,
    #[serde(rename = "data", default, deserialize_with = "crate::core::or_default")]
    pub data: Vec<SiteToSiteVpnTunnelOverview>,
    #[serde(
        rename = "limit",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub limit: i64,
    #[serde(
        rename = "offset",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub offset: i64,
    #[serde(
        rename = "totalCount",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub total_count: i64,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// SiteToSiteWireguardTunnelOverview object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct SiteToSiteWireguardTunnelOverview {
    #[serde(rename = "id", default, deserialize_with = "crate::core::or_default")]
    pub id: String,
    #[serde(
        rename = "metadata",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub metadata: SiteToSiteVpnTunnelMetadata,
    #[serde(rename = "name", default, deserialize_with = "crate::core::or_default")]
    pub name: String,
    #[serde(rename = "type", default, deserialize_with = "crate::core::or_default")]
    pub r#type: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

impl Default for SiteToSiteWireguardTunnelOverview {
    fn default() -> Self {
        Self {
            id: Default::default(),
            metadata: Default::default(),
            name: Default::default(),
            r#type: "WIREGUARD".into(),
            extra: Map::new(),
        }
    }
}

/// StandardWifiBroadcastCreateUpdate object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct StandardWifiBroadcastCreateUpdate {
    #[serde(
        rename = "advertiseDeviceName",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub advertise_device_name: bool,
    #[serde(
        rename = "arpProxyEnabled",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub arp_proxy_enabled: bool,
    #[serde(
        rename = "bandSteeringEnabled",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub band_steering_enabled: Option<bool>,
    #[serde(
        rename = "basicDataRateKbpsByFrequencyGHz",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub basic_data_rate_kbps_by_frequency_g_hz: Option<WifiBasicDataRateConfiguration>,
    #[serde(
        rename = "blackoutScheduleConfiguration",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub blackout_schedule_configuration: Option<IntegrationBlackoutScheduleConfiguration>,
    #[serde(
        rename = "broadcastingDeviceFilter",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub broadcasting_device_filter: Option<BroadcastingDeviceFilter>,
    #[serde(
        rename = "broadcastingFrequenciesGHz",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub broadcasting_frequencies_g_hz: Vec<f64>,
    #[serde(
        rename = "bssTransitionEnabled",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub bss_transition_enabled: bool,
    #[serde(
        rename = "channel2gLockedTo6",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub channel2_g_locked_to6: bool,
    #[serde(
        rename = "clientFilteringPolicy",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub client_filtering_policy: Option<WifiClientFilteringPolicy>,
    #[serde(
        rename = "clientIsolationEnabled",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub client_isolation_enabled: bool,
    #[serde(
        rename = "dnsAssistanceConfiguration",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub dns_assistance_configuration: Option<DnsAssistanceConfiguration>,
    #[serde(
        rename = "dtimPeriod2gLockedTo3",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub dtim_period2_g_locked_to3: bool,
    #[serde(
        rename = "dtimPeriodByFrequencyGHzOverride",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub dtim_period_by_frequency_g_hz_override: Option<WifiDtimPeriodConfiguration>,
    #[serde(
        rename = "enabled",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub enabled: bool,
    #[serde(
        rename = "handoffSuggestionsConfiguration",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub handoff_suggestions_configuration: Option<WifiHandoffSuggestionsConfiguration>,
    #[serde(
        rename = "hideName",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub hide_name: bool,
    #[serde(
        rename = "hotspotConfiguration",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub hotspot_configuration: Option<WifiHotspotConfiguration>,
    #[serde(
        rename = "mdnsProxyConfiguration",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub mdns_proxy_configuration: Option<MDnsFilteringConfiguration>,
    #[serde(
        rename = "mloEnabled",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub mlo_enabled: Option<bool>,
    #[serde(
        rename = "multicastFilteringPolicy",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub multicast_filtering_policy: Option<MulticastFilteringPolicy>,
    #[serde(
        rename = "multicastToUnicastConversionEnabled",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub multicast_to_unicast_conversion_enabled: bool,
    #[serde(rename = "name", default, deserialize_with = "crate::core::or_default")]
    pub name: String,
    #[serde(rename = "network", default, skip_serializing_if = "Option::is_none")]
    pub network: Option<WifiNetworkReference>,
    #[serde(
        rename = "securityConfiguration",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub security_configuration: WifiSecurityConfigurationDetailObject,
    #[serde(rename = "type", default, deserialize_with = "crate::core::or_default")]
    pub r#type: String,
    #[serde(
        rename = "uapsdEnabled",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub uapsd_enabled: bool,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

impl Default for StandardWifiBroadcastCreateUpdate {
    fn default() -> Self {
        Self {
            advertise_device_name: Default::default(),
            arp_proxy_enabled: Default::default(),
            band_steering_enabled: Default::default(),
            basic_data_rate_kbps_by_frequency_g_hz: Default::default(),
            blackout_schedule_configuration: Default::default(),
            broadcasting_device_filter: Default::default(),
            broadcasting_frequencies_g_hz: Default::default(),
            bss_transition_enabled: Default::default(),
            channel2_g_locked_to6: Default::default(),
            client_filtering_policy: Default::default(),
            client_isolation_enabled: Default::default(),
            dns_assistance_configuration: Default::default(),
            dtim_period2_g_locked_to3: Default::default(),
            dtim_period_by_frequency_g_hz_override: Default::default(),
            enabled: Default::default(),
            handoff_suggestions_configuration: Default::default(),
            hide_name: Default::default(),
            hotspot_configuration: Default::default(),
            mdns_proxy_configuration: Default::default(),
            mlo_enabled: Default::default(),
            multicast_filtering_policy: Default::default(),
            multicast_to_unicast_conversion_enabled: Default::default(),
            name: Default::default(),
            network: Default::default(),
            security_configuration: Default::default(),
            r#type: "STANDARD".into(),
            uapsd_enabled: Default::default(),
            extra: Map::new(),
        }
    }
}

/// StandardWifiBroadcastDetail object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct StandardWifiBroadcastDetail {
    #[serde(
        rename = "advertiseDeviceName",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub advertise_device_name: bool,
    #[serde(
        rename = "arpProxyEnabled",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub arp_proxy_enabled: bool,
    #[serde(
        rename = "bandSteeringEnabled",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub band_steering_enabled: Option<bool>,
    #[serde(
        rename = "basicDataRateKbpsByFrequencyGHz",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub basic_data_rate_kbps_by_frequency_g_hz: Option<WifiBasicDataRateConfiguration>,
    #[serde(
        rename = "blackoutScheduleConfiguration",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub blackout_schedule_configuration: Option<IntegrationBlackoutScheduleConfiguration>,
    #[serde(
        rename = "broadcastingDeviceFilter",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub broadcasting_device_filter: Option<BroadcastingDeviceFilter>,
    #[serde(
        rename = "broadcastingFrequenciesGHz",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub broadcasting_frequencies_g_hz: Vec<f64>,
    #[serde(
        rename = "bssTransitionEnabled",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub bss_transition_enabled: bool,
    #[serde(
        rename = "channel2gLockedTo6",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub channel2_g_locked_to6: bool,
    #[serde(
        rename = "clientFilteringPolicy",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub client_filtering_policy: Option<WifiClientFilteringPolicy>,
    #[serde(
        rename = "clientIsolationEnabled",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub client_isolation_enabled: bool,
    #[serde(
        rename = "dnsAssistanceConfiguration",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub dns_assistance_configuration: Option<DnsAssistanceConfiguration>,
    #[serde(
        rename = "dtimPeriod2gLockedTo3",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub dtim_period2_g_locked_to3: bool,
    #[serde(
        rename = "dtimPeriodByFrequencyGHzOverride",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub dtim_period_by_frequency_g_hz_override: Option<WifiDtimPeriodConfiguration>,
    #[serde(
        rename = "enabled",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub enabled: bool,
    #[serde(
        rename = "handoffSuggestionsConfiguration",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub handoff_suggestions_configuration: Option<WifiHandoffSuggestionsConfiguration>,
    #[serde(
        rename = "hideName",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub hide_name: bool,
    #[serde(
        rename = "hotspotConfiguration",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub hotspot_configuration: Option<WifiHotspotConfiguration>,
    #[serde(rename = "id", default, deserialize_with = "crate::core::or_default")]
    pub id: String,
    #[serde(
        rename = "mdnsProxyConfiguration",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub mdns_proxy_configuration: Option<MDnsFilteringConfiguration>,
    #[serde(
        rename = "metadata",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub metadata: UserOrDerivedOrOrchestratedEntityMetadata,
    #[serde(
        rename = "mloEnabled",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub mlo_enabled: Option<bool>,
    #[serde(
        rename = "multicastFilteringPolicy",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub multicast_filtering_policy: Option<MulticastFilteringPolicy>,
    #[serde(
        rename = "multicastToUnicastConversionEnabled",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub multicast_to_unicast_conversion_enabled: bool,
    #[serde(rename = "name", default, deserialize_with = "crate::core::or_default")]
    pub name: String,
    #[serde(rename = "network", default, skip_serializing_if = "Option::is_none")]
    pub network: Option<WifiNetworkReference>,
    #[serde(
        rename = "securityConfiguration",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub security_configuration: WifiSecurityConfigurationDetailObject,
    #[serde(rename = "type", default, deserialize_with = "crate::core::or_default")]
    pub r#type: String,
    #[serde(
        rename = "uapsdEnabled",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub uapsd_enabled: bool,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

impl Default for StandardWifiBroadcastDetail {
    fn default() -> Self {
        Self {
            advertise_device_name: Default::default(),
            arp_proxy_enabled: Default::default(),
            band_steering_enabled: Default::default(),
            basic_data_rate_kbps_by_frequency_g_hz: Default::default(),
            blackout_schedule_configuration: Default::default(),
            broadcasting_device_filter: Default::default(),
            broadcasting_frequencies_g_hz: Default::default(),
            bss_transition_enabled: Default::default(),
            channel2_g_locked_to6: Default::default(),
            client_filtering_policy: Default::default(),
            client_isolation_enabled: Default::default(),
            dns_assistance_configuration: Default::default(),
            dtim_period2_g_locked_to3: Default::default(),
            dtim_period_by_frequency_g_hz_override: Default::default(),
            enabled: Default::default(),
            handoff_suggestions_configuration: Default::default(),
            hide_name: Default::default(),
            hotspot_configuration: Default::default(),
            id: Default::default(),
            mdns_proxy_configuration: Default::default(),
            metadata: Default::default(),
            mlo_enabled: Default::default(),
            multicast_filtering_policy: Default::default(),
            multicast_to_unicast_conversion_enabled: Default::default(),
            name: Default::default(),
            network: Default::default(),
            security_configuration: Default::default(),
            r#type: "STANDARD".into(),
            uapsd_enabled: Default::default(),
            extra: Map::new(),
        }
    }
}

/// StandardWifiBroadcastOverview object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct StandardWifiBroadcastOverview {
    #[serde(
        rename = "broadcastingDeviceFilter",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub broadcasting_device_filter: Option<BroadcastingDeviceFilter>,
    #[serde(
        rename = "broadcastingFrequenciesGHz",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub broadcasting_frequencies_g_hz: Vec<f64>,
    #[serde(
        rename = "enabled",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub enabled: bool,
    #[serde(
        rename = "hotspotConfiguration",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub hotspot_configuration: Option<WifiHotspotConfigurationOverview>,
    #[serde(rename = "id", default, deserialize_with = "crate::core::or_default")]
    pub id: String,
    #[serde(
        rename = "metadata",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub metadata: UserOrDerivedOrOrchestratedEntityMetadata,
    #[serde(rename = "name", default, deserialize_with = "crate::core::or_default")]
    pub name: String,
    #[serde(rename = "network", default, skip_serializing_if = "Option::is_none")]
    pub network: Option<WifiNetworkReference>,
    #[serde(
        rename = "securityConfiguration",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub security_configuration: WifiSecurityConfigurationOverview,
    #[serde(rename = "type", default, deserialize_with = "crate::core::or_default")]
    pub r#type: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

impl Default for StandardWifiBroadcastOverview {
    fn default() -> Self {
        Self {
            broadcasting_device_filter: Default::default(),
            broadcasting_frequencies_g_hz: Default::default(),
            enabled: Default::default(),
            hotspot_configuration: Default::default(),
            id: Default::default(),
            metadata: Default::default(),
            name: Default::default(),
            network: Default::default(),
            security_configuration: Default::default(),
            r#type: "STANDARD".into(),
            extra: Map::new(),
        }
    }
}

/// SubnetIpv4Matching object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct SubnetIpv4Matching {
    #[serde(rename = "type", default, deserialize_with = "crate::core::or_default")]
    pub r#type: String,
    #[serde(
        rename = "value",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub value: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

impl Default for SubnetIpv4Matching {
    fn default() -> Self {
        Self {
            r#type: "SUBNET".into(),
            value: Default::default(),
            extra: Map::new(),
        }
    }
}

/// SubnetIpv6Matching object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct SubnetIpv6Matching {
    #[serde(rename = "type", default, deserialize_with = "crate::core::or_default")]
    pub r#type: String,
    #[serde(
        rename = "value",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub value: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

impl Default for SubnetIpv6Matching {
    fn default() -> Self {
        Self {
            r#type: "SUBNET".into(),
            value: Default::default(),
            extra: Map::new(),
        }
    }
}

/// SwitchManagedIpv4Configuration object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct SwitchManagedIpv4Configuration {
    #[serde(
        rename = "additionalHostIpSubnets",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub additional_host_ip_subnets: Option<Vec<String>>,
    #[serde(
        rename = "autoScaleEnabled",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub auto_scale_enabled: bool,
    #[serde(
        rename = "dhcpConfiguration",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub dhcp_configuration: Option<SwitchManagedIpv4DhcpConfiguration>,
    #[serde(
        rename = "hostIpAddress",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub host_ip_address: String,
    #[serde(
        rename = "prefixLength",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub prefix_length: i64,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

crate::core::tagged_union! {
    /// One of several types. Newer ones are kept in `Unknown`.
    pub enum SwitchManagedIpv4DhcpConfiguration by "mode" {
        Ipv4DhcpRelayConfiguration = "RELAY",
        Ipv4DhcpServerConfiguration = "SERVER",
    }
}

/// SwitchManagedNetworkCreateUpdate object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct SwitchManagedNetworkCreateUpdate {
    #[serde(
        rename = "cellularBackupEnabled",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub cellular_backup_enabled: bool,
    #[serde(
        rename = "deviceId",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub device_id: String,
    #[serde(
        rename = "dhcpGuarding",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub dhcp_guarding: Option<NetworkDhcpGuarding>,
    #[serde(
        rename = "enabled",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub enabled: bool,
    #[serde(
        rename = "ipv4Configuration",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub ipv4_configuration: SwitchManagedIpv4Configuration,
    #[serde(
        rename = "isolationEnabled",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub isolation_enabled: bool,
    #[serde(
        rename = "management",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub management: String,
    #[serde(rename = "name", default, deserialize_with = "crate::core::or_default")]
    pub name: String,
    #[serde(
        rename = "vlanId",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub vlan_id: i64,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

impl Default for SwitchManagedNetworkCreateUpdate {
    fn default() -> Self {
        Self {
            cellular_backup_enabled: Default::default(),
            device_id: Default::default(),
            dhcp_guarding: Default::default(),
            enabled: Default::default(),
            ipv4_configuration: Default::default(),
            isolation_enabled: Default::default(),
            management: "SWITCH".into(),
            name: Default::default(),
            vlan_id: Default::default(),
            extra: Map::new(),
        }
    }
}

/// SwitchManagedNetworkDetails object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct SwitchManagedNetworkDetails {
    #[serde(
        rename = "cellularBackupEnabled",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub cellular_backup_enabled: bool,
    #[serde(
        rename = "default",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub default: bool,
    #[serde(
        rename = "deviceId",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub device_id: String,
    #[serde(
        rename = "dhcpGuarding",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub dhcp_guarding: Option<NetworkDhcpGuarding>,
    #[serde(
        rename = "enabled",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub enabled: bool,
    #[serde(rename = "id", default, deserialize_with = "crate::core::or_default")]
    pub id: String,
    #[serde(
        rename = "ipv4Configuration",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub ipv4_configuration: SwitchManagedIpv4Configuration,
    #[serde(
        rename = "isolationEnabled",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub isolation_enabled: bool,
    #[serde(
        rename = "management",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub management: String,
    #[serde(
        rename = "metadata",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub metadata: UserOrSystemDefinedOrOrchestratedEntityMetadata,
    #[serde(rename = "name", default, deserialize_with = "crate::core::or_default")]
    pub name: String,
    #[serde(
        rename = "vlanId",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub vlan_id: i64,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

impl Default for SwitchManagedNetworkDetails {
    fn default() -> Self {
        Self {
            cellular_backup_enabled: Default::default(),
            default: Default::default(),
            device_id: Default::default(),
            dhcp_guarding: Default::default(),
            enabled: Default::default(),
            id: Default::default(),
            ipv4_configuration: Default::default(),
            isolation_enabled: Default::default(),
            management: "SWITCH".into(),
            metadata: Default::default(),
            name: Default::default(),
            vlan_id: Default::default(),
            extra: Map::new(),
        }
    }
}

/// SwitchManagedNetworkOverview object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct SwitchManagedNetworkOverview {
    #[serde(
        rename = "default",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub default: bool,
    #[serde(
        rename = "deviceId",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub device_id: String,
    #[serde(
        rename = "enabled",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub enabled: bool,
    #[serde(rename = "id", default, deserialize_with = "crate::core::or_default")]
    pub id: String,
    #[serde(
        rename = "management",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub management: String,
    #[serde(
        rename = "metadata",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub metadata: UserOrSystemDefinedOrOrchestratedEntityMetadata,
    #[serde(rename = "name", default, deserialize_with = "crate::core::or_default")]
    pub name: String,
    #[serde(
        rename = "vlanId",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub vlan_id: i64,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

impl Default for SwitchManagedNetworkOverview {
    fn default() -> Self {
        Self {
            default: Default::default(),
            device_id: Default::default(),
            enabled: Default::default(),
            id: Default::default(),
            management: "SWITCH".into(),
            metadata: Default::default(),
            name: Default::default(),
            vlan_id: Default::default(),
            extra: Map::new(),
        }
    }
}

/// SwitchStack object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct SwitchStack {
    #[serde(rename = "deviceId", default, skip_serializing_if = "Option::is_none")]
    pub device_id: Option<String>,
    #[serde(rename = "id", default, deserialize_with = "crate::core::or_default")]
    pub id: String,
    #[serde(rename = "lags", default, deserialize_with = "crate::core::or_default")]
    pub lags: Vec<SwitchStackLagLocal>,
    #[serde(
        rename = "metadata",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub metadata: UserDefinedEntityMetadata,
    #[serde(rename = "name", default, deserialize_with = "crate::core::or_default")]
    pub name: String,
    #[serde(
        rename = "units",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub units: Vec<SwitchStackUnit>,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// SwitchStackDtoPage object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct SwitchStackDtoPage {
    #[serde(
        rename = "count",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub count: i64,
    #[serde(rename = "data", default, deserialize_with = "crate::core::or_default")]
    pub data: Vec<SwitchStack>,
    #[serde(
        rename = "limit",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub limit: i64,
    #[serde(
        rename = "offset",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub offset: i64,
    #[serde(
        rename = "totalCount",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub total_count: i64,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// SwitchStackLagGlobal object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct SwitchStackLagGlobal {
    #[serde(rename = "id", default, deserialize_with = "crate::core::or_default")]
    pub id: String,
    #[serde(
        rename = "members",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub members: Vec<SwitchStackLagMember>,
    #[serde(
        rename = "metadata",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub metadata: UserDefinedEntityMetadata,
    #[serde(
        rename = "switchStackId",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub switch_stack_id: String,
    #[serde(rename = "type", default, deserialize_with = "crate::core::or_default")]
    pub r#type: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

impl Default for SwitchStackLagGlobal {
    fn default() -> Self {
        Self {
            id: Default::default(),
            members: Default::default(),
            metadata: Default::default(),
            switch_stack_id: Default::default(),
            r#type: "SWITCH_STACK".into(),
            extra: Map::new(),
        }
    }
}

/// SwitchStackLagLocal object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct SwitchStackLagLocal {
    #[serde(rename = "id", default, deserialize_with = "crate::core::or_default")]
    pub id: String,
    #[serde(
        rename = "members",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub members: Vec<SwitchStackLagMember>,
    #[serde(
        rename = "metadata",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub metadata: UserDefinedEntityMetadata,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// SwitchStackLagMember object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct SwitchStackLagMember {
    #[serde(
        rename = "portIdxs",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub port_idxs: Vec<i64>,
    #[serde(
        rename = "unitId",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub unit_id: i64,
    #[serde(
        rename = "unitMacAddress",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub unit_mac_address: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// SwitchStackUnit object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct SwitchStackUnit {
    #[serde(rename = "id", default, deserialize_with = "crate::core::or_default")]
    pub id: i64,
    #[serde(
        rename = "macAddress",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub mac_address: String,
    #[serde(rename = "order", default, skip_serializing_if = "Option::is_none")]
    pub order: Option<i64>,
    #[serde(rename = "role", default, skip_serializing_if = "Option::is_none")]
    pub role: Option<SwitchStackUnitRole>,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

crate::core::open_enum! {
    /// Known values. Newer ones are kept in `Unknown`.
    pub enum SwitchStackUnitRole {
        ActiveController = "ACTIVE_CONTROLLER",
        BackupController = "BACKUP_CONTROLLER",
        Member = "MEMBER",
    }
}

/// SwitchingFeatureOverview object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct SwitchingFeatureOverview {
    #[serde(rename = "lags", default, deserialize_with = "crate::core::or_default")]
    pub lags: Vec<LocalLagLocal>,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// SystemDefinedEntityMetadata object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct SystemDefinedEntityMetadata {
    #[serde(
        rename = "origin",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub origin: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

impl Default for SystemDefinedEntityMetadata {
    fn default() -> Self {
        Self {
            origin: "SYSTEM_DEFINED".into(),
            extra: Map::new(),
        }
    }
}

crate::core::tagged_union! {
    /// One of several types. Newer ones are kept in `Unknown`.
    pub enum TeleportClientAccessDetails by "type" {
        DefaultClientAccessDetails = "DEFAULT",
    }
}

crate::core::tagged_union! {
    /// One of several types. Newer ones are kept in `Unknown`.
    pub enum TeleportClientAccessOverview by "type" {
        DefaultClientAccessOverview = "DEFAULT",
    }
}

/// TeleportClientConnectionDetails object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct TeleportClientConnectionDetails {
    #[serde(
        rename = "access",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub access: TeleportClientAccessDetails,
    #[serde(
        rename = "connectedAt",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub connected_at: Option<String>,
    #[serde(rename = "id", default, deserialize_with = "crate::core::or_default")]
    pub id: String,
    #[serde(rename = "ipAddress", default, skip_serializing_if = "Option::is_none")]
    pub ip_address: Option<String>,
    #[serde(rename = "name", default, deserialize_with = "crate::core::or_default")]
    pub name: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// TeleportClientConnectionOverview object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct TeleportClientConnectionOverview {
    #[serde(
        rename = "access",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub access: TeleportClientAccessOverview,
    #[serde(
        rename = "connectedAt",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub connected_at: Option<String>,
    #[serde(rename = "id", default, deserialize_with = "crate::core::or_default")]
    pub id: String,
    #[serde(rename = "ipAddress", default, skip_serializing_if = "Option::is_none")]
    pub ip_address: Option<String>,
    #[serde(rename = "name", default, deserialize_with = "crate::core::or_default")]
    pub name: String,
    #[serde(rename = "type", default, deserialize_with = "crate::core::or_default")]
    pub r#type: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

impl Default for TeleportClientConnectionOverview {
    fn default() -> Self {
        Self {
            access: Default::default(),
            connected_at: Default::default(),
            id: Default::default(),
            ip_address: Default::default(),
            name: Default::default(),
            r#type: "TELEPORT".into(),
            extra: Map::new(),
        }
    }
}

crate::core::tagged_union! {
    /// One of several types. Newer ones are kept in `Unknown`.
    pub enum TrafficMatchingList by "type" {
        IpV4TrafficMatchingList = "IPV4_ADDRESSES",
        IpV6TrafficMatchingList = "IPV6_ADDRESSES",
        PortTrafficMatchingList = "PORTS",
    }
}

/// TrafficMatchingListsPage object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct TrafficMatchingListsPage {
    #[serde(
        rename = "count",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub count: i64,
    #[serde(rename = "data", default, deserialize_with = "crate::core::or_default")]
    pub data: Vec<TrafficMatchingList>,
    #[serde(
        rename = "limit",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub limit: i64,
    #[serde(
        rename = "offset",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub offset: i64,
    #[serde(
        rename = "totalCount",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub total_count: i64,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// UidVpnServerOverview object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct UidVpnServerOverview {
    #[serde(
        rename = "enabled",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub enabled: bool,
    #[serde(rename = "id", default, deserialize_with = "crate::core::or_default")]
    pub id: String,
    #[serde(
        rename = "metadata",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub metadata: UserDefinedOrDerivedEntityMetadata,
    #[serde(rename = "name", default, deserialize_with = "crate::core::or_default")]
    pub name: String,
    #[serde(rename = "type", default, deserialize_with = "crate::core::or_default")]
    pub r#type: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

impl Default for UidVpnServerOverview {
    fn default() -> Self {
        Self {
            enabled: Default::default(),
            id: Default::default(),
            metadata: Default::default(),
            name: Default::default(),
            r#type: "UID".into(),
            extra: Map::new(),
        }
    }
}

/// UnmanagedNetworkCreateUpdate object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct UnmanagedNetworkCreateUpdate {
    #[serde(
        rename = "dhcpGuarding",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub dhcp_guarding: Option<NetworkDhcpGuarding>,
    #[serde(
        rename = "enabled",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub enabled: bool,
    #[serde(
        rename = "management",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub management: String,
    #[serde(rename = "name", default, deserialize_with = "crate::core::or_default")]
    pub name: String,
    #[serde(
        rename = "vlanId",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub vlan_id: i64,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

impl Default for UnmanagedNetworkCreateUpdate {
    fn default() -> Self {
        Self {
            dhcp_guarding: Default::default(),
            enabled: Default::default(),
            management: "UNMANAGED".into(),
            name: Default::default(),
            vlan_id: Default::default(),
            extra: Map::new(),
        }
    }
}

/// UnmanagedNetworkDetails object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct UnmanagedNetworkDetails {
    #[serde(
        rename = "default",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub default: bool,
    #[serde(
        rename = "dhcpGuarding",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub dhcp_guarding: Option<NetworkDhcpGuarding>,
    #[serde(
        rename = "enabled",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub enabled: bool,
    #[serde(rename = "id", default, deserialize_with = "crate::core::or_default")]
    pub id: String,
    #[serde(
        rename = "management",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub management: String,
    #[serde(
        rename = "metadata",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub metadata: UserOrSystemDefinedOrOrchestratedEntityMetadata,
    #[serde(rename = "name", default, deserialize_with = "crate::core::or_default")]
    pub name: String,
    #[serde(
        rename = "vlanId",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub vlan_id: i64,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

impl Default for UnmanagedNetworkDetails {
    fn default() -> Self {
        Self {
            default: Default::default(),
            dhcp_guarding: Default::default(),
            enabled: Default::default(),
            id: Default::default(),
            management: "UNMANAGED".into(),
            metadata: Default::default(),
            name: Default::default(),
            vlan_id: Default::default(),
            extra: Map::new(),
        }
    }
}

/// UnmanagedNetworkOverview object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct UnmanagedNetworkOverview {
    #[serde(
        rename = "default",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub default: bool,
    #[serde(
        rename = "enabled",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub enabled: bool,
    #[serde(rename = "id", default, deserialize_with = "crate::core::or_default")]
    pub id: String,
    #[serde(
        rename = "management",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub management: String,
    #[serde(
        rename = "metadata",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub metadata: UserOrSystemDefinedOrOrchestratedEntityMetadata,
    #[serde(rename = "name", default, deserialize_with = "crate::core::or_default")]
    pub name: String,
    #[serde(
        rename = "vlanId",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub vlan_id: i64,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

impl Default for UnmanagedNetworkOverview {
    fn default() -> Self {
        Self {
            default: Default::default(),
            enabled: Default::default(),
            id: Default::default(),
            management: "UNMANAGED".into(),
            metadata: Default::default(),
            name: Default::default(),
            vlan_id: Default::default(),
            extra: Map::new(),
        }
    }
}

/// UserDefinedEntityMetadata object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct UserDefinedEntityMetadata {
    #[serde(
        rename = "origin",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub origin: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

impl Default for UserDefinedEntityMetadata {
    fn default() -> Self {
        Self {
            origin: "USER_DEFINED".into(),
            extra: Map::new(),
        }
    }
}

crate::core::tagged_union! {
    /// One of several types. Newer ones are kept in `Unknown`.
    pub enum UserDefinedOrDerivedEntityMetadata by "origin" {
        DerivedEntityMetadata = "DERIVED",
        UserDefinedEntityMetadata = "USER_DEFINED",
    }
}

crate::core::tagged_union! {
    /// One of several types. Newer ones are kept in `Unknown`.
    pub enum UserOrDerivedOrOrchestratedEntityMetadata by "origin" {
        DerivedEntityMetadata = "DERIVED",
        OrchestratedEntityMetadata = "ORCHESTRATED",
        UserDefinedEntityMetadata = "USER_DEFINED",
    }
}

crate::core::tagged_union! {
    /// One of several types. Newer ones are kept in `Unknown`.
    pub enum UserOrOrchestratedEntityMetadata by "origin" {
        OrchestratedEntityMetadata = "ORCHESTRATED",
        UserDefinedEntityMetadata = "USER_DEFINED",
    }
}

crate::core::tagged_union! {
    /// One of several types. Newer ones are kept in `Unknown`.
    pub enum UserOrSystemDefinedEntityMetadata by "origin" {
        SystemDefinedEntityMetadata = "SYSTEM_DEFINED",
        UserDefinedEntityMetadata = "USER_DEFINED",
    }
}

crate::core::tagged_union! {
    /// One of several types. Newer ones are kept in `Unknown`.
    pub enum UserOrSystemDefinedOrDerivedEntityMetadata by "origin" {
        DerivedEntityMetadata = "DERIVED",
        SystemDefinedEntityMetadata = "SYSTEM_DEFINED",
        UserDefinedEntityMetadata = "USER_DEFINED",
    }
}

crate::core::tagged_union! {
    /// One of several types. Newer ones are kept in `Unknown`.
    pub enum UserOrSystemDefinedOrOrchestratedEntityMetadata by "origin" {
        OrchestratedEntityMetadata = "ORCHESTRATED",
        SystemDefinedEntityMetadata = "SYSTEM_DEFINED",
        UserDefinedEntityMetadata = "USER_DEFINED",
    }
}

/// VoucherCreationResult object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct VoucherCreationResult {
    #[serde(rename = "vouchers", default, skip_serializing_if = "Option::is_none")]
    pub vouchers: Option<Vec<HotspotVoucherDetails>>,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// VoucherDeletionResults object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct VoucherDeletionResults {
    #[serde(
        rename = "vouchersDeleted",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub vouchers_deleted: Option<i64>,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

crate::core::tagged_union! {
    /// One of several types. Newer ones are kept in `Unknown`.
    pub enum VpnClientAccessDetails by "type" {
        DefaultClientAccessDetails = "DEFAULT",
    }
}

crate::core::tagged_union! {
    /// One of several types. Newer ones are kept in `Unknown`.
    pub enum VpnClientAccessOverview by "type" {
        DefaultClientAccessOverview = "DEFAULT",
    }
}

/// VpnClientConnectionDetails object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct VpnClientConnectionDetails {
    #[serde(
        rename = "access",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub access: VpnClientAccessDetails,
    #[serde(
        rename = "connectedAt",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub connected_at: Option<String>,
    #[serde(rename = "id", default, deserialize_with = "crate::core::or_default")]
    pub id: String,
    #[serde(rename = "ipAddress", default, skip_serializing_if = "Option::is_none")]
    pub ip_address: Option<String>,
    #[serde(rename = "name", default, deserialize_with = "crate::core::or_default")]
    pub name: String,
    #[serde(rename = "type", default, deserialize_with = "crate::core::or_default")]
    pub r#type: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

impl Default for VpnClientConnectionDetails {
    fn default() -> Self {
        Self {
            access: Default::default(),
            connected_at: Default::default(),
            id: Default::default(),
            ip_address: Default::default(),
            name: Default::default(),
            r#type: "VPN".into(),
            extra: Map::new(),
        }
    }
}

/// VpnClientConnectionOverview object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct VpnClientConnectionOverview {
    #[serde(
        rename = "access",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub access: VpnClientAccessOverview,
    #[serde(
        rename = "connectedAt",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub connected_at: Option<String>,
    #[serde(rename = "id", default, deserialize_with = "crate::core::or_default")]
    pub id: String,
    #[serde(rename = "ipAddress", default, skip_serializing_if = "Option::is_none")]
    pub ip_address: Option<String>,
    #[serde(rename = "name", default, deserialize_with = "crate::core::or_default")]
    pub name: String,
    #[serde(rename = "type", default, deserialize_with = "crate::core::or_default")]
    pub r#type: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

impl Default for VpnClientConnectionOverview {
    fn default() -> Self {
        Self {
            access: Default::default(),
            connected_at: Default::default(),
            id: Default::default(),
            ip_address: Default::default(),
            name: Default::default(),
            r#type: "VPN".into(),
            extra: Map::new(),
        }
    }
}

crate::core::tagged_union! {
    /// One of several types. Newer ones are kept in `Unknown`.
    pub enum VpnServerOverview by "type" {
        L2TpServerOverview = "L2TP",
        OpenVpnServerOverview = "OPENVPN",
        PptpServerOverview = "PPTP",
        UidVpnServerOverview = "UID",
        WireguardServerOverview = "WIREGUARD",
    }
}

/// VpnServerOverviewPage object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct VpnServerOverviewPage {
    #[serde(
        rename = "count",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub count: i64,
    #[serde(rename = "data", default, deserialize_with = "crate::core::or_default")]
    pub data: Vec<VpnServerOverview>,
    #[serde(
        rename = "limit",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub limit: i64,
    #[serde(
        rename = "offset",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub offset: i64,
    #[serde(
        rename = "totalCount",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub total_count: i64,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

crate::core::tagged_union! {
    /// One of several types. Newer ones are kept in `Unknown`.
    pub enum WanNatOutboundConfiguration by "type" {
        NatOutboundAutoConfiguration = "AUTO",
        NatOutboundStaticConfiguration = "STATIC",
    }
}

/// WanOverview object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct WanOverview {
    #[serde(rename = "id", default, deserialize_with = "crate::core::or_default")]
    pub id: String,
    #[serde(rename = "name", default, deserialize_with = "crate::core::or_default")]
    pub name: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// WanOverviewPage object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct WanOverviewPage {
    #[serde(
        rename = "count",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub count: i64,
    #[serde(rename = "data", default, deserialize_with = "crate::core::or_default")]
    pub data: Vec<WanOverview>,
    #[serde(
        rename = "limit",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub limit: i64,
    #[serde(
        rename = "offset",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub offset: i64,
    #[serde(
        rename = "totalCount",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub total_count: i64,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// WifiBasicDataRateConfiguration object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct WifiBasicDataRateConfiguration {
    #[serde(rename = "2.4", default, deserialize_with = "crate::core::or_default")]
    pub n2_4: WifiBasicDataRateConfigurationN2N4,
    #[serde(rename = "5", default, deserialize_with = "crate::core::or_default")]
    pub n5: WifiBasicDataRateConfigurationN5,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

crate::core::open_enum! {
    /// Known values. Newer ones are kept in `Unknown`.
    pub enum WifiBasicDataRateConfigurationN2N4 {
        N1000 = "1000",
        N2000 = "2000",
        N5500 = "5500",
        N6000 = "6000",
        N9000 = "9000",
        N11000 = "11000",
        N12000 = "12000",
        N24000 = "24000",
    }
}

crate::core::open_enum! {
    /// Known values. Newer ones are kept in `Unknown`.
    pub enum WifiBasicDataRateConfigurationN5 {
        N6000 = "6000",
        N9000 = "9000",
        N12000 = "12000",
        N24000 = "24000",
    }
}

/// WifiBlackoutScheduleConfigurationPerAllDay object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct WifiBlackoutScheduleConfigurationPerAllDay {
    #[serde(rename = "day", default, deserialize_with = "crate::core::or_default")]
    pub day: BlackoutScheduleConfigurationPerDayDay,
    #[serde(rename = "type", default, deserialize_with = "crate::core::or_default")]
    pub r#type: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

impl Default for WifiBlackoutScheduleConfigurationPerAllDay {
    fn default() -> Self {
        Self {
            day: Default::default(),
            r#type: "ALL_DAY".into(),
            extra: Map::new(),
        }
    }
}

/// WifiBlackoutScheduleConfigurationPerDayWithTimeRange object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct WifiBlackoutScheduleConfigurationPerDayWithTimeRange {
    #[serde(rename = "day", default, deserialize_with = "crate::core::or_default")]
    pub day: BlackoutScheduleConfigurationPerDayDay,
    #[serde(
        rename = "timeRanges",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub time_ranges: Vec<WifiBlackoutScheduleConfigurationTimeRange>,
    #[serde(rename = "type", default, deserialize_with = "crate::core::or_default")]
    pub r#type: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

impl Default for WifiBlackoutScheduleConfigurationPerDayWithTimeRange {
    fn default() -> Self {
        Self {
            day: Default::default(),
            time_ranges: Default::default(),
            r#type: "TIME_RANGE".into(),
            extra: Map::new(),
        }
    }
}

/// WifiBlackoutScheduleConfigurationTimeRange object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct WifiBlackoutScheduleConfigurationTimeRange {
    #[serde(
        rename = "endTime",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub end_time: String,
    #[serde(
        rename = "startTime",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub start_time: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

crate::core::tagged_union! {
    /// One of several types. Newer ones are kept in `Unknown`.
    pub enum WifiBroadcastCreateOrUpdate by "type" {
        IotOptimizedWifiBroadcastCreateUpdate = "IOT_OPTIMIZED",
        StandardWifiBroadcastCreateUpdate = "STANDARD",
    }
}

crate::core::tagged_union! {
    /// One of several types. Newer ones are kept in `Unknown`.
    pub enum WifiBroadcastDetails by "type" {
        IotOptimizedWifiBroadcastDetail = "IOT_OPTIMIZED",
        StandardWifiBroadcastDetail = "STANDARD",
    }
}

crate::core::tagged_union! {
    /// One of several types. Newer ones are kept in `Unknown`.
    pub enum WifiBroadcastOverview by "type" {
        IotOptimizedWifiBroadcastOverview = "IOT_OPTIMIZED",
        StandardWifiBroadcastOverview = "STANDARD",
    }
}

/// WifiBroadcastPage object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct WifiBroadcastPage {
    #[serde(
        rename = "count",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub count: i64,
    #[serde(rename = "data", default, deserialize_with = "crate::core::or_default")]
    pub data: Vec<WifiBroadcastOverview>,
    #[serde(
        rename = "limit",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub limit: i64,
    #[serde(
        rename = "offset",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub offset: i64,
    #[serde(
        rename = "totalCount",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub total_count: i64,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// WifiCaptivePortalConfigurationDetail object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct WifiCaptivePortalConfigurationDetail {
    #[serde(rename = "type", default, deserialize_with = "crate::core::or_default")]
    pub r#type: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

impl Default for WifiCaptivePortalConfigurationDetail {
    fn default() -> Self {
        Self {
            r#type: "CAPTIVE_PORTAL".into(),
            extra: Map::new(),
        }
    }
}

/// WifiClientFilteringPolicy object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct WifiClientFilteringPolicy {
    #[serde(
        rename = "action",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub action: WifiClientFilteringPolicyAction,
    #[serde(
        rename = "macAddressFilter",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub mac_address_filter: Vec<String>,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

crate::core::open_enum! {
    /// Known values. Newer ones are kept in `Unknown`.
    pub enum WifiClientFilteringPolicyAction {
        Allow = "ALLOW",
        Block = "BLOCK",
    }
}

/// WifiDerivedNasId object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct WifiDerivedNasId {
    #[serde(
        rename = "source",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub source: WifiDerivedNasIdSource,
    #[serde(rename = "type", default, deserialize_with = "crate::core::or_default")]
    pub r#type: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

impl Default for WifiDerivedNasId {
    fn default() -> Self {
        Self {
            source: Default::default(),
            r#type: "DERIVED".into(),
            extra: Map::new(),
        }
    }
}

crate::core::open_enum! {
    /// Known values. Newer ones are kept in `Unknown`.
    pub enum WifiDerivedNasIdSource {
        DeviceMacAddress = "DEVICE_MAC_ADDRESS",
        DeviceName = "DEVICE_NAME",
        SiteName = "SITE_NAME",
        Bssid = "BSSID",
    }
}

/// WifiDeviceTagsFilter object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct WifiDeviceTagsFilter {
    #[serde(
        rename = "deviceTagIds",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub device_tag_ids: Vec<String>,
    #[serde(rename = "type", default, deserialize_with = "crate::core::or_default")]
    pub r#type: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

impl Default for WifiDeviceTagsFilter {
    fn default() -> Self {
        Self {
            device_tag_ids: Default::default(),
            r#type: "DEVICE_TAGS".into(),
            extra: Map::new(),
        }
    }
}

/// WifiDevicesFilter object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct WifiDevicesFilter {
    #[serde(
        rename = "deviceIds",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub device_ids: Vec<String>,
    #[serde(rename = "type", default, deserialize_with = "crate::core::or_default")]
    pub r#type: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

impl Default for WifiDevicesFilter {
    fn default() -> Self {
        Self {
            device_ids: Default::default(),
            r#type: "DEVICES".into(),
            extra: Map::new(),
        }
    }
}

/// WifiDnsAssistanceAutoConfiguration object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct WifiDnsAssistanceAutoConfiguration {
    #[serde(rename = "mode", default, deserialize_with = "crate::core::or_default")]
    pub mode: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

impl Default for WifiDnsAssistanceAutoConfiguration {
    fn default() -> Self {
        Self {
            mode: "AUTO".into(),
            extra: Map::new(),
        }
    }
}

/// WifiDnsAssistanceManualConfiguration object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct WifiDnsAssistanceManualConfiguration {
    #[serde(rename = "mode", default, deserialize_with = "crate::core::or_default")]
    pub mode: String,
    #[serde(
        rename = "servers",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub servers: Vec<String>,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

impl Default for WifiDnsAssistanceManualConfiguration {
    fn default() -> Self {
        Self {
            mode: "MANUAL".into(),
            servers: Default::default(),
            extra: Map::new(),
        }
    }
}

/// WifiDtimPeriodConfiguration object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct WifiDtimPeriodConfiguration {
    #[serde(rename = "2.4", default, deserialize_with = "crate::core::or_default")]
    pub n2_4: i64,
    #[serde(rename = "5", default, deserialize_with = "crate::core::or_default")]
    pub n5: i64,
    #[serde(rename = "6", default, deserialize_with = "crate::core::or_default")]
    pub n6: i64,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// WifiEnterpriseRadiusConfiguration object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct WifiEnterpriseRadiusConfiguration {
    #[serde(
        rename = "macAuthenticationConfiguration",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub mac_authentication_configuration: Option<WifiRadiusMacAuthenticationConfiguration>,
    #[serde(
        rename = "nasId",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub nas_id: WifiRadiusNasIdConfiguration,
    #[serde(
        rename = "profileId",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub profile_id: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// WifiHandoffSuggestionsConfiguration object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct WifiHandoffSuggestionsConfiguration {
    #[serde(
        rename = "band5GHzRssiThreshold",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub band5_g_hz_rssi_threshold: Option<i64>,
    #[serde(
        rename = "band6GHzRssiThreshold",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub band6_g_hz_rssi_threshold: Option<i64>,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

crate::core::tagged_union! {
    /// One of several types. Newer ones are kept in `Unknown`.
    pub enum WifiHotspotConfiguration by "type" {
        WifiCaptivePortalConfigurationDetail = "CAPTIVE_PORTAL",
        WifiPasspointConfigurationDetail = "PASSPOINT",
    }
}

/// WifiHotspotConfigurationOverview object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct WifiHotspotConfigurationOverview {
    #[serde(rename = "type", default, deserialize_with = "crate::core::or_default")]
    pub r#type: WifiHotspotConfigurationOverviewType,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

crate::core::open_enum! {
    /// Known values. Newer ones are kept in `Unknown`.
    pub enum WifiHotspotConfigurationOverviewType {
        CaptivePortal = "CAPTIVE_PORTAL",
        Passpoint = "PASSPOINT",
    }
}

/// WifiMdnsProxyAllowPolicy object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct WifiMdnsProxyAllowPolicy {
    #[serde(
        rename = "action",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub action: String,
    #[serde(
        rename = "bridgingNetworkIds",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub bridging_network_ids: Option<Vec<String>>,
    #[serde(
        rename = "deviceFilter",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub device_filter: Option<BroadcastingDeviceFilter>,
    #[serde(
        rename = "serviceFilter",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub service_filter: Option<Vec<MDnsService>>,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

impl Default for WifiMdnsProxyAllowPolicy {
    fn default() -> Self {
        Self {
            action: "ALLOW".into(),
            bridging_network_ids: Default::default(),
            device_filter: Default::default(),
            service_filter: Default::default(),
            extra: Map::new(),
        }
    }
}

/// WifiMdnsProxyAutoConfiguration object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct WifiMdnsProxyAutoConfiguration {
    #[serde(rename = "mode", default, deserialize_with = "crate::core::or_default")]
    pub mode: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

impl Default for WifiMdnsProxyAutoConfiguration {
    fn default() -> Self {
        Self {
            mode: "AUTO".into(),
            extra: Map::new(),
        }
    }
}

/// WifiMdnsProxyBlockPolicy object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct WifiMdnsProxyBlockPolicy {
    #[serde(
        rename = "action",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub action: String,
    #[serde(
        rename = "deviceFilter",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub device_filter: Option<BroadcastingDeviceFilter>,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

impl Default for WifiMdnsProxyBlockPolicy {
    fn default() -> Self {
        Self {
            action: "BLOCK".into(),
            device_filter: Default::default(),
            extra: Map::new(),
        }
    }
}

/// WifiMdnsProxyCustomConfiguration object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct WifiMdnsProxyCustomConfiguration {
    #[serde(rename = "mode", default, deserialize_with = "crate::core::or_default")]
    pub mode: String,
    #[serde(
        rename = "policies",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub policies: Vec<MDnsProxyPolicy>,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

impl Default for WifiMdnsProxyCustomConfiguration {
    fn default() -> Self {
        Self {
            mode: "CUSTOM".into(),
            policies: Default::default(),
            extra: Map::new(),
        }
    }
}

/// WifiMdnsProxyCustomService object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct WifiMdnsProxyCustomService {
    #[serde(rename = "name", default, deserialize_with = "crate::core::or_default")]
    pub name: String,
    #[serde(rename = "type", default, deserialize_with = "crate::core::or_default")]
    pub r#type: String,
    #[serde(
        rename = "typeDomain",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub type_domain: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

impl Default for WifiMdnsProxyCustomService {
    fn default() -> Self {
        Self {
            name: Default::default(),
            r#type: "CUSTOM".into(),
            type_domain: Default::default(),
            extra: Map::new(),
        }
    }
}

/// WifiMdnsProxyPredefinedService object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct WifiMdnsProxyPredefinedService {
    #[serde(rename = "name", default, deserialize_with = "crate::core::or_default")]
    pub name: WifiMdnsProxyPredefinedServiceName,
    #[serde(rename = "type", default, deserialize_with = "crate::core::or_default")]
    pub r#type: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

impl Default for WifiMdnsProxyPredefinedService {
    fn default() -> Self {
        Self {
            name: Default::default(),
            r#type: "PREDEFINED".into(),
            extra: Map::new(),
        }
    }
}

crate::core::open_enum! {
    /// Known values. Newer ones are kept in `Unknown`.
    pub enum WifiMdnsProxyPredefinedServiceName {
        AmazonDevices = "AMAZON_DEVICES",
        AndroidTvRemote = "ANDROID_TV_REMOTE",
        AppleAirDrop = "APPLE_AIR_DROP",
        AppleAirPlay = "APPLE_AIR_PLAY",
        AppleFileSharing = "APPLE_FILE_SHARING",
        AppleIchat = "APPLE_ICHAT",
        AppleItunes = "APPLE_ITUNES",
        Aqara = "AQARA",
        Bose = "BOSE",
        DnsServiceDiscovery = "DNS_SERVICE_DISCOVERY",
        FtpServers = "FTP_SERVERS",
        GoogleChromecast = "GOOGLE_CHROMECAST",
        Homekit = "HOMEKIT",
        MatterNetwork = "MATTER_NETWORK",
        PhilipsHue = "PHILIPS_HUE",
        Printers = "PRINTERS",
        Roku = "ROKU",
        Scanners = "SCANNERS",
        Shelly = "SHELLY",
        Sonos = "SONOS",
        SpotifyConnect = "SPOTIFY_CONNECT",
        SshServers = "SSH_SERVERS",
        TimeCapsule = "TIME_CAPSULE",
        WebServers = "WEB_SERVERS",
        WindowsFileSharingSamba = "WINDOWS_FILE_SHARING_SAMBA",
    }
}

/// WifiMulticastFilteringAllowPolicy object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct WifiMulticastFilteringAllowPolicy {
    #[serde(
        rename = "action",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub action: String,
    #[serde(
        rename = "sourceMacAddressFilter",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub source_mac_address_filter: Vec<String>,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

impl Default for WifiMulticastFilteringAllowPolicy {
    fn default() -> Self {
        Self {
            action: "ALLOW".into(),
            source_mac_address_filter: Default::default(),
            extra: Map::new(),
        }
    }
}

/// WifiMulticastFilteringBlockPolicy object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct WifiMulticastFilteringBlockPolicy {
    #[serde(
        rename = "action",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub action: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

impl Default for WifiMulticastFilteringBlockPolicy {
    fn default() -> Self {
        Self {
            action: "BLOCK".into(),
            extra: Map::new(),
        }
    }
}

/// WifiNativeNetwork object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct WifiNativeNetwork {
    #[serde(rename = "type", default, deserialize_with = "crate::core::or_default")]
    pub r#type: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

impl Default for WifiNativeNetwork {
    fn default() -> Self {
        Self {
            r#type: "NATIVE".into(),
            extra: Map::new(),
        }
    }
}

crate::core::tagged_union! {
    /// One of several types. Newer ones are kept in `Unknown`.
    pub enum WifiNetworkReference by "type" {
        WifiNativeNetwork = "NATIVE",
        WifiSpecificNetwork = "SPECIFIC",
    }
}

/// WifiNonEnterpriseRadiusConfiguration object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct WifiNonEnterpriseRadiusConfiguration {
    #[serde(
        rename = "macAuthenticationConfiguration",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub mac_authentication_configuration: WifiRadiusMacAuthenticationConfiguration,
    #[serde(
        rename = "nasId",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub nas_id: WifiRadiusNasIdConfiguration,
    #[serde(
        rename = "profileId",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub profile_id: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// WifiOpenSecurityConfigurationDetail object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct WifiOpenSecurityConfigurationDetail {
    #[serde(
        rename = "encryption",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub encryption: Option<WifiOpenSecurityConfigurationDetailEncryption>,
    #[serde(
        rename = "radiusConfiguration",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub radius_configuration: Option<WifiNonEnterpriseRadiusConfiguration>,
    #[serde(rename = "type", default, deserialize_with = "crate::core::or_default")]
    pub r#type: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

impl Default for WifiOpenSecurityConfigurationDetail {
    fn default() -> Self {
        Self {
            encryption: Default::default(),
            radius_configuration: Default::default(),
            r#type: "OPEN".into(),
            extra: Map::new(),
        }
    }
}

crate::core::open_enum! {
    /// Known values. Newer ones are kept in `Unknown`.
    pub enum WifiOpenSecurityConfigurationDetailEncryption {
        EnhancedOpen = "ENHANCED_OPEN",
        EnhancedOpenWithTransition = "ENHANCED_OPEN_WITH_TRANSITION",
    }
}

/// WifiOpenSecurityConfigurationOverview object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct WifiOpenSecurityConfigurationOverview {
    #[serde(rename = "type", default, deserialize_with = "crate::core::or_default")]
    pub r#type: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

impl Default for WifiOpenSecurityConfigurationOverview {
    fn default() -> Self {
        Self {
            r#type: "OPEN".into(),
            extra: Map::new(),
        }
    }
}

/// WifiPasspointConfigurationDetail object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct WifiPasspointConfigurationDetail {
    #[serde(rename = "type", default, deserialize_with = "crate::core::or_default")]
    pub r#type: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

impl Default for WifiPasspointConfigurationDetail {
    fn default() -> Self {
        Self {
            r#type: "PASSPOINT".into(),
            extra: Map::new(),
        }
    }
}

/// WifiPresharedKey object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct WifiPresharedKey {
    #[serde(
        rename = "network",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub network: WifiNetworkReference,
    #[serde(
        rename = "passphrase",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub passphrase: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// WifiRadiusMacAuthenticationConfiguration object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct WifiRadiusMacAuthenticationConfiguration {
    #[serde(
        rename = "macAddressFormat",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub mac_address_format: WifiRadiusMacAuthenticationConfigurationMacAddressFormat,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

crate::core::open_enum! {
    /// Known values. Newer ones are kept in `Unknown`.
    pub enum WifiRadiusMacAuthenticationConfigurationMacAddressFormat {
        UppercaseNotSeparated = "UPPERCASE_NOT_SEPARATED",
        UppercaseDashSeparated = "UPPERCASE_DASH_SEPARATED",
        UppercaseColonSeparated = "UPPERCASE_COLON_SEPARATED",
        LowercaseNotSeparated = "LOWERCASE_NOT_SEPARATED",
        LowercaseColonSeparated = "LOWERCASE_COLON_SEPARATED",
        LowercaseDashSeparated = "LOWERCASE_DASH_SEPARATED",
    }
}

crate::core::tagged_union! {
    /// One of several types. Newer ones are kept in `Unknown`.
    pub enum WifiRadiusNasIdConfiguration by "type" {
        WifiDerivedNasId = "DERIVED",
        WifiUserDefinedNasId = "USER_DEFINED",
    }
}

/// WifiSaeConfiguration object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct WifiSaeConfiguration {
    #[serde(
        rename = "anticloggingThresholdSeconds",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub anticlogging_threshold_seconds: i64,
    #[serde(
        rename = "syncTimeSeconds",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub sync_time_seconds: i64,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

crate::core::tagged_union! {
    /// One of several types. Newer ones are kept in `Unknown`.
    pub enum WifiSecurityConfigurationDetailObject by "type" {
        WifiOpenSecurityConfigurationDetail = "OPEN",
        WifiWpa2EnterpriseSecurityConfigurationDetail = "WPA2_ENTERPRISE",
        WifiWpa2PersonalSecurityConfigurationDetail = "WPA2_PERSONAL",
        WifiWpa2Wpa3EnterpriseSecurityConfigurationDetail = "WPA2_WPA3_ENTERPRISE",
        WifiWpa2Wpa3PersonalSecurityConfigurationDetail = "WPA2_WPA3_PERSONAL",
        WifiWpa3EnterpriseSecurityConfigurationDetail = "WPA3_ENTERPRISE",
        WifiWpa3PersonalSecurityConfigurationDetail = "WPA3_PERSONAL",
    }
}

crate::core::tagged_union! {
    /// One of several types. Newer ones are kept in `Unknown`.
    pub enum WifiSecurityConfigurationOverview by "type" {
        WifiOpenSecurityConfigurationOverview = "OPEN",
        WifiWpa2EnterpriseSecurityConfigurationOverview = "WPA2_ENTERPRISE",
        WifiWpa2PersonalSecurityConfigurationOverview = "WPA2_PERSONAL",
        WifiWpa2Wpa3EnterpriseSecurityConfigurationOverview = "WPA2_WPA3_ENTERPRISE",
        WifiWpa2Wpa3PersonalSecurityConfigurationOverview = "WPA2_WPA3_PERSONAL",
        WifiWpa3EnterpriseSecurityConfigurationOverview = "WPA3_ENTERPRISE",
        WifiWpa3PersonalSecurityConfigurationOverview = "WPA3_PERSONAL",
    }
}

/// WifiSpecificNetwork object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct WifiSpecificNetwork {
    #[serde(
        rename = "networkId",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub network_id: String,
    #[serde(rename = "type", default, deserialize_with = "crate::core::or_default")]
    pub r#type: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

impl Default for WifiSpecificNetwork {
    fn default() -> Self {
        Self {
            network_id: Default::default(),
            r#type: "SPECIFIC".into(),
            extra: Map::new(),
        }
    }
}

/// WifiUserDefinedNasId object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct WifiUserDefinedNasId {
    #[serde(rename = "type", default, deserialize_with = "crate::core::or_default")]
    pub r#type: String,
    #[serde(
        rename = "value",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub value: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

impl Default for WifiUserDefinedNasId {
    fn default() -> Self {
        Self {
            r#type: "USER_DEFINED".into(),
            value: Default::default(),
            extra: Map::new(),
        }
    }
}

/// WifiWpa2EnterpriseSecurityConfigurationDetail object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct WifiWpa2EnterpriseSecurityConfigurationDetail {
    #[serde(
        rename = "coaEnabled",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub coa_enabled: bool,
    #[serde(
        rename = "fastRoamingEnabled",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub fast_roaming_enabled: Option<bool>,
    #[serde(
        rename = "groupRekeyIntervalSeconds",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub group_rekey_interval_seconds: Option<i64>,
    #[serde(rename = "pmfMode", default, skip_serializing_if = "Option::is_none")]
    pub pmf_mode: Option<WifiWpa2EnterpriseSecurityConfigurationDetailPmfMode>,
    #[serde(
        rename = "radiusConfiguration",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub radius_configuration: WifiEnterpriseRadiusConfiguration,
    #[serde(rename = "type", default, deserialize_with = "crate::core::or_default")]
    pub r#type: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

impl Default for WifiWpa2EnterpriseSecurityConfigurationDetail {
    fn default() -> Self {
        Self {
            coa_enabled: Default::default(),
            fast_roaming_enabled: Default::default(),
            group_rekey_interval_seconds: Default::default(),
            pmf_mode: Default::default(),
            radius_configuration: Default::default(),
            r#type: "WPA2_ENTERPRISE".into(),
            extra: Map::new(),
        }
    }
}

crate::core::open_enum! {
    /// Known values. Newer ones are kept in `Unknown`.
    pub enum WifiWpa2EnterpriseSecurityConfigurationDetailPmfMode {
        Required = "REQUIRED",
        Optional = "OPTIONAL",
    }
}

/// WifiWpa2EnterpriseSecurityConfigurationOverview object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct WifiWpa2EnterpriseSecurityConfigurationOverview {
    #[serde(rename = "type", default, deserialize_with = "crate::core::or_default")]
    pub r#type: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

impl Default for WifiWpa2EnterpriseSecurityConfigurationOverview {
    fn default() -> Self {
        Self {
            r#type: "WPA2_ENTERPRISE".into(),
            extra: Map::new(),
        }
    }
}

/// WifiWpa2PersonalSecurityConfigurationDetail object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct WifiWpa2PersonalSecurityConfigurationDetail {
    #[serde(
        rename = "fastRoamingEnabled",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub fast_roaming_enabled: Option<bool>,
    #[serde(
        rename = "groupRekeyIntervalSeconds",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub group_rekey_interval_seconds: Option<i64>,
    #[serde(
        rename = "passphrase",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub passphrase: Option<String>,
    #[serde(rename = "pmfMode", default, skip_serializing_if = "Option::is_none")]
    pub pmf_mode: Option<WifiWpa2PersonalSecurityConfigurationDetailPmfMode>,
    #[serde(
        rename = "presharedKeys",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub preshared_keys: Option<Vec<WifiPresharedKey>>,
    #[serde(
        rename = "radiusConfiguration",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub radius_configuration: Option<WifiNonEnterpriseRadiusConfiguration>,
    #[serde(rename = "type", default, deserialize_with = "crate::core::or_default")]
    pub r#type: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

impl Default for WifiWpa2PersonalSecurityConfigurationDetail {
    fn default() -> Self {
        Self {
            fast_roaming_enabled: Default::default(),
            group_rekey_interval_seconds: Default::default(),
            passphrase: Default::default(),
            pmf_mode: Default::default(),
            preshared_keys: Default::default(),
            radius_configuration: Default::default(),
            r#type: "WPA2_PERSONAL".into(),
            extra: Map::new(),
        }
    }
}

crate::core::open_enum! {
    /// Known values. Newer ones are kept in `Unknown`.
    pub enum WifiWpa2PersonalSecurityConfigurationDetailPmfMode {
        Required = "REQUIRED",
        Optional = "OPTIONAL",
    }
}

/// WifiWpa2PersonalSecurityConfigurationOverview object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct WifiWpa2PersonalSecurityConfigurationOverview {
    #[serde(
        rename = "presharedKeyNetworkIds",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub preshared_key_network_ids: Option<Vec<WifiNetworkReference>>,
    #[serde(rename = "type", default, deserialize_with = "crate::core::or_default")]
    pub r#type: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

impl Default for WifiWpa2PersonalSecurityConfigurationOverview {
    fn default() -> Self {
        Self {
            preshared_key_network_ids: Default::default(),
            r#type: "WPA2_PERSONAL".into(),
            extra: Map::new(),
        }
    }
}

/// WifiWpa2Wpa3EnterpriseSecurityConfigurationDetail object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct WifiWpa2Wpa3EnterpriseSecurityConfigurationDetail {
    #[serde(
        rename = "coaEnabled",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub coa_enabled: bool,
    #[serde(
        rename = "fastRoamingEnabled",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub fast_roaming_enabled: Option<bool>,
    #[serde(
        rename = "groupRekeyIntervalSeconds",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub group_rekey_interval_seconds: Option<i64>,
    #[serde(
        rename = "pmfMode",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub pmf_mode: WifiWpa2Wpa3EnterpriseSecurityConfigurationDetailPmfMode,
    #[serde(
        rename = "radiusConfiguration",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub radius_configuration: WifiEnterpriseRadiusConfiguration,
    #[serde(rename = "type", default, deserialize_with = "crate::core::or_default")]
    pub r#type: String,
    #[serde(
        rename = "wpa3FastRoamingEnabled",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub wpa3_fast_roaming_enabled: bool,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

impl Default for WifiWpa2Wpa3EnterpriseSecurityConfigurationDetail {
    fn default() -> Self {
        Self {
            coa_enabled: Default::default(),
            fast_roaming_enabled: Default::default(),
            group_rekey_interval_seconds: Default::default(),
            pmf_mode: Default::default(),
            radius_configuration: Default::default(),
            r#type: "WPA2_WPA3_ENTERPRISE".into(),
            wpa3_fast_roaming_enabled: Default::default(),
            extra: Map::new(),
        }
    }
}

crate::core::open_enum! {
    /// Known values. Newer ones are kept in `Unknown`.
    pub enum WifiWpa2Wpa3EnterpriseSecurityConfigurationDetailPmfMode {
        Required = "REQUIRED",
        Optional = "OPTIONAL",
    }
}

/// WifiWpa2Wpa3EnterpriseSecurityConfigurationOverview object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct WifiWpa2Wpa3EnterpriseSecurityConfigurationOverview {
    #[serde(rename = "type", default, deserialize_with = "crate::core::or_default")]
    pub r#type: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

impl Default for WifiWpa2Wpa3EnterpriseSecurityConfigurationOverview {
    fn default() -> Self {
        Self {
            r#type: "WPA2_WPA3_ENTERPRISE".into(),
            extra: Map::new(),
        }
    }
}

/// WifiWpa2Wpa3PersonalSecurityConfigurationDetail object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct WifiWpa2Wpa3PersonalSecurityConfigurationDetail {
    #[serde(
        rename = "fastRoamingEnabled",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub fast_roaming_enabled: Option<bool>,
    #[serde(
        rename = "groupRekeyIntervalSeconds",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub group_rekey_interval_seconds: Option<i64>,
    #[serde(
        rename = "passphrase",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub passphrase: String,
    #[serde(
        rename = "pmfMode",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub pmf_mode: WifiWpa2Wpa3PersonalSecurityConfigurationDetailPmfMode,
    #[serde(
        rename = "radiusConfiguration",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub radius_configuration: Option<WifiNonEnterpriseRadiusConfiguration>,
    #[serde(
        rename = "saeConfiguration",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub sae_configuration: WifiSaeConfiguration,
    #[serde(rename = "type", default, deserialize_with = "crate::core::or_default")]
    pub r#type: String,
    #[serde(
        rename = "wpa3FastRoamingEnabled",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub wpa3_fast_roaming_enabled: bool,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

impl Default for WifiWpa2Wpa3PersonalSecurityConfigurationDetail {
    fn default() -> Self {
        Self {
            fast_roaming_enabled: Default::default(),
            group_rekey_interval_seconds: Default::default(),
            passphrase: Default::default(),
            pmf_mode: Default::default(),
            radius_configuration: Default::default(),
            sae_configuration: Default::default(),
            r#type: "WPA2_WPA3_PERSONAL".into(),
            wpa3_fast_roaming_enabled: Default::default(),
            extra: Map::new(),
        }
    }
}

crate::core::open_enum! {
    /// Known values. Newer ones are kept in `Unknown`.
    pub enum WifiWpa2Wpa3PersonalSecurityConfigurationDetailPmfMode {
        Required = "REQUIRED",
        Optional = "OPTIONAL",
    }
}

/// WifiWpa2Wpa3PersonalSecurityConfigurationOverview object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct WifiWpa2Wpa3PersonalSecurityConfigurationOverview {
    #[serde(rename = "type", default, deserialize_with = "crate::core::or_default")]
    pub r#type: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

impl Default for WifiWpa2Wpa3PersonalSecurityConfigurationOverview {
    fn default() -> Self {
        Self {
            r#type: "WPA2_WPA3_PERSONAL".into(),
            extra: Map::new(),
        }
    }
}

/// WifiWpa3EnterpriseSecurityConfigurationDetail object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct WifiWpa3EnterpriseSecurityConfigurationDetail {
    #[serde(
        rename = "coaEnabled",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub coa_enabled: bool,
    #[serde(
        rename = "fastRoamingEnabled",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub fast_roaming_enabled: Option<bool>,
    #[serde(
        rename = "groupRekeyIntervalSeconds",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub group_rekey_interval_seconds: Option<i64>,
    #[serde(
        rename = "radiusConfiguration",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub radius_configuration: WifiEnterpriseRadiusConfiguration,
    #[serde(
        rename = "securityMode",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub security_mode: WifiWpa3EnterpriseSecurityConfigurationDetailSecurityMode,
    #[serde(rename = "type", default, deserialize_with = "crate::core::or_default")]
    pub r#type: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

impl Default for WifiWpa3EnterpriseSecurityConfigurationDetail {
    fn default() -> Self {
        Self {
            coa_enabled: Default::default(),
            fast_roaming_enabled: Default::default(),
            group_rekey_interval_seconds: Default::default(),
            radius_configuration: Default::default(),
            security_mode: Default::default(),
            r#type: "WPA3_ENTERPRISE".into(),
            extra: Map::new(),
        }
    }
}

crate::core::open_enum! {
    /// Known values. Newer ones are kept in `Unknown`.
    pub enum WifiWpa3EnterpriseSecurityConfigurationDetailSecurityMode {
        Default = "DEFAULT",
        HighSecurity192Bit = "HIGH_SECURITY_192_BIT",
    }
}

/// WifiWpa3EnterpriseSecurityConfigurationOverview object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct WifiWpa3EnterpriseSecurityConfigurationOverview {
    #[serde(rename = "type", default, deserialize_with = "crate::core::or_default")]
    pub r#type: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

impl Default for WifiWpa3EnterpriseSecurityConfigurationOverview {
    fn default() -> Self {
        Self {
            r#type: "WPA3_ENTERPRISE".into(),
            extra: Map::new(),
        }
    }
}

/// WifiWpa3PersonalSecurityConfigurationDetail object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct WifiWpa3PersonalSecurityConfigurationDetail {
    #[serde(
        rename = "fastRoamingEnabled",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub fast_roaming_enabled: Option<bool>,
    #[serde(
        rename = "groupRekeyIntervalSeconds",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub group_rekey_interval_seconds: Option<i64>,
    #[serde(
        rename = "passphrase",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub passphrase: String,
    #[serde(
        rename = "radiusConfiguration",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub radius_configuration: Option<WifiNonEnterpriseRadiusConfiguration>,
    #[serde(
        rename = "saeConfiguration",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub sae_configuration: WifiSaeConfiguration,
    #[serde(rename = "type", default, deserialize_with = "crate::core::or_default")]
    pub r#type: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

impl Default for WifiWpa3PersonalSecurityConfigurationDetail {
    fn default() -> Self {
        Self {
            fast_roaming_enabled: Default::default(),
            group_rekey_interval_seconds: Default::default(),
            passphrase: Default::default(),
            radius_configuration: Default::default(),
            sae_configuration: Default::default(),
            r#type: "WPA3_PERSONAL".into(),
            extra: Map::new(),
        }
    }
}

/// WifiWpa3PersonalSecurityConfigurationOverview object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct WifiWpa3PersonalSecurityConfigurationOverview {
    #[serde(rename = "type", default, deserialize_with = "crate::core::or_default")]
    pub r#type: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

impl Default for WifiWpa3PersonalSecurityConfigurationOverview {
    fn default() -> Self {
        Self {
            r#type: "WPA3_PERSONAL".into(),
            extra: Map::new(),
        }
    }
}

/// WiredClientDetails object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct WiredClientDetails {
    #[serde(
        rename = "access",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub access: LocalClientAccessDetails,
    #[serde(
        rename = "connectedAt",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub connected_at: Option<String>,
    #[serde(rename = "id", default, deserialize_with = "crate::core::or_default")]
    pub id: String,
    #[serde(rename = "ipAddress", default, skip_serializing_if = "Option::is_none")]
    pub ip_address: Option<String>,
    #[serde(
        rename = "macAddress",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub mac_address: String,
    #[serde(rename = "name", default, deserialize_with = "crate::core::or_default")]
    pub name: String,
    #[serde(rename = "type", default, deserialize_with = "crate::core::or_default")]
    pub r#type: String,
    #[serde(
        rename = "uplinkDeviceId",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub uplink_device_id: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

impl Default for WiredClientDetails {
    fn default() -> Self {
        Self {
            access: Default::default(),
            connected_at: Default::default(),
            id: Default::default(),
            ip_address: Default::default(),
            mac_address: Default::default(),
            name: Default::default(),
            r#type: "WIRED".into(),
            uplink_device_id: Default::default(),
            extra: Map::new(),
        }
    }
}

/// WiredClientOverview object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct WiredClientOverview {
    #[serde(
        rename = "access",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub access: LocalClientAccessOverview,
    #[serde(
        rename = "connectedAt",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub connected_at: Option<String>,
    #[serde(rename = "id", default, deserialize_with = "crate::core::or_default")]
    pub id: String,
    #[serde(rename = "ipAddress", default, skip_serializing_if = "Option::is_none")]
    pub ip_address: Option<String>,
    #[serde(
        rename = "macAddress",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub mac_address: String,
    #[serde(rename = "name", default, deserialize_with = "crate::core::or_default")]
    pub name: String,
    #[serde(rename = "type", default, deserialize_with = "crate::core::or_default")]
    pub r#type: String,
    #[serde(
        rename = "uplinkDeviceId",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub uplink_device_id: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

impl Default for WiredClientOverview {
    fn default() -> Self {
        Self {
            access: Default::default(),
            connected_at: Default::default(),
            id: Default::default(),
            ip_address: Default::default(),
            mac_address: Default::default(),
            name: Default::default(),
            r#type: "WIRED".into(),
            uplink_device_id: Default::default(),
            extra: Map::new(),
        }
    }
}

/// WireguardServerOverview object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct WireguardServerOverview {
    #[serde(
        rename = "enabled",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub enabled: bool,
    #[serde(rename = "id", default, deserialize_with = "crate::core::or_default")]
    pub id: String,
    #[serde(
        rename = "metadata",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub metadata: UserDefinedOrDerivedEntityMetadata,
    #[serde(rename = "name", default, deserialize_with = "crate::core::or_default")]
    pub name: String,
    #[serde(rename = "type", default, deserialize_with = "crate::core::or_default")]
    pub r#type: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

impl Default for WireguardServerOverview {
    fn default() -> Self {
        Self {
            enabled: Default::default(),
            id: Default::default(),
            metadata: Default::default(),
            name: Default::default(),
            r#type: "WIREGUARD".into(),
            extra: Map::new(),
        }
    }
}

/// WirelessClientDetails object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct WirelessClientDetails {
    #[serde(
        rename = "access",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub access: LocalClientAccessDetails,
    #[serde(
        rename = "connectedAt",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub connected_at: Option<String>,
    #[serde(rename = "id", default, deserialize_with = "crate::core::or_default")]
    pub id: String,
    #[serde(rename = "ipAddress", default, skip_serializing_if = "Option::is_none")]
    pub ip_address: Option<String>,
    #[serde(
        rename = "macAddress",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub mac_address: String,
    #[serde(rename = "name", default, deserialize_with = "crate::core::or_default")]
    pub name: String,
    #[serde(rename = "type", default, deserialize_with = "crate::core::or_default")]
    pub r#type: String,
    #[serde(
        rename = "uplinkDeviceId",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub uplink_device_id: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

impl Default for WirelessClientDetails {
    fn default() -> Self {
        Self {
            access: Default::default(),
            connected_at: Default::default(),
            id: Default::default(),
            ip_address: Default::default(),
            mac_address: Default::default(),
            name: Default::default(),
            r#type: "WIRELESS".into(),
            uplink_device_id: Default::default(),
            extra: Map::new(),
        }
    }
}

/// WirelessClientOverview object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct WirelessClientOverview {
    #[serde(
        rename = "access",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub access: LocalClientAccessOverview,
    #[serde(
        rename = "connectedAt",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub connected_at: Option<String>,
    #[serde(rename = "id", default, deserialize_with = "crate::core::or_default")]
    pub id: String,
    #[serde(rename = "ipAddress", default, skip_serializing_if = "Option::is_none")]
    pub ip_address: Option<String>,
    #[serde(
        rename = "macAddress",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub mac_address: String,
    #[serde(rename = "name", default, deserialize_with = "crate::core::or_default")]
    pub name: String,
    #[serde(rename = "type", default, deserialize_with = "crate::core::or_default")]
    pub r#type: String,
    #[serde(
        rename = "uplinkDeviceId",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub uplink_device_id: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

impl Default for WirelessClientOverview {
    fn default() -> Self {
        Self {
            access: Default::default(),
            connected_at: Default::default(),
            id: Default::default(),
            ip_address: Default::default(),
            mac_address: Default::default(),
            name: Default::default(),
            r#type: "WIRELESS".into(),
            uplink_device_id: Default::default(),
            extra: Map::new(),
        }
    }
}

/// WirelessRadioOverview object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct WirelessRadioOverview {
    #[serde(rename = "channel", default, skip_serializing_if = "Option::is_none")]
    pub channel: Option<i64>,
    #[serde(
        rename = "channelWidthMHz",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub channel_width_m_hz: i64,
    #[serde(
        rename = "frequencyGHz",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub frequency_g_hz: f64,
    #[serde(
        rename = "txPowerMode",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub tx_power_mode: WirelessRadioOverviewTxPowerMode,
    #[serde(
        rename = "wlanStandard",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub wlan_standard: WirelessRadioOverviewWlanStandard,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

crate::core::open_enum! {
    /// Known values. Newer ones are kept in `Unknown`.
    pub enum WirelessRadioOverviewTxPowerMode {
        Auto = "AUTO",
        Low = "LOW",
        Medium = "MEDIUM",
        High = "HIGH",
        Custom = "CUSTOM",
        Disabled = "DISABLED",
    }
}

crate::core::open_enum! {
    /// Known values. Newer ones are kept in `Unknown`.
    pub enum WirelessRadioOverviewWlanStandard {
        N80211a = "802.11a",
        N80211b = "802.11b",
        N80211g = "802.11g",
        N80211n = "802.11n",
        N80211ac = "802.11ac",
        N80211ax = "802.11ax",
        N80211be = "802.11be",
        N80211ah = "802.11ah",
    }
}

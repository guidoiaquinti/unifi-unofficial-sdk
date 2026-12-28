// Code generated from the official UniFi Protect API v7.4.119. DO NOT EDIT.

use std::collections::BTreeMap;

use serde::{Deserialize, Serialize};
use serde_json::{Map, Value};

/// The contract version this module was generated from.
pub const API_VERSION: &str = "v7.4.119";

/// AlarmHubBatteryConnectedEvent object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct AlarmHubBatteryConnectedEvent {
    #[serde(
        rename = "device",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub device: String,
    #[serde(
        rename = "end",
        default,
        skip_serializing_if = "Option::is_none",
        deserialize_with = "crate::core::present"
    )]
    pub end: Option<Option<f64>>,
    #[serde(rename = "id", default, deserialize_with = "crate::core::or_default")]
    pub id: String,
    #[serde(
        rename = "modelKey",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub model_key: String,
    #[serde(
        rename = "start",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub start: f64,
    #[serde(rename = "type", default, deserialize_with = "crate::core::or_default")]
    pub r#type: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

impl Default for AlarmHubBatteryConnectedEvent {
    fn default() -> Self {
        Self {
            device: Default::default(),
            end: Default::default(),
            id: Default::default(),
            model_key: "event".into(),
            start: Default::default(),
            r#type: "alarmHubBatteryConnected".into(),
            extra: Map::new(),
        }
    }
}

/// AlarmHubBatteryLowEvent object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct AlarmHubBatteryLowEvent {
    #[serde(
        rename = "device",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub device: String,
    #[serde(
        rename = "end",
        default,
        skip_serializing_if = "Option::is_none",
        deserialize_with = "crate::core::present"
    )]
    pub end: Option<Option<f64>>,
    #[serde(rename = "id", default, deserialize_with = "crate::core::or_default")]
    pub id: String,
    #[serde(
        rename = "modelKey",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub model_key: String,
    #[serde(
        rename = "start",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub start: f64,
    #[serde(rename = "type", default, deserialize_with = "crate::core::or_default")]
    pub r#type: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

impl Default for AlarmHubBatteryLowEvent {
    fn default() -> Self {
        Self {
            device: Default::default(),
            end: Default::default(),
            id: Default::default(),
            model_key: "event".into(),
            start: Default::default(),
            r#type: "alarmHubBatteryLow".into(),
            extra: Map::new(),
        }
    }
}

/// AlarmHubButtonPressEvent object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct AlarmHubButtonPressEvent {
    #[serde(
        rename = "device",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub device: String,
    #[serde(
        rename = "end",
        default,
        skip_serializing_if = "Option::is_none",
        deserialize_with = "crate::core::present"
    )]
    pub end: Option<Option<f64>>,
    #[serde(rename = "id", default, deserialize_with = "crate::core::or_default")]
    pub id: String,
    #[serde(rename = "metadata", default, skip_serializing_if = "Option::is_none")]
    pub metadata: Option<AlarmHubButtonPressEventMetadata>,
    #[serde(
        rename = "modelKey",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub model_key: String,
    #[serde(
        rename = "start",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub start: f64,
    #[serde(rename = "type", default, deserialize_with = "crate::core::or_default")]
    pub r#type: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

impl Default for AlarmHubButtonPressEvent {
    fn default() -> Self {
        Self {
            device: Default::default(),
            end: Default::default(),
            id: Default::default(),
            metadata: Default::default(),
            model_key: "event".into(),
            start: Default::default(),
            r#type: "alarmHubButtonPress".into(),
            extra: Map::new(),
        }
    }
}

/// AlarmHubButtonPressEventMetadata object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct AlarmHubButtonPressEventMetadata {
    #[serde(
        rename = "alarmType",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub alarm_type: AlarmHubButtonPressEventMetadataAlarmType,
    #[serde(
        rename = "button",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub button: AlarmHubButtonPressEventMetadataButton,
    #[serde(
        rename = "deviceId",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub device_id: AlarmHubButtonPressEventMetadataDeviceId,
    #[serde(
        rename = "deviceName",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub device_name: AlarmHubButtonPressEventMetadataDeviceName,
    #[serde(rename = "pin", default, deserialize_with = "crate::core::or_default")]
    pub pin: AlarmHubButtonPressEventMetadataPin,
    #[serde(
        rename = "status",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub status: AlarmHubButtonPressEventMetadataStatus,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// AlarmHubButtonPressEventMetadataAlarmType object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct AlarmHubButtonPressEventMetadataAlarmType {
    #[serde(rename = "text", default, deserialize_with = "crate::core::or_default")]
    pub text: AlarmHubButtonPressEventMetadataAlarmTypeText,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

crate::core::open_enum! {
    /// Known values. Newer ones are kept in `Unknown`.
    pub enum AlarmHubButtonPressEventMetadataAlarmTypeText {
        Smoke = "smoke",
        Co = "CO",
        GlassBreak = "glassBreak",
        SensorButtonPress = "sensorButtonPress",
        Tamper = "tamper",
        Short = "short",
        Cut = "cut",
    }
}

/// AlarmHubButtonPressEventMetadataButton object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct AlarmHubButtonPressEventMetadataButton {
    #[serde(rename = "text", default, deserialize_with = "crate::core::or_default")]
    pub text: AlarmHubButtonPressEventMetadataButtonText,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

crate::core::open_enum! {
    /// Known values. Newer ones are kept in `Unknown`.
    pub enum AlarmHubButtonPressEventMetadataButtonText {
        Function = "function",
        AlarmHubButton = "alarmHubButton",
        Arm = "arm",
        Disarm = "disarm",
        Night = "night",
        Panic = "panic",
        Left = "left",
        Right = "right",
        Input1 = "input1",
        Input2 = "input2",
        Main = "main",
    }
}

/// AlarmHubButtonPressEventMetadataDeviceId object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct AlarmHubButtonPressEventMetadataDeviceId {
    #[serde(rename = "text", default, deserialize_with = "crate::core::or_default")]
    pub text: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// AlarmHubButtonPressEventMetadataDeviceName object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct AlarmHubButtonPressEventMetadataDeviceName {
    #[serde(rename = "text", default, deserialize_with = "crate::core::or_default")]
    pub text: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// AlarmHubButtonPressEventMetadataPin object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct AlarmHubButtonPressEventMetadataPin {
    #[serde(rename = "text", default, deserialize_with = "crate::core::or_default")]
    pub text: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// AlarmHubButtonPressEventMetadataStatus object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct AlarmHubButtonPressEventMetadataStatus {
    #[serde(rename = "text", default, deserialize_with = "crate::core::or_default")]
    pub text: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// AlarmHubDeviceTamperEvent object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct AlarmHubDeviceTamperEvent {
    #[serde(
        rename = "device",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub device: String,
    #[serde(
        rename = "end",
        default,
        skip_serializing_if = "Option::is_none",
        deserialize_with = "crate::core::present"
    )]
    pub end: Option<Option<f64>>,
    #[serde(rename = "id", default, deserialize_with = "crate::core::or_default")]
    pub id: String,
    #[serde(rename = "metadata", default, skip_serializing_if = "Option::is_none")]
    pub metadata: Option<AlarmHubDeviceTamperEventMetadata>,
    #[serde(
        rename = "modelKey",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub model_key: String,
    #[serde(
        rename = "start",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub start: f64,
    #[serde(rename = "type", default, deserialize_with = "crate::core::or_default")]
    pub r#type: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

impl Default for AlarmHubDeviceTamperEvent {
    fn default() -> Self {
        Self {
            device: Default::default(),
            end: Default::default(),
            id: Default::default(),
            metadata: Default::default(),
            model_key: "event".into(),
            start: Default::default(),
            r#type: "alarmHubDeviceTamper".into(),
            extra: Map::new(),
        }
    }
}

/// AlarmHubDeviceTamperEventMetadata object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct AlarmHubDeviceTamperEventMetadata {
    #[serde(
        rename = "deviceId",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub device_id: AlarmHubDeviceTamperEventMetadataDeviceId,
    #[serde(
        rename = "deviceName",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub device_name: Option<AlarmHubDeviceTamperEventMetadataDeviceName>,
    #[serde(
        rename = "status",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub status: AlarmHubDeviceTamperEventMetadataStatus,
    #[serde(rename = "userName", default, skip_serializing_if = "Option::is_none")]
    pub user_name: Option<String>,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// AlarmHubDeviceTamperEventMetadataDeviceId object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct AlarmHubDeviceTamperEventMetadataDeviceId {
    #[serde(rename = "text", default, deserialize_with = "crate::core::or_default")]
    pub text: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// AlarmHubDeviceTamperEventMetadataDeviceName object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct AlarmHubDeviceTamperEventMetadataDeviceName {
    #[serde(rename = "text", default, deserialize_with = "crate::core::or_default")]
    pub text: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// AlarmHubDeviceTamperEventMetadataStatus object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct AlarmHubDeviceTamperEventMetadataStatus {
    #[serde(rename = "text", default, deserialize_with = "crate::core::or_default")]
    pub text: AlarmHubDeviceTamperEventMetadataStatusText,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

crate::core::open_enum! {
    /// Known values. Newer ones are kept in `Unknown`.
    pub enum AlarmHubDeviceTamperEventMetadataStatusText {
        Tampered = "tampered",
        Restored = "restored",
    }
}

/// AlarmHubEntryClosedEvent object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct AlarmHubEntryClosedEvent {
    #[serde(
        rename = "device",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub device: String,
    #[serde(
        rename = "end",
        default,
        skip_serializing_if = "Option::is_none",
        deserialize_with = "crate::core::present"
    )]
    pub end: Option<Option<f64>>,
    #[serde(rename = "id", default, deserialize_with = "crate::core::or_default")]
    pub id: String,
    #[serde(rename = "metadata", default, skip_serializing_if = "Option::is_none")]
    pub metadata: Option<AlarmHubEntryClosedEventMetadata>,
    #[serde(
        rename = "modelKey",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub model_key: String,
    #[serde(
        rename = "start",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub start: f64,
    #[serde(rename = "type", default, deserialize_with = "crate::core::or_default")]
    pub r#type: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

impl Default for AlarmHubEntryClosedEvent {
    fn default() -> Self {
        Self {
            device: Default::default(),
            end: Default::default(),
            id: Default::default(),
            metadata: Default::default(),
            model_key: "event".into(),
            start: Default::default(),
            r#type: "alarmHubEntryClosed".into(),
            extra: Map::new(),
        }
    }
}

/// AlarmHubEntryClosedEventMetadata object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct AlarmHubEntryClosedEventMetadata {
    #[serde(
        rename = "deviceId",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub device_id: AlarmHubEntryClosedEventMetadataDeviceId,
    #[serde(
        rename = "deviceName",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub device_name: AlarmHubEntryClosedEventMetadataDeviceName,
    #[serde(rename = "pin", default, deserialize_with = "crate::core::or_default")]
    pub pin: AlarmHubEntryClosedEventMetadataPin,
    #[serde(
        rename = "status",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub status: AlarmHubEntryClosedEventMetadataStatus,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// AlarmHubEntryClosedEventMetadataDeviceId object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct AlarmHubEntryClosedEventMetadataDeviceId {
    #[serde(rename = "text", default, deserialize_with = "crate::core::or_default")]
    pub text: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// AlarmHubEntryClosedEventMetadataDeviceName object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct AlarmHubEntryClosedEventMetadataDeviceName {
    #[serde(rename = "text", default, deserialize_with = "crate::core::or_default")]
    pub text: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// AlarmHubEntryClosedEventMetadataPin object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct AlarmHubEntryClosedEventMetadataPin {
    #[serde(rename = "text", default, deserialize_with = "crate::core::or_default")]
    pub text: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// AlarmHubEntryClosedEventMetadataStatus object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct AlarmHubEntryClosedEventMetadataStatus {
    #[serde(rename = "text", default, deserialize_with = "crate::core::or_default")]
    pub text: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// AlarmHubEntryOpenedEvent object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct AlarmHubEntryOpenedEvent {
    #[serde(
        rename = "device",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub device: String,
    #[serde(
        rename = "end",
        default,
        skip_serializing_if = "Option::is_none",
        deserialize_with = "crate::core::present"
    )]
    pub end: Option<Option<f64>>,
    #[serde(rename = "id", default, deserialize_with = "crate::core::or_default")]
    pub id: String,
    #[serde(rename = "metadata", default, skip_serializing_if = "Option::is_none")]
    pub metadata: Option<AlarmHubEntryOpenedEventMetadata>,
    #[serde(
        rename = "modelKey",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub model_key: String,
    #[serde(
        rename = "start",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub start: f64,
    #[serde(rename = "type", default, deserialize_with = "crate::core::or_default")]
    pub r#type: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

impl Default for AlarmHubEntryOpenedEvent {
    fn default() -> Self {
        Self {
            device: Default::default(),
            end: Default::default(),
            id: Default::default(),
            metadata: Default::default(),
            model_key: "event".into(),
            start: Default::default(),
            r#type: "alarmHubEntryOpened".into(),
            extra: Map::new(),
        }
    }
}

/// AlarmHubEntryOpenedEventMetadata object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct AlarmHubEntryOpenedEventMetadata {
    #[serde(
        rename = "deviceId",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub device_id: AlarmHubEntryOpenedEventMetadataDeviceId,
    #[serde(
        rename = "deviceName",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub device_name: AlarmHubEntryOpenedEventMetadataDeviceName,
    #[serde(rename = "pin", default, deserialize_with = "crate::core::or_default")]
    pub pin: AlarmHubEntryOpenedEventMetadataPin,
    #[serde(
        rename = "status",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub status: AlarmHubEntryOpenedEventMetadataStatus,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// AlarmHubEntryOpenedEventMetadataDeviceId object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct AlarmHubEntryOpenedEventMetadataDeviceId {
    #[serde(rename = "text", default, deserialize_with = "crate::core::or_default")]
    pub text: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// AlarmHubEntryOpenedEventMetadataDeviceName object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct AlarmHubEntryOpenedEventMetadataDeviceName {
    #[serde(rename = "text", default, deserialize_with = "crate::core::or_default")]
    pub text: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// AlarmHubEntryOpenedEventMetadataPin object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct AlarmHubEntryOpenedEventMetadataPin {
    #[serde(rename = "text", default, deserialize_with = "crate::core::or_default")]
    pub text: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// AlarmHubEntryOpenedEventMetadataStatus object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct AlarmHubEntryOpenedEventMetadataStatus {
    #[serde(rename = "text", default, deserialize_with = "crate::core::or_default")]
    pub text: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// AlarmHubGlassBreakEvent object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct AlarmHubGlassBreakEvent {
    #[serde(
        rename = "device",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub device: String,
    #[serde(
        rename = "end",
        default,
        skip_serializing_if = "Option::is_none",
        deserialize_with = "crate::core::present"
    )]
    pub end: Option<Option<f64>>,
    #[serde(rename = "id", default, deserialize_with = "crate::core::or_default")]
    pub id: String,
    #[serde(rename = "metadata", default, skip_serializing_if = "Option::is_none")]
    pub metadata: Option<AlarmHubGlassBreakEventMetadata>,
    #[serde(
        rename = "modelKey",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub model_key: String,
    #[serde(
        rename = "start",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub start: f64,
    #[serde(rename = "type", default, deserialize_with = "crate::core::or_default")]
    pub r#type: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

impl Default for AlarmHubGlassBreakEvent {
    fn default() -> Self {
        Self {
            device: Default::default(),
            end: Default::default(),
            id: Default::default(),
            metadata: Default::default(),
            model_key: "event".into(),
            start: Default::default(),
            r#type: "alarmHubGlassBreak".into(),
            extra: Map::new(),
        }
    }
}

/// AlarmHubGlassBreakEventMetadata object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct AlarmHubGlassBreakEventMetadata {
    #[serde(
        rename = "alarmType",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub alarm_type: AlarmHubGlassBreakEventMetadataAlarmType,
    #[serde(
        rename = "deviceId",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub device_id: AlarmHubGlassBreakEventMetadataDeviceId,
    #[serde(
        rename = "deviceName",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub device_name: AlarmHubGlassBreakEventMetadataDeviceName,
    #[serde(rename = "pin", default, deserialize_with = "crate::core::or_default")]
    pub pin: AlarmHubGlassBreakEventMetadataPin,
    #[serde(
        rename = "status",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub status: AlarmHubGlassBreakEventMetadataStatus,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// AlarmHubGlassBreakEventMetadataAlarmType object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct AlarmHubGlassBreakEventMetadataAlarmType {
    #[serde(rename = "text", default, deserialize_with = "crate::core::or_default")]
    pub text: AlarmHubGlassBreakEventMetadataAlarmTypeText,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

crate::core::open_enum! {
    /// Known values. Newer ones are kept in `Unknown`.
    pub enum AlarmHubGlassBreakEventMetadataAlarmTypeText {
        Smoke = "smoke",
        Co = "CO",
        GlassBreak = "glassBreak",
        SensorButtonPress = "sensorButtonPress",
        Tamper = "tamper",
        Short = "short",
        Cut = "cut",
    }
}

/// AlarmHubGlassBreakEventMetadataDeviceId object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct AlarmHubGlassBreakEventMetadataDeviceId {
    #[serde(rename = "text", default, deserialize_with = "crate::core::or_default")]
    pub text: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// AlarmHubGlassBreakEventMetadataDeviceName object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct AlarmHubGlassBreakEventMetadataDeviceName {
    #[serde(rename = "text", default, deserialize_with = "crate::core::or_default")]
    pub text: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// AlarmHubGlassBreakEventMetadataPin object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct AlarmHubGlassBreakEventMetadataPin {
    #[serde(rename = "text", default, deserialize_with = "crate::core::or_default")]
    pub text: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// AlarmHubGlassBreakEventMetadataStatus object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct AlarmHubGlassBreakEventMetadataStatus {
    #[serde(rename = "text", default, deserialize_with = "crate::core::or_default")]
    pub text: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// AlarmHubMotionEvent object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct AlarmHubMotionEvent {
    #[serde(
        rename = "device",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub device: String,
    #[serde(
        rename = "end",
        default,
        skip_serializing_if = "Option::is_none",
        deserialize_with = "crate::core::present"
    )]
    pub end: Option<Option<f64>>,
    #[serde(rename = "id", default, deserialize_with = "crate::core::or_default")]
    pub id: String,
    #[serde(rename = "metadata", default, skip_serializing_if = "Option::is_none")]
    pub metadata: Option<AlarmHubMotionEventMetadata>,
    #[serde(
        rename = "modelKey",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub model_key: String,
    #[serde(
        rename = "start",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub start: f64,
    #[serde(rename = "type", default, deserialize_with = "crate::core::or_default")]
    pub r#type: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

impl Default for AlarmHubMotionEvent {
    fn default() -> Self {
        Self {
            device: Default::default(),
            end: Default::default(),
            id: Default::default(),
            metadata: Default::default(),
            model_key: "event".into(),
            start: Default::default(),
            r#type: "alarmHubMotion".into(),
            extra: Map::new(),
        }
    }
}

/// AlarmHubMotionEventMetadata object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct AlarmHubMotionEventMetadata {
    #[serde(
        rename = "deviceId",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub device_id: AlarmHubMotionEventMetadataDeviceId,
    #[serde(
        rename = "deviceName",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub device_name: AlarmHubMotionEventMetadataDeviceName,
    #[serde(rename = "pin", default, deserialize_with = "crate::core::or_default")]
    pub pin: AlarmHubMotionEventMetadataPin,
    #[serde(
        rename = "status",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub status: AlarmHubMotionEventMetadataStatus,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// AlarmHubMotionEventMetadataDeviceId object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct AlarmHubMotionEventMetadataDeviceId {
    #[serde(rename = "text", default, deserialize_with = "crate::core::or_default")]
    pub text: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// AlarmHubMotionEventMetadataDeviceName object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct AlarmHubMotionEventMetadataDeviceName {
    #[serde(rename = "text", default, deserialize_with = "crate::core::or_default")]
    pub text: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// AlarmHubMotionEventMetadataPin object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct AlarmHubMotionEventMetadataPin {
    #[serde(rename = "text", default, deserialize_with = "crate::core::or_default")]
    pub text: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// AlarmHubMotionEventMetadataStatus object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct AlarmHubMotionEventMetadataStatus {
    #[serde(rename = "text", default, deserialize_with = "crate::core::or_default")]
    pub text: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// AlarmHubRelaySwitchedEvent object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct AlarmHubRelaySwitchedEvent {
    #[serde(
        rename = "device",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub device: String,
    #[serde(
        rename = "end",
        default,
        skip_serializing_if = "Option::is_none",
        deserialize_with = "crate::core::present"
    )]
    pub end: Option<Option<f64>>,
    #[serde(rename = "id", default, deserialize_with = "crate::core::or_default")]
    pub id: String,
    #[serde(
        rename = "modelKey",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub model_key: String,
    #[serde(
        rename = "start",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub start: f64,
    #[serde(rename = "type", default, deserialize_with = "crate::core::or_default")]
    pub r#type: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

impl Default for AlarmHubRelaySwitchedEvent {
    fn default() -> Self {
        Self {
            device: Default::default(),
            end: Default::default(),
            id: Default::default(),
            model_key: "event".into(),
            start: Default::default(),
            r#type: "alarmHubRelaySwitched".into(),
            extra: Map::new(),
        }
    }
}

/// AlarmHubSmokeEvent object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct AlarmHubSmokeEvent {
    #[serde(
        rename = "device",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub device: String,
    #[serde(
        rename = "end",
        default,
        skip_serializing_if = "Option::is_none",
        deserialize_with = "crate::core::present"
    )]
    pub end: Option<Option<f64>>,
    #[serde(rename = "id", default, deserialize_with = "crate::core::or_default")]
    pub id: String,
    #[serde(rename = "metadata", default, skip_serializing_if = "Option::is_none")]
    pub metadata: Option<AlarmHubSmokeEventMetadata>,
    #[serde(
        rename = "modelKey",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub model_key: String,
    #[serde(
        rename = "start",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub start: f64,
    #[serde(rename = "type", default, deserialize_with = "crate::core::or_default")]
    pub r#type: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

impl Default for AlarmHubSmokeEvent {
    fn default() -> Self {
        Self {
            device: Default::default(),
            end: Default::default(),
            id: Default::default(),
            metadata: Default::default(),
            model_key: "event".into(),
            start: Default::default(),
            r#type: "alarmHubSmoke".into(),
            extra: Map::new(),
        }
    }
}

/// AlarmHubSmokeEventMetadata object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct AlarmHubSmokeEventMetadata {
    #[serde(
        rename = "alarmType",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub alarm_type: AlarmHubSmokeEventMetadataAlarmType,
    #[serde(
        rename = "deviceId",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub device_id: AlarmHubSmokeEventMetadataDeviceId,
    #[serde(
        rename = "deviceName",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub device_name: AlarmHubSmokeEventMetadataDeviceName,
    #[serde(rename = "pin", default, deserialize_with = "crate::core::or_default")]
    pub pin: AlarmHubSmokeEventMetadataPin,
    #[serde(
        rename = "status",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub status: AlarmHubSmokeEventMetadataStatus,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// AlarmHubSmokeEventMetadataAlarmType object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct AlarmHubSmokeEventMetadataAlarmType {
    #[serde(rename = "text", default, deserialize_with = "crate::core::or_default")]
    pub text: AlarmHubSmokeEventMetadataAlarmTypeText,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

crate::core::open_enum! {
    /// Known values. Newer ones are kept in `Unknown`.
    pub enum AlarmHubSmokeEventMetadataAlarmTypeText {
        Smoke = "smoke",
        Co = "CO",
        GlassBreak = "glassBreak",
        SensorButtonPress = "sensorButtonPress",
        Tamper = "tamper",
        Short = "short",
        Cut = "cut",
    }
}

/// AlarmHubSmokeEventMetadataDeviceId object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct AlarmHubSmokeEventMetadataDeviceId {
    #[serde(rename = "text", default, deserialize_with = "crate::core::or_default")]
    pub text: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// AlarmHubSmokeEventMetadataDeviceName object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct AlarmHubSmokeEventMetadataDeviceName {
    #[serde(rename = "text", default, deserialize_with = "crate::core::or_default")]
    pub text: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// AlarmHubSmokeEventMetadataPin object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct AlarmHubSmokeEventMetadataPin {
    #[serde(rename = "text", default, deserialize_with = "crate::core::or_default")]
    pub text: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// AlarmHubSmokeEventMetadataStatus object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct AlarmHubSmokeEventMetadataStatus {
    #[serde(rename = "text", default, deserialize_with = "crate::core::or_default")]
    pub text: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// AlarmHubStatus object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct AlarmHubStatus {
    #[serde(
        rename = "armed",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub armed: AlarmHubStatusArmed,
    #[serde(
        rename = "auxiliaryPowerTerminalStatus",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub auxiliary_power_terminal_status:
        Option<BTreeMap<String, AlarmHubStatusAuxiliaryPowerTerminalStatusValue>>,
    #[serde(rename = "battery", default, skip_serializing_if = "Option::is_none")]
    pub battery: Option<AlarmHubStatusBattery>,
    #[serde(
        rename = "buckboost",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub buckboost: AlarmHubStatusBuckboost,
    #[serde(rename = "connector", default, skip_serializing_if = "Option::is_none")]
    pub connector: Option<AlarmHubStatusConnector>,
    #[serde(rename = "cover", default, skip_serializing_if = "Option::is_none")]
    pub cover: Option<AlarmHubStatusCover>,
    #[serde(
        rename = "currentMeterChannelStatus",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub current_meter_channel_status:
        BTreeMap<String, AlarmHubStatusCurrentMeterChannelStatusValue>,
    #[serde(
        rename = "currentMeterStatus",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub current_meter_status: BTreeMap<String, AlarmHubStatusCurrentMeterStatusValue>,
    #[serde(
        rename = "deviceTamperStatus",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub device_tamper_status: Option<AlarmHubStatusDeviceTamperStatus>,
    #[serde(
        rename = "emergencyTerminalStatus",
        default,
        skip_serializing_if = "Option::is_none",
        deserialize_with = "crate::core::present"
    )]
    pub emergency_terminal_status: Option<Option<AlarmHubStatusEmergencyTerminalStatus>>,
    #[serde(
        rename = "input",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub input: BTreeMap<String, AlarmHubStatusInputValue>,
    #[serde(
        rename = "inputPower",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub input_power: Option<AlarmHubStatusInputPower>,
    #[serde(
        rename = "inputTerminalStatus",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub input_terminal_status: Option<BTreeMap<String, AlarmHubStatusInputTerminalStatusValue>>,
    #[serde(
        rename = "output",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub output: BTreeMap<String, AlarmHubStatusOutputValue>,
    #[serde(
        rename = "outputTerminalStatus",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub output_terminal_status: Option<BTreeMap<String, AlarmHubStatusOutputTerminalStatusValue>>,
    #[serde(rename = "poeout", default, skip_serializing_if = "Option::is_none")]
    pub poeout: Option<AlarmHubStatusPoeout>,
    #[serde(
        rename = "powerMeter",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub power_meter: BTreeMap<String, AlarmHubStatusPowerMeterValue>,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

crate::core::open_enum! {
    /// Known values. Newer ones are kept in `Unknown`.
    pub enum AlarmHubStatusArmed {
        On = "on",
        Off = "off",
    }
}

/// AlarmHubStatusAuxiliaryPowerTerminalStatusValue object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct AlarmHubStatusAuxiliaryPowerTerminalStatusValue {
    #[serde(rename = "currentMa", default, skip_serializing_if = "Option::is_none")]
    pub current_ma: Option<f64>,
    #[serde(
        rename = "loadPercent",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub load_percent: Option<f64>,
    #[serde(
        rename = "minusPinStatus",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub minus_pin_status: AlarmHubStatusAuxiliaryPowerTerminalStatusValueMinusPinStatus,
    #[serde(
        rename = "plusPinStatus",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub plus_pin_status: AlarmHubStatusAuxiliaryPowerTerminalStatusValuePlusPinStatus,
    #[serde(
        rename = "status",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub status: AlarmHubStatusAuxiliaryPowerTerminalStatusValueStatus,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

crate::core::open_enum! {
    /// Known values. Newer ones are kept in `Unknown`.
    pub enum AlarmHubStatusAuxiliaryPowerTerminalStatusValueMinusPinStatus {
        Disabled = "disabled",
        Idle = "idle",
        NotConnected = "not-connected",
        Tamper = "tamper",
        Triggered = "triggered",
        Cut = "cut",
        Short = "short",
    }
}

crate::core::open_enum! {
    /// Known values. Newer ones are kept in `Unknown`.
    pub enum AlarmHubStatusAuxiliaryPowerTerminalStatusValuePlusPinStatus {
        Disabled = "disabled",
        Idle = "idle",
        NotConnected = "not-connected",
        Tamper = "tamper",
        Triggered = "triggered",
        Cut = "cut",
        Short = "short",
    }
}

crate::core::open_enum! {
    /// Known values. Newer ones are kept in `Unknown`.
    pub enum AlarmHubStatusAuxiliaryPowerTerminalStatusValueStatus {
        NotConnected = "not-connected",
        PartiallyConnected = "partially-connected",
        Connected = "connected",
    }
}

/// AlarmHubStatusBattery object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct AlarmHubStatusBattery {
    #[serde(
        rename = "batteryStatus",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub battery_status: Option<AlarmHubStatusBatteryBatteryStatus>,
    #[serde(rename = "charging", default, skip_serializing_if = "Option::is_none")]
    pub charging: Option<AlarmHubStatusBatteryCharging>,
    #[serde(
        rename = "connection",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub connection: Option<AlarmHubStatusBatteryConnection>,
    #[serde(rename = "voltage", default, skip_serializing_if = "Option::is_none")]
    pub voltage: Option<f64>,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

crate::core::open_enum! {
    /// Known values. Newer ones are kept in `Unknown`.
    pub enum AlarmHubStatusBatteryBatteryStatus {
        Ok = "ok",
        Low = "low",
        Critical = "critical",
    }
}

crate::core::open_enum! {
    /// Known values. Newer ones are kept in `Unknown`.
    pub enum AlarmHubStatusBatteryCharging {
        On = "on",
        Off = "off",
    }
}

crate::core::open_enum! {
    /// Known values. Newer ones are kept in `Unknown`.
    pub enum AlarmHubStatusBatteryConnection {
        Connected = "connected",
        Disconnected = "disconnected",
    }
}

crate::core::open_enum! {
    /// Known values. Newer ones are kept in `Unknown`.
    pub enum AlarmHubStatusBuckboost {
        On = "on",
        Off = "off",
    }
}

/// AlarmHubStatusConnector object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct AlarmHubStatusConnector {
    #[serde(rename = "12v", default, skip_serializing_if = "Option::is_none")]
    pub n12v: Option<BTreeMap<String, AlarmHubStatusConnectorN12VValue>>,
    #[serde(rename = "battery", default, skip_serializing_if = "Option::is_none")]
    pub battery: Option<AlarmHubStatusConnectorBattery>,
    #[serde(rename = "emergency", default, skip_serializing_if = "Option::is_none")]
    pub emergency: Option<AlarmHubStatusConnectorEmergency>,
    #[serde(rename = "poeout", default, skip_serializing_if = "Option::is_none")]
    pub poeout: Option<AlarmHubStatusConnectorPoeout>,
    #[serde(rename = "relay", default, skip_serializing_if = "Option::is_none")]
    pub relay: Option<BTreeMap<String, AlarmHubStatusConnectorRelayValue>>,
    #[serde(rename = "tb", default, skip_serializing_if = "Option::is_none")]
    pub tb: Option<BTreeMap<String, AlarmHubStatusConnectorTbValue>>,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

crate::core::open_enum! {
    /// Known values. Newer ones are kept in `Unknown`.
    pub enum AlarmHubStatusConnectorBattery {
        Connected = "connected",
        Disconnected = "disconnected",
    }
}

/// AlarmHubStatusConnectorEmergency object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct AlarmHubStatusConnectorEmergency {
    #[serde(rename = "+", default, deserialize_with = "crate::core::or_default")]
    pub plus: AlarmHubStatusConnectorEmergencyPlus,
    #[serde(rename = "-", default, deserialize_with = "crate::core::or_default")]
    pub minus: AlarmHubStatusConnectorEmergencyMinus,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

crate::core::open_enum! {
    /// Known values. Newer ones are kept in `Unknown`.
    pub enum AlarmHubStatusConnectorEmergencyMinus {
        Connected = "connected",
        Disconnected = "disconnected",
    }
}

crate::core::open_enum! {
    /// Known values. Newer ones are kept in `Unknown`.
    pub enum AlarmHubStatusConnectorEmergencyPlus {
        Connected = "connected",
        Disconnected = "disconnected",
    }
}

/// AlarmHubStatusConnectorN12VValue object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct AlarmHubStatusConnectorN12VValue {
    #[serde(rename = "+", default, deserialize_with = "crate::core::or_default")]
    pub plus: AlarmHubStatusConnectorN12VValuePlus,
    #[serde(rename = "-", default, deserialize_with = "crate::core::or_default")]
    pub minus: AlarmHubStatusConnectorN12VValueMinus,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

crate::core::open_enum! {
    /// Known values. Newer ones are kept in `Unknown`.
    pub enum AlarmHubStatusConnectorN12VValueMinus {
        Connected = "connected",
        Disconnected = "disconnected",
    }
}

crate::core::open_enum! {
    /// Known values. Newer ones are kept in `Unknown`.
    pub enum AlarmHubStatusConnectorN12VValuePlus {
        Connected = "connected",
        Disconnected = "disconnected",
    }
}

crate::core::open_enum! {
    /// Known values. Newer ones are kept in `Unknown`.
    pub enum AlarmHubStatusConnectorPoeout {
        Connected = "connected",
        Disconnected = "disconnected",
    }
}

/// AlarmHubStatusConnectorRelayValue object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct AlarmHubStatusConnectorRelayValue {
    #[serde(rename = "com", default, deserialize_with = "crate::core::or_default")]
    pub com: AlarmHubStatusConnectorRelayValueCom,
    #[serde(rename = "nc", default, deserialize_with = "crate::core::or_default")]
    pub nc: AlarmHubStatusConnectorRelayValueNc,
    #[serde(rename = "no", default, deserialize_with = "crate::core::or_default")]
    pub no: AlarmHubStatusConnectorRelayValueNo,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

crate::core::open_enum! {
    /// Known values. Newer ones are kept in `Unknown`.
    pub enum AlarmHubStatusConnectorRelayValueCom {
        Connected = "connected",
        Disconnected = "disconnected",
    }
}

crate::core::open_enum! {
    /// Known values. Newer ones are kept in `Unknown`.
    pub enum AlarmHubStatusConnectorRelayValueNc {
        Connected = "connected",
        Disconnected = "disconnected",
    }
}

crate::core::open_enum! {
    /// Known values. Newer ones are kept in `Unknown`.
    pub enum AlarmHubStatusConnectorRelayValueNo {
        Connected = "connected",
        Disconnected = "disconnected",
    }
}

/// AlarmHubStatusConnectorTbValue object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct AlarmHubStatusConnectorTbValue {
    #[serde(rename = "+", default, deserialize_with = "crate::core::or_default")]
    pub plus: AlarmHubStatusConnectorTbValuePlus,
    #[serde(rename = "-", default, deserialize_with = "crate::core::or_default")]
    pub minus: AlarmHubStatusConnectorTbValueMinus,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

crate::core::open_enum! {
    /// Known values. Newer ones are kept in `Unknown`.
    pub enum AlarmHubStatusConnectorTbValueMinus {
        Connected = "connected",
        Disconnected = "disconnected",
    }
}

crate::core::open_enum! {
    /// Known values. Newer ones are kept in `Unknown`.
    pub enum AlarmHubStatusConnectorTbValuePlus {
        Connected = "connected",
        Disconnected = "disconnected",
    }
}

/// AlarmHubStatusCover object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct AlarmHubStatusCover {
    #[serde(rename = "distance", default, skip_serializing_if = "Option::is_none")]
    pub distance: Option<i64>,
    #[serde(rename = "status", default, skip_serializing_if = "Option::is_none")]
    pub status: Option<AlarmHubStatusCoverStatus>,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

crate::core::open_enum! {
    /// Known values. Newer ones are kept in `Unknown`.
    pub enum AlarmHubStatusCoverStatus {
        Open = "open",
        Close = "close",
    }
}

/// AlarmHubStatusCurrentMeterChannelStatusValue object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct AlarmHubStatusCurrentMeterChannelStatusValue {
    #[serde(
        rename = "criticalAlarm",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub critical_alarm: AlarmHubStatusCurrentMeterChannelStatusValueCriticalAlarm,
    #[serde(
        rename = "criticalThreshold",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub critical_threshold: f64,
    #[serde(
        rename = "value",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub value: f64,
    #[serde(
        rename = "warningAlarm",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub warning_alarm: AlarmHubStatusCurrentMeterChannelStatusValueWarningAlarm,
    #[serde(
        rename = "warningThreshold",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub warning_threshold: f64,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

crate::core::open_enum! {
    /// Known values. Newer ones are kept in `Unknown`.
    pub enum AlarmHubStatusCurrentMeterChannelStatusValueCriticalAlarm {
        Normal = "normal",
        Alert = "alert",
    }
}

crate::core::open_enum! {
    /// Known values. Newer ones are kept in `Unknown`.
    pub enum AlarmHubStatusCurrentMeterChannelStatusValueWarningAlarm {
        Normal = "normal",
        Alert = "alert",
    }
}

/// AlarmHubStatusCurrentMeterStatusValue object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct AlarmHubStatusCurrentMeterStatusValue {
    #[serde(
        rename = "critical",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub critical: AlarmHubStatusCurrentMeterStatusValueCritical,
    #[serde(
        rename = "efuse",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub efuse: AlarmHubStatusCurrentMeterStatusValueEfuse,
    #[serde(
        rename = "enable",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub enable: AlarmHubStatusCurrentMeterStatusValueEnable,
    #[serde(
        rename = "powerValid",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub power_valid: AlarmHubStatusCurrentMeterStatusValuePowerValid,
    #[serde(
        rename = "timingControl",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub timing_control: AlarmHubStatusCurrentMeterStatusValueTimingControl,
    #[serde(
        rename = "warning",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub warning: AlarmHubStatusCurrentMeterStatusValueWarning,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

crate::core::open_enum! {
    /// Known values. Newer ones are kept in `Unknown`.
    pub enum AlarmHubStatusCurrentMeterStatusValueCritical {
        Normal = "normal",
        Alert = "alert",
    }
}

crate::core::open_enum! {
    /// Known values. Newer ones are kept in `Unknown`.
    pub enum AlarmHubStatusCurrentMeterStatusValueEfuse {
        Normal = "normal",
        Warning = "warning",
        Fault = "fault",
    }
}

crate::core::open_enum! {
    /// Known values. Newer ones are kept in `Unknown`.
    pub enum AlarmHubStatusCurrentMeterStatusValueEnable {
        On = "on",
        Off = "off",
    }
}

crate::core::open_enum! {
    /// Known values. Newer ones are kept in `Unknown`.
    pub enum AlarmHubStatusCurrentMeterStatusValuePowerValid {
        Normal = "normal",
        Alert = "alert",
    }
}

crate::core::open_enum! {
    /// Known values. Newer ones are kept in `Unknown`.
    pub enum AlarmHubStatusCurrentMeterStatusValueTimingControl {
        Normal = "normal",
        Alert = "alert",
    }
}

crate::core::open_enum! {
    /// Known values. Newer ones are kept in `Unknown`.
    pub enum AlarmHubStatusCurrentMeterStatusValueWarning {
        Normal = "normal",
        Alert = "alert",
    }
}

crate::core::open_enum! {
    /// Known values. Newer ones are kept in `Unknown`.
    pub enum AlarmHubStatusDeviceTamperStatus {
        Tampered = "tampered",
        Restored = "restored",
    }
}

/// AlarmHubStatusEmergencyTerminalStatus object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct AlarmHubStatusEmergencyTerminalStatus {
    #[serde(
        rename = "idleSubState",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub idle_sub_state: Option<AlarmHubStatusEmergencyTerminalStatusIdleSubState>,
    #[serde(
        rename = "minusPinStatus",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub minus_pin_status: AlarmHubStatusEmergencyTerminalStatusMinusPinStatus,
    #[serde(
        rename = "plusPinStatus",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub plus_pin_status: AlarmHubStatusEmergencyTerminalStatusPlusPinStatus,
    #[serde(
        rename = "terminalStatus",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub terminal_status: AlarmHubStatusEmergencyTerminalStatusTerminalStatus,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

crate::core::open_enum! {
    /// Known values. Newer ones are kept in `Unknown`.
    pub enum AlarmHubStatusEmergencyTerminalStatusIdleSubState {
        Open = "open",
        Closed = "closed",
    }
}

crate::core::open_enum! {
    /// Known values. Newer ones are kept in `Unknown`.
    pub enum AlarmHubStatusEmergencyTerminalStatusMinusPinStatus {
        Disabled = "disabled",
        Idle = "idle",
        NotConnected = "not-connected",
        Tamper = "tamper",
        Triggered = "triggered",
        Cut = "cut",
        Short = "short",
    }
}

crate::core::open_enum! {
    /// Known values. Newer ones are kept in `Unknown`.
    pub enum AlarmHubStatusEmergencyTerminalStatusPlusPinStatus {
        Disabled = "disabled",
        Idle = "idle",
        NotConnected = "not-connected",
        Tamper = "tamper",
        Triggered = "triggered",
        Cut = "cut",
        Short = "short",
    }
}

crate::core::open_enum! {
    /// Known values. Newer ones are kept in `Unknown`.
    pub enum AlarmHubStatusEmergencyTerminalStatusTerminalStatus {
        Disabled = "disabled",
        Idle = "idle",
        NotConnected = "not-connected",
        Tamper = "tamper",
        Triggered = "triggered",
        Cut = "cut",
        Short = "short",
        PartiallyConnected = "partially-connected",
    }
}

/// AlarmHubStatusInputPower object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct AlarmHubStatusInputPower {
    #[serde(rename = "bt", default, skip_serializing_if = "Option::is_none")]
    pub bt: Option<AlarmHubStatusInputPowerBt>,
    #[serde(rename = "typ1", default, skip_serializing_if = "Option::is_none")]
    pub typ1: Option<AlarmHubStatusInputPowerTyp1>,
    #[serde(rename = "typ2", default, skip_serializing_if = "Option::is_none")]
    pub typ2: Option<AlarmHubStatusInputPowerTyp2>,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

crate::core::open_enum! {
    /// Known values. Newer ones are kept in `Unknown`.
    pub enum AlarmHubStatusInputPowerBt {
        Low = "low",
        High = "high",
    }
}

crate::core::open_enum! {
    /// Known values. Newer ones are kept in `Unknown`.
    pub enum AlarmHubStatusInputPowerTyp1 {
        Low = "low",
        High = "high",
    }
}

crate::core::open_enum! {
    /// Known values. Newer ones are kept in `Unknown`.
    pub enum AlarmHubStatusInputPowerTyp2 {
        Low = "low",
        High = "high",
    }
}

/// AlarmHubStatusInputTerminalStatusValue object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct AlarmHubStatusInputTerminalStatusValue {
    #[serde(
        rename = "idleSubState",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub idle_sub_state: Option<AlarmHubStatusInputTerminalStatusValueIdleSubState>,
    #[serde(
        rename = "minusPinStatus",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub minus_pin_status: AlarmHubStatusInputTerminalStatusValueMinusPinStatus,
    #[serde(
        rename = "plusPinStatus",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub plus_pin_status: AlarmHubStatusInputTerminalStatusValuePlusPinStatus,
    #[serde(
        rename = "terminalStatus",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub terminal_status: AlarmHubStatusInputTerminalStatusValueTerminalStatus,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

crate::core::open_enum! {
    /// Known values. Newer ones are kept in `Unknown`.
    pub enum AlarmHubStatusInputTerminalStatusValueIdleSubState {
        Open = "open",
        Closed = "closed",
    }
}

crate::core::open_enum! {
    /// Known values. Newer ones are kept in `Unknown`.
    pub enum AlarmHubStatusInputTerminalStatusValueMinusPinStatus {
        Disabled = "disabled",
        Idle = "idle",
        NotConnected = "not-connected",
        Tamper = "tamper",
        Triggered = "triggered",
        Cut = "cut",
        Short = "short",
    }
}

crate::core::open_enum! {
    /// Known values. Newer ones are kept in `Unknown`.
    pub enum AlarmHubStatusInputTerminalStatusValuePlusPinStatus {
        Disabled = "disabled",
        Idle = "idle",
        NotConnected = "not-connected",
        Tamper = "tamper",
        Triggered = "triggered",
        Cut = "cut",
        Short = "short",
    }
}

crate::core::open_enum! {
    /// Known values. Newer ones are kept in `Unknown`.
    pub enum AlarmHubStatusInputTerminalStatusValueTerminalStatus {
        Disabled = "disabled",
        Idle = "idle",
        NotConnected = "not-connected",
        Tamper = "tamper",
        Triggered = "triggered",
        Cut = "cut",
        Short = "short",
        PartiallyConnected = "partially-connected",
    }
}

/// AlarmHubStatusInputValue object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct AlarmHubStatusInputValue {
    #[serde(
        rename = "allowedArmingProfiles",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub allowed_arming_profiles: Option<Vec<String>>,
    #[serde(
        rename = "cameraId",
        default,
        skip_serializing_if = "Option::is_none",
        deserialize_with = "crate::core::present"
    )]
    pub camera_id: Option<Option<String>>,
    #[serde(
        rename = "enable",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub enable: AlarmHubStatusInputValueEnable,
    #[serde(rename = "eolr", default, deserialize_with = "crate::core::or_default")]
    pub eolr: i64,
    #[serde(rename = "inputType", default, skip_serializing_if = "Option::is_none")]
    pub input_type: Option<AlarmHubStatusInputValueInputType>,
    #[serde(
        rename = "lastTriggeredAt",
        default,
        skip_serializing_if = "Option::is_none",
        deserialize_with = "crate::core::present"
    )]
    pub last_triggered_at: Option<Option<f64>>,
    #[serde(rename = "name", default, skip_serializing_if = "Option::is_none")]
    pub name: Option<String>,
    #[serde(
        rename = "powerReset",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub power_reset: Option<bool>,
    #[serde(
        rename = "resistor",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub resistor: f64,
    #[serde(
        rename = "status",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub status: AlarmHubStatusInputValueStatus,
    #[serde(
        rename = "trigger",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub trigger: i64,
    #[serde(
        rename = "triggerOnCurrentArmingProfile",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub trigger_on_current_arming_profile:
        Option<AlarmHubStatusInputValueTriggerOnCurrentArmingProfile>,
    #[serde(
        rename = "triggerWhenDisarmed",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub trigger_when_disarmed: Option<AlarmHubStatusInputValueTriggerWhenDisarmed>,
    #[serde(rename = "type", default, deserialize_with = "crate::core::or_default")]
    pub r#type: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

crate::core::open_enum! {
    /// Known values. Newer ones are kept in `Unknown`.
    pub enum AlarmHubStatusInputValueEnable {
        On = "on",
        Off = "off",
    }
}

crate::core::open_enum! {
    /// Known values. Newer ones are kept in `Unknown`.
    pub enum AlarmHubStatusInputValueInputType {
        Motion = "MOTION",
        Entry = "ENTRY",
        Smoke = "SMOKE",
        GlassBreak = "GLASS_BREAK",
        EmergencyButton = "EMERGENCY_BUTTON",
    }
}

crate::core::open_enum! {
    /// Known values. Newer ones are kept in `Unknown`.
    pub enum AlarmHubStatusInputValueStatus {
        Normal = "normal",
        Alarm = "alarm",
        Fault = "fault",
        Short = "short",
        Cut = "cut",
    }
}

crate::core::open_enum! {
    /// Known values. Newer ones are kept in `Unknown`.
    pub enum AlarmHubStatusInputValueTriggerOnCurrentArmingProfile {
        On = "on",
        Off = "off",
    }
}

crate::core::open_enum! {
    /// Known values. Newer ones are kept in `Unknown`.
    pub enum AlarmHubStatusInputValueTriggerWhenDisarmed {
        On = "on",
        Off = "off",
    }
}

/// AlarmHubStatusOutputTerminalStatusValue object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct AlarmHubStatusOutputTerminalStatusValue {
    #[serde(
        rename = "efuseAlert",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub efuse_alert: AlarmHubStatusOutputTerminalStatusValueEfuseAlert,
    #[serde(rename = "mode", default, deserialize_with = "crate::core::or_default")]
    pub mode: AlarmHubStatusOutputTerminalStatusValueMode,
    #[serde(rename = "pins", default, deserialize_with = "crate::core::or_default")]
    pub pins: AlarmHubStatusOutputTerminalStatusValuePins,
    #[serde(
        rename = "statusLabel",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub status_label: AlarmHubStatusOutputTerminalStatusValueStatusLabel,
    #[serde(
        rename = "wiredPins",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub wired_pins: Vec<AlarmHubStatusOutputTerminalStatusValueWiredPin>,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

crate::core::open_enum! {
    /// Known values. Newer ones are kept in `Unknown`.
    pub enum AlarmHubStatusOutputTerminalStatusValueEfuseAlert {
        None = "none",
        HighCurrent = "high-current",
        OverCurrent = "over-current",
    }
}

crate::core::open_enum! {
    /// Known values. Newer ones are kept in `Unknown`.
    pub enum AlarmHubStatusOutputTerminalStatusValueMode {
        DryContact = "dry-contact",
        Powered12v = "powered-12v",
    }
}

/// AlarmHubStatusOutputTerminalStatusValuePins object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct AlarmHubStatusOutputTerminalStatusValuePins {
    #[serde(rename = "com", default, deserialize_with = "crate::core::or_default")]
    pub com: AlarmHubStatusOutputTerminalStatusValuePinsCom,
    #[serde(rename = "nc", default, deserialize_with = "crate::core::or_default")]
    pub nc: AlarmHubStatusOutputTerminalStatusValuePinsNc,
    #[serde(rename = "no", default, deserialize_with = "crate::core::or_default")]
    pub no: AlarmHubStatusOutputTerminalStatusValuePinsNo,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

crate::core::open_enum! {
    /// Known values. Newer ones are kept in `Unknown`.
    pub enum AlarmHubStatusOutputTerminalStatusValuePinsCom {
        Disabled = "disabled",
        Idle = "idle",
        NotConnected = "not-connected",
        Tamper = "tamper",
        Triggered = "triggered",
        Cut = "cut",
        Short = "short",
    }
}

crate::core::open_enum! {
    /// Known values. Newer ones are kept in `Unknown`.
    pub enum AlarmHubStatusOutputTerminalStatusValuePinsNc {
        Disabled = "disabled",
        Idle = "idle",
        NotConnected = "not-connected",
        Tamper = "tamper",
        Triggered = "triggered",
        Cut = "cut",
        Short = "short",
    }
}

crate::core::open_enum! {
    /// Known values. Newer ones are kept in `Unknown`.
    pub enum AlarmHubStatusOutputTerminalStatusValuePinsNo {
        Disabled = "disabled",
        Idle = "idle",
        NotConnected = "not-connected",
        Tamper = "tamper",
        Triggered = "triggered",
        Cut = "cut",
        Short = "short",
    }
}

crate::core::open_enum! {
    /// Known values. Newer ones are kept in `Unknown`.
    pub enum AlarmHubStatusOutputTerminalStatusValueStatusLabel {
        Disabled = "disabled",
        Off = "off",
        Active = "active",
    }
}

crate::core::open_enum! {
    /// Known values. Newer ones are kept in `Unknown`.
    pub enum AlarmHubStatusOutputTerminalStatusValueWiredPin {
        Plus = "+",
        Minus = "-",
        Nc = "nc",
        No = "no",
        Com = "com",
    }
}

/// AlarmHubStatusOutputValue object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct AlarmHubStatusOutputValue {
    #[serde(
        rename = "active",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub active: AlarmHubStatusOutputValueActive,
    #[serde(rename = "delay", default, skip_serializing_if = "Option::is_none")]
    pub delay: Option<i64>,
    #[serde(rename = "duration", default, skip_serializing_if = "Option::is_none")]
    pub duration: Option<i64>,
    #[serde(
        rename = "enable",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub enable: AlarmHubStatusOutputValueEnable,
    #[serde(rename = "name", default, skip_serializing_if = "Option::is_none")]
    pub name: Option<String>,
    #[serde(
        rename = "status",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub status: AlarmHubStatusOutputValueStatus,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

crate::core::open_enum! {
    /// Known values. Newer ones are kept in `Unknown`.
    pub enum AlarmHubStatusOutputValueActive {
        On = "on",
        Off = "off",
    }
}

crate::core::open_enum! {
    /// Known values. Newer ones are kept in `Unknown`.
    pub enum AlarmHubStatusOutputValueEnable {
        On = "on",
        Off = "off",
    }
}

crate::core::open_enum! {
    /// Known values. Newer ones are kept in `Unknown`.
    pub enum AlarmHubStatusOutputValueStatus {
        Wet = "wet",
        Dry = "dry",
    }
}

/// AlarmHubStatusPoeout object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct AlarmHubStatusPoeout {
    #[serde(
        rename = "connection",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub connection: Option<AlarmHubStatusPoeoutConnection>,
    #[serde(
        rename = "powerSupply",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub power_supply: Option<AlarmHubStatusPoeoutPowerSupply>,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

crate::core::open_enum! {
    /// Known values. Newer ones are kept in `Unknown`.
    pub enum AlarmHubStatusPoeoutConnection {
        Connected = "connected",
        Disconnected = "disconnected",
    }
}

crate::core::open_enum! {
    /// Known values. Newer ones are kept in `Unknown`.
    pub enum AlarmHubStatusPoeoutPowerSupply {
        On = "on",
        Off = "off",
    }
}

/// AlarmHubStatusPowerMeterValue object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct AlarmHubStatusPowerMeterValue {
    #[serde(
        rename = "alarm",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub alarm: AlarmHubStatusPowerMeterValueAlarm,
    #[serde(
        rename = "current",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub current: f64,
    #[serde(
        rename = "efuse",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub efuse: AlarmHubStatusPowerMeterValueEfuse,
    #[serde(
        rename = "enable",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub enable: AlarmHubStatusPowerMeterValueEnable,
    #[serde(
        rename = "power",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub power: f64,
    #[serde(
        rename = "powerThreshold",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub power_threshold: f64,
    #[serde(
        rename = "voltage",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub voltage: f64,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

crate::core::open_enum! {
    /// Known values. Newer ones are kept in `Unknown`.
    pub enum AlarmHubStatusPowerMeterValueAlarm {
        Normal = "normal",
        Alert = "alert",
    }
}

crate::core::open_enum! {
    /// Known values. Newer ones are kept in `Unknown`.
    pub enum AlarmHubStatusPowerMeterValueEfuse {
        Normal = "normal",
        Warning = "warning",
        Fault = "fault",
    }
}

crate::core::open_enum! {
    /// Known values. Newer ones are kept in `Unknown`.
    pub enum AlarmHubStatusPowerMeterValueEnable {
        On = "on",
        Off = "off",
    }
}

/// AlarmHubTamperEvent object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct AlarmHubTamperEvent {
    #[serde(
        rename = "device",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub device: String,
    #[serde(
        rename = "end",
        default,
        skip_serializing_if = "Option::is_none",
        deserialize_with = "crate::core::present"
    )]
    pub end: Option<Option<f64>>,
    #[serde(rename = "id", default, deserialize_with = "crate::core::or_default")]
    pub id: String,
    #[serde(rename = "metadata", default, skip_serializing_if = "Option::is_none")]
    pub metadata: Option<AlarmHubTamperEventMetadata>,
    #[serde(
        rename = "modelKey",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub model_key: String,
    #[serde(
        rename = "start",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub start: f64,
    #[serde(rename = "type", default, deserialize_with = "crate::core::or_default")]
    pub r#type: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

impl Default for AlarmHubTamperEvent {
    fn default() -> Self {
        Self {
            device: Default::default(),
            end: Default::default(),
            id: Default::default(),
            metadata: Default::default(),
            model_key: "event".into(),
            start: Default::default(),
            r#type: "alarmHubTamper".into(),
            extra: Map::new(),
        }
    }
}

/// AlarmHubTamperEventMetadata object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct AlarmHubTamperEventMetadata {
    #[serde(
        rename = "alarmType",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub alarm_type: AlarmHubTamperEventMetadataAlarmType,
    #[serde(
        rename = "deviceId",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub device_id: AlarmHubTamperEventMetadataDeviceId,
    #[serde(
        rename = "deviceName",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub device_name: AlarmHubTamperEventMetadataDeviceName,
    #[serde(rename = "pin", default, deserialize_with = "crate::core::or_default")]
    pub pin: AlarmHubTamperEventMetadataPin,
    #[serde(
        rename = "status",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub status: AlarmHubTamperEventMetadataStatus,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// AlarmHubTamperEventMetadataAlarmType object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct AlarmHubTamperEventMetadataAlarmType {
    #[serde(rename = "text", default, deserialize_with = "crate::core::or_default")]
    pub text: AlarmHubTamperEventMetadataAlarmTypeText,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

crate::core::open_enum! {
    /// Known values. Newer ones are kept in `Unknown`.
    pub enum AlarmHubTamperEventMetadataAlarmTypeText {
        Smoke = "smoke",
        Co = "CO",
        GlassBreak = "glassBreak",
        SensorButtonPress = "sensorButtonPress",
        Tamper = "tamper",
        Short = "short",
        Cut = "cut",
    }
}

/// AlarmHubTamperEventMetadataDeviceId object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct AlarmHubTamperEventMetadataDeviceId {
    #[serde(rename = "text", default, deserialize_with = "crate::core::or_default")]
    pub text: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// AlarmHubTamperEventMetadataDeviceName object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct AlarmHubTamperEventMetadataDeviceName {
    #[serde(rename = "text", default, deserialize_with = "crate::core::or_default")]
    pub text: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// AlarmHubTamperEventMetadataPin object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct AlarmHubTamperEventMetadataPin {
    #[serde(rename = "text", default, deserialize_with = "crate::core::or_default")]
    pub text: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// AlarmHubTamperEventMetadataStatus object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct AlarmHubTamperEventMetadataStatus {
    #[serde(rename = "text", default, deserialize_with = "crate::core::or_default")]
    pub text: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// AlarmHubsPatchRequest object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct AlarmHubsPatchRequest {
    #[serde(rename = "name", default, skip_serializing_if = "Option::is_none")]
    pub name: Option<String>,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// AlarmHubsTriggerOutputRequest object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct AlarmHubsTriggerOutputRequest {
    #[serde(rename = "delay", default, skip_serializing_if = "Option::is_none")]
    pub delay: Option<i64>,
    #[serde(rename = "duration", default, skip_serializing_if = "Option::is_none")]
    pub duration: Option<i64>,
    #[serde(rename = "enable", default, skip_serializing_if = "Option::is_none")]
    pub enable: Option<bool>,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// AlarmSettings object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct AlarmSettings {
    #[serde(rename = "isEnabled", default, skip_serializing_if = "Option::is_none")]
    pub is_enabled: Option<bool>,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// ArmProfile object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct ArmProfile {
    #[serde(
        rename = "activationDelay",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub activation_delay: f64,
    #[serde(
        rename = "automations",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub automations: Vec<String>,
    #[serde(
        rename = "createdAt",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub created_at: f64,
    #[serde(rename = "creator", default)]
    pub creator: Option<String>,
    #[serde(rename = "id", default, deserialize_with = "crate::core::or_default")]
    pub id: String,
    #[serde(rename = "name", default, deserialize_with = "crate::core::or_default")]
    pub name: String,
    #[serde(
        rename = "recordEverything",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub record_everything: bool,
    #[serde(
        rename = "schedules",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub schedules: Vec<ArmSchedule>,
    #[serde(
        rename = "updatedAt",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub updated_at: f64,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// ArmProfilesCreateRequest object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct ArmProfilesCreateRequest {
    #[serde(
        rename = "activationDelay",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub activation_delay: f64,
    #[serde(
        rename = "automations",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub automations: Vec<String>,
    #[serde(rename = "name", default, deserialize_with = "crate::core::or_default")]
    pub name: String,
    #[serde(
        rename = "recordEverything",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub record_everything: bool,
    #[serde(
        rename = "schedules",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub schedules: Vec<ArmSchedule>,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// ArmProfilesPatchRequest object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct ArmProfilesPatchRequest {
    #[serde(
        rename = "activationDelay",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub activation_delay: Option<f64>,
    #[serde(
        rename = "automations",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub automations: Option<Vec<String>>,
    #[serde(rename = "name", default, skip_serializing_if = "Option::is_none")]
    pub name: Option<String>,
    #[serde(
        rename = "recordEverything",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub record_everything: Option<bool>,
    #[serde(rename = "schedules", default, skip_serializing_if = "Option::is_none")]
    pub schedules: Option<Vec<ArmSchedule>>,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// ArmProfilesPatchSettingsRequest object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct ArmProfilesPatchSettingsRequest {
    #[serde(
        rename = "armProfileId",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub arm_profile_id: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// ArmSchedule object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct ArmSchedule {
    #[serde(rename = "end", default, deserialize_with = "crate::core::or_default")]
    pub end: String,
    #[serde(
        rename = "start",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub start: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

crate::core::open_enum! {
    /// Known values. Newer ones are kept in `Unknown`.
    pub enum AssetFileType {
        Animations = "animations",
    }
}

crate::core::open_enum! {
    /// Known values. Newer ones are kept in `Unknown`.
    pub enum AudioType {
        AlrmSmoke = "alrmSmoke",
        AlrmCmonx = "alrmCmonx",
        AlrmSiren = "alrmSiren",
        AlrmBabyCry = "alrmBabyCry",
        AlrmSpeak = "alrmSpeak",
        AlrmBark = "alrmBark",
        AlrmBurglar = "alrmBurglar",
        AlrmCarHorn = "alrmCarHorn",
        AlrmGlassBreak = "alrmGlassBreak",
    }
}

/// BatteryStatus object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct BatteryStatus {
    #[serde(rename = "isLow", default, skip_serializing_if = "Option::is_none")]
    pub is_low: Option<bool>,
    #[serde(
        rename = "percentage",
        default,
        skip_serializing_if = "Option::is_none",
        deserialize_with = "crate::core::present"
    )]
    pub percentage: Option<Option<f64>>,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// Bridge object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct Bridge {
    #[serde(
        rename = "clients",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub clients: Vec<String>,
    #[serde(rename = "guid", default)]
    pub guid: Option<String>,
    #[serde(rename = "id", default, deserialize_with = "crate::core::or_default")]
    pub id: String,
    #[serde(rename = "mac", default, deserialize_with = "crate::core::or_default")]
    pub mac: String,
    #[serde(
        rename = "maxClients",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub max_clients: f64,
    #[serde(
        rename = "modelKey",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub model_key: String,
    #[serde(rename = "name", default)]
    pub name: Option<String>,
    #[serde(rename = "platform", default)]
    pub platform: Option<String>,
    #[serde(
        rename = "state",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub state: DeviceState,
    #[serde(rename = "type", default)]
    pub r#type: Option<String>,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

impl Default for Bridge {
    fn default() -> Self {
        Self {
            clients: Default::default(),
            guid: Default::default(),
            id: Default::default(),
            mac: Default::default(),
            max_clients: Default::default(),
            model_key: "bridge".into(),
            name: Default::default(),
            platform: Default::default(),
            state: Default::default(),
            r#type: Default::default(),
            extra: Map::new(),
        }
    }
}

/// BridgesPatchRequest object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct BridgesPatchRequest {
    #[serde(rename = "name", default, skip_serializing_if = "Option::is_none")]
    pub name: Option<String>,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// Camera object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct Camera {
    #[serde(rename = "activePatrolSlot", default)]
    pub active_patrol_slot: Option<f64>,
    #[serde(
        rename = "featureFlags",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub feature_flags: CameraFeatureFlags,
    #[serde(rename = "guid", default)]
    pub guid: Option<String>,
    #[serde(
        rename = "hasPackageCamera",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub has_package_camera: bool,
    #[serde(
        rename = "hdrType",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub hdr_type: HdrType,
    #[serde(rename = "id", default, deserialize_with = "crate::core::or_default")]
    pub id: String,
    #[serde(
        rename = "isMicEnabled",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub is_mic_enabled: bool,
    #[serde(
        rename = "lcdMessage",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub lcd_message: LcdMessageUnion,
    #[serde(
        rename = "ledSettings",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub led_settings: LedSettings,
    #[serde(rename = "mac", default, deserialize_with = "crate::core::or_default")]
    pub mac: String,
    #[serde(
        rename = "micVolume",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub mic_volume: f64,
    #[serde(
        rename = "modelKey",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub model_key: String,
    #[serde(rename = "name", default)]
    pub name: Option<String>,
    #[serde(
        rename = "osdSettings",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub osd_settings: OsdSettings,
    #[serde(
        rename = "smartDetectSettings",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub smart_detect_settings: SmartDetectSettings,
    #[serde(
        rename = "state",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub state: DeviceState,
    #[serde(rename = "type", default)]
    pub r#type: Option<String>,
    #[serde(
        rename = "videoMode",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub video_mode: VideoMode,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

impl Default for Camera {
    fn default() -> Self {
        Self {
            active_patrol_slot: Default::default(),
            feature_flags: Default::default(),
            guid: Default::default(),
            has_package_camera: Default::default(),
            hdr_type: Default::default(),
            id: Default::default(),
            is_mic_enabled: Default::default(),
            lcd_message: Default::default(),
            led_settings: Default::default(),
            mac: Default::default(),
            mic_volume: Default::default(),
            model_key: "camera".into(),
            name: Default::default(),
            osd_settings: Default::default(),
            smart_detect_settings: Default::default(),
            state: Default::default(),
            r#type: Default::default(),
            video_mode: Default::default(),
            extra: Map::new(),
        }
    }
}

/// CameraDigitalInputChangedEvent object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct CameraDigitalInputChangedEvent {
    #[serde(
        rename = "device",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub device: String,
    #[serde(
        rename = "end",
        default,
        skip_serializing_if = "Option::is_none",
        deserialize_with = "crate::core::present"
    )]
    pub end: Option<Option<f64>>,
    #[serde(rename = "id", default, deserialize_with = "crate::core::or_default")]
    pub id: String,
    #[serde(
        rename = "metadata",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub metadata: CameraDigitalInputChangedEventMetadata,
    #[serde(
        rename = "modelKey",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub model_key: String,
    #[serde(
        rename = "start",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub start: f64,
    #[serde(rename = "type", default, deserialize_with = "crate::core::or_default")]
    pub r#type: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

impl Default for CameraDigitalInputChangedEvent {
    fn default() -> Self {
        Self {
            device: Default::default(),
            end: Default::default(),
            id: Default::default(),
            metadata: Default::default(),
            model_key: "event".into(),
            start: Default::default(),
            r#type: "cameraDigitalInputChanged".into(),
            extra: Map::new(),
        }
    }
}

/// CameraDigitalInputChangedEventMetadata object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct CameraDigitalInputChangedEventMetadata {
    #[serde(
        rename = "inputChannel",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub input_channel: Option<CameraDigitalInputChangedEventMetadataInputChannel>,
    #[serde(
        rename = "inputState",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub input_state: CameraDigitalInputChangedEventMetadataInputState,
    #[serde(
        rename = "inputToken",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub input_token: Option<CameraDigitalInputChangedEventMetadataInputToken>,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// CameraDigitalInputChangedEventMetadataInputChannel object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct CameraDigitalInputChangedEventMetadataInputChannel {
    #[serde(rename = "text", default, deserialize_with = "crate::core::or_default")]
    pub text: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// CameraDigitalInputChangedEventMetadataInputState object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct CameraDigitalInputChangedEventMetadataInputState {
    #[serde(rename = "text", default, deserialize_with = "crate::core::or_default")]
    pub text: CameraDigitalInputChangedEventMetadataInputStateText,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

crate::core::open_enum! {
    /// Known values. Newer ones are kept in `Unknown`.
    pub enum CameraDigitalInputChangedEventMetadataInputStateText {
        CircuitClosed = "circuitClosed",
        CircuitOpen = "circuitOpen",
    }
}

/// CameraDigitalInputChangedEventMetadataInputToken object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct CameraDigitalInputChangedEventMetadataInputToken {
    #[serde(rename = "text", default, deserialize_with = "crate::core::or_default")]
    pub text: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// CameraFeatureFlags object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct CameraFeatureFlags {
    #[serde(
        rename = "hasHdr",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub has_hdr: bool,
    #[serde(
        rename = "hasLedStatus",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub has_led_status: bool,
    #[serde(
        rename = "hasMic",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub has_mic: bool,
    #[serde(
        rename = "hasSpeaker",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub has_speaker: bool,
    #[serde(
        rename = "smartDetectAudioTypes",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub smart_detect_audio_types: Vec<CameraFeatureFlagsSmartDetectAudioType>,
    #[serde(
        rename = "smartDetectTypes",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub smart_detect_types: Vec<CameraFeatureFlagsSmartDetectType>,
    #[serde(
        rename = "supportFullHdSnapshot",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub support_full_hd_snapshot: bool,
    #[serde(
        rename = "videoModes",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub video_modes: Vec<CameraFeatureFlagsVideoMode>,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

crate::core::open_enum! {
    /// Known values. Newer ones are kept in `Unknown`.
    pub enum CameraFeatureFlagsSmartDetectAudioType {
        AlrmSmoke = "alrmSmoke",
        AlrmCmonx = "alrmCmonx",
        AlrmSiren = "alrmSiren",
        AlrmBabyCry = "alrmBabyCry",
        AlrmSpeak = "alrmSpeak",
        AlrmBark = "alrmBark",
        AlrmBurglar = "alrmBurglar",
        AlrmCarHorn = "alrmCarHorn",
        AlrmGlassBreak = "alrmGlassBreak",
    }
}

crate::core::open_enum! {
    /// Known values. Newer ones are kept in `Unknown`.
    pub enum CameraFeatureFlagsSmartDetectType {
        Person = "person",
        Vehicle = "vehicle",
        Package = "package",
        LicensePlate = "licensePlate",
        Face = "face",
        Animal = "animal",
    }
}

crate::core::open_enum! {
    /// Known values. Newer ones are kept in `Unknown`.
    pub enum CameraFeatureFlagsVideoMode {
        Default = "default",
        HighFps = "highFps",
        Homekit = "homekit",
        Sport = "sport",
        SlowShutter = "slowShutter",
        LprReflex = "lprReflex",
        LprNoneReflex = "lprNoneReflex",
        AntiFlicker = "antiFlicker",
    }
}

/// CameraMotionEvent object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct CameraMotionEvent {
    #[serde(
        rename = "device",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub device: String,
    #[serde(
        rename = "end",
        default,
        skip_serializing_if = "Option::is_none",
        deserialize_with = "crate::core::present"
    )]
    pub end: Option<Option<f64>>,
    #[serde(rename = "id", default, deserialize_with = "crate::core::or_default")]
    pub id: String,
    #[serde(
        rename = "modelKey",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub model_key: String,
    #[serde(
        rename = "start",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub start: f64,
    #[serde(rename = "type", default, deserialize_with = "crate::core::or_default")]
    pub r#type: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

impl Default for CameraMotionEvent {
    fn default() -> Self {
        Self {
            device: Default::default(),
            end: Default::default(),
            id: Default::default(),
            model_key: "event".into(),
            start: Default::default(),
            r#type: "motion".into(),
            extra: Map::new(),
        }
    }
}

/// CameraSmartDetectAudioEvent object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct CameraSmartDetectAudioEvent {
    #[serde(
        rename = "device",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub device: String,
    #[serde(
        rename = "end",
        default,
        skip_serializing_if = "Option::is_none",
        deserialize_with = "crate::core::present"
    )]
    pub end: Option<Option<f64>>,
    #[serde(rename = "id", default, deserialize_with = "crate::core::or_default")]
    pub id: String,
    #[serde(
        rename = "modelKey",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub model_key: String,
    #[serde(rename = "smartDetectTypes", default)]
    pub smart_detect_types: Option<Vec<CameraSmartDetectAudioEventSmartDetectType>>,
    #[serde(
        rename = "start",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub start: f64,
    #[serde(rename = "type", default, deserialize_with = "crate::core::or_default")]
    pub r#type: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

impl Default for CameraSmartDetectAudioEvent {
    fn default() -> Self {
        Self {
            device: Default::default(),
            end: Default::default(),
            id: Default::default(),
            model_key: "event".into(),
            smart_detect_types: Default::default(),
            start: Default::default(),
            r#type: "smartAudioDetect".into(),
            extra: Map::new(),
        }
    }
}

crate::core::open_enum! {
    /// Known values. Newer ones are kept in `Unknown`.
    pub enum CameraSmartDetectAudioEventSmartDetectType {
        AlrmSmoke = "alrmSmoke",
        AlrmCmonx = "alrmCmonx",
        AlrmSiren = "alrmSiren",
        AlrmBabyCry = "alrmBabyCry",
        AlrmSpeak = "alrmSpeak",
        AlrmBark = "alrmBark",
        AlrmBurglar = "alrmBurglar",
        AlrmCarHorn = "alrmCarHorn",
        AlrmGlassBreak = "alrmGlassBreak",
    }
}

/// CameraSmartDetectLineEvent object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct CameraSmartDetectLineEvent {
    #[serde(
        rename = "device",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub device: String,
    #[serde(
        rename = "end",
        default,
        skip_serializing_if = "Option::is_none",
        deserialize_with = "crate::core::present"
    )]
    pub end: Option<Option<f64>>,
    #[serde(rename = "id", default, deserialize_with = "crate::core::or_default")]
    pub id: String,
    #[serde(
        rename = "modelKey",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub model_key: String,
    #[serde(rename = "smartDetectTypes", default)]
    pub smart_detect_types: Option<Vec<CameraSmartDetectLineEventSmartDetectType>>,
    #[serde(
        rename = "start",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub start: f64,
    #[serde(rename = "type", default, deserialize_with = "crate::core::or_default")]
    pub r#type: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

impl Default for CameraSmartDetectLineEvent {
    fn default() -> Self {
        Self {
            device: Default::default(),
            end: Default::default(),
            id: Default::default(),
            model_key: "event".into(),
            smart_detect_types: Default::default(),
            start: Default::default(),
            r#type: "smartDetectLine".into(),
            extra: Map::new(),
        }
    }
}

crate::core::open_enum! {
    /// Known values. Newer ones are kept in `Unknown`.
    pub enum CameraSmartDetectLineEventSmartDetectType {
        Person = "person",
        Vehicle = "vehicle",
        Package = "package",
        LicensePlate = "licensePlate",
        Face = "face",
        Animal = "animal",
    }
}

/// CameraSmartDetectLoiterEvent object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct CameraSmartDetectLoiterEvent {
    #[serde(
        rename = "device",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub device: String,
    #[serde(
        rename = "end",
        default,
        skip_serializing_if = "Option::is_none",
        deserialize_with = "crate::core::present"
    )]
    pub end: Option<Option<f64>>,
    #[serde(rename = "id", default, deserialize_with = "crate::core::or_default")]
    pub id: String,
    #[serde(
        rename = "modelKey",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub model_key: String,
    #[serde(rename = "smartDetectTypes", default)]
    pub smart_detect_types: Option<Vec<CameraSmartDetectLoiterEventSmartDetectType>>,
    #[serde(
        rename = "start",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub start: f64,
    #[serde(rename = "type", default, deserialize_with = "crate::core::or_default")]
    pub r#type: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

impl Default for CameraSmartDetectLoiterEvent {
    fn default() -> Self {
        Self {
            device: Default::default(),
            end: Default::default(),
            id: Default::default(),
            model_key: "event".into(),
            smart_detect_types: Default::default(),
            start: Default::default(),
            r#type: "smartDetectLoiterZone".into(),
            extra: Map::new(),
        }
    }
}

crate::core::open_enum! {
    /// Known values. Newer ones are kept in `Unknown`.
    pub enum CameraSmartDetectLoiterEventSmartDetectType {
        Person = "person",
        Vehicle = "vehicle",
        Package = "package",
        LicensePlate = "licensePlate",
        Face = "face",
        Animal = "animal",
    }
}

/// CameraSmartDetectZoneEvent object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct CameraSmartDetectZoneEvent {
    #[serde(
        rename = "device",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub device: String,
    #[serde(
        rename = "end",
        default,
        skip_serializing_if = "Option::is_none",
        deserialize_with = "crate::core::present"
    )]
    pub end: Option<Option<f64>>,
    #[serde(rename = "id", default, deserialize_with = "crate::core::or_default")]
    pub id: String,
    #[serde(
        rename = "modelKey",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub model_key: String,
    #[serde(rename = "smartDetectTypes", default)]
    pub smart_detect_types: Option<Vec<CameraSmartDetectZoneEventSmartDetectType>>,
    #[serde(
        rename = "start",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub start: f64,
    #[serde(rename = "type", default, deserialize_with = "crate::core::or_default")]
    pub r#type: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

impl Default for CameraSmartDetectZoneEvent {
    fn default() -> Self {
        Self {
            device: Default::default(),
            end: Default::default(),
            id: Default::default(),
            model_key: "event".into(),
            smart_detect_types: Default::default(),
            start: Default::default(),
            r#type: "smartDetectZone".into(),
            extra: Map::new(),
        }
    }
}

crate::core::open_enum! {
    /// Known values. Newer ones are kept in `Unknown`.
    pub enum CameraSmartDetectZoneEventSmartDetectType {
        Person = "person",
        Vehicle = "vehicle",
        Package = "package",
        LicensePlate = "licensePlate",
        Face = "face",
        Animal = "animal",
    }
}

/// CamerasCreateRtspsStreamRequest object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct CamerasCreateRtspsStreamRequest {
    #[serde(
        rename = "qualities",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub qualities: Vec<ChannelQuality>,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// CamerasPatchRequest object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct CamerasPatchRequest {
    #[serde(rename = "hdrType", default, skip_serializing_if = "Option::is_none")]
    pub hdr_type: Option<HdrType>,
    #[serde(
        rename = "lcdMessage",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub lcd_message: Option<LcdMessage>,
    #[serde(
        rename = "ledSettings",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub led_settings: Option<CamerasPatchRequestLedSettings>,
    #[serde(rename = "micVolume", default, skip_serializing_if = "Option::is_none")]
    pub mic_volume: Option<f64>,
    #[serde(rename = "name", default, skip_serializing_if = "Option::is_none")]
    pub name: Option<String>,
    #[serde(
        rename = "osdSettings",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub osd_settings: Option<CamerasPatchRequestOsdSettings>,
    #[serde(
        rename = "smartDetectSettings",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub smart_detect_settings: Option<CamerasPatchRequestSmartDetectSettings>,
    #[serde(rename = "videoMode", default, skip_serializing_if = "Option::is_none")]
    pub video_mode: Option<VideoMode>,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// CamerasPatchRequestLedSettings object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct CamerasPatchRequestLedSettings {
    #[serde(rename = "floodLed", default, skip_serializing_if = "Option::is_none")]
    pub flood_led: Option<bool>,
    #[serde(rename = "isEnabled", default, skip_serializing_if = "Option::is_none")]
    pub is_enabled: Option<bool>,
    #[serde(
        rename = "welcomeLed",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub welcome_led: Option<bool>,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// CamerasPatchRequestOsdSettings object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct CamerasPatchRequestOsdSettings {
    #[serde(
        rename = "isDateEnabled",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub is_date_enabled: Option<bool>,
    #[serde(
        rename = "isDebugEnabled",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub is_debug_enabled: Option<bool>,
    #[serde(
        rename = "isLogoEnabled",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub is_logo_enabled: Option<bool>,
    #[serde(
        rename = "isNameEnabled",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub is_name_enabled: Option<bool>,
    #[serde(
        rename = "overlayLocation",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub overlay_location: Option<OsdOverlayLocation>,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// CamerasPatchRequestSmartDetectSettings object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct CamerasPatchRequestSmartDetectSettings {
    #[serde(
        rename = "audioTypes",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub audio_types: Option<Vec<AudioType>>,
    #[serde(
        rename = "objectTypes",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub object_types: Option<Vec<ObjectType>>,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

crate::core::open_enum! {
    /// Known values. Newer ones are kept in `Unknown`.
    pub enum ChannelQuality {
        High = "high",
        Medium = "medium",
        Low = "low",
        Package = "package",
    }
}

/// Chime object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct Chime {
    #[serde(
        rename = "cameraIds",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub camera_ids: Vec<String>,
    #[serde(rename = "guid", default)]
    pub guid: Option<String>,
    #[serde(rename = "id", default, deserialize_with = "crate::core::or_default")]
    pub id: String,
    #[serde(rename = "mac", default, deserialize_with = "crate::core::or_default")]
    pub mac: String,
    #[serde(
        rename = "modelKey",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub model_key: String,
    #[serde(rename = "name", default)]
    pub name: Option<String>,
    #[serde(
        rename = "ringSettings",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub ring_settings: Vec<RingSettings>,
    #[serde(
        rename = "state",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub state: DeviceState,
    #[serde(rename = "type", default)]
    pub r#type: Option<String>,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

impl Default for Chime {
    fn default() -> Self {
        Self {
            camera_ids: Default::default(),
            guid: Default::default(),
            id: Default::default(),
            mac: Default::default(),
            model_key: "chime".into(),
            name: Default::default(),
            ring_settings: Default::default(),
            state: Default::default(),
            r#type: Default::default(),
            extra: Map::new(),
        }
    }
}

/// ChimesPatchRequest object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct ChimesPatchRequest {
    #[serde(rename = "cameraIds", default, skip_serializing_if = "Option::is_none")]
    pub camera_ids: Option<Vec<String>>,
    #[serde(rename = "name", default, skip_serializing_if = "Option::is_none")]
    pub name: Option<String>,
    #[serde(
        rename = "ringSettings",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub ring_settings: Option<Vec<RingSettings>>,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// CreatedRtspsStreams object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct CreatedRtspsStreams {
    #[serde(rename = "high", default, skip_serializing_if = "Option::is_none")]
    pub high: Option<String>,
    #[serde(rename = "low", default, skip_serializing_if = "Option::is_none")]
    pub low: Option<String>,
    #[serde(rename = "medium", default, skip_serializing_if = "Option::is_none")]
    pub medium: Option<String>,
    #[serde(rename = "package", default, skip_serializing_if = "Option::is_none")]
    pub package: Option<String>,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// DeviceEvent object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct DeviceEvent {
    #[serde(rename = "item", default)]
    pub item: Value,
    #[serde(rename = "type", default, deserialize_with = "crate::core::or_default")]
    pub r#type: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

crate::core::open_enum! {
    /// Known values. Newer ones are kept in `Unknown`.
    pub enum DeviceState {
        Connected = "CONNECTED",
        Connecting = "CONNECTING",
        Disconnected = "DISCONNECTED",
    }
}

/// DoorbellSettings object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct DoorbellSettings {
    #[serde(
        rename = "customImages",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub custom_images: Option<Vec<DoorbellSettingsCustomImage>>,
    #[serde(
        rename = "customMessages",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub custom_messages: Option<Vec<String>>,
    #[serde(
        rename = "defaultMessageResetTimeoutMs",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub default_message_reset_timeout_ms: Option<f64>,
    #[serde(
        rename = "defaultMessageText",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub default_message_text: Option<String>,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// DoorbellSettingsCustomImage object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct DoorbellSettingsCustomImage {
    #[serde(
        rename = "preview",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub preview: String,
    #[serde(
        rename = "sprite",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub sprite: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

crate::core::tagged_union! {
    /// One of several types. Newer ones are kept in `Unknown`.
    pub enum Event by "type" {
        AlarmHubBatteryConnectedEvent = "alarmHubBatteryConnected",
        AlarmHubBatteryLowEvent = "alarmHubBatteryLow",
        AlarmHubButtonPressEvent = "alarmHubButtonPress",
        AlarmHubDeviceTamperEvent = "alarmHubDeviceTamper",
        AlarmHubEntryClosedEvent = "alarmHubEntryClosed",
        AlarmHubEntryOpenedEvent = "alarmHubEntryOpened",
        AlarmHubGlassBreakEvent = "alarmHubGlassBreak",
        AlarmHubMotionEvent = "alarmHubMotion",
        AlarmHubRelaySwitchedEvent = "alarmHubRelaySwitched",
        AlarmHubSmokeEvent = "alarmHubSmoke",
        AlarmHubTamperEvent = "alarmHubTamper",
        CameraDigitalInputChangedEvent = "cameraDigitalInputChanged",
        CameraMotionEvent = "motion",
        CameraSmartDetectAudioEvent = "smartAudioDetect",
        CameraSmartDetectLineEvent = "smartDetectLine",
        CameraSmartDetectLoiterEvent = "smartDetectLoiterZone",
        CameraSmartDetectZoneEvent = "smartDetectZone",
        FingerprintIdentifiedEvent = "fingerprintIdentified",
        LightMotionEvent = "lightMotion",
        NfcCardScannedEvent = "nfcCardScanned",
        RelayInputChangedEvent = "relayInputChanged",
        RingEvent = "ring",
        SensorAlarmEvent = "sensorAlarm",
        SensorBatteryLowEvent = "sensorBatteryLow",
        SensorButtonPressedEvent = "sensorButtonPressed",
        SensorClosedEvent = "sensorClosed",
        SensorCoFaultEvent = "sensorCoFault",
        SensorExtremeValueEvent = "sensorExtremeValues",
        SensorMotionEvent = "sensorMotion",
        SensorOpenEvent = "sensorOpened",
        SensorSmokeBatteryLowEvent = "sensorSmokeBatteryLow",
        SensorSmokeEndOfLifeEvent = "sensorSmokeEndOfLife",
        SensorSmokeFaultEvent = "sensorSmokeFault",
        SensorSmokeNeedsCleaningEvent = "sensorSmokeNeedsCleaning",
        SensorSmokeTestEvent = "sensorSmokeTest",
        SensorTamperEvent = "sensorTamper",
        SensorVapeEvent = "sensorVape",
        SensorWaterLeakEvent = "sensorWaterLeak",
    }
}

/// EventAdd object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct EventAdd {
    #[serde(rename = "item", default, deserialize_with = "crate::core::or_default")]
    pub item: Event,
    #[serde(rename = "type", default, deserialize_with = "crate::core::or_default")]
    pub r#type: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

impl Default for EventAdd {
    fn default() -> Self {
        Self {
            item: Default::default(),
            r#type: "add".into(),
            extra: Map::new(),
        }
    }
}

/// EventUpdate object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct EventUpdate {
    #[serde(rename = "item", default, deserialize_with = "crate::core::or_default")]
    pub item: Event,
    #[serde(rename = "type", default, deserialize_with = "crate::core::or_default")]
    pub r#type: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

impl Default for EventUpdate {
    fn default() -> Self {
        Self {
            item: Default::default(),
            r#type: "update".into(),
            extra: Map::new(),
        }
    }
}

/// ExistingRtspsStreams object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct ExistingRtspsStreams {
    #[serde(
        rename = "high",
        default,
        skip_serializing_if = "Option::is_none",
        deserialize_with = "crate::core::present"
    )]
    pub high: Option<Option<String>>,
    #[serde(
        rename = "low",
        default,
        skip_serializing_if = "Option::is_none",
        deserialize_with = "crate::core::present"
    )]
    pub low: Option<Option<String>>,
    #[serde(
        rename = "medium",
        default,
        skip_serializing_if = "Option::is_none",
        deserialize_with = "crate::core::present"
    )]
    pub medium: Option<Option<String>>,
    #[serde(
        rename = "package",
        default,
        skip_serializing_if = "Option::is_none",
        deserialize_with = "crate::core::present"
    )]
    pub package: Option<Option<String>>,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// ExternalArmProfile object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct ExternalArmProfile {
    #[serde(
        rename = "activation_delay",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub activation_delay: Option<f64>,
    #[serde(
        rename = "active_breach_id",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub active_breach_id: Option<f64>,
    #[serde(
        rename = "alarm_ids",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub alarm_ids: Vec<String>,
    #[serde(
        rename = "arms_without_pin",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub arms_without_pin: Option<bool>,
    #[serde(
        rename = "created_at",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub created_at: String,
    #[serde(
        rename = "created_by",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub created_by: Option<String>,
    #[serde(
        rename = "deactivation_delay",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub deactivation_delay: Option<f64>,
    #[serde(rename = "has_pin", default, skip_serializing_if = "Option::is_none")]
    pub has_pin: Option<bool>,
    #[serde(rename = "id", default, deserialize_with = "crate::core::or_default")]
    pub id: String,
    #[serde(rename = "schedule", default, skip_serializing_if = "Option::is_none")]
    pub schedule: Option<ExternalArmProfileSchedule>,
    #[serde(
        rename = "skips_pin_lockout",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub skips_pin_lockout: Option<bool>,
    #[serde(
        rename = "state",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub state: ExternalArmProfileState,
    #[serde(
        rename = "state_promotion_due_at",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub state_promotion_due_at: Option<String>,
    #[serde(
        rename = "state_set_at",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub state_set_at: Option<String>,
    #[serde(
        rename = "title",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub title: String,
    #[serde(
        rename = "updated_at",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub updated_at: Option<String>,
    #[serde(
        rename = "updated_by",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub updated_by: Option<String>,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

crate::core::tagged_union! {
    /// One of several types. Newer ones are kept in `Unknown`.
    pub enum ExternalArmProfileDay by "type" {
        ExternalArmProfileDayAllDay = "all_day",
        ExternalArmProfileDayIntervals = "intervals",
    }
}

/// ExternalArmProfileDayAllDay object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct ExternalArmProfileDayAllDay {
    #[serde(rename = "type", default, deserialize_with = "crate::core::or_default")]
    pub r#type: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

impl Default for ExternalArmProfileDayAllDay {
    fn default() -> Self {
        Self {
            r#type: "all_day".into(),
            extra: Map::new(),
        }
    }
}

/// ExternalArmProfileDayIntervals object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct ExternalArmProfileDayIntervals {
    #[serde(
        rename = "entries",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub entries: Vec<ExternalArmProfileDayIntervalsEntry>,
    #[serde(rename = "type", default, deserialize_with = "crate::core::or_default")]
    pub r#type: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

impl Default for ExternalArmProfileDayIntervals {
    fn default() -> Self {
        Self {
            entries: Default::default(),
            r#type: "intervals".into(),
            extra: Map::new(),
        }
    }
}

/// ExternalArmProfileDayIntervalsEntry object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct ExternalArmProfileDayIntervalsEntry {
    #[serde(rename = "end", default, deserialize_with = "crate::core::or_default")]
    pub end: ExternalArmProfileDayIntervalsEntryEnd,
    #[serde(
        rename = "start",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub start: ExternalArmProfileDayIntervalsEntryStart,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// ExternalArmProfileDayIntervalsEntryEnd object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct ExternalArmProfileDayIntervalsEntryEnd {
    #[serde(rename = "hour", default, deserialize_with = "crate::core::or_default")]
    pub hour: f64,
    #[serde(
        rename = "minute",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub minute: f64,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// ExternalArmProfileDayIntervalsEntryStart object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct ExternalArmProfileDayIntervalsEntryStart {
    #[serde(rename = "hour", default, deserialize_with = "crate::core::or_default")]
    pub hour: f64,
    #[serde(
        rename = "minute",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub minute: f64,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

crate::core::tagged_union! {
    /// One of several types. Newer ones are kept in `Unknown`.
    pub enum ExternalArmProfileDayPatch by "type" {
        ExternalArmProfileDayPatchAllDay = "all_day",
        ExternalArmProfileDayPatchIntervals = "intervals",
    }
}

/// ExternalArmProfileDayPatchAllDay object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct ExternalArmProfileDayPatchAllDay {
    #[serde(rename = "type", default, deserialize_with = "crate::core::or_default")]
    pub r#type: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

impl Default for ExternalArmProfileDayPatchAllDay {
    fn default() -> Self {
        Self {
            r#type: "all_day".into(),
            extra: Map::new(),
        }
    }
}

/// ExternalArmProfileDayPatchIntervals object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct ExternalArmProfileDayPatchIntervals {
    #[serde(
        rename = "entries",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub entries: Vec<ExternalArmProfileDayPatchIntervalsEntry>,
    #[serde(rename = "type", default, deserialize_with = "crate::core::or_default")]
    pub r#type: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

impl Default for ExternalArmProfileDayPatchIntervals {
    fn default() -> Self {
        Self {
            entries: Default::default(),
            r#type: "intervals".into(),
            extra: Map::new(),
        }
    }
}

/// ExternalArmProfileDayPatchIntervalsEntry object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct ExternalArmProfileDayPatchIntervalsEntry {
    #[serde(rename = "end", default, deserialize_with = "crate::core::or_default")]
    pub end: ExternalArmProfileDayPatchIntervalsEntryEnd,
    #[serde(
        rename = "start",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub start: ExternalArmProfileDayPatchIntervalsEntryStart,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// ExternalArmProfileDayPatchIntervalsEntryEnd object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct ExternalArmProfileDayPatchIntervalsEntryEnd {
    #[serde(rename = "hour", default, deserialize_with = "crate::core::or_default")]
    pub hour: f64,
    #[serde(
        rename = "minute",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub minute: f64,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// ExternalArmProfileDayPatchIntervalsEntryStart object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct ExternalArmProfileDayPatchIntervalsEntryStart {
    #[serde(rename = "hour", default, deserialize_with = "crate::core::or_default")]
    pub hour: i64,
    #[serde(
        rename = "minute",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub minute: i64,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

crate::core::tagged_union! {
    /// One of several types. Newer ones are kept in `Unknown`.
    pub enum ExternalArmProfileDayRequest by "type" {
        ExternalArmProfileDayRequestAllDay = "all_day",
        ExternalArmProfileDayRequestIntervals = "intervals",
    }
}

/// ExternalArmProfileDayRequestAllDay object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct ExternalArmProfileDayRequestAllDay {
    #[serde(rename = "type", default, deserialize_with = "crate::core::or_default")]
    pub r#type: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

impl Default for ExternalArmProfileDayRequestAllDay {
    fn default() -> Self {
        Self {
            r#type: "all_day".into(),
            extra: Map::new(),
        }
    }
}

/// ExternalArmProfileDayRequestIntervals object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct ExternalArmProfileDayRequestIntervals {
    #[serde(
        rename = "entries",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub entries: Vec<ExternalArmProfileDayRequestIntervalsEntry>,
    #[serde(rename = "type", default, deserialize_with = "crate::core::or_default")]
    pub r#type: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

impl Default for ExternalArmProfileDayRequestIntervals {
    fn default() -> Self {
        Self {
            entries: Default::default(),
            r#type: "intervals".into(),
            extra: Map::new(),
        }
    }
}

/// ExternalArmProfileDayRequestIntervalsEntry object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct ExternalArmProfileDayRequestIntervalsEntry {
    #[serde(rename = "end", default, deserialize_with = "crate::core::or_default")]
    pub end: ExternalArmProfileDayRequestIntervalsEntryEnd,
    #[serde(
        rename = "start",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub start: ExternalArmProfileDayRequestIntervalsEntryStart,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// ExternalArmProfileDayRequestIntervalsEntryEnd object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct ExternalArmProfileDayRequestIntervalsEntryEnd {
    #[serde(rename = "hour", default, deserialize_with = "crate::core::or_default")]
    pub hour: f64,
    #[serde(
        rename = "minute",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub minute: f64,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// ExternalArmProfileDayRequestIntervalsEntryStart object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct ExternalArmProfileDayRequestIntervalsEntryStart {
    #[serde(rename = "hour", default, deserialize_with = "crate::core::or_default")]
    pub hour: i64,
    #[serde(
        rename = "minute",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub minute: i64,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// ExternalArmProfilePatch object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct ExternalArmProfilePatch {
    #[serde(
        rename = "activation_delay",
        default,
        skip_serializing_if = "Option::is_none",
        deserialize_with = "crate::core::present"
    )]
    pub activation_delay: Option<Option<i64>>,
    #[serde(
        rename = "alarm_ids",
        default,
        skip_serializing_if = "Option::is_none",
        deserialize_with = "crate::core::present"
    )]
    pub alarm_ids: Option<Option<Vec<String>>>,
    #[serde(
        rename = "deactivation_delay",
        default,
        skip_serializing_if = "Option::is_none",
        deserialize_with = "crate::core::present"
    )]
    pub deactivation_delay: Option<Option<i64>>,
    #[serde(
        rename = "pin_code",
        default,
        skip_serializing_if = "Option::is_none",
        deserialize_with = "crate::core::present"
    )]
    pub pin_code: Option<Option<String>>,
    #[serde(
        rename = "pin_codes",
        default,
        skip_serializing_if = "Option::is_none",
        deserialize_with = "crate::core::present"
    )]
    pub pin_codes: Option<Option<Vec<ExternalArmProfilePatchPinCode>>>,
    #[serde(
        rename = "schedule",
        default,
        skip_serializing_if = "Option::is_none",
        deserialize_with = "crate::core::present"
    )]
    pub schedule: Option<Option<ExternalArmProfilePatchSchedule>>,
    #[serde(rename = "title", default, skip_serializing_if = "Option::is_none")]
    pub title: Option<String>,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// ExternalArmProfilePatchPinCode object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct ExternalArmProfilePatchPinCode {
    #[serde(rename = "code", default, deserialize_with = "crate::core::or_default")]
    pub code: String,
    #[serde(
        rename = "title",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub title: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// ExternalArmProfilePatchSchedule object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct ExternalArmProfilePatchSchedule {
    #[serde(rename = "fri", default, skip_serializing_if = "Option::is_none")]
    pub fri: Option<ExternalArmProfileDayPatch>,
    #[serde(rename = "mon", default, skip_serializing_if = "Option::is_none")]
    pub mon: Option<ExternalArmProfileDayPatch>,
    #[serde(rename = "sat", default, skip_serializing_if = "Option::is_none")]
    pub sat: Option<ExternalArmProfileDayPatch>,
    #[serde(rename = "sun", default, skip_serializing_if = "Option::is_none")]
    pub sun: Option<ExternalArmProfileDayPatch>,
    #[serde(rename = "thu", default, skip_serializing_if = "Option::is_none")]
    pub thu: Option<ExternalArmProfileDayPatch>,
    #[serde(rename = "tue", default, skip_serializing_if = "Option::is_none")]
    pub tue: Option<ExternalArmProfileDayPatch>,
    #[serde(rename = "wed", default, skip_serializing_if = "Option::is_none")]
    pub wed: Option<ExternalArmProfileDayPatch>,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// ExternalArmProfileRequest object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct ExternalArmProfileRequest {
    #[serde(
        rename = "activation_delay",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub activation_delay: Option<i64>,
    #[serde(rename = "alarm_ids", default, skip_serializing_if = "Option::is_none")]
    pub alarm_ids: Option<Vec<String>>,
    #[serde(
        rename = "deactivation_delay",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub deactivation_delay: Option<i64>,
    #[serde(
        rename = "pin_code",
        default,
        skip_serializing_if = "Option::is_none",
        deserialize_with = "crate::core::present"
    )]
    pub pin_code: Option<Option<String>>,
    #[serde(
        rename = "pin_codes",
        default,
        skip_serializing_if = "Option::is_none",
        deserialize_with = "crate::core::present"
    )]
    pub pin_codes: Option<Option<Vec<ExternalArmProfileRequestPinCode>>>,
    #[serde(rename = "schedule", default, skip_serializing_if = "Option::is_none")]
    pub schedule: Option<ExternalArmProfileRequestSchedule>,
    #[serde(
        rename = "title",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub title: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// ExternalArmProfileRequestPinCode object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct ExternalArmProfileRequestPinCode {
    #[serde(rename = "code", default, deserialize_with = "crate::core::or_default")]
    pub code: String,
    #[serde(
        rename = "title",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub title: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// ExternalArmProfileRequestSchedule object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct ExternalArmProfileRequestSchedule {
    #[serde(rename = "fri", default, skip_serializing_if = "Option::is_none")]
    pub fri: Option<ExternalArmProfileDayRequest>,
    #[serde(rename = "mon", default, skip_serializing_if = "Option::is_none")]
    pub mon: Option<ExternalArmProfileDayRequest>,
    #[serde(rename = "sat", default, skip_serializing_if = "Option::is_none")]
    pub sat: Option<ExternalArmProfileDayRequest>,
    #[serde(rename = "sun", default, skip_serializing_if = "Option::is_none")]
    pub sun: Option<ExternalArmProfileDayRequest>,
    #[serde(rename = "thu", default, skip_serializing_if = "Option::is_none")]
    pub thu: Option<ExternalArmProfileDayRequest>,
    #[serde(rename = "tue", default, skip_serializing_if = "Option::is_none")]
    pub tue: Option<ExternalArmProfileDayRequest>,
    #[serde(rename = "wed", default, skip_serializing_if = "Option::is_none")]
    pub wed: Option<ExternalArmProfileDayRequest>,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// ExternalArmProfileSchedule object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct ExternalArmProfileSchedule {
    #[serde(rename = "fri", default, skip_serializing_if = "Option::is_none")]
    pub fri: Option<ExternalArmProfileDay>,
    #[serde(rename = "mon", default, skip_serializing_if = "Option::is_none")]
    pub mon: Option<ExternalArmProfileDay>,
    #[serde(rename = "sat", default, skip_serializing_if = "Option::is_none")]
    pub sat: Option<ExternalArmProfileDay>,
    #[serde(rename = "sun", default, skip_serializing_if = "Option::is_none")]
    pub sun: Option<ExternalArmProfileDay>,
    #[serde(rename = "thu", default, skip_serializing_if = "Option::is_none")]
    pub thu: Option<ExternalArmProfileDay>,
    #[serde(rename = "tue", default, skip_serializing_if = "Option::is_none")]
    pub tue: Option<ExternalArmProfileDay>,
    #[serde(rename = "wed", default, skip_serializing_if = "Option::is_none")]
    pub wed: Option<ExternalArmProfileDay>,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

crate::core::open_enum! {
    /// Known values. Newer ones are kept in `Unknown`.
    pub enum ExternalArmProfileState {
        Breached = "breached",
        Breaching = "breaching",
        Armed = "armed",
        Disarmed = "disarmed",
        Arming = "arming",
    }
}

/// FileSchema object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct FileSchema {
    #[serde(rename = "name", default, deserialize_with = "crate::core::or_default")]
    pub name: String,
    #[serde(
        rename = "originalName",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub original_name: Option<String>,
    #[serde(rename = "path", default, deserialize_with = "crate::core::or_default")]
    pub path: String,
    #[serde(rename = "type", default, deserialize_with = "crate::core::or_default")]
    pub r#type: AssetFileType,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// FingerprintIdentifiedEvent object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct FingerprintIdentifiedEvent {
    #[serde(
        rename = "device",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub device: String,
    #[serde(
        rename = "end",
        default,
        skip_serializing_if = "Option::is_none",
        deserialize_with = "crate::core::present"
    )]
    pub end: Option<Option<f64>>,
    #[serde(rename = "id", default, deserialize_with = "crate::core::or_default")]
    pub id: String,
    #[serde(
        rename = "metadata",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub metadata: FingerprintMetadata,
    #[serde(
        rename = "modelKey",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub model_key: String,
    #[serde(
        rename = "start",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub start: f64,
    #[serde(rename = "type", default, deserialize_with = "crate::core::or_default")]
    pub r#type: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

impl Default for FingerprintIdentifiedEvent {
    fn default() -> Self {
        Self {
            device: Default::default(),
            end: Default::default(),
            id: Default::default(),
            metadata: Default::default(),
            model_key: "event".into(),
            start: Default::default(),
            r#type: "fingerprintIdentified".into(),
            extra: Map::new(),
        }
    }
}

/// FingerprintMetadata object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct FingerprintMetadata {
    #[serde(
        rename = "fingerprint",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub fingerprint: FingerprintMetadataFingerprint,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// FingerprintMetadataFingerprint object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct FingerprintMetadataFingerprint {
    #[serde(rename = "ulpId", default)]
    pub ulp_id: Option<String>,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// Fob object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct Fob {
    #[serde(
        rename = "armControlSettings",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub arm_control_settings: FobArmControlSettings,
    #[serde(
        rename = "awayState",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub away_state: FobAwayState,
    #[serde(
        rename = "buttonLabels",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub button_labels: FobButtonLabels,
    #[serde(
        rename = "featureFlags",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub feature_flags: FobFeatureFlags,
    #[serde(rename = "guid", default)]
    pub guid: Option<String>,
    #[serde(rename = "id", default, deserialize_with = "crate::core::or_default")]
    pub id: String,
    #[serde(
        rename = "keypadSettings",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub keypad_settings: FobKeypadSettings,
    #[serde(rename = "mac", default, deserialize_with = "crate::core::or_default")]
    pub mac: String,
    #[serde(
        rename = "modelKey",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub model_key: String,
    #[serde(rename = "name", default)]
    pub name: Option<String>,
    #[serde(
        rename = "state",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub state: DeviceState,
    #[serde(rename = "type", default)]
    pub r#type: Option<String>,
    #[serde(
        rename = "wirelessConnectionState",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub wireless_connection_state: WirelessConnectionState,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

impl Default for Fob {
    fn default() -> Self {
        Self {
            arm_control_settings: Default::default(),
            away_state: Default::default(),
            button_labels: Default::default(),
            feature_flags: Default::default(),
            guid: Default::default(),
            id: Default::default(),
            keypad_settings: Default::default(),
            mac: Default::default(),
            model_key: "fob".into(),
            name: Default::default(),
            state: Default::default(),
            r#type: Default::default(),
            wireless_connection_state: Default::default(),
            extra: Map::new(),
        }
    }
}

/// FobArmControlSettings object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct FobArmControlSettings {
    #[serde(rename = "armProfileId", default)]
    pub arm_profile_id: Option<String>,
    #[serde(
        rename = "enabled",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub enabled: bool,
    #[serde(rename = "nightProfileId", default)]
    pub night_profile_id: Option<String>,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

crate::core::open_enum! {
    /// Known values. Newer ones are kept in `Unknown`.
    pub enum FobAwayState {
        Online = "ONLINE",
        RecentlySeen = "RECENTLY_SEEN",
        NoRecentHeartbeat = "NO_RECENT_HEARTBEAT",
        DeviceLost = "DEVICE_LOST",
    }
}

crate::core::open_enum! {
    /// Known values. Newer ones are kept in `Unknown`.
    pub enum FobButton {
        Function = "function",
        AlarmHubButton = "alarmHubButton",
        Arm = "arm",
        Disarm = "disarm",
        Night = "night",
        Panic = "panic",
        Left = "left",
        Right = "right",
        Input1 = "input1",
        Input2 = "input2",
        Main = "main",
    }
}

crate::core::open_enum! {
    /// Known values. Newer ones are kept in `Unknown`.
    pub enum FobButtonLabels {
        SecurityActions = "securityActions",
        PositionHint = "positionHint",
    }
}

/// FobFeatureFlags object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct FobFeatureFlags {
    #[serde(
        rename = "buttons",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub buttons: Vec<FobButton>,
    #[serde(
        rename = "hasKeypad",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub has_keypad: bool,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// FobKeypadSettings object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct FobKeypadSettings {
    #[serde(
        rename = "armIndicatorBrightness",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub arm_indicator_brightness: i64,
    #[serde(
        rename = "armIndicatorEnabled",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub arm_indicator_enabled: bool,
    #[serde(
        rename = "armIndicatorInterval",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub arm_indicator_interval: i64,
    #[serde(
        rename = "beepEnabled",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub beep_enabled: bool,
    #[serde(
        rename = "beepVolume",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub beep_volume: i64,
    #[serde(
        rename = "nightIndicatorBrightness",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub night_indicator_brightness: i64,
    #[serde(
        rename = "nightIndicatorEnabled",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub night_indicator_enabled: bool,
    #[serde(
        rename = "nightIndicatorInterval",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub night_indicator_interval: i64,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// FobsPatchRequest object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct FobsPatchRequest {
    #[serde(rename = "name", default, skip_serializing_if = "Option::is_none")]
    pub name: Option<String>,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

crate::core::open_enum! {
    /// Known values. Newer ones are kept in `Unknown`.
    pub enum ForceHighQuality {
        True = "true",
        False = "false",
    }
}

/// GetMetaInfoResponse object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct GetMetaInfoResponse {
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
    pub enum GetSubscribeEventsResponse by "type" {
        EventAdd = "add",
        EventUpdate = "update",
    }
}

/// GlassBreakSettings object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct GlassBreakSettings {
    #[serde(rename = "isEnabled", default, skip_serializing_if = "Option::is_none")]
    pub is_enabled: Option<bool>,
    #[serde(
        rename = "sensitivity",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub sensitivity: Option<f64>,
    #[serde(
        rename = "sensitivityWhenArmed",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub sensitivity_when_armed: Option<f64>,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

crate::core::open_enum! {
    /// Known values. Newer ones are kept in `Unknown`.
    pub enum HdrType {
        Auto = "auto",
        On = "on",
        Off = "off",
    }
}

/// HumiditySettings object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct HumiditySettings {
    #[serde(
        rename = "highThreshold",
        default,
        skip_serializing_if = "Option::is_none",
        deserialize_with = "crate::core::present"
    )]
    pub high_threshold: Option<Option<f64>>,
    #[serde(rename = "isEnabled", default, skip_serializing_if = "Option::is_none")]
    pub is_enabled: Option<bool>,
    #[serde(
        rename = "lowThreshold",
        default,
        skip_serializing_if = "Option::is_none",
        deserialize_with = "crate::core::present"
    )]
    pub low_threshold: Option<Option<f64>>,
    #[serde(rename = "margin", default, skip_serializing_if = "Option::is_none")]
    pub margin: Option<f64>,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

crate::core::tagged_union! {
    /// One of several types. Newer ones are kept in `Unknown`.
    pub enum LcdMessage by "type" {
        LcdMessageCustomMessage = "CUSTOM_MESSAGE",
        LcdMessageDoNotDisturb = "DO_NOT_DISTURB",
        LcdMessageImage = "IMAGE",
        LcdMessageLeavePackageAtDoor = "LEAVE_PACKAGE_AT_DOOR",
    }
}

/// LcdMessageCustomMessage object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct LcdMessageCustomMessage {
    #[serde(
        rename = "resetAt",
        default,
        skip_serializing_if = "Option::is_none",
        deserialize_with = "crate::core::present"
    )]
    pub reset_at: Option<Option<f64>>,
    #[serde(rename = "text", default, deserialize_with = "crate::core::or_default")]
    pub text: String,
    #[serde(rename = "type", default, deserialize_with = "crate::core::or_default")]
    pub r#type: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

impl Default for LcdMessageCustomMessage {
    fn default() -> Self {
        Self {
            reset_at: Default::default(),
            text: Default::default(),
            r#type: "CUSTOM_MESSAGE".into(),
            extra: Map::new(),
        }
    }
}

/// LcdMessageDoNotDisturb object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct LcdMessageDoNotDisturb {
    #[serde(
        rename = "resetAt",
        default,
        skip_serializing_if = "Option::is_none",
        deserialize_with = "crate::core::present"
    )]
    pub reset_at: Option<Option<f64>>,
    #[serde(rename = "type", default, deserialize_with = "crate::core::or_default")]
    pub r#type: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

impl Default for LcdMessageDoNotDisturb {
    fn default() -> Self {
        Self {
            reset_at: Default::default(),
            r#type: "DO_NOT_DISTURB".into(),
            extra: Map::new(),
        }
    }
}

/// LcdMessageImage object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct LcdMessageImage {
    #[serde(
        rename = "resetAt",
        default,
        skip_serializing_if = "Option::is_none",
        deserialize_with = "crate::core::present"
    )]
    pub reset_at: Option<Option<f64>>,
    #[serde(rename = "text", default, deserialize_with = "crate::core::or_default")]
    pub text: String,
    #[serde(rename = "type", default, deserialize_with = "crate::core::or_default")]
    pub r#type: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

impl Default for LcdMessageImage {
    fn default() -> Self {
        Self {
            reset_at: Default::default(),
            text: Default::default(),
            r#type: "IMAGE".into(),
            extra: Map::new(),
        }
    }
}

/// LcdMessageLeavePackageAtDoor object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct LcdMessageLeavePackageAtDoor {
    #[serde(
        rename = "resetAt",
        default,
        skip_serializing_if = "Option::is_none",
        deserialize_with = "crate::core::present"
    )]
    pub reset_at: Option<Option<f64>>,
    #[serde(rename = "type", default, deserialize_with = "crate::core::or_default")]
    pub r#type: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

impl Default for LcdMessageLeavePackageAtDoor {
    fn default() -> Self {
        Self {
            reset_at: Default::default(),
            r#type: "LEAVE_PACKAGE_AT_DOOR".into(),
            extra: Map::new(),
        }
    }
}

/// LcdMessageUnion object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct LcdMessageUnion {
    #[serde(
        rename = "resetAt",
        default,
        skip_serializing_if = "Option::is_none",
        deserialize_with = "crate::core::present"
    )]
    pub reset_at: Option<Option<f64>>,
    #[serde(rename = "text", default, skip_serializing_if = "Option::is_none")]
    pub text: Option<String>,
    #[serde(rename = "type", default, skip_serializing_if = "Option::is_none")]
    pub r#type: Option<LcdMessageUnionType>,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

crate::core::open_enum! {
    /// Known values. Newer ones are kept in `Unknown`.
    pub enum LcdMessageUnionType {
        LeavePackageAtDoor = "LEAVE_PACKAGE_AT_DOOR",
        DoNotDisturb = "DO_NOT_DISTURB",
        CustomMessage = "CUSTOM_MESSAGE",
        Image = "IMAGE",
    }
}

/// LeakSettings object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct LeakSettings {
    #[serde(
        rename = "isExternalEnabled",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub is_external_enabled: Option<bool>,
    #[serde(
        rename = "isInternalEnabled",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub is_internal_enabled: Option<bool>,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// LedSettings object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct LedSettings {
    #[serde(
        rename = "floodLed",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub flood_led: bool,
    #[serde(
        rename = "isEnabled",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub is_enabled: bool,
    #[serde(
        rename = "welcomeLed",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub welcome_led: bool,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// Light object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct Light {
    #[serde(rename = "camera", default)]
    pub camera: Option<String>,
    #[serde(rename = "guid", default)]
    pub guid: Option<String>,
    #[serde(rename = "id", default, deserialize_with = "crate::core::or_default")]
    pub id: String,
    #[serde(
        rename = "isDark",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub is_dark: bool,
    #[serde(
        rename = "isLightForceEnabled",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub is_light_force_enabled: bool,
    #[serde(
        rename = "isLightOn",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub is_light_on: bool,
    #[serde(
        rename = "isPirMotionDetected",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub is_pir_motion_detected: bool,
    #[serde(rename = "lastMotion", default)]
    pub last_motion: Option<f64>,
    #[serde(
        rename = "lightDeviceSettings",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub light_device_settings: LightDeviceSettings,
    #[serde(
        rename = "lightModeSettings",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub light_mode_settings: LightModeSettings,
    #[serde(rename = "mac", default, deserialize_with = "crate::core::or_default")]
    pub mac: String,
    #[serde(
        rename = "modelKey",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub model_key: String,
    #[serde(rename = "name", default)]
    pub name: Option<String>,
    #[serde(
        rename = "state",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub state: DeviceState,
    #[serde(rename = "type", default)]
    pub r#type: Option<String>,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

impl Default for Light {
    fn default() -> Self {
        Self {
            camera: Default::default(),
            guid: Default::default(),
            id: Default::default(),
            is_dark: Default::default(),
            is_light_force_enabled: Default::default(),
            is_light_on: Default::default(),
            is_pir_motion_detected: Default::default(),
            last_motion: Default::default(),
            light_device_settings: Default::default(),
            light_mode_settings: Default::default(),
            mac: Default::default(),
            model_key: "light".into(),
            name: Default::default(),
            state: Default::default(),
            r#type: Default::default(),
            extra: Map::new(),
        }
    }
}

/// LightDeviceSettings object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct LightDeviceSettings {
    #[serde(
        rename = "isIndicatorEnabled",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub is_indicator_enabled: Option<bool>,
    #[serde(rename = "ledLevel", default, skip_serializing_if = "Option::is_none")]
    pub led_level: Option<f64>,
    #[serde(
        rename = "pirDuration",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub pir_duration: Option<f64>,
    #[serde(
        rename = "pirSensitivity",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub pir_sensitivity: Option<f64>,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// LightModeSettings object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct LightModeSettings {
    #[serde(rename = "enableAt", default, skip_serializing_if = "Option::is_none")]
    pub enable_at: Option<String>,
    #[serde(rename = "mode", default, skip_serializing_if = "Option::is_none")]
    pub mode: Option<String>,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// LightMotionEvent object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct LightMotionEvent {
    #[serde(
        rename = "device",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub device: String,
    #[serde(rename = "id", default, deserialize_with = "crate::core::or_default")]
    pub id: String,
    #[serde(
        rename = "modelKey",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub model_key: String,
    #[serde(
        rename = "start",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub start: f64,
    #[serde(rename = "type", default, deserialize_with = "crate::core::or_default")]
    pub r#type: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

impl Default for LightMotionEvent {
    fn default() -> Self {
        Self {
            device: Default::default(),
            id: Default::default(),
            model_key: "event".into(),
            start: Default::default(),
            r#type: "lightMotion".into(),
            extra: Map::new(),
        }
    }
}

/// LightSettings object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct LightSettings {
    #[serde(
        rename = "highThreshold",
        default,
        skip_serializing_if = "Option::is_none",
        deserialize_with = "crate::core::present"
    )]
    pub high_threshold: Option<Option<f64>>,
    #[serde(rename = "isEnabled", default, skip_serializing_if = "Option::is_none")]
    pub is_enabled: Option<bool>,
    #[serde(
        rename = "lowThreshold",
        default,
        skip_serializing_if = "Option::is_none",
        deserialize_with = "crate::core::present"
    )]
    pub low_threshold: Option<Option<f64>>,
    #[serde(rename = "margin", default, skip_serializing_if = "Option::is_none")]
    pub margin: Option<f64>,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// LightsPatchRequest object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct LightsPatchRequest {
    #[serde(
        rename = "isLightForceEnabled",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub is_light_force_enabled: Option<bool>,
    #[serde(
        rename = "lightDeviceSettings",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub light_device_settings: Option<LightDeviceSettings>,
    #[serde(
        rename = "lightModeSettings",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub light_mode_settings: Option<LightModeSettings>,
    #[serde(rename = "name", default, skip_serializing_if = "Option::is_none")]
    pub name: Option<String>,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// LinkStation object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct LinkStation {
    #[serde(rename = "alarmHub", default, skip_serializing_if = "Option::is_none")]
    pub alarm_hub: Option<AlarmHubStatus>,
    #[serde(rename = "guid", default)]
    pub guid: Option<String>,
    #[serde(rename = "id", default, deserialize_with = "crate::core::or_default")]
    pub id: String,
    #[serde(
        rename = "isAlarmHub",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub is_alarm_hub: bool,
    #[serde(rename = "lastEvent", default)]
    pub last_event: Option<f64>,
    #[serde(
        rename = "ledSettings",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub led_settings: LinkStationLedSettings,
    #[serde(rename = "mac", default, deserialize_with = "crate::core::or_default")]
    pub mac: String,
    #[serde(
        rename = "modelKey",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub model_key: String,
    #[serde(rename = "name", default)]
    pub name: Option<String>,
    #[serde(
        rename = "state",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub state: DeviceState,
    #[serde(
        rename = "threadState",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub thread_state: LinkStationThreadState,
    #[serde(rename = "type", default)]
    pub r#type: Option<String>,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

impl Default for LinkStation {
    fn default() -> Self {
        Self {
            alarm_hub: Default::default(),
            guid: Default::default(),
            id: Default::default(),
            is_alarm_hub: Default::default(),
            last_event: Default::default(),
            led_settings: Default::default(),
            mac: Default::default(),
            model_key: "linkstation".into(),
            name: Default::default(),
            state: Default::default(),
            thread_state: Default::default(),
            r#type: Default::default(),
            extra: Map::new(),
        }
    }
}

/// LinkStationLedSettings object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct LinkStationLedSettings {
    #[serde(
        rename = "isEnabled",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub is_enabled: bool,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// LinkStationThreadNetwork object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct LinkStationThreadNetwork {
    #[serde(rename = "channel", default)]
    pub channel: Option<i64>,
    #[serde(rename = "errorReason", default)]
    pub error_reason: Option<String>,
    #[serde(rename = "extendedPanId", default)]
    pub extended_pan_id: Option<String>,
    #[serde(
        rename = "joinedDeviceCount",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub joined_device_count: i64,
    #[serde(
        rename = "lastUpdatedAt",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub last_updated_at: f64,
    #[serde(rename = "networkName", default)]
    pub network_name: Option<String>,
    #[serde(rename = "panId", default)]
    pub pan_id: Option<String>,
    #[serde(rename = "role", default)]
    pub role: Option<LinkStationThreadNetworkRole>,
    #[serde(
        rename = "status",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub status: LinkStationThreadNetworkStatus,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

crate::core::open_enum! {
    /// Known values. Newer ones are kept in `Unknown`.
    pub enum LinkStationThreadNetworkRole {
        Disabled = "disabled",
        Detached = "detached",
        Child = "child",
        Router = "router",
        Leader = "leader",
    }
}

crate::core::open_enum! {
    /// Known values. Newer ones are kept in `Unknown`.
    pub enum LinkStationThreadNetworkStatus {
        Ready = "ready",
        Error = "error",
    }
}

/// LinkStationThreadState object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct LinkStationThreadState {
    #[serde(rename = "network", default)]
    pub network: Option<LinkStationThreadNetwork>,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// LinkStationsPatchRequest object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct LinkStationsPatchRequest {
    #[serde(rename = "name", default, skip_serializing_if = "Option::is_none")]
    pub name: Option<String>,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// Liveview object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct Liveview {
    #[serde(rename = "id", default, deserialize_with = "crate::core::or_default")]
    pub id: String,
    #[serde(
        rename = "isDefault",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub is_default: bool,
    #[serde(
        rename = "isGlobal",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub is_global: bool,
    #[serde(
        rename = "layout",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub layout: f64,
    #[serde(
        rename = "modelKey",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub model_key: String,
    #[serde(rename = "name", default, deserialize_with = "crate::core::or_default")]
    pub name: String,
    #[serde(
        rename = "owner",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub owner: String,
    #[serde(
        rename = "slots",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub slots: Vec<LiveviewSlot>,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

impl Default for Liveview {
    fn default() -> Self {
        Self {
            id: Default::default(),
            is_default: Default::default(),
            is_global: Default::default(),
            layout: Default::default(),
            model_key: "liveview".into(),
            name: Default::default(),
            owner: Default::default(),
            slots: Default::default(),
            extra: Map::new(),
        }
    }
}

/// LiveviewSlot object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct LiveviewSlot {
    #[serde(
        rename = "cameras",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub cameras: Vec<String>,
    #[serde(
        rename = "cycleInterval",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub cycle_interval: f64,
    #[serde(
        rename = "cycleMode",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub cycle_mode: LiveviewSlotCycleMode,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

crate::core::open_enum! {
    /// Known values. Newer ones are kept in `Unknown`.
    pub enum LiveviewSlotCycleMode {
        Motion = "motion",
        Time = "time",
    }
}

/// ModelUpdateEvent object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct ModelUpdateEvent {
    #[serde(rename = "item", default)]
    pub item: Value,
    #[serde(rename = "type", default, deserialize_with = "crate::core::or_default")]
    pub r#type: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// MotionSettings object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct MotionSettings {
    #[serde(rename = "isEnabled", default, skip_serializing_if = "Option::is_none")]
    pub is_enabled: Option<bool>,
    #[serde(
        rename = "sensitivity",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub sensitivity: Option<f64>,
    #[serde(
        rename = "sensitivityWhenArmed",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub sensitivity_when_armed: Option<f64>,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// NfcCardScannedEvent object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct NfcCardScannedEvent {
    #[serde(
        rename = "device",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub device: String,
    #[serde(
        rename = "end",
        default,
        skip_serializing_if = "Option::is_none",
        deserialize_with = "crate::core::present"
    )]
    pub end: Option<Option<f64>>,
    #[serde(rename = "id", default, deserialize_with = "crate::core::or_default")]
    pub id: String,
    #[serde(
        rename = "metadata",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub metadata: NfcMetadata,
    #[serde(
        rename = "modelKey",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub model_key: String,
    #[serde(
        rename = "start",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub start: f64,
    #[serde(rename = "type", default, deserialize_with = "crate::core::or_default")]
    pub r#type: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

impl Default for NfcCardScannedEvent {
    fn default() -> Self {
        Self {
            device: Default::default(),
            end: Default::default(),
            id: Default::default(),
            metadata: Default::default(),
            model_key: "event".into(),
            start: Default::default(),
            r#type: "nfcCardScanned".into(),
            extra: Map::new(),
        }
    }
}

/// NfcMetadata object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct NfcMetadata {
    #[serde(rename = "nfc", default, deserialize_with = "crate::core::or_default")]
    pub nfc: NfcMetadataNfc,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// NfcMetadataNfc object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct NfcMetadataNfc {
    #[serde(rename = "ulpId", default)]
    pub ulp_id: Option<String>,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// Nvr object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct Nvr {
    #[serde(
        rename = "armMode",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub arm_mode: NvrArmMode,
    #[serde(
        rename = "doorbellSettings",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub doorbell_settings: DoorbellSettings,
    #[serde(
        rename = "featureFlags",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub feature_flags: NvrFeatureFlags,
    #[serde(rename = "guid", default)]
    pub guid: Option<String>,
    #[serde(rename = "id", default, deserialize_with = "crate::core::or_default")]
    pub id: String,
    #[serde(rename = "mac", default, deserialize_with = "crate::core::or_default")]
    pub mac: String,
    #[serde(
        rename = "modelKey",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub model_key: String,
    #[serde(rename = "name", default)]
    pub name: Option<String>,
    #[serde(rename = "type", default, deserialize_with = "crate::core::or_default")]
    pub r#type: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

impl Default for Nvr {
    fn default() -> Self {
        Self {
            arm_mode: Default::default(),
            doorbell_settings: Default::default(),
            feature_flags: Default::default(),
            guid: Default::default(),
            id: Default::default(),
            mac: Default::default(),
            model_key: "nvr".into(),
            name: Default::default(),
            r#type: Default::default(),
            extra: Map::new(),
        }
    }
}

/// NvrArmMode object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct NvrArmMode {
    #[serde(rename = "armProfileId", default)]
    pub arm_profile_id: Option<String>,
    #[serde(rename = "armedAt", default)]
    pub armed_at: Option<f64>,
    #[serde(rename = "breachDetectedAt", default)]
    pub breach_detected_at: Option<f64>,
    #[serde(
        rename = "breachEventCount",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub breach_event_count: f64,
    #[serde(rename = "breachEventId", default)]
    pub breach_event_id: Option<String>,
    #[serde(rename = "breachTriggerEventId", default)]
    pub breach_trigger_event_id: Option<String>,
    #[serde(
        rename = "status",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub status: NvrArmModeStatus,
    #[serde(rename = "willBeArmedAt", default)]
    pub will_be_armed_at: Option<f64>,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

crate::core::open_enum! {
    /// Known values. Newer ones are kept in `Unknown`.
    pub enum NvrArmModeStatus {
        Arming = "arming",
        Armed = "armed",
        Breach = "breach",
        Disabled = "disabled",
    }
}

/// NvrFeatureFlags object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct NvrFeatureFlags {
    #[serde(
        rename = "useExternalAlarmManager",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub use_external_alarm_manager: bool,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

crate::core::open_enum! {
    /// Known values. Newer ones are kept in `Unknown`.
    pub enum ObjectType {
        Person = "person",
        Vehicle = "vehicle",
        Package = "package",
        LicensePlate = "licensePlate",
        Face = "face",
        Animal = "animal",
    }
}

crate::core::open_enum! {
    /// Known values. Newer ones are kept in `Unknown`.
    pub enum OsdOverlayLocation {
        TopLeft = "topLeft",
        TopMiddle = "topMiddle",
        TopRight = "topRight",
        BottomLeft = "bottomLeft",
        BottomMiddle = "bottomMiddle",
        BottomRight = "bottomRight",
    }
}

/// OsdSettings object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct OsdSettings {
    #[serde(
        rename = "isDateEnabled",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub is_date_enabled: bool,
    #[serde(
        rename = "isDebugEnabled",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub is_debug_enabled: bool,
    #[serde(
        rename = "isLogoEnabled",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub is_logo_enabled: bool,
    #[serde(
        rename = "isNameEnabled",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub is_name_enabled: bool,
    #[serde(
        rename = "overlayLocation",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub overlay_location: OsdOverlayLocation,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// PosTransactionRequest object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct PosTransactionRequest {
    #[serde(
        rename = "amount",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub amount: f64,
    #[serde(rename = "currency", default, skip_serializing_if = "Option::is_none")]
    pub currency: Option<String>,
    #[serde(
        rename = "externalId",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub external_id: String,
    #[serde(rename = "lineItems", default, skip_serializing_if = "Option::is_none")]
    pub line_items: Option<Vec<PosTransactionRequestLineItem>>,
    #[serde(rename = "location", default, skip_serializing_if = "Option::is_none")]
    pub location: Option<PosTransactionRequestLocation>,
    #[serde(
        rename = "paymentTypes",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub payment_types: Option<Vec<String>>,
    #[serde(rename = "timestamp", default, skip_serializing_if = "Option::is_none")]
    pub timestamp: Option<i64>,
    #[serde(rename = "type", default, deserialize_with = "crate::core::or_default")]
    pub r#type: PosTransactionRequestType,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// PosTransactionRequestLineItem object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct PosTransactionRequestLineItem {
    #[serde(
        rename = "quantity",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub quantity: i64,
    #[serde(
        rename = "title",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub title: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// PosTransactionRequestLocation object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct PosTransactionRequestLocation {
    #[serde(rename = "id", default, deserialize_with = "crate::core::or_default")]
    pub id: String,
    #[serde(rename = "name", default, skip_serializing_if = "Option::is_none")]
    pub name: Option<String>,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

crate::core::open_enum! {
    /// Known values. Newer ones are kept in `Unknown`.
    pub enum PosTransactionRequestType {
        Sale = "sale",
        Refund = "refund",
    }
}

/// PosTransactionResponse object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct PosTransactionResponse {
    #[serde(
        rename = "created",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub created: bool,
    #[serde(rename = "eventId", default, skip_serializing_if = "Option::is_none")]
    pub event_id: Option<String>,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// Relay object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct Relay {
    #[serde(rename = "guid", default)]
    pub guid: Option<String>,
    #[serde(rename = "id", default, deserialize_with = "crate::core::or_default")]
    pub id: String,
    #[serde(
        rename = "inputs",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub inputs: Vec<RelayInput>,
    #[serde(
        rename = "ledSettings",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub led_settings: RelayLedSettings,
    #[serde(rename = "mac", default, deserialize_with = "crate::core::or_default")]
    pub mac: String,
    #[serde(
        rename = "modelKey",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub model_key: String,
    #[serde(rename = "name", default)]
    pub name: Option<String>,
    #[serde(
        rename = "outputs",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub outputs: Vec<RelayOutput>,
    #[serde(
        rename = "state",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub state: DeviceState,
    #[serde(rename = "type", default)]
    pub r#type: Option<String>,
    #[serde(
        rename = "wirelessConnectionState",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub wireless_connection_state: WirelessConnectionState,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

impl Default for Relay {
    fn default() -> Self {
        Self {
            guid: Default::default(),
            id: Default::default(),
            inputs: Default::default(),
            led_settings: Default::default(),
            mac: Default::default(),
            model_key: "relay".into(),
            name: Default::default(),
            outputs: Default::default(),
            state: Default::default(),
            r#type: Default::default(),
            wireless_connection_state: Default::default(),
            extra: Map::new(),
        }
    }
}

/// RelayInput object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct RelayInput {
    #[serde(rename = "actionOutputId", default)]
    pub action_output_id: Option<f64>,
    #[serde(rename = "actionTrigger", default)]
    pub action_trigger: Option<RelayInputActionTrigger>,
    #[serde(rename = "actionType", default)]
    pub action_type: Option<RelayInputActionType>,
    #[serde(rename = "id", default, deserialize_with = "crate::core::or_default")]
    pub id: f64,
    #[serde(rename = "name", default)]
    pub name: Option<String>,
    #[serde(rename = "state", default)]
    pub state: Option<RelayInputState>,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

crate::core::open_enum! {
    /// Known values. Newer ones are kept in `Unknown`.
    pub enum RelayInputActionTrigger {
        SwitchedOn = "switchedOn",
        SwitchedOff = "switchedOff",
    }
}

crate::core::open_enum! {
    /// Known values. Newer ones are kept in `Unknown`.
    pub enum RelayInputActionType {
        SetOutputOn = "setOutputOn",
        SetOutputOff = "setOutputOff",
        ToggleOutput = "toggleOutput",
        FollowInput = "followInput",
    }
}

/// RelayInputChangedEvent object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct RelayInputChangedEvent {
    #[serde(
        rename = "device",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub device: String,
    #[serde(
        rename = "end",
        default,
        skip_serializing_if = "Option::is_none",
        deserialize_with = "crate::core::present"
    )]
    pub end: Option<Option<f64>>,
    #[serde(rename = "id", default, deserialize_with = "crate::core::or_default")]
    pub id: String,
    #[serde(
        rename = "metadata",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub metadata: RelayInputChangedEventMetadata,
    #[serde(
        rename = "modelKey",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub model_key: String,
    #[serde(
        rename = "start",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub start: f64,
    #[serde(rename = "type", default, deserialize_with = "crate::core::or_default")]
    pub r#type: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

impl Default for RelayInputChangedEvent {
    fn default() -> Self {
        Self {
            device: Default::default(),
            end: Default::default(),
            id: Default::default(),
            metadata: Default::default(),
            model_key: "event".into(),
            start: Default::default(),
            r#type: "relayInputChanged".into(),
            extra: Map::new(),
        }
    }
}

/// RelayInputChangedEventMetadata object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct RelayInputChangedEventMetadata {
    #[serde(
        rename = "inputChannel",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub input_channel: RelayInputChangedEventMetadataInputChannel,
    #[serde(
        rename = "inputState",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub input_state: RelayInputChangedEventMetadataInputState,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// RelayInputChangedEventMetadataInputChannel object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct RelayInputChangedEventMetadataInputChannel {
    #[serde(rename = "text", default, deserialize_with = "crate::core::or_default")]
    pub text: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// RelayInputChangedEventMetadataInputState object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct RelayInputChangedEventMetadataInputState {
    #[serde(rename = "text", default, deserialize_with = "crate::core::or_default")]
    pub text: RelayInputChangedEventMetadataInputStateText,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

crate::core::open_enum! {
    /// Known values. Newer ones are kept in `Unknown`.
    pub enum RelayInputChangedEventMetadataInputStateText {
        CircuitClosed = "circuitClosed",
        CircuitOpen = "circuitOpen",
    }
}

crate::core::open_enum! {
    /// Known values. Newer ones are kept in `Unknown`.
    pub enum RelayInputState {
        On = "on",
        Off = "off",
    }
}

/// RelayLedSettings object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct RelayLedSettings {
    #[serde(
        rename = "isEnabled",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub is_enabled: bool,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// RelayOutput object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct RelayOutput {
    #[serde(rename = "delay", default)]
    pub delay: Option<f64>,
    #[serde(rename = "id", default, deserialize_with = "crate::core::or_default")]
    pub id: f64,
    #[serde(rename = "name", default)]
    pub name: Option<String>,
    #[serde(rename = "pulseDuration", default)]
    pub pulse_duration: Option<f64>,
    #[serde(
        rename = "rebootState",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub reboot_state: RelayOutputRebootState,
    #[serde(rename = "state", default)]
    pub state: Option<RelayOutputState>,
    #[serde(rename = "type", default)]
    pub r#type: Option<RelayOutputType>,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

crate::core::open_enum! {
    /// Known values. Newer ones are kept in `Unknown`.
    pub enum RelayOutputRebootState {
        Restore = "restore",
        On = "on",
        Off = "off",
    }
}

crate::core::open_enum! {
    /// Known values. Newer ones are kept in `Unknown`.
    pub enum RelayOutputState {
        On = "on",
        Off = "off",
        OffOtp = "offOtp",
    }
}

crate::core::open_enum! {
    /// Known values. Newer ones are kept in `Unknown`.
    pub enum RelayOutputType {
        GarageDoor = "garageDoor",
        Gate = "gate",
        Valve = "valve",
        Siren = "siren",
        Custom = "custom",
    }
}

/// RelaysActivateOutputRequest object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct RelaysActivateOutputRequest {
    #[serde(
        rename = "pulseDuration",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub pulse_duration: Option<i64>,
    #[serde(rename = "state", default, skip_serializing_if = "Option::is_none")]
    pub state: Option<RelaysActivateOutputRequestState>,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

crate::core::open_enum! {
    /// Known values. Newer ones are kept in `Unknown`.
    pub enum RelaysActivateOutputRequestState {
        On = "on",
        Off = "off",
    }
}

/// RelaysPatchRequest object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct RelaysPatchRequest {
    #[serde(
        rename = "ledSettings",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub led_settings: Option<RelaysPatchRequestLedSettings>,
    #[serde(rename = "name", default, skip_serializing_if = "Option::is_none")]
    pub name: Option<String>,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// RelaysPatchRequestLedSettings object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct RelaysPatchRequestLedSettings {
    #[serde(rename = "isEnabled", default, skip_serializing_if = "Option::is_none")]
    pub is_enabled: Option<bool>,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// RingEvent object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct RingEvent {
    #[serde(
        rename = "device",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub device: String,
    #[serde(
        rename = "end",
        default,
        skip_serializing_if = "Option::is_none",
        deserialize_with = "crate::core::present"
    )]
    pub end: Option<Option<f64>>,
    #[serde(rename = "id", default, deserialize_with = "crate::core::or_default")]
    pub id: String,
    #[serde(
        rename = "modelKey",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub model_key: String,
    #[serde(
        rename = "start",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub start: f64,
    #[serde(rename = "type", default, deserialize_with = "crate::core::or_default")]
    pub r#type: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

impl Default for RingEvent {
    fn default() -> Self {
        Self {
            device: Default::default(),
            end: Default::default(),
            id: Default::default(),
            model_key: "event".into(),
            start: Default::default(),
            r#type: "ring".into(),
            extra: Map::new(),
        }
    }
}

/// RingSettings object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct RingSettings {
    #[serde(
        rename = "cameraId",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub camera_id: String,
    #[serde(
        rename = "repeatTimes",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub repeat_times: f64,
    #[serde(
        rename = "ringtoneId",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub ringtone_id: String,
    #[serde(
        rename = "volume",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub volume: f64,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// Sensor object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct Sensor {
    #[serde(
        rename = "alarmSettings",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub alarm_settings: AlarmSettings,
    #[serde(rename = "alarmTriggeredAt", default)]
    pub alarm_triggered_at: Option<f64>,
    #[serde(rename = "armProfileIds", default)]
    pub arm_profile_ids: Option<Vec<String>>,
    #[serde(
        rename = "batteryStatus",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub battery_status: BatteryStatus,
    #[serde(rename = "externalLeakDetectedAt", default)]
    pub external_leak_detected_at: Option<f64>,
    #[serde(
        rename = "featureFlags",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub feature_flags: Option<SensorFeatureFlags>,
    #[serde(
        rename = "glassBreakSettings",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub glass_break_settings: GlassBreakSettings,
    #[serde(rename = "guid", default)]
    pub guid: Option<String>,
    #[serde(
        rename = "hasCustomSensitivityWhenArmed",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub has_custom_sensitivity_when_armed: bool,
    #[serde(
        rename = "humiditySettings",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub humidity_settings: HumiditySettings,
    #[serde(rename = "id", default, deserialize_with = "crate::core::or_default")]
    pub id: String,
    #[serde(
        rename = "isMotionDetected",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub is_motion_detected: bool,
    #[serde(rename = "isMountedIncorrectly", default)]
    pub is_mounted_incorrectly: Option<bool>,
    #[serde(rename = "isOpened", default)]
    pub is_opened: Option<bool>,
    #[serde(rename = "leakDetectedAt", default)]
    pub leak_detected_at: Option<f64>,
    #[serde(
        rename = "leakSettings",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub leak_settings: LeakSettings,
    #[serde(
        rename = "lightSettings",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub light_settings: LightSettings,
    #[serde(rename = "mac", default, deserialize_with = "crate::core::or_default")]
    pub mac: String,
    #[serde(
        rename = "modelKey",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub model_key: String,
    #[serde(rename = "motionDetectedAt", default)]
    pub motion_detected_at: Option<f64>,
    #[serde(
        rename = "motionSettings",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub motion_settings: MotionSettings,
    #[serde(
        rename = "mountType",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub mount_type: SensorMountType,
    #[serde(rename = "name", default)]
    pub name: Option<String>,
    #[serde(rename = "openStatusChangedAt", default)]
    pub open_status_changed_at: Option<f64>,
    #[serde(
        rename = "scheduleMode",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub schedule_mode: SensorScheduleMode,
    #[serde(
        rename = "state",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub state: DeviceState,
    #[serde(
        rename = "stats",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub stats: SensorStats,
    #[serde(rename = "tamperingDetectedAt", default)]
    pub tampering_detected_at: Option<f64>,
    #[serde(
        rename = "temperatureSettings",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub temperature_settings: TemperatureSettings,
    #[serde(rename = "type", default)]
    pub r#type: Option<String>,
    #[serde(
        rename = "wirelessConnectionState",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub wireless_connection_state: WirelessConnectionState,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

impl Default for Sensor {
    fn default() -> Self {
        Self {
            alarm_settings: Default::default(),
            alarm_triggered_at: Default::default(),
            arm_profile_ids: Default::default(),
            battery_status: Default::default(),
            external_leak_detected_at: Default::default(),
            feature_flags: Default::default(),
            glass_break_settings: Default::default(),
            guid: Default::default(),
            has_custom_sensitivity_when_armed: Default::default(),
            humidity_settings: Default::default(),
            id: Default::default(),
            is_motion_detected: Default::default(),
            is_mounted_incorrectly: Default::default(),
            is_opened: Default::default(),
            leak_detected_at: Default::default(),
            leak_settings: Default::default(),
            light_settings: Default::default(),
            mac: Default::default(),
            model_key: "sensor".into(),
            motion_detected_at: Default::default(),
            motion_settings: Default::default(),
            mount_type: Default::default(),
            name: Default::default(),
            open_status_changed_at: Default::default(),
            schedule_mode: Default::default(),
            state: Default::default(),
            stats: Default::default(),
            tampering_detected_at: Default::default(),
            temperature_settings: Default::default(),
            r#type: Default::default(),
            wireless_connection_state: Default::default(),
            extra: Map::new(),
        }
    }
}

/// SensorAlarmEvent object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct SensorAlarmEvent {
    #[serde(
        rename = "device",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub device: String,
    #[serde(
        rename = "end",
        default,
        skip_serializing_if = "Option::is_none",
        deserialize_with = "crate::core::present"
    )]
    pub end: Option<Option<f64>>,
    #[serde(rename = "id", default, deserialize_with = "crate::core::or_default")]
    pub id: String,
    #[serde(
        rename = "metadata",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub metadata: SensorAlarmEventMetadata,
    #[serde(
        rename = "modelKey",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub model_key: String,
    #[serde(
        rename = "start",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub start: f64,
    #[serde(rename = "type", default, deserialize_with = "crate::core::or_default")]
    pub r#type: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

impl Default for SensorAlarmEvent {
    fn default() -> Self {
        Self {
            device: Default::default(),
            end: Default::default(),
            id: Default::default(),
            metadata: Default::default(),
            model_key: "event".into(),
            start: Default::default(),
            r#type: "sensorAlarm".into(),
            extra: Map::new(),
        }
    }
}

/// SensorAlarmEventMetadata object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct SensorAlarmEventMetadata {
    #[serde(
        rename = "alarmType",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub alarm_type: SensorAlarmEventMetadataAlarmType,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// SensorAlarmEventMetadataAlarmType object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct SensorAlarmEventMetadataAlarmType {
    #[serde(rename = "text", default, deserialize_with = "crate::core::or_default")]
    pub text: SensorAlarmEventMetadataAlarmTypeText,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

crate::core::open_enum! {
    /// Known values. Newer ones are kept in `Unknown`.
    pub enum SensorAlarmEventMetadataAlarmTypeText {
        Smoke = "smoke",
        Co = "CO",
        GlassBreak = "glassBreak",
        SensorButtonPress = "sensorButtonPress",
        Tamper = "tamper",
        Short = "short",
        Cut = "cut",
    }
}

/// SensorBatteryLowEvent object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct SensorBatteryLowEvent {
    #[serde(
        rename = "device",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub device: String,
    #[serde(
        rename = "end",
        default,
        skip_serializing_if = "Option::is_none",
        deserialize_with = "crate::core::present"
    )]
    pub end: Option<Option<f64>>,
    #[serde(rename = "id", default, deserialize_with = "crate::core::or_default")]
    pub id: String,
    #[serde(
        rename = "metadata",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub metadata: SensorBatteryLowEventMetadata,
    #[serde(
        rename = "modelKey",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub model_key: String,
    #[serde(
        rename = "start",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub start: f64,
    #[serde(rename = "type", default, deserialize_with = "crate::core::or_default")]
    pub r#type: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

impl Default for SensorBatteryLowEvent {
    fn default() -> Self {
        Self {
            device: Default::default(),
            end: Default::default(),
            id: Default::default(),
            metadata: Default::default(),
            model_key: "event".into(),
            start: Default::default(),
            r#type: "sensorBatteryLow".into(),
            extra: Map::new(),
        }
    }
}

/// SensorBatteryLowEventMetadata object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct SensorBatteryLowEventMetadata {
    #[serde(
        rename = "sensorBatteryPercentage",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub sensor_battery_percentage: SensorBatteryLowEventMetadataSensorBatteryPercentage,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// SensorBatteryLowEventMetadataSensorBatteryPercentage object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct SensorBatteryLowEventMetadataSensorBatteryPercentage {
    #[serde(
        rename = "number",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub number: f64,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// SensorButtonPressedEvent object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct SensorButtonPressedEvent {
    #[serde(
        rename = "device",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub device: String,
    #[serde(
        rename = "end",
        default,
        skip_serializing_if = "Option::is_none",
        deserialize_with = "crate::core::present"
    )]
    pub end: Option<Option<f64>>,
    #[serde(rename = "id", default, deserialize_with = "crate::core::or_default")]
    pub id: String,
    #[serde(
        rename = "metadata",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub metadata: SensorButtonPressedEventMetadata,
    #[serde(
        rename = "modelKey",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub model_key: String,
    #[serde(
        rename = "start",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub start: f64,
    #[serde(rename = "type", default, deserialize_with = "crate::core::or_default")]
    pub r#type: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

impl Default for SensorButtonPressedEvent {
    fn default() -> Self {
        Self {
            device: Default::default(),
            end: Default::default(),
            id: Default::default(),
            metadata: Default::default(),
            model_key: "event".into(),
            start: Default::default(),
            r#type: "sensorButtonPressed".into(),
            extra: Map::new(),
        }
    }
}

/// SensorButtonPressedEventMetadata object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct SensorButtonPressedEventMetadata {
    #[serde(
        rename = "button",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub button: SensorButtonPressedEventMetadataButton,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// SensorButtonPressedEventMetadataButton object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct SensorButtonPressedEventMetadataButton {
    #[serde(rename = "text", default, deserialize_with = "crate::core::or_default")]
    pub text: SensorButtonPressedEventMetadataButtonText,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

crate::core::open_enum! {
    /// Known values. Newer ones are kept in `Unknown`.
    pub enum SensorButtonPressedEventMetadataButtonText {
        Function = "function",
        AlarmHubButton = "alarmHubButton",
        Arm = "arm",
        Disarm = "disarm",
        Night = "night",
        Panic = "panic",
        Left = "left",
        Right = "right",
        Input1 = "input1",
        Input2 = "input2",
        Main = "main",
    }
}

/// SensorClosedEvent object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct SensorClosedEvent {
    #[serde(
        rename = "device",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub device: String,
    #[serde(
        rename = "end",
        default,
        skip_serializing_if = "Option::is_none",
        deserialize_with = "crate::core::present"
    )]
    pub end: Option<Option<f64>>,
    #[serde(rename = "id", default, deserialize_with = "crate::core::or_default")]
    pub id: String,
    #[serde(
        rename = "metadata",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub metadata: SensorClosedEventMetadata,
    #[serde(
        rename = "modelKey",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub model_key: String,
    #[serde(
        rename = "start",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub start: f64,
    #[serde(rename = "type", default, deserialize_with = "crate::core::or_default")]
    pub r#type: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

impl Default for SensorClosedEvent {
    fn default() -> Self {
        Self {
            device: Default::default(),
            end: Default::default(),
            id: Default::default(),
            metadata: Default::default(),
            model_key: "event".into(),
            start: Default::default(),
            r#type: "sensorClosed".into(),
            extra: Map::new(),
        }
    }
}

/// SensorClosedEventMetadata object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct SensorClosedEventMetadata {
    #[serde(
        rename = "sensorMountType",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub sensor_mount_type: SensorClosedEventMetadataSensorMountType,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// SensorClosedEventMetadataSensorMountType object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct SensorClosedEventMetadataSensorMountType {
    #[serde(rename = "text", default, deserialize_with = "crate::core::or_default")]
    pub text: SensorMountType,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// SensorCoFaultEvent object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct SensorCoFaultEvent {
    #[serde(
        rename = "device",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub device: String,
    #[serde(
        rename = "end",
        default,
        skip_serializing_if = "Option::is_none",
        deserialize_with = "crate::core::present"
    )]
    pub end: Option<Option<f64>>,
    #[serde(rename = "id", default, deserialize_with = "crate::core::or_default")]
    pub id: String,
    #[serde(
        rename = "modelKey",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub model_key: String,
    #[serde(
        rename = "start",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub start: f64,
    #[serde(rename = "type", default, deserialize_with = "crate::core::or_default")]
    pub r#type: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

impl Default for SensorCoFaultEvent {
    fn default() -> Self {
        Self {
            device: Default::default(),
            end: Default::default(),
            id: Default::default(),
            model_key: "event".into(),
            start: Default::default(),
            r#type: "sensorCoFault".into(),
            extra: Map::new(),
        }
    }
}

/// SensorExtremeValueEvent object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct SensorExtremeValueEvent {
    #[serde(
        rename = "device",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub device: String,
    #[serde(
        rename = "end",
        default,
        skip_serializing_if = "Option::is_none",
        deserialize_with = "crate::core::present"
    )]
    pub end: Option<Option<f64>>,
    #[serde(rename = "id", default, deserialize_with = "crate::core::or_default")]
    pub id: String,
    #[serde(
        rename = "metadata",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub metadata: SensorExtremeValueEventMetadata,
    #[serde(
        rename = "modelKey",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub model_key: String,
    #[serde(
        rename = "start",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub start: f64,
    #[serde(rename = "type", default, deserialize_with = "crate::core::or_default")]
    pub r#type: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

impl Default for SensorExtremeValueEvent {
    fn default() -> Self {
        Self {
            device: Default::default(),
            end: Default::default(),
            id: Default::default(),
            metadata: Default::default(),
            model_key: "event".into(),
            start: Default::default(),
            r#type: "sensorExtremeValues".into(),
            extra: Map::new(),
        }
    }
}

/// SensorExtremeValueEventMetadata object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct SensorExtremeValueEventMetadata {
    #[serde(
        rename = "sensorType",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub sensor_type: SensorExtremeValueEventMetadataSensorType,
    #[serde(
        rename = "sensorValue",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub sensor_value: SensorExtremeValueEventMetadataSensorValue,
    #[serde(
        rename = "status",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub status: SensorExtremeValueEventMetadataStatus,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// SensorExtremeValueEventMetadataSensorType object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct SensorExtremeValueEventMetadataSensorType {
    #[serde(rename = "text", default, deserialize_with = "crate::core::or_default")]
    pub text: SensorExtremeValueEventMetadataSensorTypeText,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

crate::core::open_enum! {
    /// Known values. Newer ones are kept in `Unknown`.
    pub enum SensorExtremeValueEventMetadataSensorTypeText {
        Temperature = "temperature",
        Light = "light",
        Humidity = "humidity",
        Aqi = "aqi",
        Vape = "vape",
        Tvoc = "tvoc",
        Pm1P0 = "pm1p0",
        Pm2P5 = "pm2p5",
        Pm4P0 = "pm4p0",
        Pm10P0 = "pm10p0",
        Nox = "nox",
        Co2 = "co2",
        Voc = "voc",
    }
}

/// SensorExtremeValueEventMetadataSensorValue object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct SensorExtremeValueEventMetadataSensorValue {
    #[serde(rename = "text", default, deserialize_with = "crate::core::or_default")]
    pub text: f64,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// SensorExtremeValueEventMetadataStatus object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct SensorExtremeValueEventMetadataStatus {
    #[serde(rename = "text", default, deserialize_with = "crate::core::or_default")]
    pub text: SensorStatus,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// SensorFeatureFlags object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct SensorFeatureFlags {
    #[serde(rename = "humidity", default, skip_serializing_if = "Option::is_none")]
    pub humidity: Option<SensorIntegrationFeatureCapability>,
    #[serde(rename = "light", default, skip_serializing_if = "Option::is_none")]
    pub light: Option<SensorIntegrationFeatureCapability>,
    #[serde(rename = "motion", default, skip_serializing_if = "Option::is_none")]
    pub motion: Option<SensorIntegrationFeatureCapability>,
    #[serde(rename = "open", default, skip_serializing_if = "Option::is_none")]
    pub open: Option<SensorIntegrationFeatureCapability>,
    #[serde(rename = "smoke", default, skip_serializing_if = "Option::is_none")]
    pub smoke: Option<SensorIntegrationFeatureCapability>,
    #[serde(rename = "tamper", default, skip_serializing_if = "Option::is_none")]
    pub tamper: Option<SensorIntegrationFeatureCapability>,
    #[serde(
        rename = "temperature",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub temperature: Option<SensorIntegrationFeatureCapability>,
    #[serde(rename = "waterLeak", default, skip_serializing_if = "Option::is_none")]
    pub water_leak: Option<SensorIntegrationFeatureCapability>,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// SensorIntegrationFeatureCapability object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct SensorIntegrationFeatureCapability {
    #[serde(
        rename = "channelCount",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub channel_count: i64,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// SensorMotionEvent object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct SensorMotionEvent {
    #[serde(
        rename = "device",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub device: String,
    #[serde(
        rename = "end",
        default,
        skip_serializing_if = "Option::is_none",
        deserialize_with = "crate::core::present"
    )]
    pub end: Option<Option<f64>>,
    #[serde(rename = "id", default, deserialize_with = "crate::core::or_default")]
    pub id: String,
    #[serde(
        rename = "modelKey",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub model_key: String,
    #[serde(
        rename = "start",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub start: f64,
    #[serde(rename = "type", default, deserialize_with = "crate::core::or_default")]
    pub r#type: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

impl Default for SensorMotionEvent {
    fn default() -> Self {
        Self {
            device: Default::default(),
            end: Default::default(),
            id: Default::default(),
            model_key: "event".into(),
            start: Default::default(),
            r#type: "sensorMotion".into(),
            extra: Map::new(),
        }
    }
}

crate::core::open_enum! {
    /// Known values. Newer ones are kept in `Unknown`.
    pub enum SensorMountType {
        Door = "door",
        Window = "window",
        Garage = "garage",
        Leak = "leak",
        None = "none",
    }
}

/// SensorOpenEvent object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct SensorOpenEvent {
    #[serde(
        rename = "device",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub device: String,
    #[serde(
        rename = "end",
        default,
        skip_serializing_if = "Option::is_none",
        deserialize_with = "crate::core::present"
    )]
    pub end: Option<Option<f64>>,
    #[serde(rename = "id", default, deserialize_with = "crate::core::or_default")]
    pub id: String,
    #[serde(
        rename = "metadata",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub metadata: SensorOpenEventMetadata,
    #[serde(
        rename = "modelKey",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub model_key: String,
    #[serde(
        rename = "start",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub start: f64,
    #[serde(rename = "type", default, deserialize_with = "crate::core::or_default")]
    pub r#type: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

impl Default for SensorOpenEvent {
    fn default() -> Self {
        Self {
            device: Default::default(),
            end: Default::default(),
            id: Default::default(),
            metadata: Default::default(),
            model_key: "event".into(),
            start: Default::default(),
            r#type: "sensorOpened".into(),
            extra: Map::new(),
        }
    }
}

/// SensorOpenEventMetadata object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct SensorOpenEventMetadata {
    #[serde(
        rename = "sensorMountType",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub sensor_mount_type: SensorOpenEventMetadataSensorMountType,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// SensorOpenEventMetadataSensorMountType object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct SensorOpenEventMetadataSensorMountType {
    #[serde(rename = "text", default, deserialize_with = "crate::core::or_default")]
    pub text: SensorMountType,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

crate::core::open_enum! {
    /// Known values. Newer ones are kept in `Unknown`.
    pub enum SensorScheduleMode {
        Always = "always",
        WhenArmed = "when_armed",
    }
}

/// SensorSmokeBatteryLowEvent object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct SensorSmokeBatteryLowEvent {
    #[serde(
        rename = "device",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub device: String,
    #[serde(
        rename = "end",
        default,
        skip_serializing_if = "Option::is_none",
        deserialize_with = "crate::core::present"
    )]
    pub end: Option<Option<f64>>,
    #[serde(rename = "id", default, deserialize_with = "crate::core::or_default")]
    pub id: String,
    #[serde(
        rename = "modelKey",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub model_key: String,
    #[serde(
        rename = "start",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub start: f64,
    #[serde(rename = "type", default, deserialize_with = "crate::core::or_default")]
    pub r#type: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

impl Default for SensorSmokeBatteryLowEvent {
    fn default() -> Self {
        Self {
            device: Default::default(),
            end: Default::default(),
            id: Default::default(),
            model_key: "event".into(),
            start: Default::default(),
            r#type: "sensorSmokeBatteryLow".into(),
            extra: Map::new(),
        }
    }
}

/// SensorSmokeEndOfLifeEvent object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct SensorSmokeEndOfLifeEvent {
    #[serde(
        rename = "device",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub device: String,
    #[serde(
        rename = "end",
        default,
        skip_serializing_if = "Option::is_none",
        deserialize_with = "crate::core::present"
    )]
    pub end: Option<Option<f64>>,
    #[serde(rename = "id", default, deserialize_with = "crate::core::or_default")]
    pub id: String,
    #[serde(
        rename = "modelKey",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub model_key: String,
    #[serde(
        rename = "start",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub start: f64,
    #[serde(rename = "type", default, deserialize_with = "crate::core::or_default")]
    pub r#type: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

impl Default for SensorSmokeEndOfLifeEvent {
    fn default() -> Self {
        Self {
            device: Default::default(),
            end: Default::default(),
            id: Default::default(),
            model_key: "event".into(),
            start: Default::default(),
            r#type: "sensorSmokeEndOfLife".into(),
            extra: Map::new(),
        }
    }
}

/// SensorSmokeFaultEvent object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct SensorSmokeFaultEvent {
    #[serde(
        rename = "device",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub device: String,
    #[serde(
        rename = "end",
        default,
        skip_serializing_if = "Option::is_none",
        deserialize_with = "crate::core::present"
    )]
    pub end: Option<Option<f64>>,
    #[serde(rename = "id", default, deserialize_with = "crate::core::or_default")]
    pub id: String,
    #[serde(
        rename = "modelKey",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub model_key: String,
    #[serde(
        rename = "start",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub start: f64,
    #[serde(rename = "type", default, deserialize_with = "crate::core::or_default")]
    pub r#type: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

impl Default for SensorSmokeFaultEvent {
    fn default() -> Self {
        Self {
            device: Default::default(),
            end: Default::default(),
            id: Default::default(),
            model_key: "event".into(),
            start: Default::default(),
            r#type: "sensorSmokeFault".into(),
            extra: Map::new(),
        }
    }
}

/// SensorSmokeNeedsCleaningEvent object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct SensorSmokeNeedsCleaningEvent {
    #[serde(
        rename = "device",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub device: String,
    #[serde(
        rename = "end",
        default,
        skip_serializing_if = "Option::is_none",
        deserialize_with = "crate::core::present"
    )]
    pub end: Option<Option<f64>>,
    #[serde(rename = "id", default, deserialize_with = "crate::core::or_default")]
    pub id: String,
    #[serde(
        rename = "modelKey",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub model_key: String,
    #[serde(
        rename = "start",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub start: f64,
    #[serde(rename = "type", default, deserialize_with = "crate::core::or_default")]
    pub r#type: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

impl Default for SensorSmokeNeedsCleaningEvent {
    fn default() -> Self {
        Self {
            device: Default::default(),
            end: Default::default(),
            id: Default::default(),
            model_key: "event".into(),
            start: Default::default(),
            r#type: "sensorSmokeNeedsCleaning".into(),
            extra: Map::new(),
        }
    }
}

/// SensorSmokeTestEvent object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct SensorSmokeTestEvent {
    #[serde(
        rename = "device",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub device: String,
    #[serde(
        rename = "end",
        default,
        skip_serializing_if = "Option::is_none",
        deserialize_with = "crate::core::present"
    )]
    pub end: Option<Option<f64>>,
    #[serde(rename = "id", default, deserialize_with = "crate::core::or_default")]
    pub id: String,
    #[serde(
        rename = "metadata",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub metadata: SensorSmokeTestEventMetadata,
    #[serde(
        rename = "modelKey",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub model_key: String,
    #[serde(
        rename = "start",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub start: f64,
    #[serde(rename = "type", default, deserialize_with = "crate::core::or_default")]
    pub r#type: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

impl Default for SensorSmokeTestEvent {
    fn default() -> Self {
        Self {
            device: Default::default(),
            end: Default::default(),
            id: Default::default(),
            metadata: Default::default(),
            model_key: "event".into(),
            start: Default::default(),
            r#type: "sensorSmokeTest".into(),
            extra: Map::new(),
        }
    }
}

/// SensorSmokeTestEventMetadata object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct SensorSmokeTestEventMetadata {
    #[serde(rename = "source", default, skip_serializing_if = "Option::is_none")]
    pub source: Option<SensorSmokeTestEventMetadataSource>,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

crate::core::open_enum! {
    /// Known values. Newer ones are kept in `Unknown`.
    pub enum SensorSmokeTestEventMetadataSource {
        Remote = "remote",
        Local = "local",
    }
}

/// SensorStats object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct SensorStats {
    #[serde(rename = "humidity", default, skip_serializing_if = "Option::is_none")]
    pub humidity: Option<SensorStatsHumidity>,
    #[serde(rename = "light", default, skip_serializing_if = "Option::is_none")]
    pub light: Option<SensorStatsLight>,
    #[serde(
        rename = "temperature",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub temperature: Option<SensorStatsTemperature>,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// SensorStatsHumidity object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct SensorStatsHumidity {
    #[serde(rename = "status", default, skip_serializing_if = "Option::is_none")]
    pub status: Option<SensorStatus>,
    #[serde(
        rename = "value",
        default,
        skip_serializing_if = "Option::is_none",
        deserialize_with = "crate::core::present"
    )]
    pub value: Option<Option<f64>>,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// SensorStatsLight object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct SensorStatsLight {
    #[serde(rename = "status", default, skip_serializing_if = "Option::is_none")]
    pub status: Option<SensorStatus>,
    #[serde(
        rename = "value",
        default,
        skip_serializing_if = "Option::is_none",
        deserialize_with = "crate::core::present"
    )]
    pub value: Option<Option<f64>>,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// SensorStatsTemperature object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct SensorStatsTemperature {
    #[serde(rename = "status", default, skip_serializing_if = "Option::is_none")]
    pub status: Option<SensorStatus>,
    #[serde(
        rename = "value",
        default,
        skip_serializing_if = "Option::is_none",
        deserialize_with = "crate::core::present"
    )]
    pub value: Option<Option<f64>>,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

crate::core::open_enum! {
    /// Known values. Newer ones are kept in `Unknown`.
    pub enum SensorStatus {
        Neutral = "neutral",
        Low = "low",
        Safe = "safe",
        High = "high",
        UnknownValue = "unknown",
    }
}

/// SensorTamperEvent object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct SensorTamperEvent {
    #[serde(
        rename = "device",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub device: String,
    #[serde(
        rename = "end",
        default,
        skip_serializing_if = "Option::is_none",
        deserialize_with = "crate::core::present"
    )]
    pub end: Option<Option<f64>>,
    #[serde(rename = "id", default, deserialize_with = "crate::core::or_default")]
    pub id: String,
    #[serde(
        rename = "modelKey",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub model_key: String,
    #[serde(
        rename = "start",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub start: f64,
    #[serde(rename = "type", default, deserialize_with = "crate::core::or_default")]
    pub r#type: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

impl Default for SensorTamperEvent {
    fn default() -> Self {
        Self {
            device: Default::default(),
            end: Default::default(),
            id: Default::default(),
            model_key: "event".into(),
            start: Default::default(),
            r#type: "sensorTamper".into(),
            extra: Map::new(),
        }
    }
}

/// SensorVapeEvent object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct SensorVapeEvent {
    #[serde(
        rename = "device",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub device: String,
    #[serde(
        rename = "end",
        default,
        skip_serializing_if = "Option::is_none",
        deserialize_with = "crate::core::present"
    )]
    pub end: Option<Option<f64>>,
    #[serde(rename = "id", default, deserialize_with = "crate::core::or_default")]
    pub id: String,
    #[serde(
        rename = "modelKey",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub model_key: String,
    #[serde(
        rename = "start",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub start: f64,
    #[serde(rename = "type", default, deserialize_with = "crate::core::or_default")]
    pub r#type: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

impl Default for SensorVapeEvent {
    fn default() -> Self {
        Self {
            device: Default::default(),
            end: Default::default(),
            id: Default::default(),
            model_key: "event".into(),
            start: Default::default(),
            r#type: "sensorVape".into(),
            extra: Map::new(),
        }
    }
}

/// SensorWaterLeakEvent object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct SensorWaterLeakEvent {
    #[serde(
        rename = "device",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub device: String,
    #[serde(
        rename = "end",
        default,
        skip_serializing_if = "Option::is_none",
        deserialize_with = "crate::core::present"
    )]
    pub end: Option<Option<f64>>,
    #[serde(rename = "id", default, deserialize_with = "crate::core::or_default")]
    pub id: String,
    #[serde(
        rename = "metadata",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub metadata: SensorWaterLeakEventMetadata,
    #[serde(
        rename = "modelKey",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub model_key: String,
    #[serde(
        rename = "start",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub start: f64,
    #[serde(rename = "type", default, deserialize_with = "crate::core::or_default")]
    pub r#type: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

impl Default for SensorWaterLeakEvent {
    fn default() -> Self {
        Self {
            device: Default::default(),
            end: Default::default(),
            id: Default::default(),
            metadata: Default::default(),
            model_key: "event".into(),
            start: Default::default(),
            r#type: "sensorWaterLeak".into(),
            extra: Map::new(),
        }
    }
}

/// SensorWaterLeakEventMetadata object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct SensorWaterLeakEventMetadata {
    #[serde(
        rename = "sensorMountType",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub sensor_mount_type: SensorWaterLeakEventMetadataSensorMountType,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// SensorWaterLeakEventMetadataSensorMountType object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct SensorWaterLeakEventMetadataSensorMountType {
    #[serde(rename = "text", default, deserialize_with = "crate::core::or_default")]
    pub text: SensorMountType,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// SensorsPatchRequest object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct SensorsPatchRequest {
    #[serde(
        rename = "alarmSettings",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub alarm_settings: Option<AlarmSettings>,
    #[serde(
        rename = "armProfileIds",
        default,
        skip_serializing_if = "Option::is_none",
        deserialize_with = "crate::core::present"
    )]
    pub arm_profile_ids: Option<Option<Vec<String>>>,
    #[serde(
        rename = "glassBreakSettings",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub glass_break_settings: Option<GlassBreakSettings>,
    #[serde(
        rename = "hasCustomSensitivityWhenArmed",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub has_custom_sensitivity_when_armed: Option<bool>,
    #[serde(
        rename = "humiditySettings",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub humidity_settings: Option<HumiditySettings>,
    #[serde(
        rename = "lightSettings",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub light_settings: Option<LightSettings>,
    #[serde(
        rename = "motionSettings",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub motion_settings: Option<MotionSettings>,
    #[serde(rename = "name", default, skip_serializing_if = "Option::is_none")]
    pub name: Option<String>,
    #[serde(
        rename = "scheduleMode",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub schedule_mode: Option<SensorsPatchRequestScheduleMode>,
    #[serde(
        rename = "temperatureSettings",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub temperature_settings: Option<TemperatureSettings>,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

crate::core::open_enum! {
    /// Known values. Newer ones are kept in `Unknown`.
    pub enum SensorsPatchRequestScheduleMode {
        Always = "always",
        WhenArmed = "when_armed",
    }
}

/// SignalState object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct SignalState {
    #[serde(rename = "signalQuality", default)]
    pub signal_quality: Option<f64>,
    #[serde(rename = "signalStrength", default)]
    pub signal_strength: Option<f64>,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// Siren object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct Siren {
    #[serde(
        rename = "connectionType",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub connection_type: SirenConnectionType,
    #[serde(rename = "guid", default)]
    pub guid: Option<String>,
    #[serde(rename = "id", default, deserialize_with = "crate::core::or_default")]
    pub id: String,
    #[serde(
        rename = "ledSettings",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub led_settings: SirenLedSettingsExternal,
    #[serde(rename = "mac", default, deserialize_with = "crate::core::or_default")]
    pub mac: String,
    #[serde(
        rename = "modelKey",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub model_key: String,
    #[serde(rename = "name", default)]
    pub name: Option<String>,
    #[serde(
        rename = "sirenStatus",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub siren_status: SirenStatus,
    #[serde(
        rename = "state",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub state: DeviceState,
    #[serde(rename = "type", default)]
    pub r#type: Option<String>,
    #[serde(
        rename = "volume",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub volume: i64,
    #[serde(
        rename = "wirelessConnectionState",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub wireless_connection_state: WirelessConnectionState,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

impl Default for Siren {
    fn default() -> Self {
        Self {
            connection_type: Default::default(),
            guid: Default::default(),
            id: Default::default(),
            led_settings: Default::default(),
            mac: Default::default(),
            model_key: "siren".into(),
            name: Default::default(),
            siren_status: Default::default(),
            state: Default::default(),
            r#type: Default::default(),
            volume: Default::default(),
            wireless_connection_state: Default::default(),
            extra: Map::new(),
        }
    }
}

crate::core::open_enum! {
    /// Known values. Newer ones are kept in `Unknown`.
    pub enum SirenConnectionType {
        Ucp4 = "ucp4",
        Lora = "lora",
    }
}

/// SirenLedSettingsExternal object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct SirenLedSettingsExternal {
    #[serde(
        rename = "isEnabled",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub is_enabled: bool,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// SirenStatus object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct SirenStatus {
    #[serde(rename = "activatedAt", default)]
    pub activated_at: Option<f64>,
    #[serde(rename = "duration", default)]
    pub duration: Option<f64>,
    #[serde(
        rename = "isActive",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub is_active: bool,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// SirensPatchRequest object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct SirensPatchRequest {
    #[serde(
        rename = "ledSettings",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub led_settings: Option<SirenLedSettingsExternal>,
    #[serde(rename = "name", default, skip_serializing_if = "Option::is_none")]
    pub name: Option<String>,
    #[serde(rename = "volume", default, skip_serializing_if = "Option::is_none")]
    pub volume: Option<i64>,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// SirensPlayRequest object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct SirensPlayRequest {
    #[serde(rename = "duration", default, skip_serializing_if = "Option::is_none")]
    pub duration: Option<f64>,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// SirensTestSoundRequest object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct SirensTestSoundRequest {
    #[serde(rename = "volume", default, skip_serializing_if = "Option::is_none")]
    pub volume: Option<i64>,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// SmartDetectSettings object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct SmartDetectSettings {
    #[serde(
        rename = "audioTypes",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub audio_types: Vec<AudioType>,
    #[serde(
        rename = "objectTypes",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub object_types: Vec<ObjectType>,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

crate::core::open_enum! {
    /// Known values. Newer ones are kept in `Unknown`.
    pub enum SnapshotChannel {
        Main = "main",
        Package = "package",
    }
}

/// Speaker object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct Speaker {
    #[serde(
        rename = "featureFlags",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub feature_flags: SpeakerFeatureFlags,
    #[serde(rename = "guid", default)]
    pub guid: Option<String>,
    #[serde(rename = "id", default, deserialize_with = "crate::core::or_default")]
    pub id: String,
    #[serde(
        rename = "isMicEnabled",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub is_mic_enabled: bool,
    #[serde(rename = "mac", default, deserialize_with = "crate::core::or_default")]
    pub mac: String,
    #[serde(
        rename = "micVolume",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub mic_volume: i64,
    #[serde(
        rename = "modelKey",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub model_key: String,
    #[serde(rename = "name", default)]
    pub name: Option<String>,
    #[serde(
        rename = "speakerState",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub speaker_state: SpeakerState,
    #[serde(
        rename = "state",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub state: DeviceState,
    #[serde(rename = "type", default)]
    pub r#type: Option<String>,
    #[serde(
        rename = "volume",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub volume: i64,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

impl Default for Speaker {
    fn default() -> Self {
        Self {
            feature_flags: Default::default(),
            guid: Default::default(),
            id: Default::default(),
            is_mic_enabled: Default::default(),
            mac: Default::default(),
            mic_volume: Default::default(),
            model_key: "speaker".into(),
            name: Default::default(),
            speaker_state: Default::default(),
            state: Default::default(),
            r#type: Default::default(),
            volume: Default::default(),
            extra: Map::new(),
        }
    }
}

/// SpeakerFeatureFlags object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct SpeakerFeatureFlags {
    #[serde(
        rename = "hasMic",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub has_mic: bool,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// SpeakerState object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct SpeakerState {
    #[serde(rename = "mode", default, deserialize_with = "crate::core::or_default")]
    pub mode: SpeakerStateMode,
    #[serde(
        rename = "status",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub status: SpeakerStateStatus,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

crate::core::open_enum! {
    /// Known values. Newer ones are kept in `Unknown`.
    pub enum SpeakerStateMode {
        Listen = "listen",
        Talk = "talk",
    }
}

crate::core::open_enum! {
    /// Known values. Newer ones are kept in `Unknown`.
    pub enum SpeakerStateStatus {
        Idle = "idle",
        Streaming = "streaming",
        Playing = "playing",
        TtsPlaying = "tts_playing",
        Uploading = "uploading",
    }
}

/// SpeakersPatchRequest object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct SpeakersPatchRequest {
    #[serde(
        rename = "isMicEnabled",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub is_mic_enabled: Option<bool>,
    #[serde(rename = "micVolume", default, skip_serializing_if = "Option::is_none")]
    pub mic_volume: Option<i64>,
    #[serde(rename = "name", default, skip_serializing_if = "Option::is_none")]
    pub name: Option<String>,
    #[serde(rename = "volume", default, skip_serializing_if = "Option::is_none")]
    pub volume: Option<i64>,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// SpeakersTestSoundRequest object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct SpeakersTestSoundRequest {
    #[serde(rename = "volume", default, skip_serializing_if = "Option::is_none")]
    pub volume: Option<i64>,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// TalkbackSession object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct TalkbackSession {
    #[serde(
        rename = "bitsPerSample",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub bits_per_sample: i64,
    #[serde(
        rename = "codec",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub codec: String,
    #[serde(
        rename = "samplingRate",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub sampling_rate: i64,
    #[serde(rename = "url", default, deserialize_with = "crate::core::or_default")]
    pub url: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// TemperatureSettings object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct TemperatureSettings {
    #[serde(
        rename = "highThreshold",
        default,
        skip_serializing_if = "Option::is_none",
        deserialize_with = "crate::core::present"
    )]
    pub high_threshold: Option<Option<f64>>,
    #[serde(rename = "isEnabled", default, skip_serializing_if = "Option::is_none")]
    pub is_enabled: Option<bool>,
    #[serde(
        rename = "lowThreshold",
        default,
        skip_serializing_if = "Option::is_none",
        deserialize_with = "crate::core::present"
    )]
    pub low_threshold: Option<Option<f64>>,
    #[serde(rename = "margin", default, skip_serializing_if = "Option::is_none")]
    pub margin: Option<f64>,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// UlpUser object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct UlpUser {
    #[serde(
        rename = "email",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub email: String,
    #[serde(
        rename = "firstName",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub first_name: String,
    #[serde(
        rename = "fullName",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub full_name: String,
    #[serde(rename = "id", default, deserialize_with = "crate::core::or_default")]
    pub id: String,
    #[serde(
        rename = "lastName",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub last_name: String,
    #[serde(
        rename = "modelKey",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub model_key: String,
    #[serde(
        rename = "status",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub status: UlpUserStatus,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

impl Default for UlpUser {
    fn default() -> Self {
        Self {
            email: Default::default(),
            first_name: Default::default(),
            full_name: Default::default(),
            id: Default::default(),
            last_name: Default::default(),
            model_key: "ulpUser".into(),
            status: Default::default(),
            extra: Map::new(),
        }
    }
}

crate::core::open_enum! {
    /// Known values. Newer ones are kept in `Unknown`.
    pub enum UlpUserStatus {
        Active = "ACTIVE",
        Deactivated = "DEACTIVATED",
    }
}

/// User object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct User {
    #[serde(rename = "email", default)]
    pub email: Option<String>,
    #[serde(rename = "firstName", default)]
    pub first_name: Option<String>,
    #[serde(rename = "id", default, deserialize_with = "crate::core::or_default")]
    pub id: String,
    #[serde(rename = "lastName", default)]
    pub last_name: Option<String>,
    #[serde(
        rename = "modelKey",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub model_key: String,
    #[serde(rename = "name", default, deserialize_with = "crate::core::or_default")]
    pub name: String,
    #[serde(rename = "ucoreUserId", default)]
    pub ucore_user_id: Option<String>,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

impl Default for User {
    fn default() -> Self {
        Self {
            email: Default::default(),
            first_name: Default::default(),
            id: Default::default(),
            last_name: Default::default(),
            model_key: "user".into(),
            name: Default::default(),
            ucore_user_id: Default::default(),
            extra: Map::new(),
        }
    }
}

crate::core::open_enum! {
    /// Known values. Newer ones are kept in `Unknown`.
    pub enum VideoMode {
        Default = "default",
        HighFps = "highFps",
        Sport = "sport",
        SlowShutter = "slowShutter",
        LprReflex = "lprReflex",
        LprNoneReflex = "lprNoneReflex",
        AntiFlicker = "antiFlicker",
    }
}

/// Viewer object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct Viewer {
    #[serde(rename = "guid", default)]
    pub guid: Option<String>,
    #[serde(rename = "id", default, deserialize_with = "crate::core::or_default")]
    pub id: String,
    #[serde(rename = "liveview", default)]
    pub liveview: Option<String>,
    #[serde(rename = "mac", default, deserialize_with = "crate::core::or_default")]
    pub mac: String,
    #[serde(
        rename = "modelKey",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub model_key: String,
    #[serde(rename = "name", default)]
    pub name: Option<String>,
    #[serde(
        rename = "state",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub state: DeviceState,
    #[serde(
        rename = "streamLimit",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub stream_limit: f64,
    #[serde(rename = "type", default)]
    pub r#type: Option<String>,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

impl Default for Viewer {
    fn default() -> Self {
        Self {
            guid: Default::default(),
            id: Default::default(),
            liveview: Default::default(),
            mac: Default::default(),
            model_key: "viewer".into(),
            name: Default::default(),
            state: Default::default(),
            stream_limit: Default::default(),
            r#type: Default::default(),
            extra: Map::new(),
        }
    }
}

/// ViewersPatchRequest object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct ViewersPatchRequest {
    #[serde(
        rename = "liveview",
        default,
        skip_serializing_if = "Option::is_none",
        deserialize_with = "crate::core::present"
    )]
    pub liveview: Option<Option<String>>,
    #[serde(rename = "name", default, skip_serializing_if = "Option::is_none")]
    pub name: Option<String>,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// WirelessBatteryStatus object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct WirelessBatteryStatus {
    #[serde(
        rename = "isLow",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub is_low: bool,
    #[serde(rename = "percentage", default)]
    pub percentage: Option<f64>,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// WirelessConnectionState object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct WirelessConnectionState {
    #[serde(
        rename = "batteryStatus",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub battery_status: WirelessBatteryStatus,
    #[serde(rename = "bridge", default)]
    pub bridge: Option<String>,
    #[serde(
        rename = "signalState",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub signal_state: SignalState,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

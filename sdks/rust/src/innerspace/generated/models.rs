// Code generated from the official UniFi InnerSpace API v1.3.23. DO NOT EDIT.

use serde::{Deserialize, Serialize};
use serde_json::{Map, Value};

/// The contract version this module was generated from.
pub const API_VERSION: &str = "v1.3.23";

/// AccessPoint object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct AccessPoint {
    #[serde(
        rename = "azimuth",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub azimuth: f64,
    #[serde(
        rename = "floor_plan_id",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub floor_plan_id: String,
    #[serde(
        rename = "height",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub height: f64,
    #[serde(rename = "id", default, deserialize_with = "crate::core::or_default")]
    pub id: String,
    #[serde(rename = "mac", default)]
    pub mac: Option<String>,
    #[serde(
        rename = "model",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub model: String,
    #[serde(rename = "mount", default)]
    pub mount: Option<AccessPointMount>,
    #[serde(rename = "name", default, deserialize_with = "crate::core::or_default")]
    pub name: String,
    #[serde(rename = "serial", default)]
    pub serial: Option<String>,
    #[serde(
        rename = "status",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub status: AccessPointStatus,
    #[serde(rename = "x", default, deserialize_with = "crate::core::or_default")]
    pub x: f64,
    #[serde(rename = "y", default, deserialize_with = "crate::core::or_default")]
    pub y: f64,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// AccessPointList object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct AccessPointList {
    #[serde(
        rename = "access_points",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub access_points: Vec<AccessPoint>,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

crate::core::open_enum! {
    /// Known values. Newer ones are kept in `Unknown`.
    pub enum AccessPointMount {
        Ceiling = "ceiling",
        Wall = "wall",
        Rack = "rack",
        Floor = "floor",
    }
}

crate::core::open_enum! {
    /// Known values. Newer ones are kept in `Unknown`.
    pub enum AccessPointStatus {
        Online = "online",
        Offline = "offline",
    }
}

/// AttenuationObjectType object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct AttenuationObjectType {
    #[serde(rename = "id", default, deserialize_with = "crate::core::or_default")]
    pub id: String,
    #[serde(rename = "name", default, deserialize_with = "crate::core::or_default")]
    pub name: String,
    #[serde(
        rename = "projectId",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub project_id: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// FloorPlan object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct FloorPlan {
    #[serde(
        rename = "floor_number",
        default,
        skip_serializing_if = "Option::is_none"
    )]
    pub floor_number: Option<f64>,
    #[serde(rename = "height", default, skip_serializing_if = "Option::is_none")]
    pub height: Option<f64>,
    #[serde(rename = "id", default, deserialize_with = "crate::core::or_default")]
    pub id: String,
    #[serde(rename = "image_url", default, skip_serializing_if = "Option::is_none")]
    pub image_url: Option<String>,
    #[serde(rename = "name", default, deserialize_with = "crate::core::or_default")]
    pub name: String,
    #[serde(rename = "origin_x", default, skip_serializing_if = "Option::is_none")]
    pub origin_x: Option<f64>,
    #[serde(rename = "origin_y", default, skip_serializing_if = "Option::is_none")]
    pub origin_y: Option<f64>,
    #[serde(rename = "ppm", default, skip_serializing_if = "Option::is_none")]
    pub ppm: Option<f64>,
    #[serde(rename = "site_id", default, skip_serializing_if = "Option::is_none")]
    pub site_id: Option<String>,
    #[serde(rename = "width", default, skip_serializing_if = "Option::is_none")]
    pub width: Option<f64>,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// FloorPlanList object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct FloorPlanList {
    #[serde(
        rename = "floor_plans",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub floor_plans: Vec<FloorPlan>,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

crate::core::open_enum! {
    /// Known values. Newer ones are kept in `Unknown`.
    pub enum GetProjectMode {
        N3D = "3D",
        N2D = "2D",
    }
}

/// Inventory object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct Inventory {
    #[serde(
        rename = "devices",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub devices: Vec<InventoryDevice>,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// InventoryDevice object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct InventoryDevice {
    #[serde(rename = "id", default, deserialize_with = "crate::core::or_default")]
    pub id: String,
    #[serde(rename = "mac", default)]
    pub mac: Option<String>,
    #[serde(
        rename = "model",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub model: String,
    #[serde(rename = "name", default, deserialize_with = "crate::core::or_default")]
    pub name: String,
    #[serde(rename = "serial", default)]
    pub serial: Option<String>,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// Plan object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct Plan {
    #[serde(rename = "attenuation", default)]
    pub attenuation: Option<f64>,
    #[serde(
        rename = "createdAt",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub created_at: String,
    #[serde(rename = "id", default, deserialize_with = "crate::core::or_default")]
    pub id: String,
    #[serde(rename = "location", default)]
    pub location: Option<PlanLocation>,
    #[serde(
        rename = "ordering",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub ordering: f64,
    #[serde(
        rename = "projectId",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub project_id: String,
    #[serde(
        rename = "siteId",
        default,
        skip_serializing_if = "Option::is_none",
        deserialize_with = "crate::core::present"
    )]
    pub site_id: Option<Option<String>>,
    #[serde(
        rename = "title",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub title: String,
    #[serde(rename = "type", default, deserialize_with = "crate::core::or_default")]
    pub r#type: PlanType,
    #[serde(
        rename = "updatedAt",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub updated_at: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// PlanLocation object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct PlanLocation {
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
    #[serde(rename = "zoom", default, deserialize_with = "crate::core::or_default")]
    pub zoom: f64,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

crate::core::open_enum! {
    /// Known values. Newer ones are kept in `Unknown`.
    pub enum PlanType {
        Real = "real",
        Blank = "blank",
        Sample = "sample",
        Geo = "geo",
    }
}

/// Product object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct Product {
    #[serde(rename = "id", default, deserialize_with = "crate::core::or_default")]
    pub id: String,
    #[serde(rename = "sku", default, skip_serializing_if = "Option::is_none")]
    pub sku: Option<String>,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// Project object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct Project {
    #[serde(
        rename = "createdAt",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub created_at: String,
    #[serde(rename = "id", default, deserialize_with = "crate::core::or_default")]
    pub id: String,
    #[serde(
        rename = "title",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub title: String,
    #[serde(
        rename = "updatedAt",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub updated_at: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// ProjectData object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct ProjectData {
    #[serde(
        rename = "attenuationObjectTypes",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub attenuation_object_types: Vec<AttenuationObjectType>,
    #[serde(
        rename = "plans",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub plans: Vec<Plan>,
    #[serde(
        rename = "products",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub products: Vec<Product>,
    #[serde(
        rename = "project",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub project: Project,
    #[serde(
        rename = "shapes",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub shapes: Vec<Shape>,
    #[serde(
        rename = "wallTypes",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub wall_types: Vec<WallType>,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// ProjectResponse object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct ProjectResponse {
    #[serde(rename = "data", default, deserialize_with = "crate::core::or_default")]
    pub data: ProjectData,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

crate::core::tagged_union! {
    /// One of several types. Newer ones are kept in `Unknown`.
    pub enum Shape by "type" {
        ShapeAttenuationObject = "attenuationObject",
        ShapeCalibration = "calibration",
        ShapeDevice = "device",
        ShapeMap = "map",
        ShapeScale = "scale",
        ShapeWall = "wall",
    }
}

/// ShapeAttenuationObject object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct ShapeAttenuationObject {
    #[serde(
        rename = "attenuationObjectTypeId",
        default,
        skip_serializing_if = "Option::is_none",
        deserialize_with = "crate::core::present"
    )]
    pub attenuation_object_type_id: Option<Option<String>>,
    #[serde(rename = "createdAt", default, skip_serializing_if = "Option::is_none")]
    pub created_at: Option<String>,
    #[serde(rename = "id", default, deserialize_with = "crate::core::or_default")]
    pub id: String,
    #[serde(rename = "planId", default)]
    pub plan_id: Option<String>,
    #[serde(
        rename = "position",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub position: Vec<ShapeAttenuationObjectPosition>,
    #[serde(
        rename = "projectId",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub project_id: String,
    #[serde(
        rename = "status",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub status: f64,
    #[serde(rename = "type", default, deserialize_with = "crate::core::or_default")]
    pub r#type: String,
    #[serde(rename = "updatedAt", default, skip_serializing_if = "Option::is_none")]
    pub updated_at: Option<String>,
    #[serde(
        rename = "variant",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub variant: ShapeAttenuationObjectVariant,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

impl Default for ShapeAttenuationObject {
    fn default() -> Self {
        Self {
            attenuation_object_type_id: Default::default(),
            created_at: Default::default(),
            id: Default::default(),
            plan_id: Default::default(),
            position: Default::default(),
            project_id: Default::default(),
            status: Default::default(),
            r#type: "attenuationObject".into(),
            updated_at: Default::default(),
            variant: Default::default(),
            extra: Map::new(),
        }
    }
}

/// ShapeAttenuationObjectPosition object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct ShapeAttenuationObjectPosition {
    #[serde(rename = "x", default, deserialize_with = "crate::core::or_default")]
    pub x: f64,
    #[serde(rename = "y", default, deserialize_with = "crate::core::or_default")]
    pub y: f64,
    #[serde(rename = "z", default, deserialize_with = "crate::core::or_default")]
    pub z: f64,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

crate::core::open_enum! {
    /// Known values. Newer ones are kept in `Unknown`.
    pub enum ShapeAttenuationObjectVariant {
        Custom = "custom",
        Car = "car",
        Cubicles = "cubicles",
        Elevator = "elevator",
        FoliageHeavy = "foliage_heavy",
        FoliageLight = "foliage_light",
        HumanCrowd = "human_crowd",
        Machinery = "machinery",
        ServerRack = "server_rack",
        ShelfSmall = "shelf_small",
        ShelfMedium = "shelf_medium",
        ShelfWarehouse = "shelf_warehouse",
        Truck = "truck",
    }
}

/// ShapeCalibration object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct ShapeCalibration {
    #[serde(rename = "createdAt", default, skip_serializing_if = "Option::is_none")]
    pub created_at: Option<String>,
    #[serde(
        rename = "deviceId",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub device_id: String,
    #[serde(rename = "id", default, deserialize_with = "crate::core::or_default")]
    pub id: String,
    #[serde(rename = "planId", default)]
    pub plan_id: Option<String>,
    #[serde(
        rename = "position",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub position: Vec<ShapeCalibrationPosition>,
    #[serde(
        rename = "projectId",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub project_id: String,
    #[serde(
        rename = "status",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub status: f64,
    #[serde(rename = "type", default, deserialize_with = "crate::core::or_default")]
    pub r#type: String,
    #[serde(rename = "updatedAt", default, skip_serializing_if = "Option::is_none")]
    pub updated_at: Option<String>,
    #[serde(
        rename = "videoPosition",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub video_position: Vec<ShapeCalibrationVideoPosition>,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

impl Default for ShapeCalibration {
    fn default() -> Self {
        Self {
            created_at: Default::default(),
            device_id: Default::default(),
            id: Default::default(),
            plan_id: Default::default(),
            position: Default::default(),
            project_id: Default::default(),
            status: Default::default(),
            r#type: "calibration".into(),
            updated_at: Default::default(),
            video_position: Default::default(),
            extra: Map::new(),
        }
    }
}

/// ShapeCalibrationPosition object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct ShapeCalibrationPosition {
    #[serde(rename = "x", default, deserialize_with = "crate::core::or_default")]
    pub x: f64,
    #[serde(rename = "y", default, deserialize_with = "crate::core::or_default")]
    pub y: f64,
    #[serde(rename = "z", default, deserialize_with = "crate::core::or_default")]
    pub z: f64,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// ShapeCalibrationVideoPosition object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct ShapeCalibrationVideoPosition {
    #[serde(rename = "x", default, deserialize_with = "crate::core::or_default")]
    pub x: f64,
    #[serde(rename = "y", default, deserialize_with = "crate::core::or_default")]
    pub y: f64,
    #[serde(rename = "z", default, deserialize_with = "crate::core::or_default")]
    pub z: f64,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// ShapeDevice object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct ShapeDevice {
    #[serde(rename = "antenna", default)]
    pub antenna: Option<ShapeDeviceAntenna>,
    #[serde(
        rename = "childIndex",
        default,
        skip_serializing_if = "Option::is_none",
        deserialize_with = "crate::core::present"
    )]
    pub child_index: Option<Option<f64>>,
    #[serde(rename = "createdAt", default, skip_serializing_if = "Option::is_none")]
    pub created_at: Option<String>,
    #[serde(rename = "id", default, deserialize_with = "crate::core::or_default")]
    pub id: String,
    #[serde(
        rename = "location",
        default,
        skip_serializing_if = "Option::is_none",
        deserialize_with = "crate::core::present"
    )]
    pub location: Option<Option<Vec<f64>>>,
    #[serde(rename = "meta", default, skip_serializing_if = "Option::is_none")]
    pub meta: Option<ShapeDeviceMeta>,
    #[serde(rename = "mount", default)]
    pub mount: Option<ShapeDeviceMount>,
    #[serde(
        rename = "parentId",
        default,
        skip_serializing_if = "Option::is_none",
        deserialize_with = "crate::core::present"
    )]
    pub parent_id: Option<Option<String>>,
    #[serde(rename = "planId", default)]
    pub plan_id: Option<String>,
    #[serde(
        rename = "position",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub position: Vec<ShapeDevicePosition>,
    #[serde(
        rename = "productId",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub product_id: String,
    #[serde(
        rename = "projectId",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub project_id: String,
    #[serde(rename = "rackId", default)]
    pub rack_id: Option<String>,
    #[serde(rename = "rackOrder", default)]
    pub rack_order: Option<Vec<f64>>,
    #[serde(
        rename = "rotation",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub rotation: ShapeDeviceRotation,
    #[serde(
        rename = "status",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub status: f64,
    #[serde(
        rename = "title",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub title: String,
    #[serde(rename = "type", default, deserialize_with = "crate::core::or_default")]
    pub r#type: String,
    #[serde(rename = "updatedAt", default, skip_serializing_if = "Option::is_none")]
    pub updated_at: Option<String>,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

impl Default for ShapeDevice {
    fn default() -> Self {
        Self {
            antenna: Default::default(),
            child_index: Default::default(),
            created_at: Default::default(),
            id: Default::default(),
            location: Default::default(),
            meta: Default::default(),
            mount: Default::default(),
            parent_id: Default::default(),
            plan_id: Default::default(),
            position: Default::default(),
            product_id: Default::default(),
            project_id: Default::default(),
            rack_id: Default::default(),
            rack_order: Default::default(),
            rotation: Default::default(),
            status: Default::default(),
            title: Default::default(),
            r#type: "device".into(),
            updated_at: Default::default(),
            extra: Map::new(),
        }
    }
}

crate::core::open_enum! {
    /// Known values. Newer ones are kept in `Unknown`.
    pub enum ShapeDeviceAntenna {
        BuiltIn = "builtIn",
        Omni = "omni",
        Panel = "panel",
        Wide = "wide",
        Narrow = "narrow",
        Dual = "dual",
        Stub = "stub",
        Terminal = "terminal",
        HighGain = "highGain",
    }
}

/// ShapeDeviceMeta object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct ShapeDeviceMeta {
    #[serde(rename = "ip", default, skip_serializing_if = "Option::is_none")]
    pub ip: Option<String>,
    #[serde(rename = "mac", default, skip_serializing_if = "Option::is_none")]
    pub mac: Option<String>,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

crate::core::open_enum! {
    /// Known values. Newer ones are kept in `Unknown`.
    pub enum ShapeDeviceMount {
        Ceiling = "ceiling",
        Wall = "wall",
        Rack = "rack",
        Floor = "floor",
    }
}

/// ShapeDevicePosition object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct ShapeDevicePosition {
    #[serde(rename = "x", default, deserialize_with = "crate::core::or_default")]
    pub x: f64,
    #[serde(rename = "y", default, deserialize_with = "crate::core::or_default")]
    pub y: f64,
    #[serde(rename = "z", default, deserialize_with = "crate::core::or_default")]
    pub z: f64,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// ShapeDeviceRotation object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct ShapeDeviceRotation {
    #[serde(rename = "base", default, deserialize_with = "crate::core::or_default")]
    pub base: ShapeDeviceRotationBase,
    #[serde(rename = "pov", default, deserialize_with = "crate::core::or_default")]
    pub pov: ShapeDeviceRotationPov,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// ShapeDeviceRotationBase object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct ShapeDeviceRotationBase {
    #[serde(rename = "w", default, deserialize_with = "crate::core::or_default")]
    pub w: f64,
    #[serde(rename = "x", default, deserialize_with = "crate::core::or_default")]
    pub x: f64,
    #[serde(rename = "y", default, deserialize_with = "crate::core::or_default")]
    pub y: f64,
    #[serde(rename = "z", default, deserialize_with = "crate::core::or_default")]
    pub z: f64,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// ShapeDeviceRotationPov object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct ShapeDeviceRotationPov {
    #[serde(rename = "w", default, deserialize_with = "crate::core::or_default")]
    pub w: f64,
    #[serde(rename = "x", default, deserialize_with = "crate::core::or_default")]
    pub x: f64,
    #[serde(rename = "y", default, deserialize_with = "crate::core::or_default")]
    pub y: f64,
    #[serde(rename = "z", default, deserialize_with = "crate::core::or_default")]
    pub z: f64,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// ShapeMap object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct ShapeMap {
    #[serde(
        rename = "additionalBinUrl",
        default,
        skip_serializing_if = "Option::is_none",
        deserialize_with = "crate::core::present"
    )]
    pub additional_bin_url: Option<Option<String>>,
    #[serde(
        rename = "additionalZipUrl",
        default,
        skip_serializing_if = "Option::is_none",
        deserialize_with = "crate::core::present"
    )]
    pub additional_zip_url: Option<Option<String>>,
    #[serde(rename = "createdAt", default, skip_serializing_if = "Option::is_none")]
    pub created_at: Option<String>,
    #[serde(rename = "id", default, deserialize_with = "crate::core::or_default")]
    pub id: String,
    #[serde(
        rename = "opacity",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub opacity: f64,
    #[serde(rename = "planId", default)]
    pub plan_id: Option<String>,
    #[serde(
        rename = "position",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub position: Vec<ShapeMapPosition>,
    #[serde(
        rename = "projectId",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub project_id: String,
    #[serde(
        rename = "rotation",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub rotation: f64,
    #[serde(
        rename = "scale",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub scale: ShapeMapScale,
    #[serde(
        rename = "status",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub status: f64,
    #[serde(rename = "type", default, deserialize_with = "crate::core::or_default")]
    pub r#type: String,
    #[serde(rename = "updatedAt", default, skip_serializing_if = "Option::is_none")]
    pub updated_at: Option<String>,
    #[serde(
        rename = "urlImage",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub url_image: String,
    #[serde(rename = "urlModel", default)]
    pub url_model: Option<String>,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

impl Default for ShapeMap {
    fn default() -> Self {
        Self {
            additional_bin_url: Default::default(),
            additional_zip_url: Default::default(),
            created_at: Default::default(),
            id: Default::default(),
            opacity: Default::default(),
            plan_id: Default::default(),
            position: Default::default(),
            project_id: Default::default(),
            rotation: Default::default(),
            scale: Default::default(),
            status: Default::default(),
            r#type: "map".into(),
            updated_at: Default::default(),
            url_image: Default::default(),
            url_model: Default::default(),
            extra: Map::new(),
        }
    }
}

/// ShapeMapPosition object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct ShapeMapPosition {
    #[serde(rename = "x", default, deserialize_with = "crate::core::or_default")]
    pub x: f64,
    #[serde(rename = "y", default, deserialize_with = "crate::core::or_default")]
    pub y: f64,
    #[serde(rename = "z", default, deserialize_with = "crate::core::or_default")]
    pub z: f64,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// ShapeMapScale object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct ShapeMapScale {
    #[serde(rename = "x", default, deserialize_with = "crate::core::or_default")]
    pub x: f64,
    #[serde(rename = "y", default, deserialize_with = "crate::core::or_default")]
    pub y: f64,
    #[serde(rename = "z", default, deserialize_with = "crate::core::or_default")]
    pub z: f64,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// ShapeScale object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct ShapeScale {
    #[serde(rename = "computedScale", default)]
    pub computed_scale: Option<f64>,
    #[serde(rename = "createdAt", default, skip_serializing_if = "Option::is_none")]
    pub created_at: Option<String>,
    #[serde(
        rename = "defaultHeight",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub default_height: bool,
    #[serde(
        rename = "defaultScale",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub default_scale: bool,
    #[serde(rename = "height", default)]
    pub height: Option<f64>,
    #[serde(rename = "id", default, deserialize_with = "crate::core::or_default")]
    pub id: String,
    #[serde(rename = "planId", default)]
    pub plan_id: Option<String>,
    #[serde(
        rename = "position",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub position: Vec<ShapeScalePosition>,
    #[serde(
        rename = "projectId",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub project_id: String,
    #[serde(rename = "scale", default)]
    pub scale: Option<f64>,
    #[serde(
        rename = "status",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub status: f64,
    #[serde(rename = "type", default, deserialize_with = "crate::core::or_default")]
    pub r#type: String,
    #[serde(rename = "updatedAt", default, skip_serializing_if = "Option::is_none")]
    pub updated_at: Option<String>,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

impl Default for ShapeScale {
    fn default() -> Self {
        Self {
            computed_scale: Default::default(),
            created_at: Default::default(),
            default_height: Default::default(),
            default_scale: Default::default(),
            height: Default::default(),
            id: Default::default(),
            plan_id: Default::default(),
            position: Default::default(),
            project_id: Default::default(),
            scale: Default::default(),
            status: Default::default(),
            r#type: "scale".into(),
            updated_at: Default::default(),
            extra: Map::new(),
        }
    }
}

/// ShapeScalePosition object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct ShapeScalePosition {
    #[serde(rename = "x", default, deserialize_with = "crate::core::or_default")]
    pub x: f64,
    #[serde(rename = "y", default, deserialize_with = "crate::core::or_default")]
    pub y: f64,
    #[serde(rename = "z", default, deserialize_with = "crate::core::or_default")]
    pub z: f64,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// ShapeWall object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct ShapeWall {
    #[serde(rename = "createdAt", default, skip_serializing_if = "Option::is_none")]
    pub created_at: Option<String>,
    #[serde(rename = "id", default, deserialize_with = "crate::core::or_default")]
    pub id: String,
    #[serde(
        rename = "originalPosition",
        default,
        skip_serializing_if = "Option::is_none",
        deserialize_with = "crate::core::present"
    )]
    pub original_position: Option<Option<Vec<ShapeWallOriginalPosition>>>,
    #[serde(rename = "planId", default)]
    pub plan_id: Option<String>,
    #[serde(
        rename = "position",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub position: Vec<ShapeWallPosition>,
    #[serde(
        rename = "projectId",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub project_id: String,
    #[serde(
        rename = "status",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub status: f64,
    #[serde(rename = "type", default, deserialize_with = "crate::core::or_default")]
    pub r#type: String,
    #[serde(rename = "updatedAt", default, skip_serializing_if = "Option::is_none")]
    pub updated_at: Option<String>,
    #[serde(
        rename = "variant",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub variant: ShapeWallVariant,
    #[serde(
        rename = "wallTypeId",
        default,
        skip_serializing_if = "Option::is_none",
        deserialize_with = "crate::core::present"
    )]
    pub wall_type_id: Option<Option<String>>,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

impl Default for ShapeWall {
    fn default() -> Self {
        Self {
            created_at: Default::default(),
            id: Default::default(),
            original_position: Default::default(),
            plan_id: Default::default(),
            position: Default::default(),
            project_id: Default::default(),
            status: Default::default(),
            r#type: "wall".into(),
            updated_at: Default::default(),
            variant: Default::default(),
            wall_type_id: Default::default(),
            extra: Map::new(),
        }
    }
}

/// ShapeWallOriginalPosition object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct ShapeWallOriginalPosition {
    #[serde(rename = "x", default, deserialize_with = "crate::core::or_default")]
    pub x: f64,
    #[serde(rename = "y", default, deserialize_with = "crate::core::or_default")]
    pub y: f64,
    #[serde(rename = "z", default, deserialize_with = "crate::core::or_default")]
    pub z: f64,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

/// ShapeWallPosition object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct ShapeWallPosition {
    #[serde(rename = "x", default, deserialize_with = "crate::core::or_default")]
    pub x: f64,
    #[serde(rename = "y", default, deserialize_with = "crate::core::or_default")]
    pub y: f64,
    #[serde(rename = "z", default, deserialize_with = "crate::core::or_default")]
    pub z: f64,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

crate::core::open_enum! {
    /// Known values. Newer ones are kept in `Unknown`.
    pub enum ShapeWallVariant {
        Concrete = "concrete",
        Drywall = "drywall",
        DrywallHeavy = "drywall_heavy",
        Glass = "glass",
        GlassThin = "glass_thin",
        Brick = "brick",
        Metal = "metal",
        Wood = "wood",
        DoorWood = "door_wood",
        DoorMetal = "door_metal",
        DoorGlass = "door_glass",
        Window1Pane = "window_1_pane",
        Window2Pane = "window_2_pane",
        Window3Pane = "window_3_pane",
        Custom = "custom",
    }
}

/// Switch object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct Switch {
    #[serde(
        rename = "floor_plan_id",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub floor_plan_id: String,
    #[serde(rename = "id", default, deserialize_with = "crate::core::or_default")]
    pub id: String,
    #[serde(rename = "mac", default)]
    pub mac: Option<String>,
    #[serde(
        rename = "model",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub model: String,
    #[serde(rename = "name", default, deserialize_with = "crate::core::or_default")]
    pub name: String,
    #[serde(rename = "serial", default)]
    pub serial: Option<String>,
    #[serde(
        rename = "status",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub status: SwitchStatus,
    #[serde(rename = "type", default, deserialize_with = "crate::core::or_default")]
    pub r#type: String,
    #[serde(rename = "x", default, deserialize_with = "crate::core::or_default")]
    pub x: f64,
    #[serde(rename = "y", default, deserialize_with = "crate::core::or_default")]
    pub y: f64,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

impl Default for Switch {
    fn default() -> Self {
        Self {
            floor_plan_id: Default::default(),
            id: Default::default(),
            mac: Default::default(),
            model: Default::default(),
            name: Default::default(),
            serial: Default::default(),
            status: Default::default(),
            r#type: "switch".into(),
            x: Default::default(),
            y: Default::default(),
            extra: Map::new(),
        }
    }
}

/// SwitchList object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct SwitchList {
    #[serde(
        rename = "switches",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub switches: Vec<Switch>,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

crate::core::open_enum! {
    /// Known values. Newer ones are kept in `Unknown`.
    pub enum SwitchStatus {
        Online = "online",
        Offline = "offline",
    }
}

/// WallType object.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize, Default)]
#[non_exhaustive]
pub struct WallType {
    #[serde(rename = "id", default, deserialize_with = "crate::core::or_default")]
    pub id: String,
    #[serde(rename = "name", default, deserialize_with = "crate::core::or_default")]
    pub name: String,
    #[serde(
        rename = "projectId",
        default,
        deserialize_with = "crate::core::or_default"
    )]
    pub project_id: String,
    /// Fields this SDK does not know. They are sent back unchanged.
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

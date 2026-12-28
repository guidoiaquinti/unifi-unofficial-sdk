// Code generated from the official UniFi InnerSpace API v1.3.23. DO NOT EDIT.

import type { OpenString, UnknownVariant } from "../../core/index.js";

export const API_VERSION: string = "v1.3.23";

export interface AccessPoint {
  azimuth: number;
  floor_plan_id: string;
  height: number;
  id: string;
  mac: string | null;
  model: string;
  mount: AccessPointMount | null;
  name: string;
  serial: string | null;
  status: AccessPointStatus;
  x: number;
  y: number;
}

export interface AccessPointList {
  access_points: Array<AccessPoint>;
}

export type AccessPointMount = "ceiling" | "wall" | "rack" | "floor" | OpenString;

export type AccessPointStatus = "online" | "offline" | OpenString;

export interface AttenuationObjectType {
  id: string;
  name: string;
  projectId: string;
}

export interface FloorPlan {
  floor_number?: number;
  height?: number;
  id: string;
  image_url?: string;
  name: string;
  origin_x?: number;
  origin_y?: number;
  ppm?: number;
  site_id?: string;
  width?: number;
}

export interface FloorPlanList {
  floor_plans: Array<FloorPlan>;
}

export type GetProjectMode = "3D" | "2D" | OpenString;

export interface Inventory {
  devices: Array<InventoryDevice>;
}

export interface InventoryDevice {
  id: string;
  mac: string | null;
  model: string;
  name: string;
  serial: string | null;
}

export interface Plan {
  attenuation: number | null;
  createdAt: string;
  id: string;
  location: PlanLocation | null;
  ordering: number;
  projectId: string;
  siteId?: string | null;
  title: string;
  type: PlanType;
  updatedAt: string;
}

export interface PlanLocation {
  latitude: number;
  longitude: number;
  zoom: number;
}

export type PlanType = "real" | "blank" | "sample" | "geo" | OpenString;

export interface Product {
  id: string;
  sku?: string;
}

export interface Project {
  createdAt: string;
  id: string;
  title: string;
  updatedAt: string;
}

export interface ProjectData {
  attenuationObjectTypes: Array<AttenuationObjectType>;
  plans: Array<Plan>;
  products: Array<Product>;
  project: Project;
  shapes: Array<Shape>;
  wallTypes: Array<WallType>;
}

export interface ProjectResponse {
  data: ProjectData;
}

export type Shape = ShapeAttenuationObject | ShapeCalibration | ShapeDevice | ShapeMap | ShapeScale | ShapeWall | UnknownVariant;
export function isShapeShapeAttenuationObject(value: Shape): value is ShapeAttenuationObject {
  return (value as { [key: string]: unknown })["type"] === "attenuationObject";
}
export function isShapeShapeCalibration(value: Shape): value is ShapeCalibration {
  return (value as { [key: string]: unknown })["type"] === "calibration";
}
export function isShapeShapeDevice(value: Shape): value is ShapeDevice {
  return (value as { [key: string]: unknown })["type"] === "device";
}
export function isShapeShapeMap(value: Shape): value is ShapeMap {
  return (value as { [key: string]: unknown })["type"] === "map";
}
export function isShapeShapeScale(value: Shape): value is ShapeScale {
  return (value as { [key: string]: unknown })["type"] === "scale";
}
export function isShapeShapeWall(value: Shape): value is ShapeWall {
  return (value as { [key: string]: unknown })["type"] === "wall";
}

export interface ShapeAttenuationObject {
  attenuationObjectTypeId?: string | null;
  createdAt?: string;
  id: string;
  planId: string | null;
  position: Array<ShapeAttenuationObjectPosition>;
  projectId: string;
  status: number;
  type: "attenuationObject";
  updatedAt?: string;
  variant: ShapeAttenuationObjectVariant;
}

export interface ShapeAttenuationObjectPosition {
  x: number;
  y: number;
  z: number;
}

export type ShapeAttenuationObjectVariant = "custom" | "car" | "cubicles" | "elevator" | "foliage_heavy" | "foliage_light" | "human_crowd" | "machinery" | "server_rack" | "shelf_small" | "shelf_medium" | "shelf_warehouse" | "truck" | OpenString;

export interface ShapeCalibration {
  createdAt?: string;
  deviceId: string;
  id: string;
  planId: string | null;
  position: Array<ShapeCalibrationPosition>;
  projectId: string;
  status: number;
  type: "calibration";
  updatedAt?: string;
  videoPosition: Array<ShapeCalibrationVideoPosition>;
}

export interface ShapeCalibrationPosition {
  x: number;
  y: number;
  z: number;
}

export interface ShapeCalibrationVideoPosition {
  x: number;
  y: number;
  z: number;
}

export interface ShapeDevice {
  antenna: ShapeDeviceAntenna | null;
  childIndex?: number | null;
  createdAt?: string;
  id: string;
  location?: Array<number> | null;
  meta?: ShapeDeviceMeta;
  mount: ShapeDeviceMount | null;
  parentId?: string | null;
  planId: string | null;
  position: Array<ShapeDevicePosition>;
  productId: string;
  projectId: string;
  rackId: string | null;
  rackOrder: Array<number> | null;
  rotation: ShapeDeviceRotation;
  status: number;
  title: string;
  type: "device";
  updatedAt?: string;
}

export type ShapeDeviceAntenna = "builtIn" | "omni" | "panel" | "wide" | "narrow" | "dual" | "stub" | "terminal" | "highGain" | OpenString;

export interface ShapeDeviceMeta {
  ip?: string;
  mac?: string;
}

export type ShapeDeviceMount = "ceiling" | "wall" | "rack" | "floor" | OpenString;

export interface ShapeDevicePosition {
  x: number;
  y: number;
  z: number;
}

export interface ShapeDeviceRotation {
  base: ShapeDeviceRotationBase;
  pov: ShapeDeviceRotationPov;
}

export interface ShapeDeviceRotationBase {
  w: number;
  x: number;
  y: number;
  z: number;
}

export interface ShapeDeviceRotationPov {
  w: number;
  x: number;
  y: number;
  z: number;
}

export interface ShapeMap {
  additionalBinUrl?: string | null;
  additionalZipUrl?: string | null;
  createdAt?: string;
  id: string;
  opacity: number;
  planId: string | null;
  position: Array<ShapeMapPosition>;
  projectId: string;
  rotation: number;
  scale: ShapeMapScale;
  status: number;
  type: "map";
  updatedAt?: string;
  urlImage: string;
  urlModel: string | null;
}

export interface ShapeMapPosition {
  x: number;
  y: number;
  z: number;
}

export interface ShapeMapScale {
  x: number;
  y: number;
  z: number;
}

export interface ShapeScale {
  computedScale: number | null;
  createdAt?: string;
  defaultHeight: boolean;
  defaultScale: boolean;
  height: number | null;
  id: string;
  planId: string | null;
  position: Array<ShapeScalePosition>;
  projectId: string;
  scale: number | null;
  status: number;
  type: "scale";
  updatedAt?: string;
}

export interface ShapeScalePosition {
  x: number;
  y: number;
  z: number;
}

export interface ShapeWall {
  createdAt?: string;
  id: string;
  originalPosition?: Array<ShapeWallOriginalPosition> | null;
  planId: string | null;
  position: Array<ShapeWallPosition>;
  projectId: string;
  status: number;
  type: "wall";
  updatedAt?: string;
  variant: ShapeWallVariant;
  wallTypeId?: string | null;
}

export interface ShapeWallOriginalPosition {
  x: number;
  y: number;
  z: number;
}

export interface ShapeWallPosition {
  x: number;
  y: number;
  z: number;
}

export type ShapeWallVariant = "concrete" | "drywall" | "drywall_heavy" | "glass" | "glass_thin" | "brick" | "metal" | "wood" | "door_wood" | "door_metal" | "door_glass" | "window_1_pane" | "window_2_pane" | "window_3_pane" | "custom" | OpenString;

export interface Switch {
  floor_plan_id: string;
  id: string;
  mac: string | null;
  model: string;
  name: string;
  serial: string | null;
  status: SwitchStatus;
  type: "switch";
  x: number;
  y: number;
}

export interface SwitchList {
  switches: Array<Switch>;
}

export type SwitchStatus = "online" | "offline" | OpenString;

export interface WallType {
  id: string;
  name: string;
  projectId: string;
}

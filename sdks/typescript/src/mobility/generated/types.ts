// Code generated from the official UniFi Mobility API v1.0.0. DO NOT EDIT.

import type { OpenString } from "../../core/index.js";

export const API_VERSION: string = "v1.0.0";

export interface AdminListResponse {
  data: Array<AdminSummary>;
  httpStatusCode: number;
  limit?: number;
  offset?: number;
  total?: number;
  traceId: string;
}

export interface AdminPermission {
  umr?: AdminPermissionUmr;
}

export type AdminPermissionUmr = "ALL" | "VIEW_ONLY" | "NONE" | OpenString;

export interface AdminSummary {
  email: string;
  is_owner: boolean;
  name: string;
  permissions: AdminPermission | null;
  status: AdminSummaryStatus;
}

export type AdminSummaryStatus = "ACTIVE" | "PENDING" | "INACTIVE" | "DECLINED" | OpenString;

export interface DeviceClient {
  connection_status: DeviceClientConnectionStatus;
  ip_address: string;
  is_blocked: boolean;
  mac: string;
  name: string;
  type: DeviceClientType;
  wifi_experience?: number | null;
}

export type DeviceClientConnectionStatus = "ONLINE" | "OFFLINE" | "BLOCKED" | OpenString;

export interface DeviceClientListResponse {
  data: Array<DeviceClient>;
  httpStatusCode: number;
  limit?: number;
  offset?: number;
  total?: number;
  traceId: string;
}

export type DeviceClientType = "WIRED" | "WIRELESS" | OpenString;

export interface DeviceDetail {
  cellular_data_limit_bytes?: number;
  cellular_data_usage_bytes?: number;
  client_count?: number;
  ddns_profile_names?: Array<string>;
  device_mode?: DeviceDetailDeviceMode;
  enabled_wans?: Array<DeviceDetailEnabledWan>;
  firewall_rule_names?: Array<string>;
  firmware_version: string;
  host_address?: string;
  id: string;
  isp?: string;
  location?: DeviceLocation;
  lte_signal_level?: DeviceDetailLteSignalLevel;
  mac_address: string;
  memory_usage_percent?: number;
  model: DeviceSummaryModel;
  name: string;
  poe_passthrough?: boolean;
  routing_rule_names?: Array<string>;
  state: DeviceSummaryState;
  subscription_plan?: DeviceDetailSubscriptionPlan;
  subscription_status?: DeviceDetailSubscriptionStatus;
  tx_power_level?: DeviceDetailTxPowerLevel;
  uptime_seconds?: number;
  vpn_profile_name?: string;
  vpn_status?: DeviceDetailVpnStatus;
  wan_ip?: string;
  wan_source?: DeviceDetailWanSource;
  wifi_enabled?: boolean;
  wifi_ssid?: string;
}

export type DeviceDetailDeviceMode = "ROUTER" | "WANBRIDGE" | "LTEPASS" | OpenString;

export type DeviceDetailEnabledWan = "LTE" | "WAN" | "WIFIWAN" | OpenString;

export type DeviceDetailLteSignalLevel = "NO_SIGNAL" | "POOR" | "FAIR" | "STRONG" | "" | OpenString;

export interface DeviceDetailResponse {
  data: DeviceDetail;
  httpStatusCode: number;
  traceId: string;
}

export type DeviceDetailSubscriptionPlan = "FREE_TRIAL" | "1GB" | "5GB" | "20GB" | "2GB" | "CLOUD" | "" | OpenString;

export type DeviceDetailSubscriptionStatus = "ACTIVE" | "INACTIVE" | "PENDING" | "FAILED" | OpenString;

export type DeviceDetailTxPowerLevel = "HIGH" | "MEDIUM" | "LOW" | "" | OpenString;

export type DeviceDetailVpnStatus = "CONNECTING" | "CONNECTED" | "DISCONNECTED" | "FAILED" | "" | OpenString;

export type DeviceDetailWanSource = "LTE" | "WAN" | "WIFIWAN" | "" | OpenString;

export interface DeviceListResponse {
  data: Array<DeviceSummary>;
  httpStatusCode: number;
  limit?: number;
  offset?: number;
  total?: number;
  traceId: string;
}

export interface DeviceLocation {
  last_updated: number;
  latitude: number;
  longitude: number;
}

export interface DeviceSummary {
  firmware_version: string;
  id: string;
  mac_address: string;
  model: DeviceSummaryModel;
  name: string;
  state: DeviceSummaryState;
}

export type DeviceSummaryModel = "UMR" | "UMR Industrial" | "UMR Ultra" | OpenString;

export type DeviceSummaryState = "CONNECTED" | "DISCONNECTED" | "ADOPTING" | "ADOPTING_TIMEOUT" | "DOWNLOADING" | "UPGRADING" | "RESTARTING" | "FACTORY_RESET" | "GETTING_READY" | "RESTORING" | "NULL" | "DELETING" | OpenString;

export interface UpdateDeviceNameReq {
  name: string;
}

export interface UpdateNetworkReq {
  dhcp_lease_time?: number | null;
  dhcp_mode?: UpdateNetworkReqDhcpMode | null;
  dhcp_range_start?: string | null;
  dhcp_range_stop?: string | null;
  host_address?: string | null;
}

export type UpdateNetworkReqDhcpMode = "dhcp" | "none" | OpenString;

export interface UpdateWirelessReq {
  password: string;
  ssid: string;
}

export interface WorkspaceListResponse {
  data: Array<WorkspaceSummary>;
  httpStatusCode: number;
  limit?: number;
  offset?: number;
  total?: number;
  traceId: string;
}

export interface WorkspaceSummary {
  is_owner: boolean;
  status: WorkspaceSummaryStatus;
  workspace_id: string;
  workspace_name: string;
}

export type WorkspaceSummaryStatus = "ACTIVE" | "PENDING" | "INACTIVE" | "DECLINED" | OpenString;

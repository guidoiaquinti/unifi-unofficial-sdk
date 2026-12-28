// Code generated from the official UniFi Site Manager API v1.0.0. DO NOT EDIT.

import type { OpenString } from "../../core/index.js";

export const API_VERSION: string = "v1.0.0";

export interface Device {
  adoptionTime?: string | null;
  firmwareStatus?: string;
  id?: string;
  ip?: string;
  isConsole?: boolean | null;
  isManaged?: boolean | null;
  mac?: string;
  model?: string;
  name?: string;
  note?: string | null;
  productLine?: string | null;
  shortname?: string;
  startupTime?: string | null;
  status?: string;
  uidb?: unknown;
  updateAvailable?: string | null;
  version?: string;
}

export interface Host {
  hardwareId?: string;
  id?: string;
  ipAddress?: string;
  isBlocked?: boolean;
  lastConnectionStateChange?: string;
  latestBackupTime?: string;
  owner?: boolean;
  registrationTime?: string;
  reportedState?: unknown;
  type?: string;
  userData?: unknown;
}

export interface HostDevices {
  devices?: Array<Device | null>;
  hostId?: string;
  hostName?: string;
  updatedAt?: string;
}

export interface HostDevicesPage {
  code?: unknown;
  data?: Array<HostDevices | null>;
  httpStatusCode?: number;
  nextToken?: string;
  traceId?: string;
}

export interface HostPage {
  code?: unknown;
  data?: Array<Host>;
  httpStatusCode?: number;
  nextToken?: string;
  traceId?: string;
}

export interface HostResponse {
  data?: Host;
  httpStatusCode?: number;
  traceId?: string;
}

export interface IspMetrics {
  hostId?: string;
  metricType?: string;
  periods?: Array<IspMetricsPeriod | null>;
  siteId?: string;
}

export interface IspMetricsPeriod {
  data?: IspMetricsPeriodData;
  metricTime?: string;
  version?: string;
}

export interface IspMetricsPeriodData {
  wan?: IspMetricsPeriodDataWan;
}

export interface IspMetricsPeriodDataWan {
  avgLatency?: number;
  download_kbps?: number;
  downtime?: number;
  ispAsn?: string;
  ispName?: string;
  maxLatency?: number;
  packetLoss?: number;
  upload_kbps?: number;
  uptime?: number;
}

export interface IspMetricsQuery {
  sites?: Array<IspMetricsQuerySite | null>;
}

export interface IspMetricsQueryResponse {
  data?: IspMetricsQueryResult | null;
  httpStatusCode?: number;
  traceId?: string;
}

export interface IspMetricsQueryResult {
  message?: string | null;
  metrics?: Array<IspMetrics | null>;
  status?: string | null;
}

export interface IspMetricsQuerySite {
  beginTimestamp?: string;
  endTimestamp?: string;
  hostId: string;
  siteId: string;
}

export interface IspMetricsResponse {
  data?: Array<IspMetrics | null>;
  httpStatusCode?: number;
  traceId?: string;
}

export interface SdWanConfig {
  hubs?: Array<SdWanConfigHub>;
  id?: string;
  name?: string;
  settings?: SdWanConfigSettings;
  spokes?: Array<SdWanConfigSpoke>;
  type?: SdWanConfigType;
  variant?: SdWanConfigVariant;
}

export interface SdWanConfigHub {
  hostId?: string;
  id?: string;
  networkIds?: Array<string>;
  primaryWan?: string;
  routes?: Array<string>;
  siteId?: string;
  wanFailover?: boolean;
}

export interface SdWanConfigListResponse {
  data?: Array<SdWanConfigSummary>;
  httpStatusCode?: number;
  traceId?: string;
}

export interface SdWanConfigResponse {
  data?: SdWanConfig | null;
  httpStatusCode?: number;
  traceId?: string;
}

export interface SdWanConfigSettings {
  hubsInterconnect?: boolean | null;
  spokeStandardSettingsEnabled?: boolean;
  spokeStandardSettingsValues?: SdWanConfigSettingsSpokeStandardSettingsValues | null;
  spokeToHubRouting?: SdWanConfigSettingsSpokeToHubRouting | null;
  spokeToHubTunnelsMode?: SdWanConfigSettingsSpokeToHubTunnelsMode;
  spokesAutoScaleAndNatEnabled?: boolean;
  spokesAutoScaleAndNatRange?: string | null;
  spokesIsolate?: boolean;
}

export interface SdWanConfigSettingsSpokeStandardSettingsValues {
  primaryWan?: string | null;
  wanFailover?: boolean | null;
}

export type SdWanConfigSettingsSpokeToHubRouting = "custom" | "geo" | OpenString;

export type SdWanConfigSettingsSpokeToHubTunnelsMode = "maxResiliency" | "redundant" | "scalable" | OpenString;

export interface SdWanConfigSpoke {
  hostId?: string;
  hubsPriority?: Array<string>;
  id?: string;
  networkIds?: Array<string>;
  primaryWan?: string;
  routes?: Array<string>;
  siteId?: string;
  wanFailover?: boolean;
}

export interface SdWanConfigStatus {
  errors?: Array<Record<string, unknown>>;
  fingerprint?: string;
  generateStatus?: SdWanConfigStatusGenerateStatus;
  hubs?: Array<SdWanConfigStatusHub>;
  id?: string;
  lastGeneratedAt?: number;
  spokes?: Array<SdWanConfigStatusSpoke>;
  updatedAt?: number;
  warnings?: Array<Record<string, unknown>>;
}

export type SdWanConfigStatusGenerateStatus = "OK" | "GENERATING" | "GENERATE_FAILED" | OpenString;

export interface SdWanConfigStatusHub {
  applyStatus?: SdWanConfigStatusHubApplyStatus;
  errors?: Array<Record<string, unknown>>;
  hostId?: string;
  id?: string;
  name?: string;
  networks?: Array<SdWanConfigStatusHubNetwork>;
  numberOfTunnelsUsedByOtherFeatures?: number;
  primaryWanStatus?: SdWanConfigStatusHubPrimaryWanStatus;
  routes?: Array<SdWanConfigStatusHubRoute>;
  secondaryWanStatus?: SdWanConfigStatusHubSecondaryWanStatus;
  siteId?: string;
  warnings?: Array<Record<string, unknown>>;
}

export type SdWanConfigStatusHubApplyStatus = "ok" | "creating" | "updating" | "removing" | "createFailed" | "updateFailed" | "removeFailed" | OpenString;

export interface SdWanConfigStatusHubNetwork {
  errors?: Array<Record<string, unknown>>;
  name?: string;
  networkId?: string;
  warnings?: Array<Record<string, unknown>>;
}

export interface SdWanConfigStatusHubPrimaryWanStatus {
  internetIssues?: Array<Record<string, unknown>>;
  ip?: string;
  latency?: number | null;
  wanId?: string;
}

export interface SdWanConfigStatusHubRoute {
  errors?: Array<Record<string, unknown>>;
  routeValue?: string;
  warnings?: Array<Record<string, unknown>>;
}

export interface SdWanConfigStatusHubSecondaryWanStatus {
  internetIssues?: Array<Record<string, unknown>>;
  ip?: string;
  latency?: number | null;
  wanId?: string;
}

export interface SdWanConfigStatusResponse {
  data?: SdWanConfigStatus | null;
  httpStatusCode?: number;
  traceId?: string;
}

export interface SdWanConfigStatusSpoke {
  applyStatus?: SdWanConfigStatusSpokeApplyStatus;
  connections?: Array<SdWanConfigStatusSpokeConnection>;
  errors?: Array<Record<string, unknown>>;
  hostId?: string;
  id?: string;
  name?: string;
  networks?: Array<SdWanConfigStatusSpokeNetwork>;
  numberOfTunnelsUsedByOtherFeatures?: number;
  primaryWanStatus?: SdWanConfigStatusSpokePrimaryWanStatus;
  routes?: Array<SdWanConfigStatusSpokeRoute>;
  secondaryWanStatus?: SdWanConfigStatusSpokeSecondaryWanStatus;
  siteId?: string;
  warnings?: Array<Record<string, unknown>>;
}

export type SdWanConfigStatusSpokeApplyStatus = "ok" | "creating" | "updating" | "removing" | "createFailed" | "updateFailed" | "removeFailed" | OpenString;

export interface SdWanConfigStatusSpokeConnection {
  hubId?: string;
  tunnels?: Array<SdWanConfigStatusSpokeConnectionTunnel>;
}

export interface SdWanConfigStatusSpokeConnectionTunnel {
  hubWanId?: string;
  spokeWanId?: string;
  status?: SdWanConfigStatusSpokeConnectionTunnelStatus;
}

export type SdWanConfigStatusSpokeConnectionTunnelStatus = "connected" | "disconnected" | "pending" | OpenString;

export interface SdWanConfigStatusSpokeNetwork {
  errors?: Array<Record<string, unknown>>;
  name?: string;
  networkId?: string;
  warnings?: Array<Record<string, unknown>>;
}

export interface SdWanConfigStatusSpokePrimaryWanStatus {
  internetIssues?: Array<Record<string, unknown>>;
  ip?: string;
  latency?: number | null;
  wanId?: string;
}

export interface SdWanConfigStatusSpokeRoute {
  errors?: Array<Record<string, unknown>>;
  routeValue?: string;
  warnings?: Array<Record<string, unknown>>;
}

export interface SdWanConfigStatusSpokeSecondaryWanStatus {
  internetIssues?: Array<Record<string, unknown>>;
  ip?: string;
  latency?: number | null;
  wanId?: string;
}

export interface SdWanConfigSummary {
  id?: string;
  name?: string;
  type?: SdWanConfigType;
}

export type SdWanConfigType = "sdwan-hbsp" | OpenString;

export type SdWanConfigVariant = "distributed" | "failover" | "single" | OpenString;

export interface Site {
  hostId?: string;
  isOwner?: boolean;
  meta?: unknown;
  permission?: string;
  siteId?: string;
  statistics?: unknown;
}

export interface SitePage {
  code?: unknown;
  data?: Array<Site | null>;
  httpStatusCode?: number;
  nextToken?: string;
  traceId?: string;
}

export interface Whoami {
  grants?: WhoamiGrants;
  key?: WhoamiKey;
  keyGrants?: Array<WhoamiKeyGrant>;
  principal?: WhoamiPrincipal;
  reach?: Array<WhoamiReach>;
}

export interface WhoamiGrants {
  appScope?: Array<string>;
  hosts?: WhoamiGrantsHosts;
  scope?: Array<string>;
  subscriberGroups?: WhoamiGrantsSubscriberGroups;
}

export interface WhoamiGrantsHosts {
  count?: number;
  wildcard?: boolean;
}

export interface WhoamiGrantsSubscriberGroups {
  count?: number;
  wildcard?: boolean;
}

export interface WhoamiKey {
  expiresAt?: string | null;
  id?: string;
  type?: WhoamiKeyType;
}

export interface WhoamiKeyGrant {
  access?: WhoamiKeyGrantAccess;
  apps?: Array<string>;
  hosts?: WhoamiKeyGrantHosts | null;
  scope?: Array<string>;
  subscriberGroups?: WhoamiKeyGrantSubscriberGroups | null;
  surface?: WhoamiKeyGrantSurface;
}

export type WhoamiKeyGrantAccess = "read" | "full" | OpenString;

export interface WhoamiKeyGrantHosts {
  count?: number;
  wildcard?: boolean;
}

export interface WhoamiKeyGrantSubscriberGroups {
  count?: number;
  wildcard?: boolean;
}

export type WhoamiKeyGrantSurface = "site-manager" | "connector" | "mobility" | "carrier" | OpenString;

export type WhoamiKeyType = "SITE_MANAGER" | "ORG" | "MOBILITY" | "ISP" | OpenString;

export interface WhoamiPrincipal {
  orgId?: string | null;
  userId?: string | null;
}

export interface WhoamiReach {
  allowed?: boolean;
  applications?: Array<string>;
  reason?: string;
  surface?: WhoamiReachSurface;
  verbs?: Array<string>;
  writes?: boolean | null;
}

export type WhoamiReachSurface = "site-manager" | "connector" | "mobility" | "carrier" | OpenString;

export interface WhoamiResponse {
  data?: Whoami;
  httpStatusCode?: number;
  traceId?: string;
}

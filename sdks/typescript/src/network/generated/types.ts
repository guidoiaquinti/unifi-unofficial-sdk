// Code generated from the official UniFi Network API v11.1.65. DO NOT EDIT.

import type { OpenString, UnknownVariant } from "../../core/index.js";

export const API_VERSION: string = "v11.1.65";

export type AclRule = IpAclRule | MacAclRule | UnknownVariant;
export function isAclRuleIpAclRule(value: AclRule): value is IpAclRule {
  return (value as { [key: string]: unknown })["type"] === "IPV4";
}
export function isAclRuleMacAclRule(value: AclRule): value is MacAclRule {
  return (value as { [key: string]: unknown })["type"] === "MAC";
}

export type AclRuleDeviceFilter = AclRuleDevicesFilter | UnknownVariant;
export function isAclRuleDeviceFilterAclRuleDevicesFilter(value: AclRuleDeviceFilter): value is AclRuleDevicesFilter {
  return (value as { [key: string]: unknown })["type"] === "DEVICES";
}

export interface AclRuleDevicesFilter {
  deviceIds: Array<string>;
  type: "DEVICES";
}

export type AclRuleObject = IpAclRule | MacAclRule | UnknownVariant;
export function isAclRuleObjectIpAclRule(value: AclRuleObject): value is IpAclRule {
  return (value as { [key: string]: unknown })["type"] === "IPV4";
}
export function isAclRuleObjectMacAclRule(value: AclRuleObject): value is MacAclRule {
  return (value as { [key: string]: unknown })["type"] === "MAC";
}

export type AclRuleObjectAction = "ALLOW" | "BLOCK" | OpenString;

export interface AclRuleOrdering {
  orderedAclRuleIds: Array<string>;
}

export interface AclRulePage {
  count: number;
  data: Array<AclRuleObject>;
  limit: number;
  offset: number;
  totalCount: number;
}

export type AclRuleUpdate = IpAclRuleCreateUpdate | MacAclRuleCreateUpdate | UnknownVariant;
export function isAclRuleUpdateIpAclRuleCreateUpdate(value: AclRuleUpdate): value is IpAclRuleCreateUpdate {
  return (value as { [key: string]: unknown })["type"] === "IPV4";
}
export function isAclRuleUpdateMacAclRuleCreateUpdate(value: AclRuleUpdate): value is MacAclRuleCreateUpdate {
  return (value as { [key: string]: unknown })["type"] === "MAC";
}

export type AclRuleUpdateAction = "ALLOW" | "BLOCK" | OpenString;

export interface AddressIpv4Matching {
  type: "IP_ADDRESS";
  value: string;
}

export interface AddressIpv6Matching {
  type: "IP_ADDRESS";
  value: string;
}

export interface AddressRangeIpv4Matching {
  start: string;
  stop: string;
  type: "IP_ADDRESS_RANGE";
}

export interface AdoptedDeviceDetails {
  adoptedAt?: string;
  configurationId: string;
  features: DeviceFeatures;
  firmwareUpdatable: boolean;
  firmwareVersion?: string;
  id: string;
  interfaces: DevicePhysicalInterfaces;
  ipAddress: string;
  macAddress: string;
  model: string;
  name: string;
  provisionedAt?: string;
  state: AdoptedDeviceDetailsState;
  supported: boolean;
  uplink?: DeviceUplinkInterfaceOverview;
}

export type AdoptedDeviceDetailsState = "ONLINE" | "OFFLINE" | "PENDING_ADOPTION" | "UPDATING" | "GETTING_READY" | "ADOPTING" | "DELETING" | "CONNECTION_INTERRUPTED" | "ISOLATED" | "U5G_INCORRECT_TOPOLOGY" | OpenString;

export interface AdoptedDeviceOverview {
  features: Array<AdoptedDeviceOverviewFeature>;
  firmwareUpdatable: boolean;
  firmwareVersion?: string;
  id: string;
  interfaces: Array<AdoptedDeviceOverviewInterface>;
  ipAddress: string;
  macAddress: string;
  model: string;
  name: string;
  state: AdoptedDeviceOverviewState;
  supported: boolean;
}

export type AdoptedDeviceOverviewFeature = "switching" | "accessPoint" | "gateway" | OpenString;

export type AdoptedDeviceOverviewInterface = "ports" | "radios" | OpenString;

export interface AdoptedDeviceOverviewPage {
  count: number;
  data: Array<AdoptedDeviceOverview>;
  limit: number;
  offset: number;
  totalCount: number;
}

export type AdoptedDeviceOverviewState = "ONLINE" | "OFFLINE" | "PENDING_ADOPTION" | "UPDATING" | "GETTING_READY" | "ADOPTING" | "DELETING" | "CONNECTION_INTERRUPTED" | "ISOLATED" | "U5G_INCORRECT_TOPOLOGY" | OpenString;

export interface ApplicationInfo {
  applicationVersion: string;
}

export type BlackoutScheduleConfigurationPerDay = WifiBlackoutScheduleConfigurationPerAllDay | WifiBlackoutScheduleConfigurationPerDayWithTimeRange | UnknownVariant;
export function isBlackoutScheduleConfigurationPerDayWifiBlackoutScheduleConfigurationPerAllDay(value: BlackoutScheduleConfigurationPerDay): value is WifiBlackoutScheduleConfigurationPerAllDay {
  return (value as { [key: string]: unknown })["type"] === "ALL_DAY";
}
export function isBlackoutScheduleConfigurationPerDayWifiBlackoutScheduleConfigurationPerDayWithTimeRange(value: BlackoutScheduleConfigurationPerDay): value is WifiBlackoutScheduleConfigurationPerDayWithTimeRange {
  return (value as { [key: string]: unknown })["type"] === "TIME_RANGE";
}

export type BlackoutScheduleConfigurationPerDayDay = "SUN" | "MON" | "TUE" | "WED" | "THU" | "FRI" | "SAT" | OpenString;

export type BroadcastingDeviceFilter = WifiDeviceTagsFilter | WifiDevicesFilter | UnknownVariant;
export function isBroadcastingDeviceFilterWifiDeviceTagsFilter(value: BroadcastingDeviceFilter): value is WifiDeviceTagsFilter {
  return (value as { [key: string]: unknown })["type"] === "DEVICE_TAGS";
}
export function isBroadcastingDeviceFilterWifiDevicesFilter(value: BroadcastingDeviceFilter): value is WifiDevicesFilter {
  return (value as { [key: string]: unknown })["type"] === "DEVICES";
}

export type ClientActionRequest = GuestAccessAuthorizationRequest | GuestAccessUnauthorizationRequest | UnknownVariant;
export function isClientActionRequestGuestAccessAuthorizationRequest(value: ClientActionRequest): value is GuestAccessAuthorizationRequest {
  return (value as { [key: string]: unknown })["action"] === "AUTHORIZE_GUEST_ACCESS";
}
export function isClientActionRequestGuestAccessUnauthorizationRequest(value: ClientActionRequest): value is GuestAccessUnauthorizationRequest {
  return (value as { [key: string]: unknown })["action"] === "UNAUTHORIZE_GUEST_ACCESS";
}

export type ClientActionResponse = GuestAccessAuthorizationResponse | GuestAccessUnauthorizationResponse | UnknownVariant;
export function isClientActionResponseGuestAccessAuthorizationResponse(value: ClientActionResponse): value is GuestAccessAuthorizationResponse {
  return (value as { [key: string]: unknown })["action"] === "AUTHORIZE_GUEST_ACCESS";
}
export function isClientActionResponseGuestAccessUnauthorizationResponse(value: ClientActionResponse): value is GuestAccessUnauthorizationResponse {
  return (value as { [key: string]: unknown })["action"] === "UNAUTHORIZE_GUEST_ACCESS";
}

export type ClientDetails = TeleportClientConnectionDetails | VpnClientConnectionDetails | WiredClientDetails | WirelessClientDetails | UnknownVariant;
export function isClientDetailsTeleportClientConnectionDetails(value: ClientDetails): value is TeleportClientConnectionDetails {
  return (value as { [key: string]: unknown })["type"] === "TELEPORT";
}
export function isClientDetailsVpnClientConnectionDetails(value: ClientDetails): value is VpnClientConnectionDetails {
  return (value as { [key: string]: unknown })["type"] === "VPN";
}
export function isClientDetailsWiredClientDetails(value: ClientDetails): value is WiredClientDetails {
  return (value as { [key: string]: unknown })["type"] === "WIRED";
}
export function isClientDetailsWirelessClientDetails(value: ClientDetails): value is WirelessClientDetails {
  return (value as { [key: string]: unknown })["type"] === "WIRELESS";
}

export type ClientOverview = TeleportClientConnectionOverview | VpnClientConnectionOverview | WiredClientOverview | WirelessClientOverview | UnknownVariant;
export function isClientOverviewTeleportClientConnectionOverview(value: ClientOverview): value is TeleportClientConnectionOverview {
  return (value as { [key: string]: unknown })["type"] === "TELEPORT";
}
export function isClientOverviewVpnClientConnectionOverview(value: ClientOverview): value is VpnClientConnectionOverview {
  return (value as { [key: string]: unknown })["type"] === "VPN";
}
export function isClientOverviewWiredClientOverview(value: ClientOverview): value is WiredClientOverview {
  return (value as { [key: string]: unknown })["type"] === "WIRED";
}
export function isClientOverviewWirelessClientOverview(value: ClientOverview): value is WirelessClientOverview {
  return (value as { [key: string]: unknown })["type"] === "WIRELESS";
}

export interface ClientOverviewPage {
  count: number;
  data: Array<ClientOverview>;
  limit: number;
  offset: number;
  totalCount: number;
}

export interface CountryDefinition {
  code: string;
  name: string;
}

export interface CountryDefinitionPage {
  count: number;
  data: Array<CountryDefinition>;
  limit: number;
  offset: number;
  totalCount: number;
}

export type CreateOrUpdateDnsPolicy = DnsARecordCreateUpdate | DnsAaaaRecordCreateUpdate | DnsCnameRecordCreateUpdate | DnsForwardDomainPolicyCreateUpdate | DnsMxRecordCreateUpdate | DnsSrvRecordCreateUpdate | DnsTxtRecordCreateUpdate | UnknownVariant;
export function isCreateOrUpdateDnsPolicyDnsARecordCreateUpdate(value: CreateOrUpdateDnsPolicy): value is DnsARecordCreateUpdate {
  return (value as { [key: string]: unknown })["type"] === "A_RECORD";
}
export function isCreateOrUpdateDnsPolicyDnsAaaaRecordCreateUpdate(value: CreateOrUpdateDnsPolicy): value is DnsAaaaRecordCreateUpdate {
  return (value as { [key: string]: unknown })["type"] === "AAAA_RECORD";
}
export function isCreateOrUpdateDnsPolicyDnsCnameRecordCreateUpdate(value: CreateOrUpdateDnsPolicy): value is DnsCnameRecordCreateUpdate {
  return (value as { [key: string]: unknown })["type"] === "CNAME_RECORD";
}
export function isCreateOrUpdateDnsPolicyDnsForwardDomainPolicyCreateUpdate(value: CreateOrUpdateDnsPolicy): value is DnsForwardDomainPolicyCreateUpdate {
  return (value as { [key: string]: unknown })["type"] === "FORWARD_DOMAIN";
}
export function isCreateOrUpdateDnsPolicyDnsMxRecordCreateUpdate(value: CreateOrUpdateDnsPolicy): value is DnsMxRecordCreateUpdate {
  return (value as { [key: string]: unknown })["type"] === "MX_RECORD";
}
export function isCreateOrUpdateDnsPolicyDnsSrvRecordCreateUpdate(value: CreateOrUpdateDnsPolicy): value is DnsSrvRecordCreateUpdate {
  return (value as { [key: string]: unknown })["type"] === "SRV_RECORD";
}
export function isCreateOrUpdateDnsPolicyDnsTxtRecordCreateUpdate(value: CreateOrUpdateDnsPolicy): value is DnsTxtRecordCreateUpdate {
  return (value as { [key: string]: unknown })["type"] === "TXT_RECORD";
}

export interface CreateOrUpdateFirewallPolicy {
  action: FirewallPolicyAction;
  connectionStateFilter?: Array<CreateOrUpdateFirewallPolicyConnectionStateFilter>;
  description?: string;
  destination: FirewallPolicyDestination;
  enabled: boolean;
  ipProtocolScope: FirewallPolicyIpProtocolScope;
  ipsecFilter?: CreateOrUpdateFirewallPolicyIpsecFilter;
  loggingEnabled: boolean;
  name: string;
  reportFlowEnabled?: boolean;
  schedule?: FirewallSchedule;
  source: FirewallPolicySource;
}

export type CreateOrUpdateFirewallPolicyConnectionStateFilter = "NEW" | "INVALID" | "ESTABLISHED" | "RELATED" | OpenString;

export type CreateOrUpdateFirewallPolicyIpsecFilter = "MATCH_ENCRYPTED" | "MATCH_NOT_ENCRYPTED" | OpenString;

export interface CreateOrUpdateFirewallZone {
  name: string;
  networkIds: Array<string>;
}

export type CreateOrUpdateNetwork = GatewayManagedNetworkCreateUpdate | SwitchManagedNetworkCreateUpdate | UnmanagedNetworkCreateUpdate | UnknownVariant;
export function isCreateOrUpdateNetworkGatewayManagedNetworkCreateUpdate(value: CreateOrUpdateNetwork): value is GatewayManagedNetworkCreateUpdate {
  return (value as { [key: string]: unknown })["management"] === "GATEWAY";
}
export function isCreateOrUpdateNetworkSwitchManagedNetworkCreateUpdate(value: CreateOrUpdateNetwork): value is SwitchManagedNetworkCreateUpdate {
  return (value as { [key: string]: unknown })["management"] === "SWITCH";
}
export function isCreateOrUpdateNetworkUnmanagedNetworkCreateUpdate(value: CreateOrUpdateNetwork): value is UnmanagedNetworkCreateUpdate {
  return (value as { [key: string]: unknown })["management"] === "UNMANAGED";
}

export type CreateOrUpdateTrafficMatchingList = IpV4TrafficMatchingListCreateUpdate | IpV6TrafficMatchingListCreateUpdate | PortTrafficMatchingListCreateUpdate | UnknownVariant;
export function isCreateOrUpdateTrafficMatchingListIpV4TrafficMatchingListCreateUpdate(value: CreateOrUpdateTrafficMatchingList): value is IpV4TrafficMatchingListCreateUpdate {
  return (value as { [key: string]: unknown })["type"] === "IPV4_ADDRESSES";
}
export function isCreateOrUpdateTrafficMatchingListIpV6TrafficMatchingListCreateUpdate(value: CreateOrUpdateTrafficMatchingList): value is IpV6TrafficMatchingListCreateUpdate {
  return (value as { [key: string]: unknown })["type"] === "IPV6_ADDRESSES";
}
export function isCreateOrUpdateTrafficMatchingListPortTrafficMatchingListCreateUpdate(value: CreateOrUpdateTrafficMatchingList): value is PortTrafficMatchingListCreateUpdate {
  return (value as { [key: string]: unknown })["type"] === "PORTS";
}

export interface DefaultClientAccessDetails {
  type: "DEFAULT";
}

export interface DefaultClientAccessOverview {
  type: "DEFAULT";
}

export interface DerivedEntityMetadata {
  origin: "DERIVED";
}

export type DeviceActionRequest = DeviceRestartRequest | UnknownVariant;
export function isDeviceActionRequestDeviceRestartRequest(value: DeviceActionRequest): value is DeviceRestartRequest {
  return (value as { [key: string]: unknown })["action"] === "RESTART";
}

export interface DeviceAdoptionRequest {
  ignoreDeviceLimit: boolean;
  macAddress: string;
}

export interface DeviceFeatures {
  accessPoint?: unknown;
  switching?: SwitchingFeatureOverview;
}

export interface DevicePendingAdoption {
  adoptionTargetSiteIds: Array<string>;
  features: Array<DevicePendingAdoptionFeature>;
  firmwareUpdatable: boolean;
  firmwareVersion?: string;
  ipAddress: string;
  macAddress: string;
  model: string;
  state: DevicePendingAdoptionState;
  supported: boolean;
}

export type DevicePendingAdoptionFeature = "switching" | "accessPoint" | "gateway" | OpenString;

export interface DevicePendingAdoptionPage {
  count: number;
  data: Array<DevicePendingAdoption>;
  limit: number;
  offset: number;
  totalCount: number;
}

export type DevicePendingAdoptionState = "ONLINE" | "OFFLINE" | "PENDING_ADOPTION" | "UPDATING" | "GETTING_READY" | "ADOPTING" | "DELETING" | "CONNECTION_INTERRUPTED" | "ISOLATED" | "U5G_INCORRECT_TOPOLOGY" | OpenString;

export interface DevicePhysicalInterfaces {
  ports?: Array<PortOverview>;
  radios?: Array<WirelessRadioOverview>;
}

export interface DeviceRestartRequest {
  action: "RESTART";
}

export interface DeviceTag {
  deviceIds: Array<string>;
  id: string;
  metadata: UserOrOrchestratedEntityMetadata;
  name: string;
}

export interface DeviceTagPage {
  count: number;
  data: Array<DeviceTag>;
  limit: number;
  offset: number;
  totalCount: number;
}

export interface DeviceUplinkInterfaceOverview {
  deviceId: string;
}

export interface DhcpConfigurationForIpv6Network {
  ipAddressSuffixRange: Ipv6AddressSuffixRangeSelector;
  leaseTimeSeconds: number;
}

export interface DnsARecord {
  domain: string;
  enabled: boolean;
  id: string;
  ipv4Address: string;
  metadata: UserDefinedEntityMetadata;
  ttlSeconds: number;
  type: "A_RECORD";
}

export interface DnsARecordCreateUpdate {
  domain: string;
  enabled: boolean;
  ipv4Address: string;
  ttlSeconds: number;
  type: "A_RECORD";
}

export interface DnsAaaaRecord {
  domain: string;
  enabled: boolean;
  id: string;
  ipv6Address: string;
  metadata: UserDefinedEntityMetadata;
  ttlSeconds: number;
  type: "AAAA_RECORD";
}

export interface DnsAaaaRecordCreateUpdate {
  domain: string;
  enabled: boolean;
  ipv6Address: string;
  ttlSeconds: number;
  type: "AAAA_RECORD";
}

export type DnsAssistanceConfiguration = WifiDnsAssistanceAutoConfiguration | WifiDnsAssistanceManualConfiguration | UnknownVariant;
export function isDnsAssistanceConfigurationWifiDnsAssistanceAutoConfiguration(value: DnsAssistanceConfiguration): value is WifiDnsAssistanceAutoConfiguration {
  return (value as { [key: string]: unknown })["mode"] === "AUTO";
}
export function isDnsAssistanceConfigurationWifiDnsAssistanceManualConfiguration(value: DnsAssistanceConfiguration): value is WifiDnsAssistanceManualConfiguration {
  return (value as { [key: string]: unknown })["mode"] === "MANUAL";
}

export interface DnsCnameRecord {
  domain: string;
  enabled: boolean;
  id: string;
  metadata: UserDefinedEntityMetadata;
  targetDomain: string;
  ttlSeconds: number;
  type: "CNAME_RECORD";
}

export interface DnsCnameRecordCreateUpdate {
  domain: string;
  enabled: boolean;
  targetDomain: string;
  ttlSeconds: number;
  type: "CNAME_RECORD";
}

export interface DnsForwardDomainPolicy {
  domain: string;
  enabled: boolean;
  id: string;
  ipAddress: string;
  metadata: UserDefinedEntityMetadata;
  type: "FORWARD_DOMAIN";
}

export interface DnsForwardDomainPolicyCreateUpdate {
  domain: string;
  enabled: boolean;
  ipAddress: string;
  type: "FORWARD_DOMAIN";
}

export interface DnsMxRecord {
  domain: string;
  enabled: boolean;
  id: string;
  mailServerDomain: string;
  metadata: UserDefinedEntityMetadata;
  priority: number;
  type: "MX_RECORD";
}

export interface DnsMxRecordCreateUpdate {
  domain: string;
  enabled: boolean;
  mailServerDomain: string;
  priority: number;
  type: "MX_RECORD";
}

export type DnsPolicy = DnsARecord | DnsAaaaRecord | DnsCnameRecord | DnsForwardDomainPolicy | DnsMxRecord | DnsSrvRecord | DnsTxtRecord | UnknownVariant;
export function isDnsPolicyDnsARecord(value: DnsPolicy): value is DnsARecord {
  return (value as { [key: string]: unknown })["type"] === "A_RECORD";
}
export function isDnsPolicyDnsAaaaRecord(value: DnsPolicy): value is DnsAaaaRecord {
  return (value as { [key: string]: unknown })["type"] === "AAAA_RECORD";
}
export function isDnsPolicyDnsCnameRecord(value: DnsPolicy): value is DnsCnameRecord {
  return (value as { [key: string]: unknown })["type"] === "CNAME_RECORD";
}
export function isDnsPolicyDnsForwardDomainPolicy(value: DnsPolicy): value is DnsForwardDomainPolicy {
  return (value as { [key: string]: unknown })["type"] === "FORWARD_DOMAIN";
}
export function isDnsPolicyDnsMxRecord(value: DnsPolicy): value is DnsMxRecord {
  return (value as { [key: string]: unknown })["type"] === "MX_RECORD";
}
export function isDnsPolicyDnsSrvRecord(value: DnsPolicy): value is DnsSrvRecord {
  return (value as { [key: string]: unknown })["type"] === "SRV_RECORD";
}
export function isDnsPolicyDnsTxtRecord(value: DnsPolicy): value is DnsTxtRecord {
  return (value as { [key: string]: unknown })["type"] === "TXT_RECORD";
}

export interface DnsPolicyPage {
  count: number;
  data: Array<DnsPolicy>;
  limit: number;
  offset: number;
  totalCount: number;
}

export interface DnsSrvRecord {
  domain: string;
  enabled: boolean;
  id: string;
  metadata: UserDefinedEntityMetadata;
  port: number;
  priority: number;
  protocol: string;
  serverDomain: string;
  service: string;
  type: "SRV_RECORD";
  weight: number;
}

export interface DnsSrvRecordCreateUpdate {
  domain: string;
  enabled: boolean;
  port: number;
  priority: number;
  protocol: string;
  serverDomain: string;
  service: string;
  type: "SRV_RECORD";
  weight: number;
}

export interface DnsTxtRecord {
  domain: string;
  enabled: boolean;
  id: string;
  metadata: UserDefinedEntityMetadata;
  text: string;
  type: "TXT_RECORD";
}

export interface DnsTxtRecordCreateUpdate {
  domain: string;
  enabled: boolean;
  text: string;
  type: "TXT_RECORD";
}

export interface DpiApplication {
  id: number;
  name: string;
}

export interface DpiApplicationPage {
  count: number;
  data: Array<DpiApplication>;
  limit: number;
  offset: number;
  totalCount: number;
}

export interface DpiCategory {
  id: number;
  name: string;
}

export interface DpiCategoryPage {
  count: number;
  data: Array<DpiCategory>;
  limit: number;
  offset: number;
  totalCount: number;
}

export interface FirewallPolicy {
  action: FirewallPolicyAction;
  connectionStateFilter?: Array<FirewallPolicyConnectionStateFilter>;
  description?: string;
  destination: FirewallPolicyDestination;
  enabled: boolean;
  id: string;
  index: number;
  ipProtocolScope: FirewallPolicyIpProtocolScope;
  ipsecFilter?: FirewallPolicyIpsecFilter;
  loggingEnabled: boolean;
  metadata: UserOrSystemDefinedOrDerivedEntityMetadata;
  name: string;
  reportFlowEnabled: boolean;
  schedule?: FirewallSchedule;
  source: FirewallPolicySource;
}

export type FirewallPolicyAction = FirewallPolicyActionAllow | FirewallPolicyActionBlock | FirewallPolicyActionReject | UnknownVariant;
export function isFirewallPolicyActionFirewallPolicyActionAllow(value: FirewallPolicyAction): value is FirewallPolicyActionAllow {
  return (value as { [key: string]: unknown })["type"] === "ALLOW";
}
export function isFirewallPolicyActionFirewallPolicyActionBlock(value: FirewallPolicyAction): value is FirewallPolicyActionBlock {
  return (value as { [key: string]: unknown })["type"] === "BLOCK";
}
export function isFirewallPolicyActionFirewallPolicyActionReject(value: FirewallPolicyAction): value is FirewallPolicyActionReject {
  return (value as { [key: string]: unknown })["type"] === "REJECT";
}

export interface FirewallPolicyActionAllow {
  allowReturnTraffic: boolean;
  type: "ALLOW";
}

export interface FirewallPolicyActionBlock {
  type: "BLOCK";
}

export interface FirewallPolicyActionReject {
  type: "REJECT";
}

export interface FirewallPolicyApplicationCategoryFilter {
  applicationCategoryIds: Array<number>;
}

export interface FirewallPolicyApplicationFilter {
  applicationIds: Array<number>;
}

export type FirewallPolicyConnectionStateFilter = "NEW" | "INVALID" | "ESTABLISHED" | "RELATED" | OpenString;

export interface FirewallPolicyDestination {
  trafficFilter?: FirewallPolicyDestinationTrafficFilter;
  zoneId: string;
}

export interface FirewallPolicyDestinationApplicationCategoryFilter {
  applicationCategoryFilter: FirewallPolicyApplicationCategoryFilter;
  portFilter?: FirewallPolicyPortFilter;
  type: "APPLICATION_CATEGORY";
}

export interface FirewallPolicyDestinationApplicationFilter {
  applicationFilter: FirewallPolicyApplicationFilter;
  portFilter?: FirewallPolicyPortFilter;
  type: "APPLICATION";
}

export interface FirewallPolicyDestinationDomainFilter {
  domainFilter: FirewallPolicyDomainFilter;
  portFilter?: FirewallPolicyPortFilter;
  type: "DOMAIN";
}

export interface FirewallPolicyDestinationIpAddressFilter {
  ipAddressFilter: FirewallPolicyIpAddressFilter;
  portFilter?: FirewallPolicyPortFilter;
  type: "IP_ADDRESS";
}

export interface FirewallPolicyDestinationIpv6IidFilter {
  ipv6IidFilter: FirewallPolicyIpv6InterfaceIdentifierFilter;
  portFilter?: FirewallPolicyPortFilter;
  type: "IPV6_IID";
}

export interface FirewallPolicyDestinationNetworkFilter {
  networkFilter: FirewallPolicyNetworkFilter;
  portFilter?: FirewallPolicyPortFilter;
  type: "NETWORK";
}

export interface FirewallPolicyDestinationPortFilter {
  portFilter: FirewallPolicyPortFilter;
  type: "PORT";
}

export interface FirewallPolicyDestinationRegionFilter {
  portFilter?: FirewallPolicyPortFilter;
  regionFilter: FirewallPolicyRegionFilter;
  type: "REGION";
}

export interface FirewallPolicyDestinationSiteToSiteVpnTunnelFilter {
  portFilter?: FirewallPolicyPortFilter;
  siteToSiteVpnTunnelFilter: FirewallPolicySiteToSiteVpnTunnelFilter;
  type: "SITE_TO_SITE_VPN_TUNNEL";
}

export type FirewallPolicyDestinationTrafficFilter = FirewallPolicyDestinationApplicationCategoryFilter | FirewallPolicyDestinationApplicationFilter | FirewallPolicyDestinationDomainFilter | FirewallPolicyDestinationIpAddressFilter | FirewallPolicyDestinationIpv6IidFilter | FirewallPolicyDestinationNetworkFilter | FirewallPolicyDestinationPortFilter | FirewallPolicyDestinationRegionFilter | FirewallPolicyDestinationSiteToSiteVpnTunnelFilter | FirewallPolicyDestinationVpnServerFilter | UnknownVariant;
export function isFirewallPolicyDestinationTrafficFilterFirewallPolicyDestinationApplicationCategoryFilter(value: FirewallPolicyDestinationTrafficFilter): value is FirewallPolicyDestinationApplicationCategoryFilter {
  return (value as { [key: string]: unknown })["type"] === "APPLICATION_CATEGORY";
}
export function isFirewallPolicyDestinationTrafficFilterFirewallPolicyDestinationApplicationFilter(value: FirewallPolicyDestinationTrafficFilter): value is FirewallPolicyDestinationApplicationFilter {
  return (value as { [key: string]: unknown })["type"] === "APPLICATION";
}
export function isFirewallPolicyDestinationTrafficFilterFirewallPolicyDestinationDomainFilter(value: FirewallPolicyDestinationTrafficFilter): value is FirewallPolicyDestinationDomainFilter {
  return (value as { [key: string]: unknown })["type"] === "DOMAIN";
}
export function isFirewallPolicyDestinationTrafficFilterFirewallPolicyDestinationIpAddressFilter(value: FirewallPolicyDestinationTrafficFilter): value is FirewallPolicyDestinationIpAddressFilter {
  return (value as { [key: string]: unknown })["type"] === "IP_ADDRESS";
}
export function isFirewallPolicyDestinationTrafficFilterFirewallPolicyDestinationIpv6IidFilter(value: FirewallPolicyDestinationTrafficFilter): value is FirewallPolicyDestinationIpv6IidFilter {
  return (value as { [key: string]: unknown })["type"] === "IPV6_IID";
}
export function isFirewallPolicyDestinationTrafficFilterFirewallPolicyDestinationNetworkFilter(value: FirewallPolicyDestinationTrafficFilter): value is FirewallPolicyDestinationNetworkFilter {
  return (value as { [key: string]: unknown })["type"] === "NETWORK";
}
export function isFirewallPolicyDestinationTrafficFilterFirewallPolicyDestinationPortFilter(value: FirewallPolicyDestinationTrafficFilter): value is FirewallPolicyDestinationPortFilter {
  return (value as { [key: string]: unknown })["type"] === "PORT";
}
export function isFirewallPolicyDestinationTrafficFilterFirewallPolicyDestinationRegionFilter(value: FirewallPolicyDestinationTrafficFilter): value is FirewallPolicyDestinationRegionFilter {
  return (value as { [key: string]: unknown })["type"] === "REGION";
}
export function isFirewallPolicyDestinationTrafficFilterFirewallPolicyDestinationSiteToSiteVpnTunnelFilter(value: FirewallPolicyDestinationTrafficFilter): value is FirewallPolicyDestinationSiteToSiteVpnTunnelFilter {
  return (value as { [key: string]: unknown })["type"] === "SITE_TO_SITE_VPN_TUNNEL";
}
export function isFirewallPolicyDestinationTrafficFilterFirewallPolicyDestinationVpnServerFilter(value: FirewallPolicyDestinationTrafficFilter): value is FirewallPolicyDestinationVpnServerFilter {
  return (value as { [key: string]: unknown })["type"] === "VPN_SERVER";
}

export interface FirewallPolicyDestinationVpnServerFilter {
  portFilter?: FirewallPolicyPortFilter;
  type: "VPN_SERVER";
  vpnServerFilter: FirewallPolicyVpnServerFilter;
}

export type FirewallPolicyDomainFilter = FirewallPolicySpecificDomainFilter | UnknownVariant;
export function isFirewallPolicyDomainFilterFirewallPolicySpecificDomainFilter(value: FirewallPolicyDomainFilter): value is FirewallPolicySpecificDomainFilter {
  return (value as { [key: string]: unknown })["type"] === "DOMAINS";
}

export type FirewallPolicyIpAddressFilter = FirewallPolicyIpAddressTrafficMatchingListFilter | FirewallPolicySpecificIpAddressFilter | UnknownVariant;
export function isFirewallPolicyIpAddressFilterFirewallPolicyIpAddressTrafficMatchingListFilter(value: FirewallPolicyIpAddressFilter): value is FirewallPolicyIpAddressTrafficMatchingListFilter {
  return (value as { [key: string]: unknown })["type"] === "TRAFFIC_MATCHING_LIST";
}
export function isFirewallPolicyIpAddressFilterFirewallPolicySpecificIpAddressFilter(value: FirewallPolicyIpAddressFilter): value is FirewallPolicySpecificIpAddressFilter {
  return (value as { [key: string]: unknown })["type"] === "IP_ADDRESSES";
}

export interface FirewallPolicyIpAddressTrafficMatchingListFilter {
  matchOpposite: boolean;
  trafficMatchingListId: string;
  type: "TRAFFIC_MATCHING_LIST";
}

export interface FirewallPolicyIpMatchingIpAddress {
  type: "IP_ADDRESS";
  value: string;
}

export interface FirewallPolicyIpMatchingRange {
  start: string;
  stop: string;
  type: "IP_ADDRESS_RANGE";
}

export interface FirewallPolicyIpMatchingSubnet {
  type: "SUBNET";
  value: string;
}

export type FirewallPolicyIpProtocolScope = FirewallPolicyIpv4AndIpv6ProtocolScope | FirewallPolicyIpv4ProtocolScope | FirewallPolicyIpv6ProtocolScope | UnknownVariant;
export function isFirewallPolicyIpProtocolScopeFirewallPolicyIpv4AndIpv6ProtocolScope(value: FirewallPolicyIpProtocolScope): value is FirewallPolicyIpv4AndIpv6ProtocolScope {
  return (value as { [key: string]: unknown })["ipVersion"] === "IPV4_AND_IPV6";
}
export function isFirewallPolicyIpProtocolScopeFirewallPolicyIpv4ProtocolScope(value: FirewallPolicyIpProtocolScope): value is FirewallPolicyIpv4ProtocolScope {
  return (value as { [key: string]: unknown })["ipVersion"] === "IPV4";
}
export function isFirewallPolicyIpProtocolScopeFirewallPolicyIpv6ProtocolScope(value: FirewallPolicyIpProtocolScope): value is FirewallPolicyIpv6ProtocolScope {
  return (value as { [key: string]: unknown })["ipVersion"] === "IPV6";
}

export type FirewallPolicyIpsecFilter = "MATCH_ENCRYPTED" | "MATCH_NOT_ENCRYPTED" | OpenString;

export type FirewallPolicyIpv4AndIpv6NamedProtocol = FirewallPolicyIpv4AndIpv6NamedProtocolDefault | UnknownVariant;
export function isFirewallPolicyIpv4AndIpv6NamedProtocolFirewallPolicyIpv4AndIpv6NamedProtocolDefault(value: FirewallPolicyIpv4AndIpv6NamedProtocol): value is FirewallPolicyIpv4AndIpv6NamedProtocolDefault {
  return (value as { [key: string]: unknown })["name"] === "AH" || (value as { [key: string]: unknown })["name"] === "DCCP" || (value as { [key: string]: unknown })["name"] === "EIGRP" || (value as { [key: string]: unknown })["name"] === "ESP" || (value as { [key: string]: unknown })["name"] === "GRE" || (value as { [key: string]: unknown })["name"] === "IPCOMP" || (value as { [key: string]: unknown })["name"] === "ISIS" || (value as { [key: string]: unknown })["name"] === "L2TP" || (value as { [key: string]: unknown })["name"] === "MANET" || (value as { [key: string]: unknown })["name"] === "MOBILITY_HEADER" || (value as { [key: string]: unknown })["name"] === "MPLS_IN_IP" || (value as { [key: string]: unknown })["name"] === "OSPF" || (value as { [key: string]: unknown })["name"] === "PIM" || (value as { [key: string]: unknown })["name"] === "RSVP" || (value as { [key: string]: unknown })["name"] === "SCTP" || (value as { [key: string]: unknown })["name"] === "SHIM6" || (value as { [key: string]: unknown })["name"] === "TCP" || (value as { [key: string]: unknown })["name"] === "UDP" || (value as { [key: string]: unknown })["name"] === "VRRP";
}

export interface FirewallPolicyIpv4AndIpv6NamedProtocolDefault {
  name: FirewallPolicyIpv4AndIpv6NamedProtocolName;
}

export interface FirewallPolicyIpv4AndIpv6NamedProtocolFilter {
  matchOpposite: boolean;
  protocol: FirewallPolicyIpv4AndIpv6NamedProtocol;
  type: "NAMED_PROTOCOL";
}

export type FirewallPolicyIpv4AndIpv6NamedProtocolName = "ah" | "ax.25" | "dccp" | "ddp" | "egp" | "eigrp" | "encap" | "esp" | "etherip" | "fc" | "ggp" | "gre" | "hip" | "hmp" | "icmp" | "icmpv6" | "idpr-cmtp" | "idrp" | "igmp" | "igp" | "ip" | "ipcomp" | "ipencap" | "ipip" | "ipv6" | "ipv6-frag" | "ipv6-nonxt" | "ipv6-opts" | "ipv6-route" | "isis" | "iso-tp4" | "l2tp" | "manet" | "mobility-header" | "mpls-in-ip" | "ospf" | "pim" | "pup" | "rdp" | "rohc" | "rspf" | "rsvp" | "sctp" | "shim6" | "skip" | "st" | "tcp" | "tcp_udp" | "udp" | "udplite" | "vmtp" | "vrrp" | "wesp" | "xns-idp" | "xtp" | OpenString;

export type FirewallPolicyIpv4AndIpv6Protocol = FirewallPolicyIpv4AndIpv6NamedProtocolFilter | FirewallPolicyIpv4AndIpv6ProtocolNumber | FirewallPolicyIpv4AndIpv6ProtocolPresetFilter | UnknownVariant;
export function isFirewallPolicyIpv4AndIpv6ProtocolFirewallPolicyIpv4AndIpv6NamedProtocolFilter(value: FirewallPolicyIpv4AndIpv6Protocol): value is FirewallPolicyIpv4AndIpv6NamedProtocolFilter {
  return (value as { [key: string]: unknown })["type"] === "NAMED_PROTOCOL";
}
export function isFirewallPolicyIpv4AndIpv6ProtocolFirewallPolicyIpv4AndIpv6ProtocolNumber(value: FirewallPolicyIpv4AndIpv6Protocol): value is FirewallPolicyIpv4AndIpv6ProtocolNumber {
  return (value as { [key: string]: unknown })["type"] === "PROTOCOL_NUMBER";
}
export function isFirewallPolicyIpv4AndIpv6ProtocolFirewallPolicyIpv4AndIpv6ProtocolPresetFilter(value: FirewallPolicyIpv4AndIpv6Protocol): value is FirewallPolicyIpv4AndIpv6ProtocolPresetFilter {
  return (value as { [key: string]: unknown })["type"] === "PRESET";
}

export interface FirewallPolicyIpv4AndIpv6ProtocolNumber {
  matchOpposite: boolean;
  protocolNumber: number;
  type: "PROTOCOL_NUMBER";
}

export type FirewallPolicyIpv4AndIpv6ProtocolPreset = FirewallPolicyIpv4AndIpv6ProtocolPresetTcpUdp | UnknownVariant;
export function isFirewallPolicyIpv4AndIpv6ProtocolPresetFirewallPolicyIpv4AndIpv6ProtocolPresetTcpUdp(value: FirewallPolicyIpv4AndIpv6ProtocolPreset): value is FirewallPolicyIpv4AndIpv6ProtocolPresetTcpUdp {
  return (value as { [key: string]: unknown })["name"] === "TCP_UDP";
}

export interface FirewallPolicyIpv4AndIpv6ProtocolPresetFilter {
  preset: FirewallPolicyIpv4AndIpv6ProtocolPreset;
  type: "PRESET";
}

export interface FirewallPolicyIpv4AndIpv6ProtocolPresetTcpUdp {
  name: "TCP_UDP";
}

export interface FirewallPolicyIpv4AndIpv6ProtocolScope {
  ipVersion: "IPV4_AND_IPV6";
  protocolFilter?: FirewallPolicyIpv4AndIpv6Protocol;
}

export type FirewallPolicyIpv4NamedProtocol = FirewallPolicyIpv4NamedProtocolDefault | FirewallPolicyIpv4NamedProtocolIcmp | UnknownVariant;
export function isFirewallPolicyIpv4NamedProtocolFirewallPolicyIpv4NamedProtocolDefault(value: FirewallPolicyIpv4NamedProtocol): value is FirewallPolicyIpv4NamedProtocolDefault {
  return (value as { [key: string]: unknown })["name"] === "AH" || (value as { [key: string]: unknown })["name"] === "AX_25" || (value as { [key: string]: unknown })["name"] === "DCCP" || (value as { [key: string]: unknown })["name"] === "DDP" || (value as { [key: string]: unknown })["name"] === "EGP" || (value as { [key: string]: unknown })["name"] === "EIGRP" || (value as { [key: string]: unknown })["name"] === "ENCAP" || (value as { [key: string]: unknown })["name"] === "ESP" || (value as { [key: string]: unknown })["name"] === "ETHERIP" || (value as { [key: string]: unknown })["name"] === "FC" || (value as { [key: string]: unknown })["name"] === "GGP" || (value as { [key: string]: unknown })["name"] === "GRE" || (value as { [key: string]: unknown })["name"] === "HIP" || (value as { [key: string]: unknown })["name"] === "HMP" || (value as { [key: string]: unknown })["name"] === "IDPR_CMTP" || (value as { [key: string]: unknown })["name"] === "IDRP" || (value as { [key: string]: unknown })["name"] === "IGMP" || (value as { [key: string]: unknown })["name"] === "IGP" || (value as { [key: string]: unknown })["name"] === "IP" || (value as { [key: string]: unknown })["name"] === "IPCOMP" || (value as { [key: string]: unknown })["name"] === "IPENCAP" || (value as { [key: string]: unknown })["name"] === "IPIP" || (value as { [key: string]: unknown })["name"] === "ISIS" || (value as { [key: string]: unknown })["name"] === "ISO_TP4" || (value as { [key: string]: unknown })["name"] === "L2TP" || (value as { [key: string]: unknown })["name"] === "MANET" || (value as { [key: string]: unknown })["name"] === "MOBILITY_HEADER" || (value as { [key: string]: unknown })["name"] === "MPLS_IN_IP" || (value as { [key: string]: unknown })["name"] === "OSPF" || (value as { [key: string]: unknown })["name"] === "PIM" || (value as { [key: string]: unknown })["name"] === "PUP" || (value as { [key: string]: unknown })["name"] === "RDP" || (value as { [key: string]: unknown })["name"] === "ROHC" || (value as { [key: string]: unknown })["name"] === "RSPF" || (value as { [key: string]: unknown })["name"] === "RSVP" || (value as { [key: string]: unknown })["name"] === "SCTP" || (value as { [key: string]: unknown })["name"] === "SHIM6" || (value as { [key: string]: unknown })["name"] === "SKIP" || (value as { [key: string]: unknown })["name"] === "ST" || (value as { [key: string]: unknown })["name"] === "TCP" || (value as { [key: string]: unknown })["name"] === "UDP" || (value as { [key: string]: unknown })["name"] === "UDPLITE" || (value as { [key: string]: unknown })["name"] === "VMTP" || (value as { [key: string]: unknown })["name"] === "VRRP" || (value as { [key: string]: unknown })["name"] === "WESP" || (value as { [key: string]: unknown })["name"] === "XNS_IDP" || (value as { [key: string]: unknown })["name"] === "XTP";
}
export function isFirewallPolicyIpv4NamedProtocolFirewallPolicyIpv4NamedProtocolIcmp(value: FirewallPolicyIpv4NamedProtocol): value is FirewallPolicyIpv4NamedProtocolIcmp {
  return (value as { [key: string]: unknown })["name"] === "ICMP";
}

export interface FirewallPolicyIpv4NamedProtocolDefault {
  name?: FirewallPolicyIpv4NamedProtocolName;
}

export interface FirewallPolicyIpv4NamedProtocolFilter {
  matchOpposite: boolean;
  protocol: FirewallPolicyIpv4NamedProtocol;
  type: "NAMED_PROTOCOL";
}

export interface FirewallPolicyIpv4NamedProtocolIcmp {
  name?: "ICMP";
  typenameFilter?: FirewallPolicyIpv4NamedProtocolIcmpTypenameFilter;
}

export type FirewallPolicyIpv4NamedProtocolIcmpTypenameFilter = "ADDRESS_MASK_REPLY" | "ADDRESS_MASK_REQUEST" | "COMMUNICATION_PROHIBITED" | "DESTINATION_UNREACHABLE" | "ECHO_REPLY" | "ECHO_REQUEST" | "FRAGMENTATION_NEEDED" | "HOST_PRECEDENCE_VIOLATION" | "HOST_PROHIBITED" | "HOST_REDIRECT" | "HOST_UNKNOWN" | "HOST_UNREACHABLE" | "IP_HEADER_BAD" | "NETWORK_PROHIBITED" | "NETWORK_REDIRECT" | "NETWORK_UNKNOWN" | "NETWORK_UNREACHABLE" | "PARAMETER_PROBLEM" | "PORT_UNREACHABLE" | "PRECEDENCE_CUTOFF" | "PROTOCOL_UNREACHABLE" | "REDIRECT" | "REQUIRED_OPTION_MISSING" | "ROUTER_ADVERTISEMENT" | "ROUTER_SOLICITATION" | "SOURCE_QUENCH" | "SOURCE_ROUTE_FAILED" | "TIME_EXCEEDED" | "TIMESTAMP_REPLY" | "TIMESTAMP_REQUEST" | "TOS_HOST_REDIRECT" | "TOS_HOST_UNREACHABLE" | "TOS_NETWORK_REDIRECT" | "TOS_NETWORK_UNREACHABLE" | "TTL_ZERO_DURING_REASSEMBLY" | "TTL_ZERO_DURING_TRANSIT" | OpenString;

export type FirewallPolicyIpv4NamedProtocolName = "ah" | "ax.25" | "dccp" | "ddp" | "egp" | "eigrp" | "encap" | "esp" | "etherip" | "fc" | "ggp" | "gre" | "hip" | "hmp" | "icmp" | "icmpv6" | "idpr-cmtp" | "idrp" | "igmp" | "igp" | "ip" | "ipcomp" | "ipencap" | "ipip" | "ipv6" | "ipv6-frag" | "ipv6-nonxt" | "ipv6-opts" | "ipv6-route" | "isis" | "iso-tp4" | "l2tp" | "manet" | "mobility-header" | "mpls-in-ip" | "ospf" | "pim" | "pup" | "rdp" | "rohc" | "rspf" | "rsvp" | "sctp" | "shim6" | "skip" | "st" | "tcp" | "tcp_udp" | "udp" | "udplite" | "vmtp" | "vrrp" | "wesp" | "xns-idp" | "xtp" | OpenString;

export type FirewallPolicyIpv4Protocol = FirewallPolicyIpv4NamedProtocolFilter | FirewallPolicyIpv4ProtocolNumber | FirewallPolicyIpv4ProtocolPresetFilter | UnknownVariant;
export function isFirewallPolicyIpv4ProtocolFirewallPolicyIpv4NamedProtocolFilter(value: FirewallPolicyIpv4Protocol): value is FirewallPolicyIpv4NamedProtocolFilter {
  return (value as { [key: string]: unknown })["type"] === "NAMED_PROTOCOL";
}
export function isFirewallPolicyIpv4ProtocolFirewallPolicyIpv4ProtocolNumber(value: FirewallPolicyIpv4Protocol): value is FirewallPolicyIpv4ProtocolNumber {
  return (value as { [key: string]: unknown })["type"] === "PROTOCOL_NUMBER";
}
export function isFirewallPolicyIpv4ProtocolFirewallPolicyIpv4ProtocolPresetFilter(value: FirewallPolicyIpv4Protocol): value is FirewallPolicyIpv4ProtocolPresetFilter {
  return (value as { [key: string]: unknown })["type"] === "PRESET";
}

export interface FirewallPolicyIpv4ProtocolNumber {
  matchOpposite: boolean;
  protocolNumber: number;
  type: "PROTOCOL_NUMBER";
}

export type FirewallPolicyIpv4ProtocolPreset = FirewallPolicyIpv4ProtocolPresetTcpUdp | UnknownVariant;
export function isFirewallPolicyIpv4ProtocolPresetFirewallPolicyIpv4ProtocolPresetTcpUdp(value: FirewallPolicyIpv4ProtocolPreset): value is FirewallPolicyIpv4ProtocolPresetTcpUdp {
  return (value as { [key: string]: unknown })["name"] === "TCP_UDP";
}

export interface FirewallPolicyIpv4ProtocolPresetFilter {
  preset: FirewallPolicyIpv4ProtocolPreset;
  type: "PRESET";
}

export interface FirewallPolicyIpv4ProtocolPresetTcpUdp {
  name: "TCP_UDP";
}

export interface FirewallPolicyIpv4ProtocolScope {
  ipVersion: "IPV4";
  protocolFilter?: FirewallPolicyIpv4Protocol;
}

export interface FirewallPolicyIpv6InterfaceIdentifierFilter {
  ipv6Iid: string;
  matchOpposite: boolean;
}

export type FirewallPolicyIpv6NamedProtocol = FirewallPolicyIpv6NamedProtocolDefault | FirewallPolicyIpv6NamedProtocolIcmpv6 | UnknownVariant;
export function isFirewallPolicyIpv6NamedProtocolFirewallPolicyIpv6NamedProtocolDefault(value: FirewallPolicyIpv6NamedProtocol): value is FirewallPolicyIpv6NamedProtocolDefault {
  return (value as { [key: string]: unknown })["name"] === "AH" || (value as { [key: string]: unknown })["name"] === "DCCP" || (value as { [key: string]: unknown })["name"] === "EIGRP" || (value as { [key: string]: unknown })["name"] === "ESP" || (value as { [key: string]: unknown })["name"] === "GRE" || (value as { [key: string]: unknown })["name"] === "IPCOMP" || (value as { [key: string]: unknown })["name"] === "IPV6" || (value as { [key: string]: unknown })["name"] === "IPV6_FRAG" || (value as { [key: string]: unknown })["name"] === "IPV6_NONXT" || (value as { [key: string]: unknown })["name"] === "IPV6_OPTS" || (value as { [key: string]: unknown })["name"] === "IPV6_ROUTE" || (value as { [key: string]: unknown })["name"] === "ISIS" || (value as { [key: string]: unknown })["name"] === "L2TP" || (value as { [key: string]: unknown })["name"] === "MANET" || (value as { [key: string]: unknown })["name"] === "MOBILITY_HEADER" || (value as { [key: string]: unknown })["name"] === "MPLS_IN_IP" || (value as { [key: string]: unknown })["name"] === "OSPF" || (value as { [key: string]: unknown })["name"] === "PIM" || (value as { [key: string]: unknown })["name"] === "RSVP" || (value as { [key: string]: unknown })["name"] === "SCTP" || (value as { [key: string]: unknown })["name"] === "SHIM6" || (value as { [key: string]: unknown })["name"] === "TCP" || (value as { [key: string]: unknown })["name"] === "UDP" || (value as { [key: string]: unknown })["name"] === "VRRP";
}
export function isFirewallPolicyIpv6NamedProtocolFirewallPolicyIpv6NamedProtocolIcmpv6(value: FirewallPolicyIpv6NamedProtocol): value is FirewallPolicyIpv6NamedProtocolIcmpv6 {
  return (value as { [key: string]: unknown })["name"] === "ICMPV6";
}

export interface FirewallPolicyIpv6NamedProtocolDefault {
  name?: FirewallPolicyIpv6NamedProtocolName;
}

export interface FirewallPolicyIpv6NamedProtocolFilter {
  matchOpposite: boolean;
  protocol: FirewallPolicyIpv6NamedProtocol;
  type: "NAMED_PROTOCOL";
}

export interface FirewallPolicyIpv6NamedProtocolIcmpv6 {
  name?: "ICMPV6";
  typenameFilter?: FirewallPolicyIpv6NamedProtocolIcmpv6TypenameFilter;
}

export type FirewallPolicyIpv6NamedProtocolIcmpv6TypenameFilter = "ADDRESS_UNREACHABLE" | "BAD_HEADER" | "BEYOND_SCOPE" | "COMMUNICATION_PROHIBITED" | "DESTINATION_UNREACHABLE" | "ECHO_REPLY" | "ECHO_REQUEST" | "FAILED_POLICY" | "NEIGHBOR_ADVERTISEMENT" | "NEIGHBOR_SOLICITATION" | "NO_ROUTE" | "PACKET_TOO_BIG" | "PARAMETER_PROBLEM" | "PORT_UNREACHABLE" | "REDIRECT" | "REJECT_ROUTE" | "ROUTER_ADVERTISEMENT" | "ROUTER_SOLICITATION" | "TIME_EXCEEDED" | "TTL_ZERO_DURING_REASSEMBLY" | "TTL_ZERO_DURING_TRANSIT" | "UNKNOWN_HEADER_TYPE" | "UNKNOWN_OPTION" | OpenString;

export type FirewallPolicyIpv6NamedProtocolName = "ah" | "ax.25" | "dccp" | "ddp" | "egp" | "eigrp" | "encap" | "esp" | "etherip" | "fc" | "ggp" | "gre" | "hip" | "hmp" | "icmp" | "icmpv6" | "idpr-cmtp" | "idrp" | "igmp" | "igp" | "ip" | "ipcomp" | "ipencap" | "ipip" | "ipv6" | "ipv6-frag" | "ipv6-nonxt" | "ipv6-opts" | "ipv6-route" | "isis" | "iso-tp4" | "l2tp" | "manet" | "mobility-header" | "mpls-in-ip" | "ospf" | "pim" | "pup" | "rdp" | "rohc" | "rspf" | "rsvp" | "sctp" | "shim6" | "skip" | "st" | "tcp" | "tcp_udp" | "udp" | "udplite" | "vmtp" | "vrrp" | "wesp" | "xns-idp" | "xtp" | OpenString;

export type FirewallPolicyIpv6Protocol = FirewallPolicyIpv4ProtocolNumber | FirewallPolicyIpv6NamedProtocolFilter | FirewallPolicyIpv6ProtocolPresetFilter | UnknownVariant;
export function isFirewallPolicyIpv6ProtocolFirewallPolicyIpv4ProtocolNumber(value: FirewallPolicyIpv6Protocol): value is FirewallPolicyIpv4ProtocolNumber {
  return (value as { [key: string]: unknown })["type"] === "PROTOCOL_NUMBER";
}
export function isFirewallPolicyIpv6ProtocolFirewallPolicyIpv6NamedProtocolFilter(value: FirewallPolicyIpv6Protocol): value is FirewallPolicyIpv6NamedProtocolFilter {
  return (value as { [key: string]: unknown })["type"] === "NAMED_PROTOCOL";
}
export function isFirewallPolicyIpv6ProtocolFirewallPolicyIpv6ProtocolPresetFilter(value: FirewallPolicyIpv6Protocol): value is FirewallPolicyIpv6ProtocolPresetFilter {
  return (value as { [key: string]: unknown })["type"] === "PRESET";
}

export type FirewallPolicyIpv6ProtocolPreset = FirewallPolicyIpv6ProtocolPresetTcpUdp | UnknownVariant;
export function isFirewallPolicyIpv6ProtocolPresetFirewallPolicyIpv6ProtocolPresetTcpUdp(value: FirewallPolicyIpv6ProtocolPreset): value is FirewallPolicyIpv6ProtocolPresetTcpUdp {
  return (value as { [key: string]: unknown })["name"] === "TCP_UDP";
}

export interface FirewallPolicyIpv6ProtocolPresetFilter {
  preset: FirewallPolicyIpv6ProtocolPreset;
  type: "PRESET";
}

export interface FirewallPolicyIpv6ProtocolPresetTcpUdp {
  name: "TCP_UDP";
}

export interface FirewallPolicyIpv6ProtocolScope {
  ipVersion: "IPV6";
  protocolFilter?: FirewallPolicyIpv6Protocol;
}

export interface FirewallPolicyMacAddressFilter {
  macAddresses: Array<string>;
}

export interface FirewallPolicyNetworkFilter {
  matchOpposite: boolean;
  networkIds: Array<string>;
}

export interface FirewallPolicyOrdering {
  orderedFirewallPolicyIds: OrderedFirewallPolicyIds;
}

export interface FirewallPolicyPage {
  count: number;
  data: Array<FirewallPolicy>;
  limit: number;
  offset: number;
  totalCount: number;
}

export type FirewallPolicyPortFilter = FirewallPolicyPortReferenceFilter | FirewallPolicyPortValueFilter | UnknownVariant;
export function isFirewallPolicyPortFilterFirewallPolicyPortReferenceFilter(value: FirewallPolicyPortFilter): value is FirewallPolicyPortReferenceFilter {
  return (value as { [key: string]: unknown })["type"] === "TRAFFIC_MATCHING_LIST";
}
export function isFirewallPolicyPortFilterFirewallPolicyPortValueFilter(value: FirewallPolicyPortFilter): value is FirewallPolicyPortValueFilter {
  return (value as { [key: string]: unknown })["type"] === "PORTS";
}

export interface FirewallPolicyPortReferenceFilter {
  matchOpposite: boolean;
  trafficMatchingListId: string;
  type: "TRAFFIC_MATCHING_LIST";
}

export interface FirewallPolicyPortValueFilter {
  items: Array<PortMatching>;
  matchOpposite: boolean;
  type: "PORTS";
}

export interface FirewallPolicyRegionFilter {
  regions: Array<FirewallPolicyRegionFilterRegion>;
}

export type FirewallPolicyRegionFilterRegion = "AD" | "AE" | "AF" | "AG" | "AI" | "AL" | "AM" | "AO" | "AQ" | "AR" | "AS" | "AT" | "AU" | "AW" | "AX" | "AZ" | "BA" | "BB" | "BD" | "BE" | "BF" | "BG" | "BH" | "BI" | "BJ" | "BL" | "BM" | "BN" | "BO" | "BQ" | "BR" | "BS" | "BT" | "BW" | "BY" | "BZ" | "CA" | "CC" | "CD" | "CF" | "CG" | "CH" | "CI" | "CK" | "CL" | "CM" | "CN" | "CO" | "CR" | "CU" | "CV" | "CW" | "CX" | "CY" | "CZ" | "DE" | "DJ" | "DK" | "DM" | "DO" | "DZ" | "EC" | "EE" | "EG" | "EH" | "ER" | "ES" | "ET" | "FI" | "FJ" | "FK" | "FM" | "FO" | "FR" | "GA" | "GB" | "GD" | "GE" | "GF" | "GG" | "GH" | "GI" | "GL" | "GM" | "GN" | "GP" | "GQ" | "GR" | "GS" | "GT" | "GU" | "GW" | "GY" | "HK" | "HN" | "HR" | "HT" | "HU" | "ID" | "IE" | "IL" | "IM" | "IN" | "IO" | "IQ" | "IR" | "IS" | "IT" | "JE" | "JM" | "JO" | "JP" | "KE" | "KG" | "KH" | "KI" | "KM" | "KN" | "KP" | "KR" | "KW" | "KY" | "KZ" | "LA" | "LB" | "LC" | "LI" | "LK" | "LR" | "LS" | "LT" | "LU" | "LV" | "LY" | "MA" | "MC" | "MD" | "ME" | "MF" | "MG" | "MH" | "MK" | "ML" | "MM" | "MN" | "MO" | "MP" | "MQ" | "MR" | "MS" | "MT" | "MU" | "MV" | "MW" | "MX" | "MY" | "MZ" | "NA" | "NC" | "NE" | "NF" | "NG" | "NI" | "NL" | "NO" | "NP" | "NR" | "NU" | "NZ" | "OM" | "PA" | "PE" | "PF" | "PG" | "PH" | "PK" | "PL" | "PM" | "PN" | "PR" | "PS" | "PT" | "PW" | "PY" | "QA" | "RE" | "RO" | "RS" | "RU" | "RW" | "SA" | "SB" | "SC" | "SD" | "SE" | "SG" | "SH" | "SI" | "SJ" | "SK" | "SL" | "SM" | "SN" | "SO" | "SR" | "SS" | "ST" | "SV" | "SX" | "SY" | "SZ" | "TC" | "TD" | "TF" | "TG" | "TH" | "TJ" | "TK" | "TL" | "TM" | "TN" | "TO" | "TR" | "TT" | "TV" | "TW" | "TZ" | "UA" | "UG" | "UM" | "US" | "UY" | "UZ" | "VA" | "VC" | "VE" | "VG" | "VI" | "VN" | "VU" | "WF" | "WS" | "XK" | "YE" | "YT" | "ZA" | "ZM" | "ZW" | OpenString;

export interface FirewallPolicySiteToSiteVpnTunnelFilter {
  siteToSiteVpnTunnelId: string;
}

export interface FirewallPolicySource {
  trafficFilter?: FirewallPolicySourceTrafficFilter;
  zoneId: string;
}

export interface FirewallPolicySourceDomainFilter {
  domainFilter: FirewallPolicyDomainFilter;
  portFilter?: FirewallPolicyPortFilter;
  type: "DOMAIN";
}

export interface FirewallPolicySourceIpAddressFilter {
  ipAddressFilter: FirewallPolicyIpAddressFilter;
  macAddressFilter?: string;
  portFilter?: FirewallPolicyPortFilter;
  type: "IP_ADDRESS";
}

export interface FirewallPolicySourceIpv6IidFilter {
  ipv6IidFilter: FirewallPolicyIpv6InterfaceIdentifierFilter;
  macAddressFilter?: string;
  portFilter?: FirewallPolicyPortFilter;
  type: "IPV6_IID";
}

export interface FirewallPolicySourceMacAddressFilter {
  macAddressFilter: FirewallPolicyMacAddressFilter;
  portFilter?: FirewallPolicyPortFilter;
  type: "MAC_ADDRESS";
}

export interface FirewallPolicySourceNetworkFilter {
  macAddressFilter?: string;
  networkFilter: FirewallPolicyNetworkFilter;
  portFilter?: FirewallPolicyPortFilter;
  type: "NETWORK";
}

export interface FirewallPolicySourcePortFilter {
  portFilter: FirewallPolicyPortFilter;
  type: "PORT";
}

export interface FirewallPolicySourceRegionFilter {
  portFilter?: FirewallPolicyPortFilter;
  regionFilter: FirewallPolicyRegionFilter;
  type: "REGION";
}

export interface FirewallPolicySourceSiteToSiteVpnTunnelFilter {
  portFilter?: FirewallPolicyPortFilter;
  siteToSiteVpnTunnelFilter: FirewallPolicySiteToSiteVpnTunnelFilter;
  type: "SITE_TO_SITE_VPN_TUNNEL";
}

export type FirewallPolicySourceTrafficFilter = FirewallPolicySourceDomainFilter | FirewallPolicySourceIpAddressFilter | FirewallPolicySourceIpv6IidFilter | FirewallPolicySourceMacAddressFilter | FirewallPolicySourceNetworkFilter | FirewallPolicySourcePortFilter | FirewallPolicySourceRegionFilter | FirewallPolicySourceSiteToSiteVpnTunnelFilter | FirewallPolicySourceVpnServerFilter | UnknownVariant;
export function isFirewallPolicySourceTrafficFilterFirewallPolicySourceDomainFilter(value: FirewallPolicySourceTrafficFilter): value is FirewallPolicySourceDomainFilter {
  return (value as { [key: string]: unknown })["type"] === "DOMAIN";
}
export function isFirewallPolicySourceTrafficFilterFirewallPolicySourceIpAddressFilter(value: FirewallPolicySourceTrafficFilter): value is FirewallPolicySourceIpAddressFilter {
  return (value as { [key: string]: unknown })["type"] === "IP_ADDRESS";
}
export function isFirewallPolicySourceTrafficFilterFirewallPolicySourceIpv6IidFilter(value: FirewallPolicySourceTrafficFilter): value is FirewallPolicySourceIpv6IidFilter {
  return (value as { [key: string]: unknown })["type"] === "IPV6_IID";
}
export function isFirewallPolicySourceTrafficFilterFirewallPolicySourceMacAddressFilter(value: FirewallPolicySourceTrafficFilter): value is FirewallPolicySourceMacAddressFilter {
  return (value as { [key: string]: unknown })["type"] === "MAC_ADDRESS";
}
export function isFirewallPolicySourceTrafficFilterFirewallPolicySourceNetworkFilter(value: FirewallPolicySourceTrafficFilter): value is FirewallPolicySourceNetworkFilter {
  return (value as { [key: string]: unknown })["type"] === "NETWORK";
}
export function isFirewallPolicySourceTrafficFilterFirewallPolicySourcePortFilter(value: FirewallPolicySourceTrafficFilter): value is FirewallPolicySourcePortFilter {
  return (value as { [key: string]: unknown })["type"] === "PORT";
}
export function isFirewallPolicySourceTrafficFilterFirewallPolicySourceRegionFilter(value: FirewallPolicySourceTrafficFilter): value is FirewallPolicySourceRegionFilter {
  return (value as { [key: string]: unknown })["type"] === "REGION";
}
export function isFirewallPolicySourceTrafficFilterFirewallPolicySourceSiteToSiteVpnTunnelFilter(value: FirewallPolicySourceTrafficFilter): value is FirewallPolicySourceSiteToSiteVpnTunnelFilter {
  return (value as { [key: string]: unknown })["type"] === "SITE_TO_SITE_VPN_TUNNEL";
}
export function isFirewallPolicySourceTrafficFilterFirewallPolicySourceVpnServerFilter(value: FirewallPolicySourceTrafficFilter): value is FirewallPolicySourceVpnServerFilter {
  return (value as { [key: string]: unknown })["type"] === "VPN_SERVER";
}

export interface FirewallPolicySourceVpnServerFilter {
  portFilter?: FirewallPolicyPortFilter;
  type: "VPN_SERVER";
  vpnServerFilter: FirewallPolicyVpnServerFilter;
}

export interface FirewallPolicySpecificDomainFilter {
  domains: Array<string>;
  type: "DOMAINS";
}

export interface FirewallPolicySpecificIpAddressFilter {
  items: Array<IpMatching>;
  matchOpposite: boolean;
  type: "IP_ADDRESSES";
}

export interface FirewallPolicyVpnServerFilter {
  matchOpposite: boolean;
  vpnServerIds: Array<string>;
}

export type FirewallSchedule = FirewallScheduleCustom | FirewallScheduleEveryDay | FirewallScheduleEveryWeek | FirewallScheduleOneTimeOnly | UnknownVariant;
export function isFirewallScheduleFirewallScheduleCustom(value: FirewallSchedule): value is FirewallScheduleCustom {
  return (value as { [key: string]: unknown })["mode"] === "CUSTOM";
}
export function isFirewallScheduleFirewallScheduleEveryDay(value: FirewallSchedule): value is FirewallScheduleEveryDay {
  return (value as { [key: string]: unknown })["mode"] === "EVERY_DAY";
}
export function isFirewallScheduleFirewallScheduleEveryWeek(value: FirewallSchedule): value is FirewallScheduleEveryWeek {
  return (value as { [key: string]: unknown })["mode"] === "EVERY_WEEK";
}
export function isFirewallScheduleFirewallScheduleOneTimeOnly(value: FirewallSchedule): value is FirewallScheduleOneTimeOnly {
  return (value as { [key: string]: unknown })["mode"] === "ONE_TIME_ONLY";
}

export interface FirewallScheduleCustom {
  mode: "CUSTOM";
  repeatOnDays: Array<FirewallScheduleCustomRepeatOnDay>;
  startDate: string;
  stopDate: string;
  timeFilter?: FirewallScheduleTime;
}

export type FirewallScheduleCustomRepeatOnDay = "MONDAY" | "TUESDAY" | "WEDNESDAY" | "THURSDAY" | "FRIDAY" | "SATURDAY" | "SUNDAY" | OpenString;

export interface FirewallScheduleEveryDay {
  mode: "EVERY_DAY";
  timeFilter: FirewallScheduleTime;
}

export interface FirewallScheduleEveryWeek {
  mode: "EVERY_WEEK";
  repeatOnDays: Array<FirewallScheduleEveryWeekRepeatOnDay>;
  timeFilter?: FirewallScheduleTime;
}

export type FirewallScheduleEveryWeekRepeatOnDay = "MONDAY" | "TUESDAY" | "WEDNESDAY" | "THURSDAY" | "FRIDAY" | "SATURDAY" | "SUNDAY" | OpenString;

export interface FirewallScheduleOneTimeOnly {
  date: string;
  mode: "ONE_TIME_ONLY";
  timeFilter: FirewallScheduleTime;
}

export interface FirewallScheduleTime {
  startTime: string;
  stopTime: string;
}

export interface FirewallZone {
  id: string;
  metadata: UserOrSystemDefinedEntityMetadata;
  name: string;
  networkIds: Array<string>;
}

export interface FirewallZonesPage {
  count: number;
  data: Array<FirewallZone>;
  limit: number;
  offset: number;
  totalCount: number;
}

export interface GatewayManagedIpv4Configuration {
  additionalHostIpSubnets?: Array<string>;
  autoScaleEnabled: boolean;
  dhcpConfiguration?: GatewayManagedIpv4DhcpConfiguration;
  hostIpAddress: string;
  natOutboundIpAddressConfiguration?: Array<WanNatOutboundConfiguration>;
  prefixLength: number;
}

export type GatewayManagedIpv4DhcpConfiguration = GatewayManagedIpv4DhcpServerConfiguration | Ipv4DhcpRelayConfiguration | UnknownVariant;
export function isGatewayManagedIpv4DhcpConfigurationGatewayManagedIpv4DhcpServerConfiguration(value: GatewayManagedIpv4DhcpConfiguration): value is GatewayManagedIpv4DhcpServerConfiguration {
  return (value as { [key: string]: unknown })["mode"] === "SERVER";
}
export function isGatewayManagedIpv4DhcpConfigurationIpv4DhcpRelayConfiguration(value: GatewayManagedIpv4DhcpConfiguration): value is Ipv4DhcpRelayConfiguration {
  return (value as { [key: string]: unknown })["mode"] === "RELAY";
}

export interface GatewayManagedIpv4DhcpServerConfiguration {
  dnsServerIpAddressesOverride?: Array<string>;
  domainName?: string;
  gatewayIpAddressOverride?: string;
  ipAddressRange: IpAddressRange;
  leaseTimeSeconds: number;
  mode: "SERVER";
  ntpServerIpAddresses?: Array<string>;
  option43Value?: string;
  pingConflictDetectionEnabled: boolean;
  pxeConfiguration?: PxeConfiguration;
  tftpServerAddress?: string;
  timeOffsetSeconds?: number;
  winsServerIpAddresses?: Array<string>;
  wpadUrl?: string;
}

export interface GatewayManagedNetworkCreateUpdate {
  cellularBackupEnabled: boolean;
  dhcpGuarding?: NetworkDhcpGuarding;
  enabled: boolean;
  internetAccessEnabled: boolean;
  ipv4Configuration: GatewayManagedIpv4Configuration;
  ipv6Configuration?: NetworkIpv6Configuration;
  isolationEnabled: boolean;
  management: "GATEWAY";
  mdnsForwardingEnabled?: boolean;
  name: string;
  vlanId: number;
  zoneId?: string;
}

export interface GatewayManagedNetworkDetails {
  cellularBackupEnabled: boolean;
  default: boolean;
  dhcpGuarding?: NetworkDhcpGuarding;
  enabled: boolean;
  id: string;
  internetAccessEnabled: boolean;
  ipv4Configuration: GatewayManagedIpv4Configuration;
  ipv6Configuration?: NetworkIpv6Configuration;
  isolationEnabled: boolean;
  management: "GATEWAY";
  mdnsForwardingEnabled: boolean;
  metadata: UserOrSystemDefinedOrOrchestratedEntityMetadata;
  name: string;
  vlanId: number;
  zoneId?: string;
}

export interface GatewayManagedNetworkOverview {
  default: boolean;
  enabled: boolean;
  id: string;
  management: "GATEWAY";
  metadata: UserOrSystemDefinedOrOrchestratedEntityMetadata;
  name: string;
  vlanId: number;
  zoneId?: string;
}

export interface GuestAccessAuthorizationRequest {
  action: "AUTHORIZE_GUEST_ACCESS";
  dataUsageLimitMBytes?: number;
  rxRateLimitKbps?: number;
  timeLimitMinutes?: number;
  txRateLimitKbps?: number;
}

export interface GuestAccessAuthorizationResponse {
  action: "AUTHORIZE_GUEST_ACCESS";
  grantedAuthorization: GuestAuthorizationDetails;
  revokedAuthorization?: GuestAuthorizationDetails;
}

export interface GuestAccessDetails {
  authorization?: GuestAuthorizationDetails;
  authorized: boolean;
  type: "GUEST";
}

export interface GuestAccessOverview {
  authorized: boolean;
  type: "GUEST";
}

export interface GuestAccessUnauthorizationRequest {
  action: "UNAUTHORIZE_GUEST_ACCESS";
}

export interface GuestAccessUnauthorizationResponse {
  action: "UNAUTHORIZE_GUEST_ACCESS";
  revokedAuthorization: GuestAuthorizationDetails;
}

export interface GuestAuthorizationDetails {
  authorizationMethod: GuestAuthorizationDetailsAuthorizationMethod;
  authorizedAt: string;
  dataUsageLimitMBytes?: number;
  expiresAt: string;
  rxRateLimitKbps?: number;
  txRateLimitKbps?: number;
  usage?: GuestAuthorizationUsageDetails;
  voucherId?: string;
}

export type GuestAuthorizationDetailsAuthorizationMethod = "VOUCHER" | "API" | "OTHER" | OpenString;

export interface GuestAuthorizationUsageDetails {
  bytes: number;
  durationSec: number;
  rxBytes: number;
  txBytes: number;
}

export interface HotspotGuest {
  authorization: GuestAuthorizationDetails;
  guestDetails?: HotspotGuestDetails;
  id: string;
  macAddress: string;
  personalWifiPassword?: HotspotGuestPersonalWifiPassword;
}

export interface HotspotGuestDetails {
  email?: string;
  firstName?: string;
  lastName?: string;
  roomNumber?: string;
}

export interface HotspotGuestPage {
  count: number;
  data: Array<HotspotGuest>;
  limit: number;
  offset: number;
  totalCount: number;
}

export interface HotspotGuestPersonalWifiPassword {
  chosenByGuest: boolean;
  password?: string;
  ssid: string;
}

export interface HotspotGuestUnauthorizationResult {
  unauthorizedGuestDeviceCount: number;
}

export interface HotspotVoucherCreationRequest {
  authorizedGuestLimit?: number;
  count?: number;
  dataUsageLimitMBytes?: number;
  name: string;
  rxRateLimitKbps?: number;
  timeLimitMinutes: number;
  txRateLimitKbps?: number;
}

export interface HotspotVoucherDetailPage {
  count: number;
  data: Array<HotspotVoucherDetails>;
  limit: number;
  offset: number;
  totalCount: number;
}

export interface HotspotVoucherDetails {
  activatedAt?: string;
  authorizedGuestCount: number;
  authorizedGuestLimit?: number;
  code: string;
  createdAt: string;
  dataUsageLimitMBytes?: number;
  expired: boolean;
  expiresAt?: string;
  id: string;
  name: string;
  rxRateLimitKbps?: number;
  timeLimitMinutes: number;
  txRateLimitKbps?: number;
}

export interface IntegrationBlackoutScheduleConfiguration {
  days: Array<BlackoutScheduleConfigurationPerDay>;
}

export interface IntegrationDerivedSiteToSiteTunnelMetadata {
  origin: "DERIVED";
  source: IntegrationDerivedSiteToSiteTunnelMetadataSource;
}

export type IntegrationDerivedSiteToSiteTunnelMetadataSource = "SDWAN" | OpenString;

export interface IotOptimizedWifiBroadcastCreateUpdate {
  basicDataRateKbpsByFrequencyGHz?: WifiBasicDataRateConfiguration;
  blackoutScheduleConfiguration?: IntegrationBlackoutScheduleConfiguration;
  broadcastingDeviceFilter?: BroadcastingDeviceFilter;
  channel2gLockedTo6: boolean;
  clientFilteringPolicy?: WifiClientFilteringPolicy;
  clientIsolationEnabled: boolean;
  dtimPeriod2gLockedTo3: boolean;
  enabled: boolean;
  hideName: boolean;
  mdnsProxyConfiguration?: MDnsFilteringConfiguration;
  multicastFilteringPolicy?: MulticastFilteringPolicy;
  multicastToUnicastConversionEnabled: boolean;
  name: string;
  network?: WifiNetworkReference;
  securityConfiguration: WifiSecurityConfigurationDetailObject;
  type: "IOT_OPTIMIZED";
  uapsdEnabled: boolean;
}

export interface IotOptimizedWifiBroadcastDetail {
  basicDataRateKbpsByFrequencyGHz?: WifiBasicDataRateConfiguration;
  blackoutScheduleConfiguration?: IntegrationBlackoutScheduleConfiguration;
  broadcastingDeviceFilter?: BroadcastingDeviceFilter;
  channel2gLockedTo6: boolean;
  clientFilteringPolicy?: WifiClientFilteringPolicy;
  clientIsolationEnabled: boolean;
  dtimPeriod2gLockedTo3: boolean;
  enabled: boolean;
  hideName: boolean;
  id: string;
  mdnsProxyConfiguration?: MDnsFilteringConfiguration;
  metadata: UserOrDerivedOrOrchestratedEntityMetadata;
  multicastFilteringPolicy?: MulticastFilteringPolicy;
  multicastToUnicastConversionEnabled: boolean;
  name: string;
  network?: WifiNetworkReference;
  securityConfiguration: WifiSecurityConfigurationDetailObject;
  type: "IOT_OPTIMIZED";
  uapsdEnabled: boolean;
}

export interface IotOptimizedWifiBroadcastOverview {
  broadcastingDeviceFilter?: BroadcastingDeviceFilter;
  enabled: boolean;
  id: string;
  metadata: UserOrDerivedOrOrchestratedEntityMetadata;
  name: string;
  network?: WifiNetworkReference;
  securityConfiguration: WifiSecurityConfigurationOverview;
  type: "IOT_OPTIMIZED";
}

export interface IpAclRule {
  action: AclRuleObjectAction;
  description?: string;
  destinationFilter?: unknown;
  enabled: boolean;
  enforcingDeviceFilter?: AclRuleDeviceFilter;
  id: string;
  index: number;
  metadata: UserDefinedOrDerivedEntityMetadata;
  name: string;
  protocolFilter?: Array<IpAclRuleProtocolFilter>;
  sourceFilter?: unknown;
  type: "IPV4";
}

export interface IpAclRuleCreateUpdate {
  action: AclRuleUpdateAction;
  description?: string;
  destinationFilter?: IpAclRuleEndpoint;
  enabled: boolean;
  enforcingDeviceFilter?: AclRuleDeviceFilter;
  index?: number;
  name: string;
  protocolFilter?: Array<IpAclRuleCreateUpdateProtocolFilter>;
  sourceFilter?: IpAclRuleEndpoint;
  type: "IPV4";
}

export type IpAclRuleCreateUpdateProtocolFilter = "TCP" | "UDP" | OpenString;

export type IpAclRuleEndpoint = IpAclRuleNetworkEndpointFilter | IpAclRulePortEndpointFilter | IpAclRuleSubnetEndpointFilter | UnknownVariant;
export function isIpAclRuleEndpointIpAclRuleNetworkEndpointFilter(value: IpAclRuleEndpoint): value is IpAclRuleNetworkEndpointFilter {
  return (value as { [key: string]: unknown })["type"] === "NETWORKS";
}
export function isIpAclRuleEndpointIpAclRulePortEndpointFilter(value: IpAclRuleEndpoint): value is IpAclRulePortEndpointFilter {
  return (value as { [key: string]: unknown })["type"] === "PORTS";
}
export function isIpAclRuleEndpointIpAclRuleSubnetEndpointFilter(value: IpAclRuleEndpoint): value is IpAclRuleSubnetEndpointFilter {
  return (value as { [key: string]: unknown })["type"] === "IP_ADDRESSES_OR_SUBNETS";
}

export interface IpAclRuleNetworkEndpointFilter {
  networkIds: Array<string>;
  portFilter?: Array<number>;
  type: "NETWORKS";
}

export interface IpAclRulePortEndpointFilter {
  portFilter: Array<number>;
  type: "PORTS";
}

export type IpAclRuleProtocolFilter = "TCP" | "UDP" | OpenString;

export interface IpAclRuleSubnetEndpointFilter {
  ipAddressesOrSubnets: Array<string>;
  portFilter?: Array<number>;
  type: "IP_ADDRESSES_OR_SUBNETS";
}

export interface IpAddressRange {
  start: string;
  stop: string;
}

export interface IpAddressRangeSelector {
  start: string;
  stop: string;
  type: "IP_ADDRESS_RANGE";
}

export type IpAddressSelector = IpAddressRangeSelector | SingleIpAddressSelector | UnknownVariant;
export function isIpAddressSelectorIpAddressRangeSelector(value: IpAddressSelector): value is IpAddressRangeSelector {
  return (value as { [key: string]: unknown })["type"] === "IP_ADDRESS_RANGE";
}
export function isIpAddressSelectorSingleIpAddressSelector(value: IpAddressSelector): value is SingleIpAddressSelector {
  return (value as { [key: string]: unknown })["type"] === "IP_ADDRESS";
}

export type IpMatching = FirewallPolicyIpMatchingIpAddress | FirewallPolicyIpMatchingRange | FirewallPolicyIpMatchingSubnet | UnknownVariant;
export function isIpMatchingFirewallPolicyIpMatchingIpAddress(value: IpMatching): value is FirewallPolicyIpMatchingIpAddress {
  return (value as { [key: string]: unknown })["type"] === "IP_ADDRESS";
}
export function isIpMatchingFirewallPolicyIpMatchingRange(value: IpMatching): value is FirewallPolicyIpMatchingRange {
  return (value as { [key: string]: unknown })["type"] === "IP_ADDRESS_RANGE";
}
export function isIpMatchingFirewallPolicyIpMatchingSubnet(value: IpMatching): value is FirewallPolicyIpMatchingSubnet {
  return (value as { [key: string]: unknown })["type"] === "SUBNET";
}

export interface IpV4TrafficMatchingList {
  id: string;
  items: Array<Ipv4Matching>;
  name: string;
  type: "IPV4_ADDRESSES";
}

export interface IpV4TrafficMatchingListCreateUpdate {
  items: Array<Ipv4Matching>;
  name: string;
  type: "IPV4_ADDRESSES";
}

export interface IpV6TrafficMatchingList {
  id: string;
  items: Array<Ipv6Matching>;
  name: string;
  type: "IPV6_ADDRESSES";
}

export interface IpV6TrafficMatchingListCreateUpdate {
  items: Array<Ipv6Matching>;
  name: string;
  type: "IPV6_ADDRESSES";
}

export interface Ipv4DhcpRelayConfiguration {
  dhcpServerIpAddresses: Array<string>;
  mode: "RELAY";
}

export interface Ipv4DhcpServerConfiguration {
  dnsServerIpAddressesOverride?: Array<string>;
  domainName?: string;
  gatewayIpAddressOverride?: string;
  ipAddressRange: IpAddressRange;
  leaseTimeSeconds: number;
  mode: "SERVER";
}

export type Ipv4Matching = AddressIpv4Matching | AddressRangeIpv4Matching | SubnetIpv4Matching | UnknownVariant;
export function isIpv4MatchingAddressIpv4Matching(value: Ipv4Matching): value is AddressIpv4Matching {
  return (value as { [key: string]: unknown })["type"] === "IP_ADDRESS";
}
export function isIpv4MatchingAddressRangeIpv4Matching(value: Ipv4Matching): value is AddressRangeIpv4Matching {
  return (value as { [key: string]: unknown })["type"] === "IP_ADDRESS_RANGE";
}
export function isIpv4MatchingSubnetIpv4Matching(value: Ipv4Matching): value is SubnetIpv4Matching {
  return (value as { [key: string]: unknown })["type"] === "SUBNET";
}

export interface Ipv6AddressSuffixRangeSelector {
  start: string;
  stop: string;
}

export interface Ipv6ClientAddressAssignment {
  dhcpConfiguration?: DhcpConfigurationForIpv6Network;
  slaacEnabled: boolean;
}

export type Ipv6Matching = AddressIpv6Matching | SubnetIpv6Matching | UnknownVariant;
export function isIpv6MatchingAddressIpv6Matching(value: Ipv6Matching): value is AddressIpv6Matching {
  return (value as { [key: string]: unknown })["type"] === "IP_ADDRESS";
}
export function isIpv6MatchingSubnetIpv6Matching(value: Ipv6Matching): value is SubnetIpv6Matching {
  return (value as { [key: string]: unknown })["type"] === "SUBNET";
}

export interface Ipv6StaticConfiguration {
  additionalHostIpSubnets?: Array<string>;
  clientAddressAssignment: Ipv6ClientAddressAssignment;
  dnsServerIpAddressesOverride?: Array<string>;
  hostIpAddress: string;
  interfaceType: "STATIC";
  prefixLength: number;
  routerAdvertisement?: RouterAdvertisementConfiguration;
}

export interface L2TpServerOverview {
  enabled: boolean;
  id: string;
  metadata: UserDefinedOrDerivedEntityMetadata;
  name: string;
  type: "L2TP";
}

export type LagDetails = LocalLagGlobal | McLagGlobal | SwitchStackLagGlobal | UnknownVariant;
export function isLagDetailsLocalLagGlobal(value: LagDetails): value is LocalLagGlobal {
  return (value as { [key: string]: unknown })["type"] === "LOCAL";
}
export function isLagDetailsMcLagGlobal(value: LagDetails): value is McLagGlobal {
  return (value as { [key: string]: unknown })["type"] === "MULTI_CHASSIS";
}
export function isLagDetailsSwitchStackLagGlobal(value: LagDetails): value is SwitchStackLagGlobal {
  return (value as { [key: string]: unknown })["type"] === "SWITCH_STACK";
}

export interface LagMember {
  deviceId: string;
  portIdxs: Array<number>;
}

export interface LagPage {
  count: number;
  data: Array<LagDetails>;
  limit: number;
  offset: number;
  totalCount: number;
}

export interface LatestStatisticsForADevice {
  cpuUtilizationPct?: number;
  interfaces: LatestStatisticsForDeviceInterfaces;
  lastHeartbeatAt?: string;
  loadAverage15Min?: number;
  loadAverage1Min?: number;
  loadAverage5Min?: number;
  memoryUtilizationPct?: number;
  nextHeartbeatAt?: string;
  uplink?: LatestStatisticsForADeviceUplinkInterface;
  uptimeSec?: number;
}

export interface LatestStatisticsForADeviceUplinkInterface {
  rxRateBps?: number;
  txRateBps?: number;
}

export interface LatestStatisticsForDeviceInterfaces {
  radios?: Array<LatestStatisticsForWirelessRadio>;
}

export interface LatestStatisticsForWirelessRadio {
  frequencyGHz: number;
  txRetriesPct?: number;
}

export type LocalClientAccessDetails = DefaultClientAccessDetails | GuestAccessDetails | UnknownVariant;
export function isLocalClientAccessDetailsDefaultClientAccessDetails(value: LocalClientAccessDetails): value is DefaultClientAccessDetails {
  return (value as { [key: string]: unknown })["type"] === "DEFAULT";
}
export function isLocalClientAccessDetailsGuestAccessDetails(value: LocalClientAccessDetails): value is GuestAccessDetails {
  return (value as { [key: string]: unknown })["type"] === "GUEST";
}

export type LocalClientAccessOverview = DefaultClientAccessOverview | GuestAccessOverview | UnknownVariant;
export function isLocalClientAccessOverviewDefaultClientAccessOverview(value: LocalClientAccessOverview): value is DefaultClientAccessOverview {
  return (value as { [key: string]: unknown })["type"] === "DEFAULT";
}
export function isLocalClientAccessOverviewGuestAccessOverview(value: LocalClientAccessOverview): value is GuestAccessOverview {
  return (value as { [key: string]: unknown })["type"] === "GUEST";
}

export interface LocalLagGlobal {
  id: string;
  members: Array<LagMember>;
  metadata: UserDefinedEntityMetadata;
  type: "LOCAL";
}

export interface LocalLagLocal {
  id: string;
  metadata: UserDefinedEntityMetadata;
  portIdxs: Array<number>;
}

export type MDnsFilteringConfiguration = WifiMdnsProxyAutoConfiguration | WifiMdnsProxyCustomConfiguration | UnknownVariant;
export function isMDnsFilteringConfigurationWifiMdnsProxyAutoConfiguration(value: MDnsFilteringConfiguration): value is WifiMdnsProxyAutoConfiguration {
  return (value as { [key: string]: unknown })["mode"] === "AUTO";
}
export function isMDnsFilteringConfigurationWifiMdnsProxyCustomConfiguration(value: MDnsFilteringConfiguration): value is WifiMdnsProxyCustomConfiguration {
  return (value as { [key: string]: unknown })["mode"] === "CUSTOM";
}

export type MDnsProxyPolicy = WifiMdnsProxyAllowPolicy | WifiMdnsProxyBlockPolicy | UnknownVariant;
export function isMDnsProxyPolicyWifiMdnsProxyAllowPolicy(value: MDnsProxyPolicy): value is WifiMdnsProxyAllowPolicy {
  return (value as { [key: string]: unknown })["action"] === "ALLOW";
}
export function isMDnsProxyPolicyWifiMdnsProxyBlockPolicy(value: MDnsProxyPolicy): value is WifiMdnsProxyBlockPolicy {
  return (value as { [key: string]: unknown })["action"] === "BLOCK";
}

export type MDnsService = WifiMdnsProxyCustomService | WifiMdnsProxyPredefinedService | UnknownVariant;
export function isMDnsServiceWifiMdnsProxyCustomService(value: MDnsService): value is WifiMdnsProxyCustomService {
  return (value as { [key: string]: unknown })["type"] === "CUSTOM";
}
export function isMDnsServiceWifiMdnsProxyPredefinedService(value: MDnsService): value is WifiMdnsProxyPredefinedService {
  return (value as { [key: string]: unknown })["type"] === "PREDEFINED";
}

export interface MacAclRule {
  action: AclRuleObjectAction;
  description?: string;
  destinationFilter?: unknown;
  enabled: boolean;
  enforcingDeviceFilter?: AclRuleDeviceFilter;
  id: string;
  index: number;
  metadata: UserDefinedOrDerivedEntityMetadata;
  name: string;
  networkIdFilter: string;
  sourceFilter?: unknown;
  type: "MAC";
}

export interface MacAclRuleCreateUpdate {
  action: AclRuleUpdateAction;
  description?: string;
  destinationFilter?: MacAclRuleEndpoint;
  enabled: boolean;
  enforcingDeviceFilter?: AclRuleDeviceFilter;
  index?: number;
  name: string;
  networkIdFilter: string;
  sourceFilter?: MacAclRuleEndpoint;
  type: "MAC";
}

export type MacAclRuleEndpoint = MacAclRuleMacAddressEndpointFilter | UnknownVariant;
export function isMacAclRuleEndpointMacAclRuleMacAddressEndpointFilter(value: MacAclRuleEndpoint): value is MacAclRuleMacAddressEndpointFilter {
  return (value as { [key: string]: unknown })["type"] === "MAC_ADDRESSES";
}

export interface MacAclRuleMacAddressEndpointFilter {
  macAddresses: Array<string>;
  prefixLength?: number;
  type: "MAC_ADDRESSES";
}

export interface McLagDomain {
  id: string;
  lags: Array<McLagLocal>;
  metadata: UserDefinedEntityMetadata;
  name: string;
  peers: Array<McLagPeer>;
}

export interface McLagDomainDtoPage {
  count: number;
  data: Array<McLagDomain>;
  limit: number;
  offset: number;
  totalCount: number;
}

export interface McLagGlobal {
  id: string;
  mcLagDomainId: string;
  members: Array<LagMember>;
  metadata: UserDefinedEntityMetadata;
  type: "MULTI_CHASSIS";
}

export interface McLagLocal {
  id: string;
  members: Array<LagMember>;
  metadata: UserDefinedEntityMetadata;
}

export interface McLagPeer {
  deviceId: string;
  linkPortIdxs: Array<number>;
  role: McLagPeerRole;
}

export type McLagPeerRole = "TOP" | "BOTTOM" | OpenString;

export type MulticastFilteringPolicy = WifiMulticastFilteringAllowPolicy | WifiMulticastFilteringBlockPolicy | UnknownVariant;
export function isMulticastFilteringPolicyWifiMulticastFilteringAllowPolicy(value: MulticastFilteringPolicy): value is WifiMulticastFilteringAllowPolicy {
  return (value as { [key: string]: unknown })["action"] === "ALLOW";
}
export function isMulticastFilteringPolicyWifiMulticastFilteringBlockPolicy(value: MulticastFilteringPolicy): value is WifiMulticastFilteringBlockPolicy {
  return (value as { [key: string]: unknown })["action"] === "BLOCK";
}

export interface NatOutboundAutoConfiguration {
  ipAddressSelectionMode: NatOutboundAutoConfigurationIpAddressSelectionMode;
  type: "AUTO";
  wanInterfaceId: string;
}

export type NatOutboundAutoConfigurationIpAddressSelectionMode = "MAIN" | "ALL" | OpenString;

export interface NatOutboundStaticConfiguration {
  ipAddressSelectors: Array<IpAddressSelector>;
  type: "STATIC";
  wanInterfaceId: string;
}

export type NetworkDetails = GatewayManagedNetworkDetails | SwitchManagedNetworkDetails | UnmanagedNetworkDetails | UnknownVariant;
export function isNetworkDetailsGatewayManagedNetworkDetails(value: NetworkDetails): value is GatewayManagedNetworkDetails {
  return (value as { [key: string]: unknown })["management"] === "GATEWAY";
}
export function isNetworkDetailsSwitchManagedNetworkDetails(value: NetworkDetails): value is SwitchManagedNetworkDetails {
  return (value as { [key: string]: unknown })["management"] === "SWITCH";
}
export function isNetworkDetailsUnmanagedNetworkDetails(value: NetworkDetails): value is UnmanagedNetworkDetails {
  return (value as { [key: string]: unknown })["management"] === "UNMANAGED";
}

export interface NetworkDhcpGuarding {
  trustedDhcpServerIpAddresses: Array<string>;
}

export type NetworkIpv6Configuration = Ipv6StaticConfiguration | PrefixDelegationIpv6Configuration | UnknownVariant;
export function isNetworkIpv6ConfigurationIpv6StaticConfiguration(value: NetworkIpv6Configuration): value is Ipv6StaticConfiguration {
  return (value as { [key: string]: unknown })["interfaceType"] === "STATIC";
}
export function isNetworkIpv6ConfigurationPrefixDelegationIpv6Configuration(value: NetworkIpv6Configuration): value is PrefixDelegationIpv6Configuration {
  return (value as { [key: string]: unknown })["interfaceType"] === "PREFIX_DELEGATION";
}

export type NetworkOverview = GatewayManagedNetworkOverview | SwitchManagedNetworkOverview | UnmanagedNetworkOverview | UnknownVariant;
export function isNetworkOverviewGatewayManagedNetworkOverview(value: NetworkOverview): value is GatewayManagedNetworkOverview {
  return (value as { [key: string]: unknown })["management"] === "GATEWAY";
}
export function isNetworkOverviewSwitchManagedNetworkOverview(value: NetworkOverview): value is SwitchManagedNetworkOverview {
  return (value as { [key: string]: unknown })["management"] === "SWITCH";
}
export function isNetworkOverviewUnmanagedNetworkOverview(value: NetworkOverview): value is UnmanagedNetworkOverview {
  return (value as { [key: string]: unknown })["management"] === "UNMANAGED";
}

export interface NetworkOverviewPage {
  count: number;
  data: Array<NetworkOverview>;
  limit: number;
  offset: number;
  totalCount: number;
}

export interface NetworkReferenceDetail {
  referenceId: string;
}

export interface NetworkReferenceResource {
  referenceCount: number;
  references?: Array<NetworkReferenceDetail>;
  resourceType: NetworkReferenceResourceResourceType;
}

export type NetworkReferenceResourceResourceType = "CLIENT" | "DEVICE" | "STATIC_ROUTE" | "OSPF_ROUTE" | "NEXT_AI" | "WIFI" | "NAT_RULE" | "SD_WAN" | "WAN" | OpenString;

export interface NetworkReferences {
  referenceResources: Array<NetworkReferenceResource>;
}

export interface NumberPortMatching {
  type: "PORT_NUMBER";
  value: number;
}

export interface NumberRangePortMatching {
  start: number;
  stop: number;
  type: "PORT_NUMBER_RANGE";
}

export interface OpenVpnServerOverview {
  enabled: boolean;
  id: string;
  metadata: UserDefinedOrDerivedEntityMetadata;
  name: string;
  type: "OPENVPN";
}

export interface OrchestratedEntityMetadata {
  origin: "ORCHESTRATED";
}

export interface OrderedFirewallPolicyIds {
  afterSystemDefined: Array<string>;
  beforeSystemDefined: Array<string>;
}

export interface PatchFirewallPolicy {
  loggingEnabled?: boolean;
  reportFlowEnabled?: boolean;
}

export type PortActionRequest = PortPoEPowerCycleRequest | UnknownVariant;
export function isPortActionRequestPortPoEPowerCycleRequest(value: PortActionRequest): value is PortPoEPowerCycleRequest {
  return (value as { [key: string]: unknown })["action"] === "POWER_CYCLE";
}

export type PortMatching = NumberPortMatching | NumberRangePortMatching | UnknownVariant;
export function isPortMatchingNumberPortMatching(value: PortMatching): value is NumberPortMatching {
  return (value as { [key: string]: unknown })["type"] === "PORT_NUMBER";
}
export function isPortMatchingNumberRangePortMatching(value: PortMatching): value is NumberRangePortMatching {
  return (value as { [key: string]: unknown })["type"] === "PORT_NUMBER_RANGE";
}

export interface PortOverview {
  connector: PortOverviewConnector;
  idx: number;
  maxSpeedMbps: number;
  poe?: PortPoEOverview;
  speedMbps?: number;
  state: PortOverviewState;
}

export type PortOverviewConnector = "RJ45" | "SFP" | "SFPPLUS" | "SFP28" | "QSFP28" | OpenString;

export type PortOverviewState = "UP" | "DOWN" | "UNKNOWN" | OpenString;

export interface PortPoEOverview {
  enabled: boolean;
  standard: PortPoEOverviewStandard;
  state: PortPoEOverviewState;
  type: PortPoEOverviewType;
}

export type PortPoEOverviewStandard = "802.3af" | "802.3at" | "802.3bt" | OpenString;

export type PortPoEOverviewState = "UP" | "DOWN" | "LIMITED" | "UNKNOWN" | OpenString;

export type PortPoEOverviewType = "1" | "2" | "3" | "4" | OpenString;

export interface PortPoEPowerCycleRequest {
  action: "POWER_CYCLE";
}

export interface PortTrafficMatchingList {
  id: string;
  items: Array<PortMatching>;
  name: string;
  type: "PORTS";
}

export interface PortTrafficMatchingListCreateUpdate {
  items: Array<PortMatching>;
  name: string;
  type: "PORTS";
}

export interface PptpServerOverview {
  enabled: boolean;
  id: string;
  metadata: UserDefinedOrDerivedEntityMetadata;
  name: string;
  type: "PPTP";
}

export interface PrefixDelegationIpv6Configuration {
  additionalHostIpSubnets?: Array<string>;
  clientAddressAssignment: Ipv6ClientAddressAssignment;
  dnsServerIpAddressesOverride?: Array<string>;
  interfaceType: "PREFIX_DELEGATION";
  prefixDelegationWanInterfaceId: string;
  routerAdvertisement?: RouterAdvertisementConfiguration;
}

export interface PxeConfiguration {
  filename: string;
  serverIpAddress: string;
}

export interface RadiusProfileOverview {
  id: string;
  metadata: UserOrSystemDefinedOrDerivedEntityMetadata;
  name: string;
}

export interface RadiusProfileOverviewPage {
  count: number;
  data: Array<RadiusProfileOverview>;
  limit: number;
  offset: number;
  totalCount: number;
}

export interface RouterAdvertisementConfiguration {
  priority: RouterAdvertisementConfigurationPriority;
}

export type RouterAdvertisementConfigurationPriority = "LOW" | "MEDIUM" | "HIGH" | OpenString;

export interface SingleIpAddressSelector {
  type: "IP_ADDRESS";
  value: string;
}

export interface SiteOverview {
  id: string;
  internalReference: string;
  name: string;
}

export interface SiteOverviewPage {
  count: number;
  data: Array<SiteOverview>;
  limit: number;
  offset: number;
  totalCount: number;
}

export interface SiteToSiteIpsecTunnelOverview {
  id: string;
  metadata: SiteToSiteVpnTunnelMetadata;
  name: string;
  type: "IPSEC";
}

export interface SiteToSiteOpenVpnTunnelOverview {
  id: string;
  metadata: SiteToSiteVpnTunnelMetadata;
  name: string;
  type: "OPENVPN";
}

export type SiteToSiteVpnTunnelMetadata = IntegrationDerivedSiteToSiteTunnelMetadata | UserDefinedEntityMetadata | UnknownVariant;
export function isSiteToSiteVpnTunnelMetadataIntegrationDerivedSiteToSiteTunnelMetadata(value: SiteToSiteVpnTunnelMetadata): value is IntegrationDerivedSiteToSiteTunnelMetadata {
  return (value as { [key: string]: unknown })["origin"] === "DERIVED";
}
export function isSiteToSiteVpnTunnelMetadataUserDefinedEntityMetadata(value: SiteToSiteVpnTunnelMetadata): value is UserDefinedEntityMetadata {
  return (value as { [key: string]: unknown })["origin"] === "USER_DEFINED";
}

export type SiteToSiteVpnTunnelOverview = SiteToSiteIpsecTunnelOverview | SiteToSiteOpenVpnTunnelOverview | SiteToSiteWireguardTunnelOverview | UnknownVariant;
export function isSiteToSiteVpnTunnelOverviewSiteToSiteIpsecTunnelOverview(value: SiteToSiteVpnTunnelOverview): value is SiteToSiteIpsecTunnelOverview {
  return (value as { [key: string]: unknown })["type"] === "IPSEC";
}
export function isSiteToSiteVpnTunnelOverviewSiteToSiteOpenVpnTunnelOverview(value: SiteToSiteVpnTunnelOverview): value is SiteToSiteOpenVpnTunnelOverview {
  return (value as { [key: string]: unknown })["type"] === "OPENVPN";
}
export function isSiteToSiteVpnTunnelOverviewSiteToSiteWireguardTunnelOverview(value: SiteToSiteVpnTunnelOverview): value is SiteToSiteWireguardTunnelOverview {
  return (value as { [key: string]: unknown })["type"] === "WIREGUARD";
}

export interface SiteToSiteVpnTunnelOverviewPage {
  count: number;
  data: Array<SiteToSiteVpnTunnelOverview>;
  limit: number;
  offset: number;
  totalCount: number;
}

export interface SiteToSiteWireguardTunnelOverview {
  id: string;
  metadata: SiteToSiteVpnTunnelMetadata;
  name: string;
  type: "WIREGUARD";
}

export interface StandardWifiBroadcastCreateUpdate {
  advertiseDeviceName: boolean;
  arpProxyEnabled: boolean;
  bandSteeringEnabled?: boolean;
  basicDataRateKbpsByFrequencyGHz?: WifiBasicDataRateConfiguration;
  blackoutScheduleConfiguration?: IntegrationBlackoutScheduleConfiguration;
  broadcastingDeviceFilter?: BroadcastingDeviceFilter;
  broadcastingFrequenciesGHz: Array<number>;
  bssTransitionEnabled: boolean;
  channel2gLockedTo6: boolean;
  clientFilteringPolicy?: WifiClientFilteringPolicy;
  clientIsolationEnabled: boolean;
  dnsAssistanceConfiguration?: DnsAssistanceConfiguration;
  dtimPeriod2gLockedTo3: boolean;
  dtimPeriodByFrequencyGHzOverride?: WifiDtimPeriodConfiguration;
  enabled: boolean;
  handoffSuggestionsConfiguration?: WifiHandoffSuggestionsConfiguration;
  hideName: boolean;
  hotspotConfiguration?: WifiHotspotConfiguration;
  mdnsProxyConfiguration?: MDnsFilteringConfiguration;
  mloEnabled?: boolean;
  multicastFilteringPolicy?: MulticastFilteringPolicy;
  multicastToUnicastConversionEnabled: boolean;
  name: string;
  network?: WifiNetworkReference;
  securityConfiguration: WifiSecurityConfigurationDetailObject;
  type: "STANDARD";
  uapsdEnabled: boolean;
}

export interface StandardWifiBroadcastDetail {
  advertiseDeviceName: boolean;
  arpProxyEnabled: boolean;
  bandSteeringEnabled?: boolean;
  basicDataRateKbpsByFrequencyGHz?: WifiBasicDataRateConfiguration;
  blackoutScheduleConfiguration?: IntegrationBlackoutScheduleConfiguration;
  broadcastingDeviceFilter?: BroadcastingDeviceFilter;
  broadcastingFrequenciesGHz: Array<number>;
  bssTransitionEnabled: boolean;
  channel2gLockedTo6: boolean;
  clientFilteringPolicy?: WifiClientFilteringPolicy;
  clientIsolationEnabled: boolean;
  dnsAssistanceConfiguration?: DnsAssistanceConfiguration;
  dtimPeriod2gLockedTo3: boolean;
  dtimPeriodByFrequencyGHzOverride?: WifiDtimPeriodConfiguration;
  enabled: boolean;
  handoffSuggestionsConfiguration?: WifiHandoffSuggestionsConfiguration;
  hideName: boolean;
  hotspotConfiguration?: WifiHotspotConfiguration;
  id: string;
  mdnsProxyConfiguration?: MDnsFilteringConfiguration;
  metadata: UserOrDerivedOrOrchestratedEntityMetadata;
  mloEnabled?: boolean;
  multicastFilteringPolicy?: MulticastFilteringPolicy;
  multicastToUnicastConversionEnabled: boolean;
  name: string;
  network?: WifiNetworkReference;
  securityConfiguration: WifiSecurityConfigurationDetailObject;
  type: "STANDARD";
  uapsdEnabled: boolean;
}

export interface StandardWifiBroadcastOverview {
  broadcastingDeviceFilter?: BroadcastingDeviceFilter;
  broadcastingFrequenciesGHz: Array<number>;
  enabled: boolean;
  hotspotConfiguration?: WifiHotspotConfigurationOverview;
  id: string;
  metadata: UserOrDerivedOrOrchestratedEntityMetadata;
  name: string;
  network?: WifiNetworkReference;
  securityConfiguration: WifiSecurityConfigurationOverview;
  type: "STANDARD";
}

export interface SubnetIpv4Matching {
  type: "SUBNET";
  value: string;
}

export interface SubnetIpv6Matching {
  type: "SUBNET";
  value: string;
}

export interface SwitchManagedIpv4Configuration {
  additionalHostIpSubnets?: Array<string>;
  autoScaleEnabled: boolean;
  dhcpConfiguration?: SwitchManagedIpv4DhcpConfiguration;
  hostIpAddress: string;
  prefixLength: number;
}

export type SwitchManagedIpv4DhcpConfiguration = Ipv4DhcpRelayConfiguration | Ipv4DhcpServerConfiguration | UnknownVariant;
export function isSwitchManagedIpv4DhcpConfigurationIpv4DhcpRelayConfiguration(value: SwitchManagedIpv4DhcpConfiguration): value is Ipv4DhcpRelayConfiguration {
  return (value as { [key: string]: unknown })["mode"] === "RELAY";
}
export function isSwitchManagedIpv4DhcpConfigurationIpv4DhcpServerConfiguration(value: SwitchManagedIpv4DhcpConfiguration): value is Ipv4DhcpServerConfiguration {
  return (value as { [key: string]: unknown })["mode"] === "SERVER";
}

export interface SwitchManagedNetworkCreateUpdate {
  cellularBackupEnabled: boolean;
  deviceId: string;
  dhcpGuarding?: NetworkDhcpGuarding;
  enabled: boolean;
  ipv4Configuration: SwitchManagedIpv4Configuration;
  isolationEnabled: boolean;
  management: "SWITCH";
  name: string;
  vlanId: number;
}

export interface SwitchManagedNetworkDetails {
  cellularBackupEnabled: boolean;
  default: boolean;
  deviceId: string;
  dhcpGuarding?: NetworkDhcpGuarding;
  enabled: boolean;
  id: string;
  ipv4Configuration: SwitchManagedIpv4Configuration;
  isolationEnabled: boolean;
  management: "SWITCH";
  metadata: UserOrSystemDefinedOrOrchestratedEntityMetadata;
  name: string;
  vlanId: number;
}

export interface SwitchManagedNetworkOverview {
  default: boolean;
  deviceId: string;
  enabled: boolean;
  id: string;
  management: "SWITCH";
  metadata: UserOrSystemDefinedOrOrchestratedEntityMetadata;
  name: string;
  vlanId: number;
}

export interface SwitchStack {
  deviceId?: string;
  id: string;
  lags: Array<SwitchStackLagLocal>;
  metadata: UserDefinedEntityMetadata;
  name: string;
  units: Array<SwitchStackUnit>;
}

export interface SwitchStackDtoPage {
  count: number;
  data: Array<SwitchStack>;
  limit: number;
  offset: number;
  totalCount: number;
}

export interface SwitchStackLagGlobal {
  id: string;
  members: Array<SwitchStackLagMember>;
  metadata: UserDefinedEntityMetadata;
  switchStackId: string;
  type: "SWITCH_STACK";
}

export interface SwitchStackLagLocal {
  id: string;
  members: Array<SwitchStackLagMember>;
  metadata: UserDefinedEntityMetadata;
}

export interface SwitchStackLagMember {
  portIdxs: Array<number>;
  unitId: number;
  unitMacAddress: string;
}

export interface SwitchStackUnit {
  id: number;
  macAddress: string;
  order?: number;
  role?: SwitchStackUnitRole;
}

export type SwitchStackUnitRole = "ACTIVE_CONTROLLER" | "BACKUP_CONTROLLER" | "MEMBER" | OpenString;

export interface SwitchingFeatureOverview {
  lags: Array<LocalLagLocal>;
}

export interface SystemDefinedEntityMetadata {
  origin: "SYSTEM_DEFINED";
}

export type TeleportClientAccessDetails = DefaultClientAccessDetails | UnknownVariant;
export function isTeleportClientAccessDetailsDefaultClientAccessDetails(value: TeleportClientAccessDetails): value is DefaultClientAccessDetails {
  return (value as { [key: string]: unknown })["type"] === "DEFAULT";
}

export type TeleportClientAccessOverview = DefaultClientAccessOverview | UnknownVariant;
export function isTeleportClientAccessOverviewDefaultClientAccessOverview(value: TeleportClientAccessOverview): value is DefaultClientAccessOverview {
  return (value as { [key: string]: unknown })["type"] === "DEFAULT";
}

export interface TeleportClientConnectionDetails {
  access: TeleportClientAccessDetails;
  connectedAt?: string;
  id: string;
  ipAddress?: string;
  name: string;
}

export interface TeleportClientConnectionOverview {
  access: TeleportClientAccessOverview;
  connectedAt?: string;
  id: string;
  ipAddress?: string;
  name: string;
  type: "TELEPORT";
}

export type TrafficMatchingList = IpV4TrafficMatchingList | IpV6TrafficMatchingList | PortTrafficMatchingList | UnknownVariant;
export function isTrafficMatchingListIpV4TrafficMatchingList(value: TrafficMatchingList): value is IpV4TrafficMatchingList {
  return (value as { [key: string]: unknown })["type"] === "IPV4_ADDRESSES";
}
export function isTrafficMatchingListIpV6TrafficMatchingList(value: TrafficMatchingList): value is IpV6TrafficMatchingList {
  return (value as { [key: string]: unknown })["type"] === "IPV6_ADDRESSES";
}
export function isTrafficMatchingListPortTrafficMatchingList(value: TrafficMatchingList): value is PortTrafficMatchingList {
  return (value as { [key: string]: unknown })["type"] === "PORTS";
}

export interface TrafficMatchingListsPage {
  count: number;
  data: Array<TrafficMatchingList>;
  limit: number;
  offset: number;
  totalCount: number;
}

export interface UidVpnServerOverview {
  enabled: boolean;
  id: string;
  metadata: UserDefinedOrDerivedEntityMetadata;
  name: string;
  type: "UID";
}

export interface UnmanagedNetworkCreateUpdate {
  dhcpGuarding?: NetworkDhcpGuarding;
  enabled: boolean;
  management: "UNMANAGED";
  name: string;
  vlanId: number;
}

export interface UnmanagedNetworkDetails {
  default: boolean;
  dhcpGuarding?: NetworkDhcpGuarding;
  enabled: boolean;
  id: string;
  management: "UNMANAGED";
  metadata: UserOrSystemDefinedOrOrchestratedEntityMetadata;
  name: string;
  vlanId: number;
}

export interface UnmanagedNetworkOverview {
  default: boolean;
  enabled: boolean;
  id: string;
  management: "UNMANAGED";
  metadata: UserOrSystemDefinedOrOrchestratedEntityMetadata;
  name: string;
  vlanId: number;
}

export interface UserDefinedEntityMetadata {
  origin: "USER_DEFINED";
}

export type UserDefinedOrDerivedEntityMetadata = DerivedEntityMetadata | UserDefinedEntityMetadata | UnknownVariant;
export function isUserDefinedOrDerivedEntityMetadataDerivedEntityMetadata(value: UserDefinedOrDerivedEntityMetadata): value is DerivedEntityMetadata {
  return (value as { [key: string]: unknown })["origin"] === "DERIVED";
}
export function isUserDefinedOrDerivedEntityMetadataUserDefinedEntityMetadata(value: UserDefinedOrDerivedEntityMetadata): value is UserDefinedEntityMetadata {
  return (value as { [key: string]: unknown })["origin"] === "USER_DEFINED";
}

export type UserOrDerivedOrOrchestratedEntityMetadata = DerivedEntityMetadata | OrchestratedEntityMetadata | UserDefinedEntityMetadata | UnknownVariant;
export function isUserOrDerivedOrOrchestratedEntityMetadataDerivedEntityMetadata(value: UserOrDerivedOrOrchestratedEntityMetadata): value is DerivedEntityMetadata {
  return (value as { [key: string]: unknown })["origin"] === "DERIVED";
}
export function isUserOrDerivedOrOrchestratedEntityMetadataOrchestratedEntityMetadata(value: UserOrDerivedOrOrchestratedEntityMetadata): value is OrchestratedEntityMetadata {
  return (value as { [key: string]: unknown })["origin"] === "ORCHESTRATED";
}
export function isUserOrDerivedOrOrchestratedEntityMetadataUserDefinedEntityMetadata(value: UserOrDerivedOrOrchestratedEntityMetadata): value is UserDefinedEntityMetadata {
  return (value as { [key: string]: unknown })["origin"] === "USER_DEFINED";
}

export type UserOrOrchestratedEntityMetadata = OrchestratedEntityMetadata | UserDefinedEntityMetadata | UnknownVariant;
export function isUserOrOrchestratedEntityMetadataOrchestratedEntityMetadata(value: UserOrOrchestratedEntityMetadata): value is OrchestratedEntityMetadata {
  return (value as { [key: string]: unknown })["origin"] === "ORCHESTRATED";
}
export function isUserOrOrchestratedEntityMetadataUserDefinedEntityMetadata(value: UserOrOrchestratedEntityMetadata): value is UserDefinedEntityMetadata {
  return (value as { [key: string]: unknown })["origin"] === "USER_DEFINED";
}

export type UserOrSystemDefinedEntityMetadata = SystemDefinedEntityMetadata | UserDefinedEntityMetadata | UnknownVariant;
export function isUserOrSystemDefinedEntityMetadataSystemDefinedEntityMetadata(value: UserOrSystemDefinedEntityMetadata): value is SystemDefinedEntityMetadata {
  return (value as { [key: string]: unknown })["origin"] === "SYSTEM_DEFINED";
}
export function isUserOrSystemDefinedEntityMetadataUserDefinedEntityMetadata(value: UserOrSystemDefinedEntityMetadata): value is UserDefinedEntityMetadata {
  return (value as { [key: string]: unknown })["origin"] === "USER_DEFINED";
}

export type UserOrSystemDefinedOrDerivedEntityMetadata = DerivedEntityMetadata | SystemDefinedEntityMetadata | UserDefinedEntityMetadata | UnknownVariant;
export function isUserOrSystemDefinedOrDerivedEntityMetadataDerivedEntityMetadata(value: UserOrSystemDefinedOrDerivedEntityMetadata): value is DerivedEntityMetadata {
  return (value as { [key: string]: unknown })["origin"] === "DERIVED";
}
export function isUserOrSystemDefinedOrDerivedEntityMetadataSystemDefinedEntityMetadata(value: UserOrSystemDefinedOrDerivedEntityMetadata): value is SystemDefinedEntityMetadata {
  return (value as { [key: string]: unknown })["origin"] === "SYSTEM_DEFINED";
}
export function isUserOrSystemDefinedOrDerivedEntityMetadataUserDefinedEntityMetadata(value: UserOrSystemDefinedOrDerivedEntityMetadata): value is UserDefinedEntityMetadata {
  return (value as { [key: string]: unknown })["origin"] === "USER_DEFINED";
}

export type UserOrSystemDefinedOrOrchestratedEntityMetadata = OrchestratedEntityMetadata | SystemDefinedEntityMetadata | UserDefinedEntityMetadata | UnknownVariant;
export function isUserOrSystemDefinedOrOrchestratedEntityMetadataOrchestratedEntityMetadata(value: UserOrSystemDefinedOrOrchestratedEntityMetadata): value is OrchestratedEntityMetadata {
  return (value as { [key: string]: unknown })["origin"] === "ORCHESTRATED";
}
export function isUserOrSystemDefinedOrOrchestratedEntityMetadataSystemDefinedEntityMetadata(value: UserOrSystemDefinedOrOrchestratedEntityMetadata): value is SystemDefinedEntityMetadata {
  return (value as { [key: string]: unknown })["origin"] === "SYSTEM_DEFINED";
}
export function isUserOrSystemDefinedOrOrchestratedEntityMetadataUserDefinedEntityMetadata(value: UserOrSystemDefinedOrOrchestratedEntityMetadata): value is UserDefinedEntityMetadata {
  return (value as { [key: string]: unknown })["origin"] === "USER_DEFINED";
}

export interface VoucherCreationResult {
  vouchers?: Array<HotspotVoucherDetails>;
}

export interface VoucherDeletionResults {
  vouchersDeleted?: number;
}

export type VpnClientAccessDetails = DefaultClientAccessDetails | UnknownVariant;
export function isVpnClientAccessDetailsDefaultClientAccessDetails(value: VpnClientAccessDetails): value is DefaultClientAccessDetails {
  return (value as { [key: string]: unknown })["type"] === "DEFAULT";
}

export type VpnClientAccessOverview = DefaultClientAccessOverview | UnknownVariant;
export function isVpnClientAccessOverviewDefaultClientAccessOverview(value: VpnClientAccessOverview): value is DefaultClientAccessOverview {
  return (value as { [key: string]: unknown })["type"] === "DEFAULT";
}

export interface VpnClientConnectionDetails {
  access: VpnClientAccessDetails;
  connectedAt?: string;
  id: string;
  ipAddress?: string;
  name: string;
  type: "VPN";
}

export interface VpnClientConnectionOverview {
  access: VpnClientAccessOverview;
  connectedAt?: string;
  id: string;
  ipAddress?: string;
  name: string;
  type: "VPN";
}

export type VpnServerOverview = L2TpServerOverview | OpenVpnServerOverview | PptpServerOverview | UidVpnServerOverview | WireguardServerOverview | UnknownVariant;
export function isVpnServerOverviewL2TpServerOverview(value: VpnServerOverview): value is L2TpServerOverview {
  return (value as { [key: string]: unknown })["type"] === "L2TP";
}
export function isVpnServerOverviewOpenVpnServerOverview(value: VpnServerOverview): value is OpenVpnServerOverview {
  return (value as { [key: string]: unknown })["type"] === "OPENVPN";
}
export function isVpnServerOverviewPptpServerOverview(value: VpnServerOverview): value is PptpServerOverview {
  return (value as { [key: string]: unknown })["type"] === "PPTP";
}
export function isVpnServerOverviewUidVpnServerOverview(value: VpnServerOverview): value is UidVpnServerOverview {
  return (value as { [key: string]: unknown })["type"] === "UID";
}
export function isVpnServerOverviewWireguardServerOverview(value: VpnServerOverview): value is WireguardServerOverview {
  return (value as { [key: string]: unknown })["type"] === "WIREGUARD";
}

export interface VpnServerOverviewPage {
  count: number;
  data: Array<VpnServerOverview>;
  limit: number;
  offset: number;
  totalCount: number;
}

export type WanNatOutboundConfiguration = NatOutboundAutoConfiguration | NatOutboundStaticConfiguration | UnknownVariant;
export function isWanNatOutboundConfigurationNatOutboundAutoConfiguration(value: WanNatOutboundConfiguration): value is NatOutboundAutoConfiguration {
  return (value as { [key: string]: unknown })["type"] === "AUTO";
}
export function isWanNatOutboundConfigurationNatOutboundStaticConfiguration(value: WanNatOutboundConfiguration): value is NatOutboundStaticConfiguration {
  return (value as { [key: string]: unknown })["type"] === "STATIC";
}

export interface WanOverview {
  id: string;
  name: string;
}

export interface WanOverviewPage {
  count: number;
  data: Array<WanOverview>;
  limit: number;
  offset: number;
  totalCount: number;
}

export interface WifiBasicDataRateConfiguration {
  "2.4": WifiBasicDataRateConfigurationN2N4;
  "5": WifiBasicDataRateConfigurationN5;
}

export type WifiBasicDataRateConfigurationN2N4 = "1000" | "2000" | "5500" | "6000" | "9000" | "11000" | "12000" | "24000" | OpenString;

export type WifiBasicDataRateConfigurationN5 = "6000" | "9000" | "12000" | "24000" | OpenString;

export interface WifiBlackoutScheduleConfigurationPerAllDay {
  day: BlackoutScheduleConfigurationPerDayDay;
  type: "ALL_DAY";
}

export interface WifiBlackoutScheduleConfigurationPerDayWithTimeRange {
  day: BlackoutScheduleConfigurationPerDayDay;
  timeRanges: Array<WifiBlackoutScheduleConfigurationTimeRange>;
  type: "TIME_RANGE";
}

export interface WifiBlackoutScheduleConfigurationTimeRange {
  endTime: string;
  startTime: string;
}

export type WifiBroadcastCreateOrUpdate = IotOptimizedWifiBroadcastCreateUpdate | StandardWifiBroadcastCreateUpdate | UnknownVariant;
export function isWifiBroadcastCreateOrUpdateIotOptimizedWifiBroadcastCreateUpdate(value: WifiBroadcastCreateOrUpdate): value is IotOptimizedWifiBroadcastCreateUpdate {
  return (value as { [key: string]: unknown })["type"] === "IOT_OPTIMIZED";
}
export function isWifiBroadcastCreateOrUpdateStandardWifiBroadcastCreateUpdate(value: WifiBroadcastCreateOrUpdate): value is StandardWifiBroadcastCreateUpdate {
  return (value as { [key: string]: unknown })["type"] === "STANDARD";
}

export type WifiBroadcastDetails = IotOptimizedWifiBroadcastDetail | StandardWifiBroadcastDetail | UnknownVariant;
export function isWifiBroadcastDetailsIotOptimizedWifiBroadcastDetail(value: WifiBroadcastDetails): value is IotOptimizedWifiBroadcastDetail {
  return (value as { [key: string]: unknown })["type"] === "IOT_OPTIMIZED";
}
export function isWifiBroadcastDetailsStandardWifiBroadcastDetail(value: WifiBroadcastDetails): value is StandardWifiBroadcastDetail {
  return (value as { [key: string]: unknown })["type"] === "STANDARD";
}

export type WifiBroadcastOverview = IotOptimizedWifiBroadcastOverview | StandardWifiBroadcastOverview | UnknownVariant;
export function isWifiBroadcastOverviewIotOptimizedWifiBroadcastOverview(value: WifiBroadcastOverview): value is IotOptimizedWifiBroadcastOverview {
  return (value as { [key: string]: unknown })["type"] === "IOT_OPTIMIZED";
}
export function isWifiBroadcastOverviewStandardWifiBroadcastOverview(value: WifiBroadcastOverview): value is StandardWifiBroadcastOverview {
  return (value as { [key: string]: unknown })["type"] === "STANDARD";
}

export interface WifiBroadcastPage {
  count: number;
  data: Array<WifiBroadcastOverview>;
  limit: number;
  offset: number;
  totalCount: number;
}

export interface WifiCaptivePortalConfigurationDetail {
  type: "CAPTIVE_PORTAL";
}

export interface WifiClientFilteringPolicy {
  action: WifiClientFilteringPolicyAction;
  macAddressFilter: Array<string>;
}

export type WifiClientFilteringPolicyAction = "ALLOW" | "BLOCK" | OpenString;

export interface WifiDerivedNasId {
  source: WifiDerivedNasIdSource;
  type: "DERIVED";
}

export type WifiDerivedNasIdSource = "DEVICE_MAC_ADDRESS" | "DEVICE_NAME" | "SITE_NAME" | "BSSID" | OpenString;

export interface WifiDeviceTagsFilter {
  deviceTagIds: Array<string>;
  type: "DEVICE_TAGS";
}

export interface WifiDevicesFilter {
  deviceIds: Array<string>;
  type: "DEVICES";
}

export interface WifiDnsAssistanceAutoConfiguration {
  mode: "AUTO";
}

export interface WifiDnsAssistanceManualConfiguration {
  mode: "MANUAL";
  servers: Array<string>;
}

export interface WifiDtimPeriodConfiguration {
  "2.4": number;
  "5": number;
  "6": number;
}

export interface WifiEnterpriseRadiusConfiguration {
  macAuthenticationConfiguration?: WifiRadiusMacAuthenticationConfiguration;
  nasId: WifiRadiusNasIdConfiguration;
  profileId: string;
}

export interface WifiHandoffSuggestionsConfiguration {
  band5GHzRssiThreshold?: number;
  band6GHzRssiThreshold?: number;
}

export type WifiHotspotConfiguration = WifiCaptivePortalConfigurationDetail | WifiPasspointConfigurationDetail | UnknownVariant;
export function isWifiHotspotConfigurationWifiCaptivePortalConfigurationDetail(value: WifiHotspotConfiguration): value is WifiCaptivePortalConfigurationDetail {
  return (value as { [key: string]: unknown })["type"] === "CAPTIVE_PORTAL";
}
export function isWifiHotspotConfigurationWifiPasspointConfigurationDetail(value: WifiHotspotConfiguration): value is WifiPasspointConfigurationDetail {
  return (value as { [key: string]: unknown })["type"] === "PASSPOINT";
}

export interface WifiHotspotConfigurationOverview {
  type: WifiHotspotConfigurationOverviewType;
}

export type WifiHotspotConfigurationOverviewType = "CAPTIVE_PORTAL" | "PASSPOINT" | OpenString;

export interface WifiMdnsProxyAllowPolicy {
  action: "ALLOW";
  bridgingNetworkIds?: Array<string>;
  deviceFilter?: BroadcastingDeviceFilter;
  serviceFilter?: Array<MDnsService>;
}

export interface WifiMdnsProxyAutoConfiguration {
  mode: "AUTO";
}

export interface WifiMdnsProxyBlockPolicy {
  action: "BLOCK";
  deviceFilter?: BroadcastingDeviceFilter;
}

export interface WifiMdnsProxyCustomConfiguration {
  mode: "CUSTOM";
  policies: Array<MDnsProxyPolicy>;
}

export interface WifiMdnsProxyCustomService {
  name: string;
  type: "CUSTOM";
  typeDomain: string;
}

export interface WifiMdnsProxyPredefinedService {
  name: WifiMdnsProxyPredefinedServiceName;
  type: "PREDEFINED";
}

export type WifiMdnsProxyPredefinedServiceName = "AMAZON_DEVICES" | "ANDROID_TV_REMOTE" | "APPLE_AIR_DROP" | "APPLE_AIR_PLAY" | "APPLE_FILE_SHARING" | "APPLE_ICHAT" | "APPLE_ITUNES" | "AQARA" | "BOSE" | "DNS_SERVICE_DISCOVERY" | "FTP_SERVERS" | "GOOGLE_CHROMECAST" | "HOMEKIT" | "MATTER_NETWORK" | "PHILIPS_HUE" | "PRINTERS" | "ROKU" | "SCANNERS" | "SHELLY" | "SONOS" | "SPOTIFY_CONNECT" | "SSH_SERVERS" | "TIME_CAPSULE" | "WEB_SERVERS" | "WINDOWS_FILE_SHARING_SAMBA" | OpenString;

export interface WifiMulticastFilteringAllowPolicy {
  action: "ALLOW";
  sourceMacAddressFilter: Array<string>;
}

export interface WifiMulticastFilteringBlockPolicy {
  action: "BLOCK";
}

export interface WifiNativeNetwork {
  type: "NATIVE";
}

export type WifiNetworkReference = WifiNativeNetwork | WifiSpecificNetwork | UnknownVariant;
export function isWifiNetworkReferenceWifiNativeNetwork(value: WifiNetworkReference): value is WifiNativeNetwork {
  return (value as { [key: string]: unknown })["type"] === "NATIVE";
}
export function isWifiNetworkReferenceWifiSpecificNetwork(value: WifiNetworkReference): value is WifiSpecificNetwork {
  return (value as { [key: string]: unknown })["type"] === "SPECIFIC";
}

export interface WifiNonEnterpriseRadiusConfiguration {
  macAuthenticationConfiguration: WifiRadiusMacAuthenticationConfiguration;
  nasId: WifiRadiusNasIdConfiguration;
  profileId: string;
}

export interface WifiOpenSecurityConfigurationDetail {
  encryption?: WifiOpenSecurityConfigurationDetailEncryption;
  radiusConfiguration?: WifiNonEnterpriseRadiusConfiguration;
  type: "OPEN";
}

export type WifiOpenSecurityConfigurationDetailEncryption = "ENHANCED_OPEN" | "ENHANCED_OPEN_WITH_TRANSITION" | OpenString;

export interface WifiOpenSecurityConfigurationOverview {
  type: "OPEN";
}

export interface WifiPasspointConfigurationDetail {
  type: "PASSPOINT";
}

export interface WifiPresharedKey {
  network: WifiNetworkReference;
  passphrase: string;
}

export interface WifiRadiusMacAuthenticationConfiguration {
  macAddressFormat: WifiRadiusMacAuthenticationConfigurationMacAddressFormat;
}

export type WifiRadiusMacAuthenticationConfigurationMacAddressFormat = "UPPERCASE_NOT_SEPARATED" | "UPPERCASE_DASH_SEPARATED" | "UPPERCASE_COLON_SEPARATED" | "LOWERCASE_NOT_SEPARATED" | "LOWERCASE_COLON_SEPARATED" | "LOWERCASE_DASH_SEPARATED" | OpenString;

export type WifiRadiusNasIdConfiguration = WifiDerivedNasId | WifiUserDefinedNasId | UnknownVariant;
export function isWifiRadiusNasIdConfigurationWifiDerivedNasId(value: WifiRadiusNasIdConfiguration): value is WifiDerivedNasId {
  return (value as { [key: string]: unknown })["type"] === "DERIVED";
}
export function isWifiRadiusNasIdConfigurationWifiUserDefinedNasId(value: WifiRadiusNasIdConfiguration): value is WifiUserDefinedNasId {
  return (value as { [key: string]: unknown })["type"] === "USER_DEFINED";
}

export interface WifiSaeConfiguration {
  anticloggingThresholdSeconds: number;
  syncTimeSeconds: number;
}

export type WifiSecurityConfigurationDetailObject = WifiOpenSecurityConfigurationDetail | WifiWpa2EnterpriseSecurityConfigurationDetail | WifiWpa2PersonalSecurityConfigurationDetail | WifiWpa2Wpa3EnterpriseSecurityConfigurationDetail | WifiWpa2Wpa3PersonalSecurityConfigurationDetail | WifiWpa3EnterpriseSecurityConfigurationDetail | WifiWpa3PersonalSecurityConfigurationDetail | UnknownVariant;
export function isWifiSecurityConfigurationDetailObjectWifiOpenSecurityConfigurationDetail(value: WifiSecurityConfigurationDetailObject): value is WifiOpenSecurityConfigurationDetail {
  return (value as { [key: string]: unknown })["type"] === "OPEN";
}
export function isWifiSecurityConfigurationDetailObjectWifiWpa2EnterpriseSecurityConfigurationDetail(value: WifiSecurityConfigurationDetailObject): value is WifiWpa2EnterpriseSecurityConfigurationDetail {
  return (value as { [key: string]: unknown })["type"] === "WPA2_ENTERPRISE";
}
export function isWifiSecurityConfigurationDetailObjectWifiWpa2PersonalSecurityConfigurationDetail(value: WifiSecurityConfigurationDetailObject): value is WifiWpa2PersonalSecurityConfigurationDetail {
  return (value as { [key: string]: unknown })["type"] === "WPA2_PERSONAL";
}
export function isWifiSecurityConfigurationDetailObjectWifiWpa2Wpa3EnterpriseSecurityConfigurationDetail(value: WifiSecurityConfigurationDetailObject): value is WifiWpa2Wpa3EnterpriseSecurityConfigurationDetail {
  return (value as { [key: string]: unknown })["type"] === "WPA2_WPA3_ENTERPRISE";
}
export function isWifiSecurityConfigurationDetailObjectWifiWpa2Wpa3PersonalSecurityConfigurationDetail(value: WifiSecurityConfigurationDetailObject): value is WifiWpa2Wpa3PersonalSecurityConfigurationDetail {
  return (value as { [key: string]: unknown })["type"] === "WPA2_WPA3_PERSONAL";
}
export function isWifiSecurityConfigurationDetailObjectWifiWpa3EnterpriseSecurityConfigurationDetail(value: WifiSecurityConfigurationDetailObject): value is WifiWpa3EnterpriseSecurityConfigurationDetail {
  return (value as { [key: string]: unknown })["type"] === "WPA3_ENTERPRISE";
}
export function isWifiSecurityConfigurationDetailObjectWifiWpa3PersonalSecurityConfigurationDetail(value: WifiSecurityConfigurationDetailObject): value is WifiWpa3PersonalSecurityConfigurationDetail {
  return (value as { [key: string]: unknown })["type"] === "WPA3_PERSONAL";
}

export type WifiSecurityConfigurationOverview = WifiOpenSecurityConfigurationOverview | WifiWpa2EnterpriseSecurityConfigurationOverview | WifiWpa2PersonalSecurityConfigurationOverview | WifiWpa2Wpa3EnterpriseSecurityConfigurationOverview | WifiWpa2Wpa3PersonalSecurityConfigurationOverview | WifiWpa3EnterpriseSecurityConfigurationOverview | WifiWpa3PersonalSecurityConfigurationOverview | UnknownVariant;
export function isWifiSecurityConfigurationOverviewWifiOpenSecurityConfigurationOverview(value: WifiSecurityConfigurationOverview): value is WifiOpenSecurityConfigurationOverview {
  return (value as { [key: string]: unknown })["type"] === "OPEN";
}
export function isWifiSecurityConfigurationOverviewWifiWpa2EnterpriseSecurityConfigurationOverview(value: WifiSecurityConfigurationOverview): value is WifiWpa2EnterpriseSecurityConfigurationOverview {
  return (value as { [key: string]: unknown })["type"] === "WPA2_ENTERPRISE";
}
export function isWifiSecurityConfigurationOverviewWifiWpa2PersonalSecurityConfigurationOverview(value: WifiSecurityConfigurationOverview): value is WifiWpa2PersonalSecurityConfigurationOverview {
  return (value as { [key: string]: unknown })["type"] === "WPA2_PERSONAL";
}
export function isWifiSecurityConfigurationOverviewWifiWpa2Wpa3EnterpriseSecurityConfigurationOverview(value: WifiSecurityConfigurationOverview): value is WifiWpa2Wpa3EnterpriseSecurityConfigurationOverview {
  return (value as { [key: string]: unknown })["type"] === "WPA2_WPA3_ENTERPRISE";
}
export function isWifiSecurityConfigurationOverviewWifiWpa2Wpa3PersonalSecurityConfigurationOverview(value: WifiSecurityConfigurationOverview): value is WifiWpa2Wpa3PersonalSecurityConfigurationOverview {
  return (value as { [key: string]: unknown })["type"] === "WPA2_WPA3_PERSONAL";
}
export function isWifiSecurityConfigurationOverviewWifiWpa3EnterpriseSecurityConfigurationOverview(value: WifiSecurityConfigurationOverview): value is WifiWpa3EnterpriseSecurityConfigurationOverview {
  return (value as { [key: string]: unknown })["type"] === "WPA3_ENTERPRISE";
}
export function isWifiSecurityConfigurationOverviewWifiWpa3PersonalSecurityConfigurationOverview(value: WifiSecurityConfigurationOverview): value is WifiWpa3PersonalSecurityConfigurationOverview {
  return (value as { [key: string]: unknown })["type"] === "WPA3_PERSONAL";
}

export interface WifiSpecificNetwork {
  networkId: string;
  type: "SPECIFIC";
}

export interface WifiUserDefinedNasId {
  type: "USER_DEFINED";
  value: string;
}

export interface WifiWpa2EnterpriseSecurityConfigurationDetail {
  coaEnabled: boolean;
  fastRoamingEnabled?: boolean;
  groupRekeyIntervalSeconds?: number;
  pmfMode?: WifiWpa2EnterpriseSecurityConfigurationDetailPmfMode;
  radiusConfiguration: WifiEnterpriseRadiusConfiguration;
  type: "WPA2_ENTERPRISE";
}

export type WifiWpa2EnterpriseSecurityConfigurationDetailPmfMode = "REQUIRED" | "OPTIONAL" | OpenString;

export interface WifiWpa2EnterpriseSecurityConfigurationOverview {
  type: "WPA2_ENTERPRISE";
}

export interface WifiWpa2PersonalSecurityConfigurationDetail {
  fastRoamingEnabled?: boolean;
  groupRekeyIntervalSeconds?: number;
  passphrase?: string;
  pmfMode?: WifiWpa2PersonalSecurityConfigurationDetailPmfMode;
  presharedKeys?: Array<WifiPresharedKey>;
  radiusConfiguration?: WifiNonEnterpriseRadiusConfiguration;
  type: "WPA2_PERSONAL";
}

export type WifiWpa2PersonalSecurityConfigurationDetailPmfMode = "REQUIRED" | "OPTIONAL" | OpenString;

export interface WifiWpa2PersonalSecurityConfigurationOverview {
  presharedKeyNetworkIds?: Array<WifiNetworkReference>;
  type: "WPA2_PERSONAL";
}

export interface WifiWpa2Wpa3EnterpriseSecurityConfigurationDetail {
  coaEnabled: boolean;
  fastRoamingEnabled?: boolean;
  groupRekeyIntervalSeconds?: number;
  pmfMode: WifiWpa2Wpa3EnterpriseSecurityConfigurationDetailPmfMode;
  radiusConfiguration: WifiEnterpriseRadiusConfiguration;
  type: "WPA2_WPA3_ENTERPRISE";
  wpa3FastRoamingEnabled: boolean;
}

export type WifiWpa2Wpa3EnterpriseSecurityConfigurationDetailPmfMode = "REQUIRED" | "OPTIONAL" | OpenString;

export interface WifiWpa2Wpa3EnterpriseSecurityConfigurationOverview {
  type: "WPA2_WPA3_ENTERPRISE";
}

export interface WifiWpa2Wpa3PersonalSecurityConfigurationDetail {
  fastRoamingEnabled?: boolean;
  groupRekeyIntervalSeconds?: number;
  passphrase: string;
  pmfMode: WifiWpa2Wpa3PersonalSecurityConfigurationDetailPmfMode;
  radiusConfiguration?: WifiNonEnterpriseRadiusConfiguration;
  saeConfiguration: WifiSaeConfiguration;
  type: "WPA2_WPA3_PERSONAL";
  wpa3FastRoamingEnabled: boolean;
}

export type WifiWpa2Wpa3PersonalSecurityConfigurationDetailPmfMode = "REQUIRED" | "OPTIONAL" | OpenString;

export interface WifiWpa2Wpa3PersonalSecurityConfigurationOverview {
  type: "WPA2_WPA3_PERSONAL";
}

export interface WifiWpa3EnterpriseSecurityConfigurationDetail {
  coaEnabled: boolean;
  fastRoamingEnabled?: boolean;
  groupRekeyIntervalSeconds?: number;
  radiusConfiguration: WifiEnterpriseRadiusConfiguration;
  securityMode: WifiWpa3EnterpriseSecurityConfigurationDetailSecurityMode;
  type: "WPA3_ENTERPRISE";
}

export type WifiWpa3EnterpriseSecurityConfigurationDetailSecurityMode = "DEFAULT" | "HIGH_SECURITY_192_BIT" | OpenString;

export interface WifiWpa3EnterpriseSecurityConfigurationOverview {
  type: "WPA3_ENTERPRISE";
}

export interface WifiWpa3PersonalSecurityConfigurationDetail {
  fastRoamingEnabled?: boolean;
  groupRekeyIntervalSeconds?: number;
  passphrase: string;
  radiusConfiguration?: WifiNonEnterpriseRadiusConfiguration;
  saeConfiguration: WifiSaeConfiguration;
  type: "WPA3_PERSONAL";
}

export interface WifiWpa3PersonalSecurityConfigurationOverview {
  type: "WPA3_PERSONAL";
}

export interface WiredClientDetails {
  access: LocalClientAccessDetails;
  connectedAt?: string;
  id: string;
  ipAddress?: string;
  macAddress: string;
  name: string;
  type: "WIRED";
  uplinkDeviceId: string;
}

export interface WiredClientOverview {
  access: LocalClientAccessOverview;
  connectedAt?: string;
  id: string;
  ipAddress?: string;
  macAddress: string;
  name: string;
  type: "WIRED";
  uplinkDeviceId: string;
}

export interface WireguardServerOverview {
  enabled: boolean;
  id: string;
  metadata: UserDefinedOrDerivedEntityMetadata;
  name: string;
  type: "WIREGUARD";
}

export interface WirelessClientDetails {
  access: LocalClientAccessDetails;
  connectedAt?: string;
  id: string;
  ipAddress?: string;
  macAddress: string;
  name: string;
  type: "WIRELESS";
  uplinkDeviceId: string;
}

export interface WirelessClientOverview {
  access: LocalClientAccessOverview;
  connectedAt?: string;
  id: string;
  ipAddress?: string;
  macAddress: string;
  name: string;
  type: "WIRELESS";
  uplinkDeviceId: string;
}

export interface WirelessRadioOverview {
  channel?: number;
  channelWidthMHz: number;
  frequencyGHz: number;
  txPowerMode: WirelessRadioOverviewTxPowerMode;
  wlanStandard: WirelessRadioOverviewWlanStandard;
}

export type WirelessRadioOverviewTxPowerMode = "AUTO" | "LOW" | "MEDIUM" | "HIGH" | "CUSTOM" | "DISABLED" | OpenString;

export type WirelessRadioOverviewWlanStandard = "802.11a" | "802.11b" | "802.11g" | "802.11n" | "802.11ac" | "802.11ax" | "802.11be" | "802.11ah" | OpenString;

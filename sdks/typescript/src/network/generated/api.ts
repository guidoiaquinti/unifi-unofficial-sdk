// Code generated from the official UniFi Network API v11.1.65. DO NOT EDIT.

import { iterateOffset, segment } from "../../core/index.js";
import type { RequestOptions, Transport } from "../../core/index.js";
import type * as types from "./types.js";

export interface AclRulesListParams {
  filter?: string;
  limit?: number;
  offset?: number;
}

export class AclRulesApi {
  readonly #transport: Transport;

  constructor(transport: Transport) {
    this.#transport = transport;
  }

  /** GET /v1/sites/{siteId}/acl-rules */
  list(siteId: string, params: AclRulesListParams = {}, options?: RequestOptions): Promise<types.AclRulePage> {
    return this.#transport.request({
      method: "GET",
      path: `/v1/sites/${segment(siteId)}/acl-rules`,
      query: { "filter": params.filter, "limit": params.limit, "offset": params.offset },
      result: "json",
    }, options);
  }

  /** Yield every item, requesting further pages only when they are needed. */
  listAll(siteId: string, params: Omit<AclRulesListParams, "offset"> = {}, options?: RequestOptions): AsyncGenerator<types.AclRuleObject, void, undefined> {
    return iterateOffset((cursor) => this.list(siteId, { ...params, limit: params.limit ?? 200, offset: cursor }, options), "totalCount");
  }

  /** POST /v1/sites/{siteId}/acl-rules */
  create(siteId: string, body: types.AclRuleUpdate, options?: RequestOptions): Promise<types.AclRule> {
    return this.#transport.request({
      method: "POST",
      path: `/v1/sites/${segment(siteId)}/acl-rules`,
      body,
      result: "json",
    }, options);
  }

  /** GET /v1/sites/{siteId}/acl-rules/ordering */
  getOrdering(siteId: string, options?: RequestOptions): Promise<types.AclRuleOrdering> {
    return this.#transport.request({
      method: "GET",
      path: `/v1/sites/${segment(siteId)}/acl-rules/ordering`,
      result: "json",
    }, options);
  }

  /** PUT /v1/sites/{siteId}/acl-rules/ordering */
  updateOrdering(siteId: string, body: types.AclRuleOrdering, options?: RequestOptions): Promise<types.AclRuleOrdering> {
    return this.#transport.request({
      method: "PUT",
      path: `/v1/sites/${segment(siteId)}/acl-rules/ordering`,
      body,
      result: "json",
    }, options);
  }

  /** DELETE /v1/sites/{siteId}/acl-rules/{aclRuleId} */
  delete_(aclRuleId: string, siteId: string, options?: RequestOptions): Promise<void> {
    return this.#transport.request({
      method: "DELETE",
      path: `/v1/sites/${segment(siteId)}/acl-rules/${segment(aclRuleId)}`,
      result: "empty",
    }, options);
  }

  /** GET /v1/sites/{siteId}/acl-rules/{aclRuleId} */
  get(aclRuleId: string, siteId: string, options?: RequestOptions): Promise<types.AclRule> {
    return this.#transport.request({
      method: "GET",
      path: `/v1/sites/${segment(siteId)}/acl-rules/${segment(aclRuleId)}`,
      result: "json",
    }, options);
  }

  /** PUT /v1/sites/{siteId}/acl-rules/{aclRuleId} */
  update(aclRuleId: string, siteId: string, body: types.AclRuleUpdate, options?: RequestOptions): Promise<types.AclRule> {
    return this.#transport.request({
      method: "PUT",
      path: `/v1/sites/${segment(siteId)}/acl-rules/${segment(aclRuleId)}`,
      body,
      result: "json",
    }, options);
  }
}

export interface ClientsListParams {
  filter?: string;
  limit?: number;
  offset?: number;
}

export class ClientsApi {
  readonly #transport: Transport;

  constructor(transport: Transport) {
    this.#transport = transport;
  }

  /** GET /v1/sites/{siteId}/clients */
  list(siteId: string, params: ClientsListParams = {}, options?: RequestOptions): Promise<types.ClientOverviewPage> {
    return this.#transport.request({
      method: "GET",
      path: `/v1/sites/${segment(siteId)}/clients`,
      query: { "filter": params.filter, "limit": params.limit, "offset": params.offset },
      result: "json",
    }, options);
  }

  /** Yield every item, requesting further pages only when they are needed. */
  listAll(siteId: string, params: Omit<ClientsListParams, "offset"> = {}, options?: RequestOptions): AsyncGenerator<types.ClientOverview, void, undefined> {
    return iterateOffset((cursor) => this.list(siteId, { ...params, limit: params.limit ?? 200, offset: cursor }, options), "totalCount");
  }

  /** GET /v1/sites/{siteId}/clients/{clientId} */
  get(clientId: string, siteId: string, options?: RequestOptions): Promise<types.ClientDetails> {
    return this.#transport.request({
      method: "GET",
      path: `/v1/sites/${segment(siteId)}/clients/${segment(clientId)}`,
      result: "json",
    }, options);
  }

  /** POST /v1/sites/{siteId}/clients/{clientId}/actions */
  executeAction(clientId: string, siteId: string, body: types.ClientActionRequest, options?: RequestOptions): Promise<types.ClientActionResponse> {
    return this.#transport.request({
      method: "POST",
      path: `/v1/sites/${segment(siteId)}/clients/${segment(clientId)}/actions`,
      body,
      result: "json",
    }, options);
  }
}

export interface CountriesListParams {
  filter?: string;
  limit?: number;
  offset?: number;
}

export class CountriesApi {
  readonly #transport: Transport;

  constructor(transport: Transport) {
    this.#transport = transport;
  }

  /** GET /v1/countries */
  list(params: CountriesListParams = {}, options?: RequestOptions): Promise<types.CountryDefinitionPage> {
    return this.#transport.request({
      method: "GET",
      path: `/v1/countries`,
      query: { "filter": params.filter, "limit": params.limit, "offset": params.offset },
      result: "json",
    }, options);
  }

  /** Yield every item, requesting further pages only when they are needed. */
  listAll(params: Omit<CountriesListParams, "offset"> = {}, options?: RequestOptions): AsyncGenerator<types.CountryDefinition, void, undefined> {
    return iterateOffset((cursor) => this.list({ ...params, limit: params.limit ?? 200, offset: cursor }, options), "totalCount");
  }
}

export interface DeviceTagsListParams {
  filter?: string;
  limit?: number;
  offset?: number;
}

export class DeviceTagsApi {
  readonly #transport: Transport;

  constructor(transport: Transport) {
    this.#transport = transport;
  }

  /** GET /v1/sites/{siteId}/device-tags */
  list(siteId: string, params: DeviceTagsListParams = {}, options?: RequestOptions): Promise<types.DeviceTagPage> {
    return this.#transport.request({
      method: "GET",
      path: `/v1/sites/${segment(siteId)}/device-tags`,
      query: { "filter": params.filter, "limit": params.limit, "offset": params.offset },
      result: "json",
    }, options);
  }

  /** Yield every item, requesting further pages only when they are needed. */
  listAll(siteId: string, params: Omit<DeviceTagsListParams, "offset"> = {}, options?: RequestOptions): AsyncGenerator<types.DeviceTag, void, undefined> {
    return iterateOffset((cursor) => this.list(siteId, { ...params, limit: params.limit ?? 200, offset: cursor }, options), "totalCount");
  }
}

export interface DevicesListParams {
  filter?: string;
  limit?: number;
  offset?: number;
}

export class DevicesApi {
  readonly #transport: Transport;

  constructor(transport: Transport) {
    this.#transport = transport;
  }

  /** GET /v1/sites/{siteId}/devices */
  list(siteId: string, params: DevicesListParams = {}, options?: RequestOptions): Promise<types.AdoptedDeviceOverviewPage> {
    return this.#transport.request({
      method: "GET",
      path: `/v1/sites/${segment(siteId)}/devices`,
      query: { "filter": params.filter, "limit": params.limit, "offset": params.offset },
      result: "json",
    }, options);
  }

  /** Yield every item, requesting further pages only when they are needed. */
  listAll(siteId: string, params: Omit<DevicesListParams, "offset"> = {}, options?: RequestOptions): AsyncGenerator<types.AdoptedDeviceOverview, void, undefined> {
    return iterateOffset((cursor) => this.list(siteId, { ...params, limit: params.limit ?? 200, offset: cursor }, options), "totalCount");
  }

  /** POST /v1/sites/{siteId}/devices */
  adopt(siteId: string, body: types.DeviceAdoptionRequest, options?: RequestOptions): Promise<types.AdoptedDeviceDetails> {
    return this.#transport.request({
      method: "POST",
      path: `/v1/sites/${segment(siteId)}/devices`,
      body,
      result: "json",
    }, options);
  }

  /** DELETE /v1/sites/{siteId}/devices/{deviceId} */
  remove(deviceId: string, siteId: string, options?: RequestOptions): Promise<void> {
    return this.#transport.request({
      method: "DELETE",
      path: `/v1/sites/${segment(siteId)}/devices/${segment(deviceId)}`,
      result: "empty",
    }, options);
  }

  /** GET /v1/sites/{siteId}/devices/{deviceId} */
  get(deviceId: string, siteId: string, options?: RequestOptions): Promise<types.AdoptedDeviceDetails> {
    return this.#transport.request({
      method: "GET",
      path: `/v1/sites/${segment(siteId)}/devices/${segment(deviceId)}`,
      result: "json",
    }, options);
  }

  /** POST /v1/sites/{siteId}/devices/{deviceId}/actions */
  executeAction(deviceId: string, siteId: string, body: types.DeviceActionRequest, options?: RequestOptions): Promise<void> {
    return this.#transport.request({
      method: "POST",
      path: `/v1/sites/${segment(siteId)}/devices/${segment(deviceId)}/actions`,
      body,
      result: "empty",
    }, options);
  }

  /** POST /v1/sites/{siteId}/devices/{deviceId}/interfaces/ports/{portIdx}/actions */
  executePortAction(deviceId: string, portIdx: number, siteId: string, body: types.PortActionRequest, options?: RequestOptions): Promise<void> {
    return this.#transport.request({
      method: "POST",
      path: `/v1/sites/${segment(siteId)}/devices/${segment(deviceId)}/interfaces/ports/${segment(portIdx)}/actions`,
      body,
      result: "empty",
    }, options);
  }

  /** GET /v1/sites/{siteId}/devices/{deviceId}/statistics/latest */
  getLatestStatistics(deviceId: string, siteId: string, options?: RequestOptions): Promise<types.LatestStatisticsForADevice> {
    return this.#transport.request({
      method: "GET",
      path: `/v1/sites/${segment(siteId)}/devices/${segment(deviceId)}/statistics/latest`,
      result: "json",
    }, options);
  }
}

export interface DnsListPoliciesParams {
  filter?: string;
  limit?: number;
  offset?: number;
}

export class DnsApi {
  readonly #transport: Transport;

  constructor(transport: Transport) {
    this.#transport = transport;
  }

  /** GET /v1/sites/{siteId}/dns/policies */
  listPolicies(siteId: string, params: DnsListPoliciesParams = {}, options?: RequestOptions): Promise<types.DnsPolicyPage> {
    return this.#transport.request({
      method: "GET",
      path: `/v1/sites/${segment(siteId)}/dns/policies`,
      query: { "filter": params.filter, "limit": params.limit, "offset": params.offset },
      result: "json",
    }, options);
  }

  /** Yield every item, requesting further pages only when they are needed. */
  listAllPolicies(siteId: string, params: Omit<DnsListPoliciesParams, "offset"> = {}, options?: RequestOptions): AsyncGenerator<types.DnsPolicy, void, undefined> {
    return iterateOffset((cursor) => this.listPolicies(siteId, { ...params, limit: params.limit ?? 200, offset: cursor }, options), "totalCount");
  }

  /** POST /v1/sites/{siteId}/dns/policies */
  createPolicy(siteId: string, body: types.CreateOrUpdateDnsPolicy, options?: RequestOptions): Promise<types.DnsPolicy> {
    return this.#transport.request({
      method: "POST",
      path: `/v1/sites/${segment(siteId)}/dns/policies`,
      body,
      result: "json",
    }, options);
  }

  /** DELETE /v1/sites/{siteId}/dns/policies/{dnsPolicyId} */
  deletePolicy(dnsPolicyId: string, siteId: string, options?: RequestOptions): Promise<void> {
    return this.#transport.request({
      method: "DELETE",
      path: `/v1/sites/${segment(siteId)}/dns/policies/${segment(dnsPolicyId)}`,
      result: "empty",
    }, options);
  }

  /** GET /v1/sites/{siteId}/dns/policies/{dnsPolicyId} */
  getPolicy(dnsPolicyId: string, siteId: string, options?: RequestOptions): Promise<types.DnsPolicy> {
    return this.#transport.request({
      method: "GET",
      path: `/v1/sites/${segment(siteId)}/dns/policies/${segment(dnsPolicyId)}`,
      result: "json",
    }, options);
  }

  /** PUT /v1/sites/{siteId}/dns/policies/{dnsPolicyId} */
  updatePolicy(dnsPolicyId: string, siteId: string, body: types.CreateOrUpdateDnsPolicy, options?: RequestOptions): Promise<types.DnsPolicy> {
    return this.#transport.request({
      method: "PUT",
      path: `/v1/sites/${segment(siteId)}/dns/policies/${segment(dnsPolicyId)}`,
      body,
      result: "json",
    }, options);
  }
}

export interface DpiListApplicationsParams {
  filter?: string;
  limit?: number;
  offset?: number;
}

export interface DpiListCategoriesParams {
  filter?: string;
  limit?: number;
  offset?: number;
}

export class DpiApi {
  readonly #transport: Transport;

  constructor(transport: Transport) {
    this.#transport = transport;
  }

  /** GET /v1/dpi/applications */
  listApplications(params: DpiListApplicationsParams = {}, options?: RequestOptions): Promise<types.DpiApplicationPage> {
    return this.#transport.request({
      method: "GET",
      path: `/v1/dpi/applications`,
      query: { "filter": params.filter, "limit": params.limit, "offset": params.offset },
      result: "json",
    }, options);
  }

  /** Yield every item, requesting further pages only when they are needed. */
  listAllApplications(params: Omit<DpiListApplicationsParams, "offset"> = {}, options?: RequestOptions): AsyncGenerator<types.DpiApplication, void, undefined> {
    return iterateOffset((cursor) => this.listApplications({ ...params, limit: params.limit ?? 200, offset: cursor }, options), "totalCount");
  }

  /** GET /v1/dpi/categories */
  listCategories(params: DpiListCategoriesParams = {}, options?: RequestOptions): Promise<types.DpiCategoryPage> {
    return this.#transport.request({
      method: "GET",
      path: `/v1/dpi/categories`,
      query: { "filter": params.filter, "limit": params.limit, "offset": params.offset },
      result: "json",
    }, options);
  }

  /** Yield every item, requesting further pages only when they are needed. */
  listAllCategories(params: Omit<DpiListCategoriesParams, "offset"> = {}, options?: RequestOptions): AsyncGenerator<types.DpiCategory, void, undefined> {
    return iterateOffset((cursor) => this.listCategories({ ...params, limit: params.limit ?? 200, offset: cursor }, options), "totalCount");
  }
}

export interface FirewallListPoliciesParams {
  filter?: string;
  limit?: number;
  offset?: number;
}

export interface FirewallGetPoliciesOrderingParams {
  destinationFirewallZoneId: string;
  sourceFirewallZoneId: string;
}

export interface FirewallUpdatePoliciesOrderingParams {
  destinationFirewallZoneId: string;
  sourceFirewallZoneId: string;
}

export interface FirewallListZonesParams {
  filter?: string;
  limit?: number;
  offset?: number;
}

export class FirewallApi {
  readonly #transport: Transport;

  constructor(transport: Transport) {
    this.#transport = transport;
  }

  /** GET /v1/sites/{siteId}/firewall/policies */
  listPolicies(siteId: string, params: FirewallListPoliciesParams = {}, options?: RequestOptions): Promise<types.FirewallPolicyPage> {
    return this.#transport.request({
      method: "GET",
      path: `/v1/sites/${segment(siteId)}/firewall/policies`,
      query: { "filter": params.filter, "limit": params.limit, "offset": params.offset },
      result: "json",
    }, options);
  }

  /** Yield every item, requesting further pages only when they are needed. */
  listAllPolicies(siteId: string, params: Omit<FirewallListPoliciesParams, "offset"> = {}, options?: RequestOptions): AsyncGenerator<types.FirewallPolicy, void, undefined> {
    return iterateOffset((cursor) => this.listPolicies(siteId, { ...params, limit: params.limit ?? 200, offset: cursor }, options), "totalCount");
  }

  /** POST /v1/sites/{siteId}/firewall/policies */
  createPolicy(siteId: string, body: types.CreateOrUpdateFirewallPolicy, options?: RequestOptions): Promise<types.FirewallPolicy> {
    return this.#transport.request({
      method: "POST",
      path: `/v1/sites/${segment(siteId)}/firewall/policies`,
      body,
      result: "json",
    }, options);
  }

  /** GET /v1/sites/{siteId}/firewall/policies/ordering */
  getPoliciesOrdering(siteId: string, params: FirewallGetPoliciesOrderingParams, options?: RequestOptions): Promise<types.FirewallPolicyOrdering> {
    return this.#transport.request({
      method: "GET",
      path: `/v1/sites/${segment(siteId)}/firewall/policies/ordering`,
      query: { "destinationFirewallZoneId": params.destinationFirewallZoneId, "sourceFirewallZoneId": params.sourceFirewallZoneId },
      result: "json",
    }, options);
  }

  /** PUT /v1/sites/{siteId}/firewall/policies/ordering */
  updatePoliciesOrdering(siteId: string, body: types.FirewallPolicyOrdering, params: FirewallUpdatePoliciesOrderingParams, options?: RequestOptions): Promise<types.FirewallPolicyOrdering> {
    return this.#transport.request({
      method: "PUT",
      path: `/v1/sites/${segment(siteId)}/firewall/policies/ordering`,
      query: { "destinationFirewallZoneId": params.destinationFirewallZoneId, "sourceFirewallZoneId": params.sourceFirewallZoneId },
      body,
      result: "json",
    }, options);
  }

  /** DELETE /v1/sites/{siteId}/firewall/policies/{firewallPolicyId} */
  deletePolicy(firewallPolicyId: string, siteId: string, options?: RequestOptions): Promise<void> {
    return this.#transport.request({
      method: "DELETE",
      path: `/v1/sites/${segment(siteId)}/firewall/policies/${segment(firewallPolicyId)}`,
      result: "empty",
    }, options);
  }

  /** GET /v1/sites/{siteId}/firewall/policies/{firewallPolicyId} */
  getPolicy(firewallPolicyId: string, siteId: string, options?: RequestOptions): Promise<types.FirewallPolicy> {
    return this.#transport.request({
      method: "GET",
      path: `/v1/sites/${segment(siteId)}/firewall/policies/${segment(firewallPolicyId)}`,
      result: "json",
    }, options);
  }

  /** PATCH /v1/sites/{siteId}/firewall/policies/{firewallPolicyId} */
  patchPolicy(firewallPolicyId: string, siteId: string, body: types.PatchFirewallPolicy, options?: RequestOptions): Promise<types.FirewallPolicy> {
    return this.#transport.request({
      method: "PATCH",
      path: `/v1/sites/${segment(siteId)}/firewall/policies/${segment(firewallPolicyId)}`,
      body,
      result: "json",
    }, options);
  }

  /** PUT /v1/sites/{siteId}/firewall/policies/{firewallPolicyId} */
  updatePolicy(firewallPolicyId: string, siteId: string, body: types.CreateOrUpdateFirewallPolicy, options?: RequestOptions): Promise<types.FirewallPolicy> {
    return this.#transport.request({
      method: "PUT",
      path: `/v1/sites/${segment(siteId)}/firewall/policies/${segment(firewallPolicyId)}`,
      body,
      result: "json",
    }, options);
  }

  /** GET /v1/sites/{siteId}/firewall/zones */
  listZones(siteId: string, params: FirewallListZonesParams = {}, options?: RequestOptions): Promise<types.FirewallZonesPage> {
    return this.#transport.request({
      method: "GET",
      path: `/v1/sites/${segment(siteId)}/firewall/zones`,
      query: { "filter": params.filter, "limit": params.limit, "offset": params.offset },
      result: "json",
    }, options);
  }

  /** Yield every item, requesting further pages only when they are needed. */
  listAllZones(siteId: string, params: Omit<FirewallListZonesParams, "offset"> = {}, options?: RequestOptions): AsyncGenerator<types.FirewallZone, void, undefined> {
    return iterateOffset((cursor) => this.listZones(siteId, { ...params, limit: params.limit ?? 200, offset: cursor }, options), "totalCount");
  }

  /** POST /v1/sites/{siteId}/firewall/zones */
  createZone(siteId: string, body: types.CreateOrUpdateFirewallZone, options?: RequestOptions): Promise<types.FirewallZone> {
    return this.#transport.request({
      method: "POST",
      path: `/v1/sites/${segment(siteId)}/firewall/zones`,
      body,
      result: "json",
    }, options);
  }

  /** DELETE /v1/sites/{siteId}/firewall/zones/{firewallZoneId} */
  deleteZone(firewallZoneId: string, siteId: string, options?: RequestOptions): Promise<void> {
    return this.#transport.request({
      method: "DELETE",
      path: `/v1/sites/${segment(siteId)}/firewall/zones/${segment(firewallZoneId)}`,
      result: "empty",
    }, options);
  }

  /** GET /v1/sites/{siteId}/firewall/zones/{firewallZoneId} */
  getZone(firewallZoneId: string, siteId: string, options?: RequestOptions): Promise<types.FirewallZone> {
    return this.#transport.request({
      method: "GET",
      path: `/v1/sites/${segment(siteId)}/firewall/zones/${segment(firewallZoneId)}`,
      result: "json",
    }, options);
  }

  /** PUT /v1/sites/{siteId}/firewall/zones/{firewallZoneId} */
  updateZone(firewallZoneId: string, siteId: string, body: types.CreateOrUpdateFirewallZone, options?: RequestOptions): Promise<types.FirewallZone> {
    return this.#transport.request({
      method: "PUT",
      path: `/v1/sites/${segment(siteId)}/firewall/zones/${segment(firewallZoneId)}`,
      body,
      result: "json",
    }, options);
  }
}

export interface HotspotUnauthorizeGuestsParams {
  filter: string;
}

export interface HotspotListGuestsParams {
  filter?: string;
  limit?: number;
  offset?: number;
}

export interface HotspotDeleteVouchersParams {
  filter: string;
}

export interface HotspotListVouchersParams {
  filter?: string;
  limit?: number;
  offset?: number;
}

export class HotspotApi {
  readonly #transport: Transport;

  constructor(transport: Transport) {
    this.#transport = transport;
  }

  /** DELETE /v1/sites/{siteId}/hotspot/guests */
  unauthorizeGuests(siteId: string, params: HotspotUnauthorizeGuestsParams, options?: RequestOptions): Promise<types.HotspotGuestUnauthorizationResult> {
    return this.#transport.request({
      method: "DELETE",
      path: `/v1/sites/${segment(siteId)}/hotspot/guests`,
      query: { "filter": params.filter },
      result: "json",
    }, options);
  }

  /** GET /v1/sites/{siteId}/hotspot/guests */
  listGuests(siteId: string, params: HotspotListGuestsParams = {}, options?: RequestOptions): Promise<types.HotspotGuestPage> {
    return this.#transport.request({
      method: "GET",
      path: `/v1/sites/${segment(siteId)}/hotspot/guests`,
      query: { "filter": params.filter, "limit": params.limit, "offset": params.offset },
      result: "json",
    }, options);
  }

  /** Yield every item, requesting further pages only when they are needed. */
  listAllGuests(siteId: string, params: Omit<HotspotListGuestsParams, "offset"> = {}, options?: RequestOptions): AsyncGenerator<types.HotspotGuest, void, undefined> {
    return iterateOffset((cursor) => this.listGuests(siteId, { ...params, limit: params.limit ?? 200, offset: cursor }, options), "totalCount");
  }

  /** DELETE /v1/sites/{siteId}/hotspot/guests/{guestId} */
  unauthorizeGuest(guestId: string, siteId: string, options?: RequestOptions): Promise<types.HotspotGuestUnauthorizationResult> {
    return this.#transport.request({
      method: "DELETE",
      path: `/v1/sites/${segment(siteId)}/hotspot/guests/${segment(guestId)}`,
      result: "json",
    }, options);
  }

  /** GET /v1/sites/{siteId}/hotspot/guests/{guestId} */
  getGuest(guestId: string, siteId: string, options?: RequestOptions): Promise<types.HotspotGuest> {
    return this.#transport.request({
      method: "GET",
      path: `/v1/sites/${segment(siteId)}/hotspot/guests/${segment(guestId)}`,
      result: "json",
    }, options);
  }

  /** DELETE /v1/sites/{siteId}/hotspot/guests/{guestId}/personal-wifi-password */
  revokePersonalWifiPassword(guestId: string, siteId: string, options?: RequestOptions): Promise<void> {
    return this.#transport.request({
      method: "DELETE",
      path: `/v1/sites/${segment(siteId)}/hotspot/guests/${segment(guestId)}/personal-wifi-password`,
      result: "empty",
    }, options);
  }

  /** POST /v1/sites/{siteId}/hotspot/guests/{guestId}/personal-wifi-password */
  issuePersonalWifiPassword(guestId: string, siteId: string, options?: RequestOptions): Promise<types.HotspotGuestPersonalWifiPassword> {
    return this.#transport.request({
      method: "POST",
      path: `/v1/sites/${segment(siteId)}/hotspot/guests/${segment(guestId)}/personal-wifi-password`,
      result: "json",
    }, options);
  }

  /** DELETE /v1/sites/{siteId}/hotspot/vouchers */
  deleteVouchers(siteId: string, params: HotspotDeleteVouchersParams, options?: RequestOptions): Promise<types.VoucherDeletionResults> {
    return this.#transport.request({
      method: "DELETE",
      path: `/v1/sites/${segment(siteId)}/hotspot/vouchers`,
      query: { "filter": params.filter },
      result: "json",
    }, options);
  }

  /** GET /v1/sites/{siteId}/hotspot/vouchers */
  listVouchers(siteId: string, params: HotspotListVouchersParams = {}, options?: RequestOptions): Promise<types.HotspotVoucherDetailPage> {
    return this.#transport.request({
      method: "GET",
      path: `/v1/sites/${segment(siteId)}/hotspot/vouchers`,
      query: { "filter": params.filter, "limit": params.limit, "offset": params.offset },
      result: "json",
    }, options);
  }

  /** Yield every item, requesting further pages only when they are needed. */
  listAllVouchers(siteId: string, params: Omit<HotspotListVouchersParams, "offset"> = {}, options?: RequestOptions): AsyncGenerator<types.HotspotVoucherDetails, void, undefined> {
    return iterateOffset((cursor) => this.listVouchers(siteId, { ...params, limit: params.limit ?? 1000, offset: cursor }, options), "totalCount");
  }

  /** POST /v1/sites/{siteId}/hotspot/vouchers */
  createVouchers(siteId: string, body: types.HotspotVoucherCreationRequest, options?: RequestOptions): Promise<types.VoucherCreationResult> {
    return this.#transport.request({
      method: "POST",
      path: `/v1/sites/${segment(siteId)}/hotspot/vouchers`,
      body,
      result: "json",
    }, options);
  }

  /** DELETE /v1/sites/{siteId}/hotspot/vouchers/{voucherId} */
  deleteVoucher(siteId: string, voucherId: string, options?: RequestOptions): Promise<types.VoucherDeletionResults> {
    return this.#transport.request({
      method: "DELETE",
      path: `/v1/sites/${segment(siteId)}/hotspot/vouchers/${segment(voucherId)}`,
      result: "json",
    }, options);
  }

  /** GET /v1/sites/{siteId}/hotspot/vouchers/{voucherId} */
  getVoucher(siteId: string, voucherId: string, options?: RequestOptions): Promise<types.HotspotVoucherDetails> {
    return this.#transport.request({
      method: "GET",
      path: `/v1/sites/${segment(siteId)}/hotspot/vouchers/${segment(voucherId)}`,
      result: "json",
    }, options);
  }
}

export class InfoApi {
  readonly #transport: Transport;

  constructor(transport: Transport) {
    this.#transport = transport;
  }

  /** GET /v1/info */
  get(options?: RequestOptions): Promise<types.ApplicationInfo> {
    return this.#transport.request({
      method: "GET",
      path: `/v1/info`,
      result: "json",
    }, options);
  }
}

export interface NetworksListParams {
  filter?: string;
  limit?: number;
  offset?: number;
}

export interface NetworksDeleteParams {
  force?: boolean;
}

export class NetworksApi {
  readonly #transport: Transport;

  constructor(transport: Transport) {
    this.#transport = transport;
  }

  /** GET /v1/sites/{siteId}/networks */
  list(siteId: string, params: NetworksListParams = {}, options?: RequestOptions): Promise<types.NetworkOverviewPage> {
    return this.#transport.request({
      method: "GET",
      path: `/v1/sites/${segment(siteId)}/networks`,
      query: { "filter": params.filter, "limit": params.limit, "offset": params.offset },
      result: "json",
    }, options);
  }

  /** Yield every item, requesting further pages only when they are needed. */
  listAll(siteId: string, params: Omit<NetworksListParams, "offset"> = {}, options?: RequestOptions): AsyncGenerator<types.NetworkOverview, void, undefined> {
    return iterateOffset((cursor) => this.list(siteId, { ...params, limit: params.limit ?? 200, offset: cursor }, options), "totalCount");
  }

  /** POST /v1/sites/{siteId}/networks */
  create(siteId: string, body: types.CreateOrUpdateNetwork, options?: RequestOptions): Promise<types.NetworkDetails> {
    return this.#transport.request({
      method: "POST",
      path: `/v1/sites/${segment(siteId)}/networks`,
      body,
      result: "json",
    }, options);
  }

  /** DELETE /v1/sites/{siteId}/networks/{networkId} */
  delete_(networkId: string, siteId: string, params: NetworksDeleteParams = {}, options?: RequestOptions): Promise<void> {
    return this.#transport.request({
      method: "DELETE",
      path: `/v1/sites/${segment(siteId)}/networks/${segment(networkId)}`,
      query: { "force": params.force },
      result: "empty",
    }, options);
  }

  /** GET /v1/sites/{siteId}/networks/{networkId} */
  get(networkId: string, siteId: string, options?: RequestOptions): Promise<types.NetworkDetails> {
    return this.#transport.request({
      method: "GET",
      path: `/v1/sites/${segment(siteId)}/networks/${segment(networkId)}`,
      result: "json",
    }, options);
  }

  /** PUT /v1/sites/{siteId}/networks/{networkId} */
  update(networkId: string, siteId: string, body: types.CreateOrUpdateNetwork, options?: RequestOptions): Promise<types.NetworkDetails> {
    return this.#transport.request({
      method: "PUT",
      path: `/v1/sites/${segment(siteId)}/networks/${segment(networkId)}`,
      body,
      result: "json",
    }, options);
  }

  /** GET /v1/sites/{siteId}/networks/{networkId}/references */
  getReferences(networkId: string, siteId: string, options?: RequestOptions): Promise<types.NetworkReferences> {
    return this.#transport.request({
      method: "GET",
      path: `/v1/sites/${segment(siteId)}/networks/${segment(networkId)}/references`,
      result: "json",
    }, options);
  }
}

export interface PendingDevicesListParams {
  filter?: string;
  limit?: number;
  offset?: number;
}

export class PendingDevicesApi {
  readonly #transport: Transport;

  constructor(transport: Transport) {
    this.#transport = transport;
  }

  /** GET /v1/pending-devices */
  list(params: PendingDevicesListParams = {}, options?: RequestOptions): Promise<types.DevicePendingAdoptionPage> {
    return this.#transport.request({
      method: "GET",
      path: `/v1/pending-devices`,
      query: { "filter": params.filter, "limit": params.limit, "offset": params.offset },
      result: "json",
    }, options);
  }

  /** Yield every item, requesting further pages only when they are needed. */
  listAll(params: Omit<PendingDevicesListParams, "offset"> = {}, options?: RequestOptions): AsyncGenerator<types.DevicePendingAdoption, void, undefined> {
    return iterateOffset((cursor) => this.list({ ...params, limit: params.limit ?? 200, offset: cursor }, options), "totalCount");
  }
}

export interface RadiusListProfilesParams {
  filter?: string;
  limit?: number;
  offset?: number;
}

export class RadiusApi {
  readonly #transport: Transport;

  constructor(transport: Transport) {
    this.#transport = transport;
  }

  /** GET /v1/sites/{siteId}/radius/profiles */
  listProfiles(siteId: string, params: RadiusListProfilesParams = {}, options?: RequestOptions): Promise<types.RadiusProfileOverviewPage> {
    return this.#transport.request({
      method: "GET",
      path: `/v1/sites/${segment(siteId)}/radius/profiles`,
      query: { "filter": params.filter, "limit": params.limit, "offset": params.offset },
      result: "json",
    }, options);
  }

  /** Yield every item, requesting further pages only when they are needed. */
  listAllProfiles(siteId: string, params: Omit<RadiusListProfilesParams, "offset"> = {}, options?: RequestOptions): AsyncGenerator<types.RadiusProfileOverview, void, undefined> {
    return iterateOffset((cursor) => this.listProfiles(siteId, { ...params, limit: params.limit ?? 200, offset: cursor }, options), "totalCount");
  }
}

export interface SitesListParams {
  filter?: string;
  limit?: number;
  offset?: number;
}

export class SitesApi {
  readonly #transport: Transport;

  constructor(transport: Transport) {
    this.#transport = transport;
  }

  /** GET /v1/sites */
  list(params: SitesListParams = {}, options?: RequestOptions): Promise<types.SiteOverviewPage> {
    return this.#transport.request({
      method: "GET",
      path: `/v1/sites`,
      query: { "filter": params.filter, "limit": params.limit, "offset": params.offset },
      result: "json",
    }, options);
  }

  /** Yield every item, requesting further pages only when they are needed. */
  listAll(params: Omit<SitesListParams, "offset"> = {}, options?: RequestOptions): AsyncGenerator<types.SiteOverview, void, undefined> {
    return iterateOffset((cursor) => this.list({ ...params, limit: params.limit ?? 200, offset: cursor }, options), "totalCount");
  }
}

export interface SwitchingListLagsParams {
  filter?: string;
  limit?: number;
  offset?: number;
}

export interface SwitchingListMcLagDomainsParams {
  filter?: string;
  limit?: number;
  offset?: number;
}

export interface SwitchingListSwitchStacksParams {
  filter?: string;
  limit?: number;
  offset?: number;
}

export class SwitchingApi {
  readonly #transport: Transport;

  constructor(transport: Transport) {
    this.#transport = transport;
  }

  /** GET /v1/sites/{siteId}/switching/lags */
  listLags(siteId: string, params: SwitchingListLagsParams = {}, options?: RequestOptions): Promise<types.LagPage> {
    return this.#transport.request({
      method: "GET",
      path: `/v1/sites/${segment(siteId)}/switching/lags`,
      query: { "filter": params.filter, "limit": params.limit, "offset": params.offset },
      result: "json",
    }, options);
  }

  /** Yield every item, requesting further pages only when they are needed. */
  listAllLags(siteId: string, params: Omit<SwitchingListLagsParams, "offset"> = {}, options?: RequestOptions): AsyncGenerator<types.LagDetails, void, undefined> {
    return iterateOffset((cursor) => this.listLags(siteId, { ...params, limit: params.limit ?? 200, offset: cursor }, options), "totalCount");
  }

  /** GET /v1/sites/{siteId}/switching/lags/{lagId} */
  getLag(lagId: string, siteId: string, options?: RequestOptions): Promise<types.LagDetails> {
    return this.#transport.request({
      method: "GET",
      path: `/v1/sites/${segment(siteId)}/switching/lags/${segment(lagId)}`,
      result: "json",
    }, options);
  }

  /** GET /v1/sites/{siteId}/switching/mc-lag-domains */
  listMcLagDomains(siteId: string, params: SwitchingListMcLagDomainsParams = {}, options?: RequestOptions): Promise<types.McLagDomainDtoPage> {
    return this.#transport.request({
      method: "GET",
      path: `/v1/sites/${segment(siteId)}/switching/mc-lag-domains`,
      query: { "filter": params.filter, "limit": params.limit, "offset": params.offset },
      result: "json",
    }, options);
  }

  /** Yield every item, requesting further pages only when they are needed. */
  listAllMcLagDomains(siteId: string, params: Omit<SwitchingListMcLagDomainsParams, "offset"> = {}, options?: RequestOptions): AsyncGenerator<types.McLagDomain, void, undefined> {
    return iterateOffset((cursor) => this.listMcLagDomains(siteId, { ...params, limit: params.limit ?? 200, offset: cursor }, options), "totalCount");
  }

  /** GET /v1/sites/{siteId}/switching/mc-lag-domains/{mcLagDomainId} */
  getMcLagDomain(mcLagDomainId: string, siteId: string, options?: RequestOptions): Promise<types.McLagDomain> {
    return this.#transport.request({
      method: "GET",
      path: `/v1/sites/${segment(siteId)}/switching/mc-lag-domains/${segment(mcLagDomainId)}`,
      result: "json",
    }, options);
  }

  /** GET /v1/sites/{siteId}/switching/switch-stacks */
  listSwitchStacks(siteId: string, params: SwitchingListSwitchStacksParams = {}, options?: RequestOptions): Promise<types.SwitchStackDtoPage> {
    return this.#transport.request({
      method: "GET",
      path: `/v1/sites/${segment(siteId)}/switching/switch-stacks`,
      query: { "filter": params.filter, "limit": params.limit, "offset": params.offset },
      result: "json",
    }, options);
  }

  /** Yield every item, requesting further pages only when they are needed. */
  listAllSwitchStacks(siteId: string, params: Omit<SwitchingListSwitchStacksParams, "offset"> = {}, options?: RequestOptions): AsyncGenerator<types.SwitchStack, void, undefined> {
    return iterateOffset((cursor) => this.listSwitchStacks(siteId, { ...params, limit: params.limit ?? 200, offset: cursor }, options), "totalCount");
  }

  /** GET /v1/sites/{siteId}/switching/switch-stacks/{switchStackId} */
  getSwitchStack(siteId: string, switchStackId: string, options?: RequestOptions): Promise<types.SwitchStack> {
    return this.#transport.request({
      method: "GET",
      path: `/v1/sites/${segment(siteId)}/switching/switch-stacks/${segment(switchStackId)}`,
      result: "json",
    }, options);
  }
}

export interface TrafficMatchingListsListParams {
  filter?: string;
  limit?: number;
  offset?: number;
}

export class TrafficMatchingListsApi {
  readonly #transport: Transport;

  constructor(transport: Transport) {
    this.#transport = transport;
  }

  /** GET /v1/sites/{siteId}/traffic-matching-lists */
  list(siteId: string, params: TrafficMatchingListsListParams = {}, options?: RequestOptions): Promise<types.TrafficMatchingListsPage> {
    return this.#transport.request({
      method: "GET",
      path: `/v1/sites/${segment(siteId)}/traffic-matching-lists`,
      query: { "filter": params.filter, "limit": params.limit, "offset": params.offset },
      result: "json",
    }, options);
  }

  /** Yield every item, requesting further pages only when they are needed. */
  listAll(siteId: string, params: Omit<TrafficMatchingListsListParams, "offset"> = {}, options?: RequestOptions): AsyncGenerator<types.TrafficMatchingList, void, undefined> {
    return iterateOffset((cursor) => this.list(siteId, { ...params, limit: params.limit ?? 200, offset: cursor }, options), "totalCount");
  }

  /** POST /v1/sites/{siteId}/traffic-matching-lists */
  create(siteId: string, body: types.CreateOrUpdateTrafficMatchingList, options?: RequestOptions): Promise<types.TrafficMatchingList> {
    return this.#transport.request({
      method: "POST",
      path: `/v1/sites/${segment(siteId)}/traffic-matching-lists`,
      body,
      result: "json",
    }, options);
  }

  /** DELETE /v1/sites/{siteId}/traffic-matching-lists/{trafficMatchingListId} */
  delete_(siteId: string, trafficMatchingListId: string, options?: RequestOptions): Promise<void> {
    return this.#transport.request({
      method: "DELETE",
      path: `/v1/sites/${segment(siteId)}/traffic-matching-lists/${segment(trafficMatchingListId)}`,
      result: "empty",
    }, options);
  }

  /** GET /v1/sites/{siteId}/traffic-matching-lists/{trafficMatchingListId} */
  get(siteId: string, trafficMatchingListId: string, options?: RequestOptions): Promise<types.TrafficMatchingList> {
    return this.#transport.request({
      method: "GET",
      path: `/v1/sites/${segment(siteId)}/traffic-matching-lists/${segment(trafficMatchingListId)}`,
      result: "json",
    }, options);
  }

  /** PUT /v1/sites/{siteId}/traffic-matching-lists/{trafficMatchingListId} */
  update(siteId: string, trafficMatchingListId: string, body: types.CreateOrUpdateTrafficMatchingList, options?: RequestOptions): Promise<types.TrafficMatchingList> {
    return this.#transport.request({
      method: "PUT",
      path: `/v1/sites/${segment(siteId)}/traffic-matching-lists/${segment(trafficMatchingListId)}`,
      body,
      result: "json",
    }, options);
  }
}

export interface VpnListServersParams {
  filter?: string;
  limit?: number;
  offset?: number;
}

export interface VpnListSiteToSiteTunnelsParams {
  filter?: string;
  limit?: number;
  offset?: number;
}

export class VpnApi {
  readonly #transport: Transport;

  constructor(transport: Transport) {
    this.#transport = transport;
  }

  /** GET /v1/sites/{siteId}/vpn/servers */
  listServers(siteId: string, params: VpnListServersParams = {}, options?: RequestOptions): Promise<types.VpnServerOverviewPage> {
    return this.#transport.request({
      method: "GET",
      path: `/v1/sites/${segment(siteId)}/vpn/servers`,
      query: { "filter": params.filter, "limit": params.limit, "offset": params.offset },
      result: "json",
    }, options);
  }

  /** Yield every item, requesting further pages only when they are needed. */
  listAllServers(siteId: string, params: Omit<VpnListServersParams, "offset"> = {}, options?: RequestOptions): AsyncGenerator<types.VpnServerOverview, void, undefined> {
    return iterateOffset((cursor) => this.listServers(siteId, { ...params, limit: params.limit ?? 200, offset: cursor }, options), "totalCount");
  }

  /** GET /v1/sites/{siteId}/vpn/site-to-site-tunnels */
  listSiteToSiteTunnels(siteId: string, params: VpnListSiteToSiteTunnelsParams = {}, options?: RequestOptions): Promise<types.SiteToSiteVpnTunnelOverviewPage> {
    return this.#transport.request({
      method: "GET",
      path: `/v1/sites/${segment(siteId)}/vpn/site-to-site-tunnels`,
      query: { "filter": params.filter, "limit": params.limit, "offset": params.offset },
      result: "json",
    }, options);
  }

  /** Yield every item, requesting further pages only when they are needed. */
  listAllSiteToSiteTunnels(siteId: string, params: Omit<VpnListSiteToSiteTunnelsParams, "offset"> = {}, options?: RequestOptions): AsyncGenerator<types.SiteToSiteVpnTunnelOverview, void, undefined> {
    return iterateOffset((cursor) => this.listSiteToSiteTunnels(siteId, { ...params, limit: params.limit ?? 200, offset: cursor }, options), "totalCount");
  }
}

export interface WansListParams {
  limit?: number;
  offset?: number;
}

export class WansApi {
  readonly #transport: Transport;

  constructor(transport: Transport) {
    this.#transport = transport;
  }

  /** GET /v1/sites/{siteId}/wans */
  list(siteId: string, params: WansListParams = {}, options?: RequestOptions): Promise<types.WanOverviewPage> {
    return this.#transport.request({
      method: "GET",
      path: `/v1/sites/${segment(siteId)}/wans`,
      query: { "limit": params.limit, "offset": params.offset },
      result: "json",
    }, options);
  }

  /** Yield every item, requesting further pages only when they are needed. */
  listAll(siteId: string, params: Omit<WansListParams, "offset"> = {}, options?: RequestOptions): AsyncGenerator<types.WanOverview, void, undefined> {
    return iterateOffset((cursor) => this.list(siteId, { ...params, limit: params.limit ?? 200, offset: cursor }, options), "totalCount");
  }
}

export interface WifiListBroadcastsParams {
  filter?: string;
  limit?: number;
  offset?: number;
}

export interface WifiDeleteBroadcastParams {
  force?: boolean;
}

export class WifiApi {
  readonly #transport: Transport;

  constructor(transport: Transport) {
    this.#transport = transport;
  }

  /** GET /v1/sites/{siteId}/wifi/broadcasts */
  listBroadcasts(siteId: string, params: WifiListBroadcastsParams = {}, options?: RequestOptions): Promise<types.WifiBroadcastPage> {
    return this.#transport.request({
      method: "GET",
      path: `/v1/sites/${segment(siteId)}/wifi/broadcasts`,
      query: { "filter": params.filter, "limit": params.limit, "offset": params.offset },
      result: "json",
    }, options);
  }

  /** Yield every item, requesting further pages only when they are needed. */
  listAllBroadcasts(siteId: string, params: Omit<WifiListBroadcastsParams, "offset"> = {}, options?: RequestOptions): AsyncGenerator<types.WifiBroadcastOverview, void, undefined> {
    return iterateOffset((cursor) => this.listBroadcasts(siteId, { ...params, limit: params.limit ?? 200, offset: cursor }, options), "totalCount");
  }

  /** POST /v1/sites/{siteId}/wifi/broadcasts */
  createBroadcast(siteId: string, body: types.WifiBroadcastCreateOrUpdate, options?: RequestOptions): Promise<types.WifiBroadcastDetails> {
    return this.#transport.request({
      method: "POST",
      path: `/v1/sites/${segment(siteId)}/wifi/broadcasts`,
      body,
      result: "json",
    }, options);
  }

  /** DELETE /v1/sites/{siteId}/wifi/broadcasts/{wifiBroadcastId} */
  deleteBroadcast(siteId: string, wifiBroadcastId: string, params: WifiDeleteBroadcastParams = {}, options?: RequestOptions): Promise<void> {
    return this.#transport.request({
      method: "DELETE",
      path: `/v1/sites/${segment(siteId)}/wifi/broadcasts/${segment(wifiBroadcastId)}`,
      query: { "force": params.force },
      result: "empty",
    }, options);
  }

  /** GET /v1/sites/{siteId}/wifi/broadcasts/{wifiBroadcastId} */
  getBroadcast(siteId: string, wifiBroadcastId: string, options?: RequestOptions): Promise<types.WifiBroadcastDetails> {
    return this.#transport.request({
      method: "GET",
      path: `/v1/sites/${segment(siteId)}/wifi/broadcasts/${segment(wifiBroadcastId)}`,
      result: "json",
    }, options);
  }

  /** PUT /v1/sites/{siteId}/wifi/broadcasts/{wifiBroadcastId} */
  updateBroadcast(siteId: string, wifiBroadcastId: string, body: types.WifiBroadcastCreateOrUpdate, options?: RequestOptions): Promise<types.WifiBroadcastDetails> {
    return this.#transport.request({
      method: "PUT",
      path: `/v1/sites/${segment(siteId)}/wifi/broadcasts/${segment(wifiBroadcastId)}`,
      body,
      result: "json",
    }, options);
  }
}

/** Every documented Network operation, grouped by resource. */
export class NetworkApi {
  readonly aclRules: AclRulesApi;
  readonly clients: ClientsApi;
  readonly countries: CountriesApi;
  readonly deviceTags: DeviceTagsApi;
  readonly devices: DevicesApi;
  readonly dns: DnsApi;
  readonly dpi: DpiApi;
  readonly firewall: FirewallApi;
  readonly hotspot: HotspotApi;
  readonly info: InfoApi;
  readonly networks: NetworksApi;
  readonly pendingDevices: PendingDevicesApi;
  readonly radius: RadiusApi;
  readonly sites: SitesApi;
  readonly switching: SwitchingApi;
  readonly trafficMatchingLists: TrafficMatchingListsApi;
  readonly vpn: VpnApi;
  readonly wans: WansApi;
  readonly wifi: WifiApi;

  constructor(transport: Transport) {
    this.aclRules = new AclRulesApi(transport);
    this.clients = new ClientsApi(transport);
    this.countries = new CountriesApi(transport);
    this.deviceTags = new DeviceTagsApi(transport);
    this.devices = new DevicesApi(transport);
    this.dns = new DnsApi(transport);
    this.dpi = new DpiApi(transport);
    this.firewall = new FirewallApi(transport);
    this.hotspot = new HotspotApi(transport);
    this.info = new InfoApi(transport);
    this.networks = new NetworksApi(transport);
    this.pendingDevices = new PendingDevicesApi(transport);
    this.radius = new RadiusApi(transport);
    this.sites = new SitesApi(transport);
    this.switching = new SwitchingApi(transport);
    this.trafficMatchingLists = new TrafficMatchingListsApi(transport);
    this.vpn = new VpnApi(transport);
    this.wans = new WansApi(transport);
    this.wifi = new WifiApi(transport);
  }
}

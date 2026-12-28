// Code generated from the official UniFi Site Manager API v1.0.0. DO NOT EDIT.

import { iterateToken, segment } from "../../core/index.js";
import type { RequestOptions, Transport } from "../../core/index.js";
import type * as types from "./types.js";

export interface DevicesListParams {
  hostIds?: Array<string>;
  nextToken?: string;
  pageSize?: string;
  time?: string;
}

export class DevicesApi {
  readonly #transport: Transport;

  constructor(transport: Transport) {
    this.#transport = transport;
  }

  /** GET /v1/devices */
  list(params: DevicesListParams = {}, options?: RequestOptions): Promise<types.HostDevicesPage> {
    return this.#transport.request({
      method: "GET",
      path: `/v1/devices`,
      query: { "hostIds[]": params.hostIds, "nextToken": params.nextToken, "pageSize": params.pageSize, "time": params.time },
      result: "json",
    }, options);
  }

  /** Yield every item, requesting further pages only when they are needed. */
  listAll(params: Omit<DevicesListParams, "nextToken"> = {}, options?: RequestOptions): AsyncGenerator<types.HostDevices, void, undefined> {
    return iterateToken((cursor) => this.list({ ...params, nextToken: cursor }, options));
  }
}

export interface HostsListParams {
  nextToken?: string;
  pageSize?: string;
}

export class HostsApi {
  readonly #transport: Transport;

  constructor(transport: Transport) {
    this.#transport = transport;
  }

  /** GET /v1/hosts */
  list(params: HostsListParams = {}, options?: RequestOptions): Promise<types.HostPage> {
    return this.#transport.request({
      method: "GET",
      path: `/v1/hosts`,
      query: { "nextToken": params.nextToken, "pageSize": params.pageSize },
      result: "json",
    }, options);
  }

  /** Yield every item, requesting further pages only when they are needed. */
  listAll(params: Omit<HostsListParams, "nextToken"> = {}, options?: RequestOptions): AsyncGenerator<types.Host, void, undefined> {
    return iterateToken((cursor) => this.list({ ...params, nextToken: cursor }, options));
  }

  /** GET /v1/hosts/{id} */
  get(id: string, options?: RequestOptions): Promise<types.HostResponse> {
    return this.#transport.request({
      method: "GET",
      path: `/v1/hosts/${segment(id)}`,
      result: "json",
    }, options);
  }
}

export interface IspMetricsGetParams {
  beginTimestamp?: string;
  duration?: string;
  endTimestamp?: string;
}

export class IspMetricsApi {
  readonly #transport: Transport;

  constructor(transport: Transport) {
    this.#transport = transport;
  }

  /** GET /v1/isp-metrics/{type} */
  get(type: string, params: IspMetricsGetParams = {}, options?: RequestOptions): Promise<types.IspMetricsResponse> {
    return this.#transport.request({
      method: "GET",
      path: `/v1/isp-metrics/${segment(type)}`,
      query: { "beginTimestamp": params.beginTimestamp, "duration": params.duration, "endTimestamp": params.endTimestamp },
      result: "json",
    }, options);
  }

  /** POST /v1/isp-metrics/{type}/query */
  query(type: string, body?: types.IspMetricsQuery, options?: RequestOptions): Promise<types.IspMetricsQueryResponse> {
    return this.#transport.request({
      method: "POST",
      path: `/v1/isp-metrics/${segment(type)}/query`,
      body,
      result: "json",
    }, options);
  }
}

export class SdWanConfigsApi {
  readonly #transport: Transport;

  constructor(transport: Transport) {
    this.#transport = transport;
  }

  /** GET /v1/sd-wan-configs */
  list(options?: RequestOptions): Promise<types.SdWanConfigListResponse> {
    return this.#transport.request({
      method: "GET",
      path: `/v1/sd-wan-configs`,
      result: "json",
    }, options);
  }

  /** GET /v1/sd-wan-configs/{id} */
  get(id: string, options?: RequestOptions): Promise<types.SdWanConfigResponse> {
    return this.#transport.request({
      method: "GET",
      path: `/v1/sd-wan-configs/${segment(id)}`,
      result: "json",
    }, options);
  }

  /** GET /v1/sd-wan-configs/{id}/status */
  getStatus(id: string, options?: RequestOptions): Promise<types.SdWanConfigStatusResponse> {
    return this.#transport.request({
      method: "GET",
      path: `/v1/sd-wan-configs/${segment(id)}/status`,
      result: "json",
    }, options);
  }
}

export interface SitesListParams {
  nextToken?: string;
  pageSize?: string;
}

export class SitesApi {
  readonly #transport: Transport;

  constructor(transport: Transport) {
    this.#transport = transport;
  }

  /** GET /v1/sites */
  list(params: SitesListParams = {}, options?: RequestOptions): Promise<types.SitePage> {
    return this.#transport.request({
      method: "GET",
      path: `/v1/sites`,
      query: { "nextToken": params.nextToken, "pageSize": params.pageSize },
      result: "json",
    }, options);
  }

  /** Yield every item, requesting further pages only when they are needed. */
  listAll(params: Omit<SitesListParams, "nextToken"> = {}, options?: RequestOptions): AsyncGenerator<types.Site, void, undefined> {
    return iterateToken((cursor) => this.list({ ...params, nextToken: cursor }, options));
  }
}

export class WhoamiApi {
  readonly #transport: Transport;

  constructor(transport: Transport) {
    this.#transport = transport;
  }

  /** GET /v1/whoami */
  get(options?: RequestOptions): Promise<types.WhoamiResponse> {
    return this.#transport.request({
      method: "GET",
      path: `/v1/whoami`,
      result: "json",
    }, options);
  }
}

/** Every documented Site Manager operation, grouped by resource. */
export class SiteManagerApi {
  readonly devices: DevicesApi;
  readonly hosts: HostsApi;
  readonly ispMetrics: IspMetricsApi;
  readonly sdWanConfigs: SdWanConfigsApi;
  readonly sites: SitesApi;
  readonly whoami: WhoamiApi;

  constructor(transport: Transport) {
    this.devices = new DevicesApi(transport);
    this.hosts = new HostsApi(transport);
    this.ispMetrics = new IspMetricsApi(transport);
    this.sdWanConfigs = new SdWanConfigsApi(transport);
    this.sites = new SitesApi(transport);
    this.whoami = new WhoamiApi(transport);
  }
}

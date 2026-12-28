// Code generated from the official UniFi InnerSpace API v1.3.23. DO NOT EDIT.

import { segment } from "../../core/index.js";
import type { Download, RequestOptions, Transport } from "../../core/index.js";
import type * as types from "./types.js";

export interface AccessPointsListParams {
  siteId?: string;
}

export class AccessPointsApi {
  readonly #transport: Transport;

  constructor(transport: Transport) {
    this.#transport = transport;
  }

  /** GET /v1/access_points */
  list(params: AccessPointsListParams = {}, options?: RequestOptions): Promise<types.AccessPointList> {
    return this.#transport.request({
      method: "GET",
      path: `/v1/access_points`,
      query: { "siteId": params.siteId },
      result: "json",
    }, options);
  }
}

export class AssetsApi {
  readonly #transport: Transport;

  constructor(transport: Transport) {
    this.#transport = transport;
  }

  /** GET /v1/assets/{planId}/{filename} */
  get(filename: string, planId: string, options?: RequestOptions): Promise<Download> {
    return this.#transport.request({
      method: "GET",
      path: `/v1/assets/${segment(planId)}/${segment(filename)}`,
      result: "bytes",
    }, options);
  }
}

export interface FloorPlansListParams {
  siteId?: string;
}

export class FloorPlansApi {
  readonly #transport: Transport;

  constructor(transport: Transport) {
    this.#transport = transport;
  }

  /** GET /v1/floor_plans */
  list(params: FloorPlansListParams = {}, options?: RequestOptions): Promise<types.FloorPlanList> {
    return this.#transport.request({
      method: "GET",
      path: `/v1/floor_plans`,
      query: { "siteId": params.siteId },
      result: "json",
    }, options);
  }
}

export interface InventoryGetParams {
  siteId?: string;
}

export class InventoryApi {
  readonly #transport: Transport;

  constructor(transport: Transport) {
    this.#transport = transport;
  }

  /** GET /v1/inventory */
  get(params: InventoryGetParams = {}, options?: RequestOptions): Promise<types.Inventory> {
    return this.#transport.request({
      method: "GET",
      path: `/v1/inventory`,
      query: { "siteId": params.siteId },
      result: "json",
    }, options);
  }
}

export interface ProjectGetParams {
  mode?: types.GetProjectMode;
}

export class ProjectApi {
  readonly #transport: Transport;

  constructor(transport: Transport) {
    this.#transport = transport;
  }

  /** GET /v1/project */
  get(params: ProjectGetParams = {}, options?: RequestOptions): Promise<types.ProjectResponse> {
    return this.#transport.request({
      method: "GET",
      path: `/v1/project`,
      query: { "mode": params.mode },
      result: "json",
    }, options);
  }
}

export interface SwitchesListParams {
  siteId?: string;
}

export class SwitchesApi {
  readonly #transport: Transport;

  constructor(transport: Transport) {
    this.#transport = transport;
  }

  /** GET /v1/switches */
  list(params: SwitchesListParams = {}, options?: RequestOptions): Promise<types.SwitchList> {
    return this.#transport.request({
      method: "GET",
      path: `/v1/switches`,
      query: { "siteId": params.siteId },
      result: "json",
    }, options);
  }
}

/** Every documented InnerSpace operation, grouped by resource. */
export class InnerspaceApi {
  readonly accessPoints: AccessPointsApi;
  readonly assets: AssetsApi;
  readonly floorPlans: FloorPlansApi;
  readonly inventory: InventoryApi;
  readonly project: ProjectApi;
  readonly switches: SwitchesApi;

  constructor(transport: Transport) {
    this.accessPoints = new AccessPointsApi(transport);
    this.assets = new AssetsApi(transport);
    this.floorPlans = new FloorPlansApi(transport);
    this.inventory = new InventoryApi(transport);
    this.project = new ProjectApi(transport);
    this.switches = new SwitchesApi(transport);
  }
}

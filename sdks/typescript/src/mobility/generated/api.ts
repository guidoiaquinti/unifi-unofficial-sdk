// Code generated from the official UniFi Mobility API v1.0.0. DO NOT EDIT.

import { iterateOffset, segment } from "../../core/index.js";
import type { RequestOptions, Transport } from "../../core/index.js";
import type * as types from "./types.js";

export class AdminsApi {
  readonly #transport: Transport;

  constructor(transport: Transport) {
    this.#transport = transport;
  }

  /** GET /v1/mobility/workspaces/{workspaceID}/admins */
  list(workspaceId: string, options?: RequestOptions): Promise<types.AdminListResponse> {
    return this.#transport.request({
      method: "GET",
      path: `/v1/mobility/workspaces/${segment(workspaceId)}/admins`,
      result: "json",
    }, options);
  }
}

export interface DevicesListParams {
  limit?: number;
  offset?: number;
}

export interface DevicesListClientsParams {
  limit?: number;
  offset?: number;
}

export class DevicesApi {
  readonly #transport: Transport;

  constructor(transport: Transport) {
    this.#transport = transport;
  }

  /** GET /v1/mobility/workspaces/{workspaceID}/devices */
  list(workspaceId: string, params: DevicesListParams = {}, options?: RequestOptions): Promise<types.DeviceListResponse> {
    return this.#transport.request({
      method: "GET",
      path: `/v1/mobility/workspaces/${segment(workspaceId)}/devices`,
      query: { "limit": params.limit, "offset": params.offset },
      result: "json",
    }, options);
  }

  /** Yield every item, requesting further pages only when they are needed. */
  listAll(workspaceId: string, params: Omit<DevicesListParams, "offset"> = {}, options?: RequestOptions): AsyncGenerator<types.DeviceSummary, void, undefined> {
    return iterateOffset((cursor) => this.list(workspaceId, { ...params, limit: params.limit ?? 200, offset: cursor }, options), "total");
  }

  /** GET /v1/mobility/workspaces/{workspaceID}/devices/{deviceID} */
  get(deviceId: string, workspaceId: string, options?: RequestOptions): Promise<types.DeviceDetailResponse> {
    return this.#transport.request({
      method: "GET",
      path: `/v1/mobility/workspaces/${segment(workspaceId)}/devices/${segment(deviceId)}`,
      result: "json",
    }, options);
  }

  /** PUT /v1/mobility/workspaces/{workspaceID}/devices/{deviceID} */
  updateName(deviceId: string, workspaceId: string, body: types.UpdateDeviceNameReq, options?: RequestOptions): Promise<void> {
    return this.#transport.request({
      method: "PUT",
      path: `/v1/mobility/workspaces/${segment(workspaceId)}/devices/${segment(deviceId)}`,
      body,
      result: "empty",
    }, options);
  }

  /** GET /v1/mobility/workspaces/{workspaceID}/devices/{deviceID}/clients */
  listClients(deviceId: string, workspaceId: string, params: DevicesListClientsParams = {}, options?: RequestOptions): Promise<types.DeviceClientListResponse> {
    return this.#transport.request({
      method: "GET",
      path: `/v1/mobility/workspaces/${segment(workspaceId)}/devices/${segment(deviceId)}/clients`,
      query: { "limit": params.limit, "offset": params.offset },
      result: "json",
    }, options);
  }

  /** Yield every item, requesting further pages only when they are needed. */
  listAllClients(deviceId: string, workspaceId: string, params: Omit<DevicesListClientsParams, "offset"> = {}, options?: RequestOptions): AsyncGenerator<types.DeviceClient, void, undefined> {
    return iterateOffset((cursor) => this.listClients(deviceId, workspaceId, { ...params, limit: params.limit ?? 200, offset: cursor }, options), "total");
  }

  /** PUT /v1/mobility/workspaces/{workspaceID}/devices/{deviceID}/network */
  updateNetwork(deviceId: string, workspaceId: string, body: types.UpdateNetworkReq, options?: RequestOptions): Promise<void> {
    return this.#transport.request({
      method: "PUT",
      path: `/v1/mobility/workspaces/${segment(workspaceId)}/devices/${segment(deviceId)}/network`,
      body,
      result: "empty",
    }, options);
  }

  /** PUT /v1/mobility/workspaces/{workspaceID}/devices/{deviceID}/wireless */
  updateWireless(deviceId: string, workspaceId: string, body: types.UpdateWirelessReq, options?: RequestOptions): Promise<void> {
    return this.#transport.request({
      method: "PUT",
      path: `/v1/mobility/workspaces/${segment(workspaceId)}/devices/${segment(deviceId)}/wireless`,
      body,
      result: "empty",
    }, options);
  }
}

export class WorkspacesApi {
  readonly #transport: Transport;

  constructor(transport: Transport) {
    this.#transport = transport;
  }

  /** GET /v1/mobility/workspaces */
  list(options?: RequestOptions): Promise<types.WorkspaceListResponse> {
    return this.#transport.request({
      method: "GET",
      path: `/v1/mobility/workspaces`,
      result: "json",
    }, options);
  }
}

/** Every documented Mobility operation, grouped by resource. */
export class MobilityApi {
  readonly admins: AdminsApi;
  readonly devices: DevicesApi;
  readonly workspaces: WorkspacesApi;

  constructor(transport: Transport) {
    this.admins = new AdminsApi(transport);
    this.devices = new DevicesApi(transport);
    this.workspaces = new WorkspacesApi(transport);
  }
}

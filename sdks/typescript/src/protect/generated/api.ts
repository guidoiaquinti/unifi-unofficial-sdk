// Code generated from the official UniFi Protect API v7.4.119. DO NOT EDIT.

import { segment } from "../../core/index.js";
import type { Download, RequestOptions, Transport, Upload } from "../../core/index.js";
import { openStream, type StreamOptions } from "../../core/stream.js";
import type * as types from "./types.js";

export class AlarmHubsApi {
  readonly #transport: Transport;

  constructor(transport: Transport) {
    this.#transport = transport;
  }

  /** GET /v1/alarm-hubs */
  list(options?: RequestOptions): Promise<Array<types.LinkStation>> {
    return this.#transport.request({
      method: "GET",
      path: `/v1/alarm-hubs`,
      result: "json",
    }, options);
  }

  /** GET /v1/alarm-hubs/{id} */
  get(id: string, options?: RequestOptions): Promise<types.LinkStation> {
    return this.#transport.request({
      method: "GET",
      path: `/v1/alarm-hubs/${segment(id)}`,
      result: "json",
    }, options);
  }

  /** PATCH /v1/alarm-hubs/{id} */
  patch(id: string, body: types.AlarmHubsPatchRequest, options?: RequestOptions): Promise<types.LinkStation> {
    return this.#transport.request({
      method: "PATCH",
      path: `/v1/alarm-hubs/${segment(id)}`,
      body,
      result: "json",
    }, options);
  }

  /** POST /v1/alarm-hubs/{id}/outputs/{outputId}/trigger */
  triggerOutput(id: string, outputId: number, body?: types.AlarmHubsTriggerOutputRequest, options?: RequestOptions): Promise<void> {
    return this.#transport.request({
      method: "POST",
      path: `/v1/alarm-hubs/${segment(id)}/outputs/${segment(outputId)}/trigger`,
      body,
      result: "empty",
    }, options);
  }
}

export class AlarmManagerApi {
  readonly #transport: Transport;

  constructor(transport: Transport) {
    this.#transport = transport;
  }

  /** POST /v1/alarm-manager/webhook/{id} */
  triggerWebhook(id: string, options?: RequestOptions): Promise<void> {
    return this.#transport.request({
      method: "POST",
      path: `/v1/alarm-manager/webhook/${segment(id)}`,
      result: "empty",
    }, options);
  }
}

export class ArmProfilesApi {
  readonly #transport: Transport;

  constructor(transport: Transport) {
    this.#transport = transport;
  }

  /** GET /v1/arm-profiles */
  list(options?: RequestOptions): Promise<Array<types.ArmProfile>> {
    return this.#transport.request({
      method: "GET",
      path: `/v1/arm-profiles`,
      result: "json",
    }, options);
  }

  /** POST /v1/arm-profiles */
  create(body: types.ArmProfilesCreateRequest, options?: RequestOptions): Promise<types.ArmProfile> {
    return this.#transport.request({
      method: "POST",
      path: `/v1/arm-profiles`,
      body,
      result: "json",
    }, options);
  }

  /** POST /v1/arm-profiles/disable */
  disable(options?: RequestOptions): Promise<void> {
    return this.#transport.request({
      method: "POST",
      path: `/v1/arm-profiles/disable`,
      result: "empty",
    }, options);
  }

  /** POST /v1/arm-profiles/enable */
  enable(options?: RequestOptions): Promise<void> {
    return this.#transport.request({
      method: "POST",
      path: `/v1/arm-profiles/enable`,
      result: "empty",
    }, options);
  }

  /** PATCH /v1/arm-profiles/settings */
  patchSettings(body: types.ArmProfilesPatchSettingsRequest, options?: RequestOptions): Promise<void> {
    return this.#transport.request({
      method: "PATCH",
      path: `/v1/arm-profiles/settings`,
      body,
      result: "empty",
    }, options);
  }

  /** DELETE /v1/arm-profiles/{id} */
  delete_(id: string, options?: RequestOptions): Promise<void> {
    return this.#transport.request({
      method: "DELETE",
      path: `/v1/arm-profiles/${segment(id)}`,
      result: "empty",
    }, options);
  }

  /** PATCH /v1/arm-profiles/{id} */
  patch(id: string, body: types.ArmProfilesPatchRequest, options?: RequestOptions): Promise<types.ArmProfile> {
    return this.#transport.request({
      method: "PATCH",
      path: `/v1/arm-profiles/${segment(id)}`,
      body,
      result: "json",
    }, options);
  }
}

export class BridgesApi {
  readonly #transport: Transport;

  constructor(transport: Transport) {
    this.#transport = transport;
  }

  /** GET /v1/bridges */
  list(options?: RequestOptions): Promise<Array<types.Bridge>> {
    return this.#transport.request({
      method: "GET",
      path: `/v1/bridges`,
      result: "json",
    }, options);
  }

  /** GET /v1/bridges/{id} */
  get(id: string, options?: RequestOptions): Promise<types.Bridge> {
    return this.#transport.request({
      method: "GET",
      path: `/v1/bridges/${segment(id)}`,
      result: "json",
    }, options);
  }

  /** PATCH /v1/bridges/{id} */
  patch(id: string, body: types.BridgesPatchRequest, options?: RequestOptions): Promise<types.Bridge> {
    return this.#transport.request({
      method: "PATCH",
      path: `/v1/bridges/${segment(id)}`,
      body,
      result: "json",
    }, options);
  }
}

export interface CamerasDeleteRtspsStreamParams {
  qualities: Array<types.ChannelQuality>;
}

export interface CamerasGetSnapshotParams {
  channel?: types.SnapshotChannel;
  highQuality?: types.ForceHighQuality;
}

export class CamerasApi {
  readonly #transport: Transport;

  constructor(transport: Transport) {
    this.#transport = transport;
  }

  /** GET /v1/cameras */
  list(options?: RequestOptions): Promise<Array<types.Camera>> {
    return this.#transport.request({
      method: "GET",
      path: `/v1/cameras`,
      result: "json",
    }, options);
  }

  /** GET /v1/cameras/{id} */
  get(id: string, options?: RequestOptions): Promise<types.Camera> {
    return this.#transport.request({
      method: "GET",
      path: `/v1/cameras/${segment(id)}`,
      result: "json",
    }, options);
  }

  /** PATCH /v1/cameras/{id} */
  patch(id: string, body: types.CamerasPatchRequest, options?: RequestOptions): Promise<types.Camera> {
    return this.#transport.request({
      method: "PATCH",
      path: `/v1/cameras/${segment(id)}`,
      body,
      result: "json",
    }, options);
  }

  /** POST /v1/cameras/{id}/disable-mic-permanently */
  disableMicPermanently(id: string, options?: RequestOptions): Promise<types.Camera> {
    return this.#transport.request({
      method: "POST",
      path: `/v1/cameras/${segment(id)}/disable-mic-permanently`,
      result: "json",
    }, options);
  }

  /** POST /v1/cameras/{id}/ptz/goto/{slot} */
  ptzGoto(id: string, slot: string, options?: RequestOptions): Promise<void> {
    return this.#transport.request({
      method: "POST",
      path: `/v1/cameras/${segment(id)}/ptz/goto/${segment(slot)}`,
      result: "empty",
    }, options);
  }

  /** POST /v1/cameras/{id}/ptz/patrol/start/{slot} */
  ptzPatrolStart(id: string, slot: string, options?: RequestOptions): Promise<void> {
    return this.#transport.request({
      method: "POST",
      path: `/v1/cameras/${segment(id)}/ptz/patrol/start/${segment(slot)}`,
      result: "empty",
    }, options);
  }

  /** POST /v1/cameras/{id}/ptz/patrol/stop */
  ptzPatrolStop(id: string, options?: RequestOptions): Promise<void> {
    return this.#transport.request({
      method: "POST",
      path: `/v1/cameras/${segment(id)}/ptz/patrol/stop`,
      result: "empty",
    }, options);
  }

  /** DELETE /v1/cameras/{id}/rtsps-stream */
  deleteRtspsStream(id: string, params: CamerasDeleteRtspsStreamParams, options?: RequestOptions): Promise<void> {
    return this.#transport.request({
      method: "DELETE",
      path: `/v1/cameras/${segment(id)}/rtsps-stream`,
      query: { "qualities": params.qualities },
      result: "empty",
    }, options);
  }

  /** GET /v1/cameras/{id}/rtsps-stream */
  getRtspsStream(id: string, options?: RequestOptions): Promise<types.ExistingRtspsStreams> {
    return this.#transport.request({
      method: "GET",
      path: `/v1/cameras/${segment(id)}/rtsps-stream`,
      result: "json",
    }, options);
  }

  /** POST /v1/cameras/{id}/rtsps-stream */
  createRtspsStream(id: string, body: types.CamerasCreateRtspsStreamRequest, options?: RequestOptions): Promise<types.CreatedRtspsStreams> {
    return this.#transport.request({
      method: "POST",
      path: `/v1/cameras/${segment(id)}/rtsps-stream`,
      body,
      result: "json",
    }, options);
  }

  /** GET /v1/cameras/{id}/snapshot */
  getSnapshot(id: string, params: CamerasGetSnapshotParams = {}, options?: RequestOptions): Promise<Download> {
    return this.#transport.request({
      method: "GET",
      path: `/v1/cameras/${segment(id)}/snapshot`,
      query: { "channel": params.channel, "highQuality": params.highQuality },
      result: "bytes",
    }, options);
  }

  /** POST /v1/cameras/{id}/talkback-session */
  createTalkbackSession(id: string, options?: RequestOptions): Promise<types.TalkbackSession> {
    return this.#transport.request({
      method: "POST",
      path: `/v1/cameras/${segment(id)}/talkback-session`,
      result: "json",
    }, options);
  }
}

export class ChimesApi {
  readonly #transport: Transport;

  constructor(transport: Transport) {
    this.#transport = transport;
  }

  /** GET /v1/chimes */
  list(options?: RequestOptions): Promise<Array<types.Chime>> {
    return this.#transport.request({
      method: "GET",
      path: `/v1/chimes`,
      result: "json",
    }, options);
  }

  /** GET /v1/chimes/{id} */
  get(id: string, options?: RequestOptions): Promise<types.Chime> {
    return this.#transport.request({
      method: "GET",
      path: `/v1/chimes/${segment(id)}`,
      result: "json",
    }, options);
  }

  /** PATCH /v1/chimes/{id} */
  patch(id: string, body: types.ChimesPatchRequest, options?: RequestOptions): Promise<types.Chime> {
    return this.#transport.request({
      method: "PATCH",
      path: `/v1/chimes/${segment(id)}`,
      body,
      result: "json",
    }, options);
  }
}

export class ExternalArmProfilesApi {
  readonly #transport: Transport;

  constructor(transport: Transport) {
    this.#transport = transport;
  }

  /** GET /v1/external/arm-profiles */
  list(options?: RequestOptions): Promise<Array<types.ExternalArmProfile>> {
    return this.#transport.request({
      method: "GET",
      path: `/v1/external/arm-profiles`,
      result: "json",
    }, options);
  }

  /** POST /v1/external/arm-profiles */
  create(body: types.ExternalArmProfileRequest, options?: RequestOptions): Promise<types.ExternalArmProfile> {
    return this.#transport.request({
      method: "POST",
      path: `/v1/external/arm-profiles`,
      body,
      result: "json",
    }, options);
  }

  /** DELETE /v1/external/arm-profiles/{id} */
  delete_(id: string, options?: RequestOptions): Promise<void> {
    return this.#transport.request({
      method: "DELETE",
      path: `/v1/external/arm-profiles/${segment(id)}`,
      result: "empty",
    }, options);
  }

  /** GET /v1/external/arm-profiles/{id} */
  get(id: string, options?: RequestOptions): Promise<types.ExternalArmProfile> {
    return this.#transport.request({
      method: "GET",
      path: `/v1/external/arm-profiles/${segment(id)}`,
      result: "json",
    }, options);
  }

  /** PATCH /v1/external/arm-profiles/{id} */
  patch(id: string, body: types.ExternalArmProfilePatch, options?: RequestOptions): Promise<types.ExternalArmProfile> {
    return this.#transport.request({
      method: "PATCH",
      path: `/v1/external/arm-profiles/${segment(id)}`,
      body,
      result: "json",
    }, options);
  }

  /** POST /v1/external/arm-profiles/{id}/actions/arm */
  arm(id: string, options?: RequestOptions): Promise<types.ExternalArmProfile> {
    return this.#transport.request({
      method: "POST",
      path: `/v1/external/arm-profiles/${segment(id)}/actions/arm`,
      result: "json",
    }, options);
  }

  /** POST /v1/external/arm-profiles/{id}/actions/disarm */
  disarm(id: string, options?: RequestOptions): Promise<types.ExternalArmProfile> {
    return this.#transport.request({
      method: "POST",
      path: `/v1/external/arm-profiles/${segment(id)}/actions/disarm`,
      result: "json",
    }, options);
  }
}

export class FilesApi {
  readonly #transport: Transport;

  constructor(transport: Transport) {
    this.#transport = transport;
  }

  /** GET /v1/files/{fileType} */
  list(fileType: types.AssetFileType, options?: RequestOptions): Promise<Array<types.FileSchema>> {
    return this.#transport.request({
      method: "GET",
      path: `/v1/files/${segment(fileType)}`,
      result: "json",
    }, options);
  }

  /** POST /v1/files/{fileType} */
  upload(fileType: types.AssetFileType, body?: Upload, options?: RequestOptions): Promise<types.FileSchema> {
    return this.#transport.request({
      method: "POST",
      path: `/v1/files/${segment(fileType)}`,
      body,
      result: "json",
    }, options);
  }
}

export class FobsApi {
  readonly #transport: Transport;

  constructor(transport: Transport) {
    this.#transport = transport;
  }

  /** GET /v1/fobs */
  list(options?: RequestOptions): Promise<Array<types.Fob>> {
    return this.#transport.request({
      method: "GET",
      path: `/v1/fobs`,
      result: "json",
    }, options);
  }

  /** GET /v1/fobs/{id} */
  get(id: string, options?: RequestOptions): Promise<types.Fob> {
    return this.#transport.request({
      method: "GET",
      path: `/v1/fobs/${segment(id)}`,
      result: "json",
    }, options);
  }

  /** PATCH /v1/fobs/{id} */
  patch(id: string, body: types.FobsPatchRequest, options?: RequestOptions): Promise<types.Fob> {
    return this.#transport.request({
      method: "PATCH",
      path: `/v1/fobs/${segment(id)}`,
      body,
      result: "json",
    }, options);
  }
}

export class LightsApi {
  readonly #transport: Transport;

  constructor(transport: Transport) {
    this.#transport = transport;
  }

  /** GET /v1/lights */
  list(options?: RequestOptions): Promise<Array<types.Light>> {
    return this.#transport.request({
      method: "GET",
      path: `/v1/lights`,
      result: "json",
    }, options);
  }

  /** GET /v1/lights/{id} */
  get(id: string, options?: RequestOptions): Promise<types.Light> {
    return this.#transport.request({
      method: "GET",
      path: `/v1/lights/${segment(id)}`,
      result: "json",
    }, options);
  }

  /** PATCH /v1/lights/{id} */
  patch(id: string, body: types.LightsPatchRequest, options?: RequestOptions): Promise<types.Light> {
    return this.#transport.request({
      method: "PATCH",
      path: `/v1/lights/${segment(id)}`,
      body,
      result: "json",
    }, options);
  }
}

export class LinkStationsApi {
  readonly #transport: Transport;

  constructor(transport: Transport) {
    this.#transport = transport;
  }

  /** GET /v1/link-stations */
  list(options?: RequestOptions): Promise<Array<types.LinkStation>> {
    return this.#transport.request({
      method: "GET",
      path: `/v1/link-stations`,
      result: "json",
    }, options);
  }

  /** GET /v1/link-stations/{id} */
  get(id: string, options?: RequestOptions): Promise<types.LinkStation> {
    return this.#transport.request({
      method: "GET",
      path: `/v1/link-stations/${segment(id)}`,
      result: "json",
    }, options);
  }

  /** PATCH /v1/link-stations/{id} */
  patch(id: string, body: types.LinkStationsPatchRequest, options?: RequestOptions): Promise<types.LinkStation> {
    return this.#transport.request({
      method: "PATCH",
      path: `/v1/link-stations/${segment(id)}`,
      body,
      result: "json",
    }, options);
  }
}

export class LiveviewsApi {
  readonly #transport: Transport;

  constructor(transport: Transport) {
    this.#transport = transport;
  }

  /** GET /v1/liveviews */
  list(options?: RequestOptions): Promise<Array<types.Liveview>> {
    return this.#transport.request({
      method: "GET",
      path: `/v1/liveviews`,
      result: "json",
    }, options);
  }

  /** POST /v1/liveviews */
  create(body: types.Liveview, options?: RequestOptions): Promise<types.Liveview> {
    return this.#transport.request({
      method: "POST",
      path: `/v1/liveviews`,
      body,
      result: "json",
    }, options);
  }

  /** GET /v1/liveviews/{id} */
  get(id: string, options?: RequestOptions): Promise<types.Liveview> {
    return this.#transport.request({
      method: "GET",
      path: `/v1/liveviews/${segment(id)}`,
      result: "json",
    }, options);
  }

  /** PATCH /v1/liveviews/{id} */
  patch(id: string, body: types.Liveview, options?: RequestOptions): Promise<types.Liveview> {
    return this.#transport.request({
      method: "PATCH",
      path: `/v1/liveviews/${segment(id)}`,
      body,
      result: "json",
    }, options);
  }
}

export class MetaApi {
  readonly #transport: Transport;

  constructor(transport: Transport) {
    this.#transport = transport;
  }

  /** GET /v1/meta/info */
  getInfo(options?: RequestOptions): Promise<types.GetMetaInfoResponse> {
    return this.#transport.request({
      method: "GET",
      path: `/v1/meta/info`,
      result: "json",
    }, options);
  }
}

export class NvrsApi {
  readonly #transport: Transport;

  constructor(transport: Transport) {
    this.#transport = transport;
  }

  /** GET /v1/nvrs */
  get(options?: RequestOptions): Promise<types.Nvr> {
    return this.#transport.request({
      method: "GET",
      path: `/v1/nvrs`,
      result: "json",
    }, options);
  }
}

export class PosApi {
  readonly #transport: Transport;

  constructor(transport: Transport) {
    this.#transport = transport;
  }

  /** POST /v1/pos/cameras/{id}/transactions */
  createTransaction(id: string, body: types.PosTransactionRequest, options?: RequestOptions): Promise<types.PosTransactionResponse> {
    return this.#transport.request({
      method: "POST",
      path: `/v1/pos/cameras/${segment(id)}/transactions`,
      body,
      result: "json",
    }, options);
  }
}

export class RelaysApi {
  readonly #transport: Transport;

  constructor(transport: Transport) {
    this.#transport = transport;
  }

  /** GET /v1/relays */
  list(options?: RequestOptions): Promise<Array<types.Relay>> {
    return this.#transport.request({
      method: "GET",
      path: `/v1/relays`,
      result: "json",
    }, options);
  }

  /** GET /v1/relays/{id} */
  get(id: string, options?: RequestOptions): Promise<types.Relay> {
    return this.#transport.request({
      method: "GET",
      path: `/v1/relays/${segment(id)}`,
      result: "json",
    }, options);
  }

  /** PATCH /v1/relays/{id} */
  patch(id: string, body: types.RelaysPatchRequest, options?: RequestOptions): Promise<types.Relay> {
    return this.#transport.request({
      method: "PATCH",
      path: `/v1/relays/${segment(id)}`,
      body,
      result: "json",
    }, options);
  }

  /** POST /v1/relays/{id}/outputs/{outputId}/activate */
  activateOutput(id: string, outputId: number, body?: types.RelaysActivateOutputRequest, options?: RequestOptions): Promise<void> {
    return this.#transport.request({
      method: "POST",
      path: `/v1/relays/${segment(id)}/outputs/${segment(outputId)}/activate`,
      body,
      result: "empty",
    }, options);
  }
}

export class SensorsApi {
  readonly #transport: Transport;

  constructor(transport: Transport) {
    this.#transport = transport;
  }

  /** GET /v1/sensors */
  list(options?: RequestOptions): Promise<Array<types.Sensor>> {
    return this.#transport.request({
      method: "GET",
      path: `/v1/sensors`,
      result: "json",
    }, options);
  }

  /** GET /v1/sensors/{id} */
  get(id: string, options?: RequestOptions): Promise<types.Sensor> {
    return this.#transport.request({
      method: "GET",
      path: `/v1/sensors/${segment(id)}`,
      result: "json",
    }, options);
  }

  /** PATCH /v1/sensors/{id} */
  patch(id: string, body: types.SensorsPatchRequest, options?: RequestOptions): Promise<types.Sensor> {
    return this.#transport.request({
      method: "PATCH",
      path: `/v1/sensors/${segment(id)}`,
      body,
      result: "json",
    }, options);
  }
}

export class SirensApi {
  readonly #transport: Transport;

  constructor(transport: Transport) {
    this.#transport = transport;
  }

  /** GET /v1/sirens */
  list(options?: RequestOptions): Promise<Array<types.Siren>> {
    return this.#transport.request({
      method: "GET",
      path: `/v1/sirens`,
      result: "json",
    }, options);
  }

  /** GET /v1/sirens/{id} */
  get(id: string, options?: RequestOptions): Promise<types.Siren> {
    return this.#transport.request({
      method: "GET",
      path: `/v1/sirens/${segment(id)}`,
      result: "json",
    }, options);
  }

  /** PATCH /v1/sirens/{id} */
  patch(id: string, body: types.SirensPatchRequest, options?: RequestOptions): Promise<types.Siren> {
    return this.#transport.request({
      method: "PATCH",
      path: `/v1/sirens/${segment(id)}`,
      body,
      result: "json",
    }, options);
  }

  /** POST /v1/sirens/{id}/play */
  play(id: string, body?: types.SirensPlayRequest, options?: RequestOptions): Promise<void> {
    return this.#transport.request({
      method: "POST",
      path: `/v1/sirens/${segment(id)}/play`,
      body,
      result: "empty",
    }, options);
  }

  /** POST /v1/sirens/{id}/stop */
  stop(id: string, options?: RequestOptions): Promise<void> {
    return this.#transport.request({
      method: "POST",
      path: `/v1/sirens/${segment(id)}/stop`,
      result: "empty",
    }, options);
  }

  /** POST /v1/sirens/{id}/test-sound */
  testSound(id: string, body?: types.SirensTestSoundRequest, options?: RequestOptions): Promise<void> {
    return this.#transport.request({
      method: "POST",
      path: `/v1/sirens/${segment(id)}/test-sound`,
      body,
      result: "empty",
    }, options);
  }
}

export class SpeakersApi {
  readonly #transport: Transport;

  constructor(transport: Transport) {
    this.#transport = transport;
  }

  /** GET /v1/speakers */
  list(options?: RequestOptions): Promise<Array<types.Speaker>> {
    return this.#transport.request({
      method: "GET",
      path: `/v1/speakers`,
      result: "json",
    }, options);
  }

  /** GET /v1/speakers/{id} */
  get(id: string, options?: RequestOptions): Promise<types.Speaker> {
    return this.#transport.request({
      method: "GET",
      path: `/v1/speakers/${segment(id)}`,
      result: "json",
    }, options);
  }

  /** PATCH /v1/speakers/{id} */
  patch(id: string, body: types.SpeakersPatchRequest, options?: RequestOptions): Promise<types.Speaker> {
    return this.#transport.request({
      method: "PATCH",
      path: `/v1/speakers/${segment(id)}`,
      body,
      result: "json",
    }, options);
  }

  /** POST /v1/speakers/{id}/stop-siren */
  stopSiren(id: string, options?: RequestOptions): Promise<void> {
    return this.#transport.request({
      method: "POST",
      path: `/v1/speakers/${segment(id)}/stop-siren`,
      result: "empty",
    }, options);
  }

  /** POST /v1/speakers/{id}/test-sound */
  testSound(id: string, body?: types.SpeakersTestSoundRequest, options?: RequestOptions): Promise<void> {
    return this.#transport.request({
      method: "POST",
      path: `/v1/speakers/${segment(id)}/test-sound`,
      body,
      result: "empty",
    }, options);
  }
}

export interface SubscribeUpdatesParams {
  modelKeys: Array<string>;
}

export class SubscribeApi {
  readonly #transport: Transport;

  constructor(transport: Transport) {
    this.#transport = transport;
  }

  /** GET /v1/subscribe/devices */
  devices(options?: StreamOptions): AsyncGenerator<types.DeviceEvent, void, undefined> {
    return openStream(this.#transport, "/v1/subscribe/devices", {}, options);
  }

  /** GET /v1/subscribe/events */
  events(options?: StreamOptions): AsyncGenerator<types.GetSubscribeEventsResponse, void, undefined> {
    return openStream(this.#transport, "/v1/subscribe/events", {}, options);
  }

  /** GET /v1/subscribe/updates */
  updates(params: SubscribeUpdatesParams, options?: StreamOptions): AsyncGenerator<types.ModelUpdateEvent, void, undefined> {
    return openStream(this.#transport, "/v1/subscribe/updates", { "modelKeys": params.modelKeys }, options);
  }
}

export class UlpUsersApi {
  readonly #transport: Transport;

  constructor(transport: Transport) {
    this.#transport = transport;
  }

  /** GET /v1/ulp-users */
  list(options?: RequestOptions): Promise<Array<types.UlpUser>> {
    return this.#transport.request({
      method: "GET",
      path: `/v1/ulp-users`,
      result: "json",
    }, options);
  }

  /** GET /v1/ulp-users/{id} */
  get(id: string, options?: RequestOptions): Promise<types.UlpUser> {
    return this.#transport.request({
      method: "GET",
      path: `/v1/ulp-users/${segment(id)}`,
      result: "json",
    }, options);
  }
}

export class UsersApi {
  readonly #transport: Transport;

  constructor(transport: Transport) {
    this.#transport = transport;
  }

  /** GET /v1/users */
  list(options?: RequestOptions): Promise<Array<types.User>> {
    return this.#transport.request({
      method: "GET",
      path: `/v1/users`,
      result: "json",
    }, options);
  }

  /** GET /v1/users/{id} */
  get(id: string, options?: RequestOptions): Promise<types.User> {
    return this.#transport.request({
      method: "GET",
      path: `/v1/users/${segment(id)}`,
      result: "json",
    }, options);
  }
}

export class ViewersApi {
  readonly #transport: Transport;

  constructor(transport: Transport) {
    this.#transport = transport;
  }

  /** GET /v1/viewers */
  list(options?: RequestOptions): Promise<Array<types.Viewer>> {
    return this.#transport.request({
      method: "GET",
      path: `/v1/viewers`,
      result: "json",
    }, options);
  }

  /** GET /v1/viewers/{id} */
  get(id: string, options?: RequestOptions): Promise<types.Viewer> {
    return this.#transport.request({
      method: "GET",
      path: `/v1/viewers/${segment(id)}`,
      result: "json",
    }, options);
  }

  /** PATCH /v1/viewers/{id} */
  patch(id: string, body: types.ViewersPatchRequest, options?: RequestOptions): Promise<types.Viewer> {
    return this.#transport.request({
      method: "PATCH",
      path: `/v1/viewers/${segment(id)}`,
      body,
      result: "json",
    }, options);
  }
}

/** Every documented Protect operation, grouped by resource. */
export class ProtectApi {
  readonly alarmHubs: AlarmHubsApi;
  readonly alarmManager: AlarmManagerApi;
  readonly armProfiles: ArmProfilesApi;
  readonly bridges: BridgesApi;
  readonly cameras: CamerasApi;
  readonly chimes: ChimesApi;
  readonly externalArmProfiles: ExternalArmProfilesApi;
  readonly files: FilesApi;
  readonly fobs: FobsApi;
  readonly lights: LightsApi;
  readonly linkStations: LinkStationsApi;
  readonly liveviews: LiveviewsApi;
  readonly meta: MetaApi;
  readonly nvrs: NvrsApi;
  readonly pos: PosApi;
  readonly relays: RelaysApi;
  readonly sensors: SensorsApi;
  readonly sirens: SirensApi;
  readonly speakers: SpeakersApi;
  readonly subscribe: SubscribeApi;
  readonly ulpUsers: UlpUsersApi;
  readonly users: UsersApi;
  readonly viewers: ViewersApi;

  constructor(transport: Transport) {
    this.alarmHubs = new AlarmHubsApi(transport);
    this.alarmManager = new AlarmManagerApi(transport);
    this.armProfiles = new ArmProfilesApi(transport);
    this.bridges = new BridgesApi(transport);
    this.cameras = new CamerasApi(transport);
    this.chimes = new ChimesApi(transport);
    this.externalArmProfiles = new ExternalArmProfilesApi(transport);
    this.files = new FilesApi(transport);
    this.fobs = new FobsApi(transport);
    this.lights = new LightsApi(transport);
    this.linkStations = new LinkStationsApi(transport);
    this.liveviews = new LiveviewsApi(transport);
    this.meta = new MetaApi(transport);
    this.nvrs = new NvrsApi(transport);
    this.pos = new PosApi(transport);
    this.relays = new RelaysApi(transport);
    this.sensors = new SensorsApi(transport);
    this.sirens = new SirensApi(transport);
    this.speakers = new SpeakersApi(transport);
    this.subscribe = new SubscribeApi(transport);
    this.ulpUsers = new UlpUsersApi(transport);
    this.users = new UsersApi(transport);
    this.viewers = new ViewersApi(transport);
  }
}

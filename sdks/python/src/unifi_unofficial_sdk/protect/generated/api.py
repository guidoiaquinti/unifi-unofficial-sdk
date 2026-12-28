# Code generated from the official UniFi Protect API v7.4.119. DO NOT EDIT.
from __future__ import annotations

from collections.abc import Iterator
from typing import Any, List

from ...core import Download, Transport, Upload
from ...core.http import segment
from ...core.model import list_of, map_of, open_enum
from ...core.pagination import iterate_offset, iterate_token
from ...core.stream import Stream
from .models import (
    AlarmHubsPatchRequest,
    AlarmHubsTriggerOutputRequest,
    ArmProfile,
    ArmProfilesCreateRequest,
    ArmProfilesPatchRequest,
    ArmProfilesPatchSettingsRequest,
    AssetFileType,
    Bridge,
    BridgesPatchRequest,
    Camera,
    CamerasCreateRtspsStreamRequest,
    CamerasPatchRequest,
    ChannelQuality,
    Chime,
    ChimesPatchRequest,
    CreatedRtspsStreams,
    DeviceEvent,
    ExistingRtspsStreams,
    ExternalArmProfile,
    ExternalArmProfilePatch,
    ExternalArmProfileRequest,
    FileSchema,
    Fob,
    FobsPatchRequest,
    ForceHighQuality,
    GetMetaInfoResponse,
    GetSubscribeEventsResponse,
    Light,
    LightsPatchRequest,
    LinkStation,
    LinkStationsPatchRequest,
    Liveview,
    ModelUpdateEvent,
    Nvr,
    PosTransactionRequest,
    PosTransactionResponse,
    Relay,
    RelaysActivateOutputRequest,
    RelaysPatchRequest,
    Sensor,
    SensorsPatchRequest,
    Siren,
    SirensPatchRequest,
    SirensPlayRequest,
    SirensTestSoundRequest,
    SnapshotChannel,
    Speaker,
    SpeakersPatchRequest,
    SpeakersTestSoundRequest,
    TalkbackSession,
    UlpUser,
    User,
    Viewer,
    ViewersPatchRequest,
    decode_get_subscribe_events_response,
)


class AlarmHubsApi:
    def __init__(self, transport: Transport) -> None:
        self._transport = transport

    def list(
        self,
        *,
        timeout: float | None = None,
    ) -> List[LinkStation]:
        """GET /v1/alarm-hubs"""
        return self._transport.request(
            "GET",
            f"/v1/alarm-hubs",
            decode=list_of(LinkStation.from_raw),
            timeout=timeout,
        )

    def get(
        self,
        id: str,
        *,
        timeout: float | None = None,
    ) -> LinkStation:
        """GET /v1/alarm-hubs/{id}"""
        return self._transport.request(
            "GET",
            f"/v1/alarm-hubs/{segment(id)}",
            decode=LinkStation.from_raw,
            timeout=timeout,
        )

    def patch(
        self,
        id: str,
        *,
        body: AlarmHubsPatchRequest,
        timeout: float | None = None,
    ) -> LinkStation:
        """PATCH /v1/alarm-hubs/{id}"""
        return self._transport.request(
            "PATCH",
            f"/v1/alarm-hubs/{segment(id)}",
            body=body,
            decode=LinkStation.from_raw,
            timeout=timeout,
        )

    def trigger_output(
        self,
        id: str,
        output_id: int,
        *,
        body: AlarmHubsTriggerOutputRequest | None = None,
        timeout: float | None = None,
    ) -> None:
        """POST /v1/alarm-hubs/{id}/outputs/{outputId}/trigger"""
        return self._transport.request(
            "POST",
            f"/v1/alarm-hubs/{segment(id)}/outputs/{segment(output_id)}/trigger",
            body=body,
            empty=True,
            timeout=timeout,
        )


class AlarmManagerApi:
    def __init__(self, transport: Transport) -> None:
        self._transport = transport

    def trigger_webhook(
        self,
        id: str,
        *,
        timeout: float | None = None,
    ) -> None:
        """POST /v1/alarm-manager/webhook/{id}"""
        return self._transport.request(
            "POST",
            f"/v1/alarm-manager/webhook/{segment(id)}",
            empty=True,
            timeout=timeout,
        )


class ArmProfilesApi:
    def __init__(self, transport: Transport) -> None:
        self._transport = transport

    def list(
        self,
        *,
        timeout: float | None = None,
    ) -> List[ArmProfile]:
        """GET /v1/arm-profiles"""
        return self._transport.request(
            "GET",
            f"/v1/arm-profiles",
            decode=list_of(ArmProfile.from_raw),
            timeout=timeout,
        )

    def create(
        self,
        *,
        body: ArmProfilesCreateRequest,
        timeout: float | None = None,
    ) -> ArmProfile:
        """POST /v1/arm-profiles"""
        return self._transport.request(
            "POST",
            f"/v1/arm-profiles",
            body=body,
            decode=ArmProfile.from_raw,
            timeout=timeout,
        )

    def disable(
        self,
        *,
        timeout: float | None = None,
    ) -> None:
        """POST /v1/arm-profiles/disable"""
        return self._transport.request(
            "POST",
            f"/v1/arm-profiles/disable",
            empty=True,
            timeout=timeout,
        )

    def enable(
        self,
        *,
        timeout: float | None = None,
    ) -> None:
        """POST /v1/arm-profiles/enable"""
        return self._transport.request(
            "POST",
            f"/v1/arm-profiles/enable",
            empty=True,
            timeout=timeout,
        )

    def patch_settings(
        self,
        *,
        body: ArmProfilesPatchSettingsRequest,
        timeout: float | None = None,
    ) -> None:
        """PATCH /v1/arm-profiles/settings"""
        return self._transport.request(
            "PATCH",
            f"/v1/arm-profiles/settings",
            body=body,
            empty=True,
            timeout=timeout,
        )

    def delete(
        self,
        id: str,
        *,
        timeout: float | None = None,
    ) -> None:
        """DELETE /v1/arm-profiles/{id}"""
        return self._transport.request(
            "DELETE",
            f"/v1/arm-profiles/{segment(id)}",
            empty=True,
            timeout=timeout,
        )

    def patch(
        self,
        id: str,
        *,
        body: ArmProfilesPatchRequest,
        timeout: float | None = None,
    ) -> ArmProfile:
        """PATCH /v1/arm-profiles/{id}"""
        return self._transport.request(
            "PATCH",
            f"/v1/arm-profiles/{segment(id)}",
            body=body,
            decode=ArmProfile.from_raw,
            timeout=timeout,
        )


class BridgesApi:
    def __init__(self, transport: Transport) -> None:
        self._transport = transport

    def list(
        self,
        *,
        timeout: float | None = None,
    ) -> List[Bridge]:
        """GET /v1/bridges"""
        return self._transport.request(
            "GET",
            f"/v1/bridges",
            decode=list_of(Bridge.from_raw),
            timeout=timeout,
        )

    def get(
        self,
        id: str,
        *,
        timeout: float | None = None,
    ) -> Bridge:
        """GET /v1/bridges/{id}"""
        return self._transport.request(
            "GET",
            f"/v1/bridges/{segment(id)}",
            decode=Bridge.from_raw,
            timeout=timeout,
        )

    def patch(
        self,
        id: str,
        *,
        body: BridgesPatchRequest,
        timeout: float | None = None,
    ) -> Bridge:
        """PATCH /v1/bridges/{id}"""
        return self._transport.request(
            "PATCH",
            f"/v1/bridges/{segment(id)}",
            body=body,
            decode=Bridge.from_raw,
            timeout=timeout,
        )


class CamerasApi:
    def __init__(self, transport: Transport) -> None:
        self._transport = transport

    def list(
        self,
        *,
        timeout: float | None = None,
    ) -> List[Camera]:
        """GET /v1/cameras"""
        return self._transport.request(
            "GET",
            f"/v1/cameras",
            decode=list_of(Camera.from_raw),
            timeout=timeout,
        )

    def get(
        self,
        id: str,
        *,
        timeout: float | None = None,
    ) -> Camera:
        """GET /v1/cameras/{id}"""
        return self._transport.request(
            "GET",
            f"/v1/cameras/{segment(id)}",
            decode=Camera.from_raw,
            timeout=timeout,
        )

    def patch(
        self,
        id: str,
        *,
        body: CamerasPatchRequest,
        timeout: float | None = None,
    ) -> Camera:
        """PATCH /v1/cameras/{id}"""
        return self._transport.request(
            "PATCH",
            f"/v1/cameras/{segment(id)}",
            body=body,
            decode=Camera.from_raw,
            timeout=timeout,
        )

    def disable_mic_permanently(
        self,
        id: str,
        *,
        timeout: float | None = None,
    ) -> Camera:
        """POST /v1/cameras/{id}/disable-mic-permanently"""
        return self._transport.request(
            "POST",
            f"/v1/cameras/{segment(id)}/disable-mic-permanently",
            decode=Camera.from_raw,
            timeout=timeout,
        )

    def ptz_goto(
        self,
        id: str,
        slot: str,
        *,
        timeout: float | None = None,
    ) -> None:
        """POST /v1/cameras/{id}/ptz/goto/{slot}"""
        return self._transport.request(
            "POST",
            f"/v1/cameras/{segment(id)}/ptz/goto/{segment(slot)}",
            empty=True,
            timeout=timeout,
        )

    def ptz_patrol_start(
        self,
        id: str,
        slot: str,
        *,
        timeout: float | None = None,
    ) -> None:
        """POST /v1/cameras/{id}/ptz/patrol/start/{slot}"""
        return self._transport.request(
            "POST",
            f"/v1/cameras/{segment(id)}/ptz/patrol/start/{segment(slot)}",
            empty=True,
            timeout=timeout,
        )

    def ptz_patrol_stop(
        self,
        id: str,
        *,
        timeout: float | None = None,
    ) -> None:
        """POST /v1/cameras/{id}/ptz/patrol/stop"""
        return self._transport.request(
            "POST",
            f"/v1/cameras/{segment(id)}/ptz/patrol/stop",
            empty=True,
            timeout=timeout,
        )

    def delete_rtsps_stream(
        self,
        id: str,
        *,
        qualities: List[ChannelQuality | str],
        timeout: float | None = None,
    ) -> None:
        """DELETE /v1/cameras/{id}/rtsps-stream"""
        return self._transport.request(
            "DELETE",
            f"/v1/cameras/{segment(id)}/rtsps-stream",
            query={"qualities": qualities},
            empty=True,
            timeout=timeout,
        )

    def get_rtsps_stream(
        self,
        id: str,
        *,
        timeout: float | None = None,
    ) -> ExistingRtspsStreams:
        """GET /v1/cameras/{id}/rtsps-stream"""
        return self._transport.request(
            "GET",
            f"/v1/cameras/{segment(id)}/rtsps-stream",
            decode=ExistingRtspsStreams.from_raw,
            timeout=timeout,
        )

    def create_rtsps_stream(
        self,
        id: str,
        *,
        body: CamerasCreateRtspsStreamRequest,
        timeout: float | None = None,
    ) -> CreatedRtspsStreams:
        """POST /v1/cameras/{id}/rtsps-stream"""
        return self._transport.request(
            "POST",
            f"/v1/cameras/{segment(id)}/rtsps-stream",
            body=body,
            decode=CreatedRtspsStreams.from_raw,
            timeout=timeout,
        )

    def get_snapshot(
        self,
        id: str,
        *,
        channel: SnapshotChannel | str | None = None,
        high_quality: ForceHighQuality | str | None = None,
        timeout: float | None = None,
    ) -> Download:
        """GET /v1/cameras/{id}/snapshot"""
        return self._transport.request(
            "GET",
            f"/v1/cameras/{segment(id)}/snapshot",
            query={"channel": channel, "highQuality": high_quality},
            binary=True,
            timeout=timeout,
        )

    def create_talkback_session(
        self,
        id: str,
        *,
        timeout: float | None = None,
    ) -> TalkbackSession:
        """POST /v1/cameras/{id}/talkback-session"""
        return self._transport.request(
            "POST",
            f"/v1/cameras/{segment(id)}/talkback-session",
            decode=TalkbackSession.from_raw,
            timeout=timeout,
        )


class ChimesApi:
    def __init__(self, transport: Transport) -> None:
        self._transport = transport

    def list(
        self,
        *,
        timeout: float | None = None,
    ) -> List[Chime]:
        """GET /v1/chimes"""
        return self._transport.request(
            "GET",
            f"/v1/chimes",
            decode=list_of(Chime.from_raw),
            timeout=timeout,
        )

    def get(
        self,
        id: str,
        *,
        timeout: float | None = None,
    ) -> Chime:
        """GET /v1/chimes/{id}"""
        return self._transport.request(
            "GET",
            f"/v1/chimes/{segment(id)}",
            decode=Chime.from_raw,
            timeout=timeout,
        )

    def patch(
        self,
        id: str,
        *,
        body: ChimesPatchRequest,
        timeout: float | None = None,
    ) -> Chime:
        """PATCH /v1/chimes/{id}"""
        return self._transport.request(
            "PATCH",
            f"/v1/chimes/{segment(id)}",
            body=body,
            decode=Chime.from_raw,
            timeout=timeout,
        )


class ExternalArmProfilesApi:
    def __init__(self, transport: Transport) -> None:
        self._transport = transport

    def list(
        self,
        *,
        timeout: float | None = None,
    ) -> List[ExternalArmProfile]:
        """GET /v1/external/arm-profiles"""
        return self._transport.request(
            "GET",
            f"/v1/external/arm-profiles",
            decode=list_of(ExternalArmProfile.from_raw),
            timeout=timeout,
        )

    def create(
        self,
        *,
        body: ExternalArmProfileRequest,
        timeout: float | None = None,
    ) -> ExternalArmProfile:
        """POST /v1/external/arm-profiles"""
        return self._transport.request(
            "POST",
            f"/v1/external/arm-profiles",
            body=body,
            decode=ExternalArmProfile.from_raw,
            timeout=timeout,
        )

    def delete(
        self,
        id: str,
        *,
        timeout: float | None = None,
    ) -> None:
        """DELETE /v1/external/arm-profiles/{id}"""
        return self._transport.request(
            "DELETE",
            f"/v1/external/arm-profiles/{segment(id)}",
            empty=True,
            timeout=timeout,
        )

    def get(
        self,
        id: str,
        *,
        timeout: float | None = None,
    ) -> ExternalArmProfile:
        """GET /v1/external/arm-profiles/{id}"""
        return self._transport.request(
            "GET",
            f"/v1/external/arm-profiles/{segment(id)}",
            decode=ExternalArmProfile.from_raw,
            timeout=timeout,
        )

    def patch(
        self,
        id: str,
        *,
        body: ExternalArmProfilePatch,
        timeout: float | None = None,
    ) -> ExternalArmProfile:
        """PATCH /v1/external/arm-profiles/{id}"""
        return self._transport.request(
            "PATCH",
            f"/v1/external/arm-profiles/{segment(id)}",
            body=body,
            decode=ExternalArmProfile.from_raw,
            timeout=timeout,
        )

    def arm(
        self,
        id: str,
        *,
        timeout: float | None = None,
    ) -> ExternalArmProfile:
        """POST /v1/external/arm-profiles/{id}/actions/arm"""
        return self._transport.request(
            "POST",
            f"/v1/external/arm-profiles/{segment(id)}/actions/arm",
            decode=ExternalArmProfile.from_raw,
            timeout=timeout,
        )

    def disarm(
        self,
        id: str,
        *,
        timeout: float | None = None,
    ) -> ExternalArmProfile:
        """POST /v1/external/arm-profiles/{id}/actions/disarm"""
        return self._transport.request(
            "POST",
            f"/v1/external/arm-profiles/{segment(id)}/actions/disarm",
            decode=ExternalArmProfile.from_raw,
            timeout=timeout,
        )


class FilesApi:
    def __init__(self, transport: Transport) -> None:
        self._transport = transport

    def list(
        self,
        file_type: AssetFileType | str,
        *,
        timeout: float | None = None,
    ) -> List[FileSchema]:
        """GET /v1/files/{fileType}"""
        return self._transport.request(
            "GET",
            f"/v1/files/{segment(file_type)}",
            decode=list_of(FileSchema.from_raw),
            timeout=timeout,
        )

    def upload(
        self,
        file_type: AssetFileType | str,
        *,
        body: Upload | None = None,
        timeout: float | None = None,
    ) -> FileSchema:
        """POST /v1/files/{fileType}"""
        return self._transport.request(
            "POST",
            f"/v1/files/{segment(file_type)}",
            body=body,
            decode=FileSchema.from_raw,
            timeout=timeout,
        )


class FobsApi:
    def __init__(self, transport: Transport) -> None:
        self._transport = transport

    def list(
        self,
        *,
        timeout: float | None = None,
    ) -> List[Fob]:
        """GET /v1/fobs"""
        return self._transport.request(
            "GET",
            f"/v1/fobs",
            decode=list_of(Fob.from_raw),
            timeout=timeout,
        )

    def get(
        self,
        id: str,
        *,
        timeout: float | None = None,
    ) -> Fob:
        """GET /v1/fobs/{id}"""
        return self._transport.request(
            "GET",
            f"/v1/fobs/{segment(id)}",
            decode=Fob.from_raw,
            timeout=timeout,
        )

    def patch(
        self,
        id: str,
        *,
        body: FobsPatchRequest,
        timeout: float | None = None,
    ) -> Fob:
        """PATCH /v1/fobs/{id}"""
        return self._transport.request(
            "PATCH",
            f"/v1/fobs/{segment(id)}",
            body=body,
            decode=Fob.from_raw,
            timeout=timeout,
        )


class LightsApi:
    def __init__(self, transport: Transport) -> None:
        self._transport = transport

    def list(
        self,
        *,
        timeout: float | None = None,
    ) -> List[Light]:
        """GET /v1/lights"""
        return self._transport.request(
            "GET",
            f"/v1/lights",
            decode=list_of(Light.from_raw),
            timeout=timeout,
        )

    def get(
        self,
        id: str,
        *,
        timeout: float | None = None,
    ) -> Light:
        """GET /v1/lights/{id}"""
        return self._transport.request(
            "GET",
            f"/v1/lights/{segment(id)}",
            decode=Light.from_raw,
            timeout=timeout,
        )

    def patch(
        self,
        id: str,
        *,
        body: LightsPatchRequest,
        timeout: float | None = None,
    ) -> Light:
        """PATCH /v1/lights/{id}"""
        return self._transport.request(
            "PATCH",
            f"/v1/lights/{segment(id)}",
            body=body,
            decode=Light.from_raw,
            timeout=timeout,
        )


class LinkStationsApi:
    def __init__(self, transport: Transport) -> None:
        self._transport = transport

    def list(
        self,
        *,
        timeout: float | None = None,
    ) -> List[LinkStation]:
        """GET /v1/link-stations"""
        return self._transport.request(
            "GET",
            f"/v1/link-stations",
            decode=list_of(LinkStation.from_raw),
            timeout=timeout,
        )

    def get(
        self,
        id: str,
        *,
        timeout: float | None = None,
    ) -> LinkStation:
        """GET /v1/link-stations/{id}"""
        return self._transport.request(
            "GET",
            f"/v1/link-stations/{segment(id)}",
            decode=LinkStation.from_raw,
            timeout=timeout,
        )

    def patch(
        self,
        id: str,
        *,
        body: LinkStationsPatchRequest,
        timeout: float | None = None,
    ) -> LinkStation:
        """PATCH /v1/link-stations/{id}"""
        return self._transport.request(
            "PATCH",
            f"/v1/link-stations/{segment(id)}",
            body=body,
            decode=LinkStation.from_raw,
            timeout=timeout,
        )


class LiveviewsApi:
    def __init__(self, transport: Transport) -> None:
        self._transport = transport

    def list(
        self,
        *,
        timeout: float | None = None,
    ) -> List[Liveview]:
        """GET /v1/liveviews"""
        return self._transport.request(
            "GET",
            f"/v1/liveviews",
            decode=list_of(Liveview.from_raw),
            timeout=timeout,
        )

    def create(
        self,
        *,
        body: Liveview,
        timeout: float | None = None,
    ) -> Liveview:
        """POST /v1/liveviews"""
        return self._transport.request(
            "POST",
            f"/v1/liveviews",
            body=body,
            decode=Liveview.from_raw,
            timeout=timeout,
        )

    def get(
        self,
        id: str,
        *,
        timeout: float | None = None,
    ) -> Liveview:
        """GET /v1/liveviews/{id}"""
        return self._transport.request(
            "GET",
            f"/v1/liveviews/{segment(id)}",
            decode=Liveview.from_raw,
            timeout=timeout,
        )

    def patch(
        self,
        id: str,
        *,
        body: Liveview,
        timeout: float | None = None,
    ) -> Liveview:
        """PATCH /v1/liveviews/{id}"""
        return self._transport.request(
            "PATCH",
            f"/v1/liveviews/{segment(id)}",
            body=body,
            decode=Liveview.from_raw,
            timeout=timeout,
        )


class MetaApi:
    def __init__(self, transport: Transport) -> None:
        self._transport = transport

    def get_info(
        self,
        *,
        timeout: float | None = None,
    ) -> GetMetaInfoResponse:
        """GET /v1/meta/info"""
        return self._transport.request(
            "GET",
            f"/v1/meta/info",
            decode=GetMetaInfoResponse.from_raw,
            timeout=timeout,
        )


class NvrsApi:
    def __init__(self, transport: Transport) -> None:
        self._transport = transport

    def get(
        self,
        *,
        timeout: float | None = None,
    ) -> Nvr:
        """GET /v1/nvrs"""
        return self._transport.request(
            "GET",
            f"/v1/nvrs",
            decode=Nvr.from_raw,
            timeout=timeout,
        )


class PosApi:
    def __init__(self, transport: Transport) -> None:
        self._transport = transport

    def create_transaction(
        self,
        id: str,
        *,
        body: PosTransactionRequest,
        timeout: float | None = None,
    ) -> PosTransactionResponse:
        """POST /v1/pos/cameras/{id}/transactions"""
        return self._transport.request(
            "POST",
            f"/v1/pos/cameras/{segment(id)}/transactions",
            body=body,
            decode=PosTransactionResponse.from_raw,
            timeout=timeout,
        )


class RelaysApi:
    def __init__(self, transport: Transport) -> None:
        self._transport = transport

    def list(
        self,
        *,
        timeout: float | None = None,
    ) -> List[Relay]:
        """GET /v1/relays"""
        return self._transport.request(
            "GET",
            f"/v1/relays",
            decode=list_of(Relay.from_raw),
            timeout=timeout,
        )

    def get(
        self,
        id: str,
        *,
        timeout: float | None = None,
    ) -> Relay:
        """GET /v1/relays/{id}"""
        return self._transport.request(
            "GET",
            f"/v1/relays/{segment(id)}",
            decode=Relay.from_raw,
            timeout=timeout,
        )

    def patch(
        self,
        id: str,
        *,
        body: RelaysPatchRequest,
        timeout: float | None = None,
    ) -> Relay:
        """PATCH /v1/relays/{id}"""
        return self._transport.request(
            "PATCH",
            f"/v1/relays/{segment(id)}",
            body=body,
            decode=Relay.from_raw,
            timeout=timeout,
        )

    def activate_output(
        self,
        id: str,
        output_id: int,
        *,
        body: RelaysActivateOutputRequest | None = None,
        timeout: float | None = None,
    ) -> None:
        """POST /v1/relays/{id}/outputs/{outputId}/activate"""
        return self._transport.request(
            "POST",
            f"/v1/relays/{segment(id)}/outputs/{segment(output_id)}/activate",
            body=body,
            empty=True,
            timeout=timeout,
        )


class SensorsApi:
    def __init__(self, transport: Transport) -> None:
        self._transport = transport

    def list(
        self,
        *,
        timeout: float | None = None,
    ) -> List[Sensor]:
        """GET /v1/sensors"""
        return self._transport.request(
            "GET",
            f"/v1/sensors",
            decode=list_of(Sensor.from_raw),
            timeout=timeout,
        )

    def get(
        self,
        id: str,
        *,
        timeout: float | None = None,
    ) -> Sensor:
        """GET /v1/sensors/{id}"""
        return self._transport.request(
            "GET",
            f"/v1/sensors/{segment(id)}",
            decode=Sensor.from_raw,
            timeout=timeout,
        )

    def patch(
        self,
        id: str,
        *,
        body: SensorsPatchRequest,
        timeout: float | None = None,
    ) -> Sensor:
        """PATCH /v1/sensors/{id}"""
        return self._transport.request(
            "PATCH",
            f"/v1/sensors/{segment(id)}",
            body=body,
            decode=Sensor.from_raw,
            timeout=timeout,
        )


class SirensApi:
    def __init__(self, transport: Transport) -> None:
        self._transport = transport

    def list(
        self,
        *,
        timeout: float | None = None,
    ) -> List[Siren]:
        """GET /v1/sirens"""
        return self._transport.request(
            "GET",
            f"/v1/sirens",
            decode=list_of(Siren.from_raw),
            timeout=timeout,
        )

    def get(
        self,
        id: str,
        *,
        timeout: float | None = None,
    ) -> Siren:
        """GET /v1/sirens/{id}"""
        return self._transport.request(
            "GET",
            f"/v1/sirens/{segment(id)}",
            decode=Siren.from_raw,
            timeout=timeout,
        )

    def patch(
        self,
        id: str,
        *,
        body: SirensPatchRequest,
        timeout: float | None = None,
    ) -> Siren:
        """PATCH /v1/sirens/{id}"""
        return self._transport.request(
            "PATCH",
            f"/v1/sirens/{segment(id)}",
            body=body,
            decode=Siren.from_raw,
            timeout=timeout,
        )

    def play(
        self,
        id: str,
        *,
        body: SirensPlayRequest | None = None,
        timeout: float | None = None,
    ) -> None:
        """POST /v1/sirens/{id}/play"""
        return self._transport.request(
            "POST",
            f"/v1/sirens/{segment(id)}/play",
            body=body,
            empty=True,
            timeout=timeout,
        )

    def stop(
        self,
        id: str,
        *,
        timeout: float | None = None,
    ) -> None:
        """POST /v1/sirens/{id}/stop"""
        return self._transport.request(
            "POST",
            f"/v1/sirens/{segment(id)}/stop",
            empty=True,
            timeout=timeout,
        )

    def test_sound(
        self,
        id: str,
        *,
        body: SirensTestSoundRequest | None = None,
        timeout: float | None = None,
    ) -> None:
        """POST /v1/sirens/{id}/test-sound"""
        return self._transport.request(
            "POST",
            f"/v1/sirens/{segment(id)}/test-sound",
            body=body,
            empty=True,
            timeout=timeout,
        )


class SpeakersApi:
    def __init__(self, transport: Transport) -> None:
        self._transport = transport

    def list(
        self,
        *,
        timeout: float | None = None,
    ) -> List[Speaker]:
        """GET /v1/speakers"""
        return self._transport.request(
            "GET",
            f"/v1/speakers",
            decode=list_of(Speaker.from_raw),
            timeout=timeout,
        )

    def get(
        self,
        id: str,
        *,
        timeout: float | None = None,
    ) -> Speaker:
        """GET /v1/speakers/{id}"""
        return self._transport.request(
            "GET",
            f"/v1/speakers/{segment(id)}",
            decode=Speaker.from_raw,
            timeout=timeout,
        )

    def patch(
        self,
        id: str,
        *,
        body: SpeakersPatchRequest,
        timeout: float | None = None,
    ) -> Speaker:
        """PATCH /v1/speakers/{id}"""
        return self._transport.request(
            "PATCH",
            f"/v1/speakers/{segment(id)}",
            body=body,
            decode=Speaker.from_raw,
            timeout=timeout,
        )

    def stop_siren(
        self,
        id: str,
        *,
        timeout: float | None = None,
    ) -> None:
        """POST /v1/speakers/{id}/stop-siren"""
        return self._transport.request(
            "POST",
            f"/v1/speakers/{segment(id)}/stop-siren",
            empty=True,
            timeout=timeout,
        )

    def test_sound(
        self,
        id: str,
        *,
        body: SpeakersTestSoundRequest | None = None,
        timeout: float | None = None,
    ) -> None:
        """POST /v1/speakers/{id}/test-sound"""
        return self._transport.request(
            "POST",
            f"/v1/speakers/{segment(id)}/test-sound",
            body=body,
            empty=True,
            timeout=timeout,
        )


class SubscribeApi:
    def __init__(self, transport: Transport) -> None:
        self._transport = transport

    def devices(
        self,
    ) -> Stream[DeviceEvent]:
        """GET /v1/subscribe/devices"""
        return self._transport.stream(
            f"/v1/subscribe/devices",
            decode=DeviceEvent.from_raw,
        )

    def events(
        self,
    ) -> Stream[GetSubscribeEventsResponse]:
        """GET /v1/subscribe/events"""
        return self._transport.stream(
            f"/v1/subscribe/events",
            decode=decode_get_subscribe_events_response,
        )

    def updates(
        self,
        *,
        model_keys: List[str],
    ) -> Stream[ModelUpdateEvent]:
        """GET /v1/subscribe/updates"""
        return self._transport.stream(
            f"/v1/subscribe/updates",
            query={"modelKeys": model_keys},
            decode=ModelUpdateEvent.from_raw,
        )


class UlpUsersApi:
    def __init__(self, transport: Transport) -> None:
        self._transport = transport

    def list(
        self,
        *,
        timeout: float | None = None,
    ) -> List[UlpUser]:
        """GET /v1/ulp-users"""
        return self._transport.request(
            "GET",
            f"/v1/ulp-users",
            decode=list_of(UlpUser.from_raw),
            timeout=timeout,
        )

    def get(
        self,
        id: str,
        *,
        timeout: float | None = None,
    ) -> UlpUser:
        """GET /v1/ulp-users/{id}"""
        return self._transport.request(
            "GET",
            f"/v1/ulp-users/{segment(id)}",
            decode=UlpUser.from_raw,
            timeout=timeout,
        )


class UsersApi:
    def __init__(self, transport: Transport) -> None:
        self._transport = transport

    def list(
        self,
        *,
        timeout: float | None = None,
    ) -> List[User]:
        """GET /v1/users"""
        return self._transport.request(
            "GET",
            f"/v1/users",
            decode=list_of(User.from_raw),
            timeout=timeout,
        )

    def get(
        self,
        id: str,
        *,
        timeout: float | None = None,
    ) -> User:
        """GET /v1/users/{id}"""
        return self._transport.request(
            "GET",
            f"/v1/users/{segment(id)}",
            decode=User.from_raw,
            timeout=timeout,
        )


class ViewersApi:
    def __init__(self, transport: Transport) -> None:
        self._transport = transport

    def list(
        self,
        *,
        timeout: float | None = None,
    ) -> List[Viewer]:
        """GET /v1/viewers"""
        return self._transport.request(
            "GET",
            f"/v1/viewers",
            decode=list_of(Viewer.from_raw),
            timeout=timeout,
        )

    def get(
        self,
        id: str,
        *,
        timeout: float | None = None,
    ) -> Viewer:
        """GET /v1/viewers/{id}"""
        return self._transport.request(
            "GET",
            f"/v1/viewers/{segment(id)}",
            decode=Viewer.from_raw,
            timeout=timeout,
        )

    def patch(
        self,
        id: str,
        *,
        body: ViewersPatchRequest,
        timeout: float | None = None,
    ) -> Viewer:
        """PATCH /v1/viewers/{id}"""
        return self._transport.request(
            "PATCH",
            f"/v1/viewers/{segment(id)}",
            body=body,
            decode=Viewer.from_raw,
            timeout=timeout,
        )


class ProtectApi:
    """Every documented Protect operation, grouped by resource."""

    def __init__(self, transport: Transport) -> None:
        self._transport = transport
        self.alarm_hubs = AlarmHubsApi(transport)
        self.alarm_manager = AlarmManagerApi(transport)
        self.arm_profiles = ArmProfilesApi(transport)
        self.bridges = BridgesApi(transport)
        self.cameras = CamerasApi(transport)
        self.chimes = ChimesApi(transport)
        self.external_arm_profiles = ExternalArmProfilesApi(transport)
        self.files = FilesApi(transport)
        self.fobs = FobsApi(transport)
        self.lights = LightsApi(transport)
        self.link_stations = LinkStationsApi(transport)
        self.liveviews = LiveviewsApi(transport)
        self.meta = MetaApi(transport)
        self.nvrs = NvrsApi(transport)
        self.pos = PosApi(transport)
        self.relays = RelaysApi(transport)
        self.sensors = SensorsApi(transport)
        self.sirens = SirensApi(transport)
        self.speakers = SpeakersApi(transport)
        self.subscribe = SubscribeApi(transport)
        self.ulp_users = UlpUsersApi(transport)
        self.users = UsersApi(transport)
        self.viewers = ViewersApi(transport)

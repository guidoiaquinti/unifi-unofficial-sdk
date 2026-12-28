# Code generated from the official UniFi Mobility API v1.0.0. DO NOT EDIT.
from __future__ import annotations

from collections.abc import Iterator
from typing import Any, List

from ...core import Download, Transport, Upload
from ...core.http import segment
from ...core.model import list_of, map_of, open_enum
from ...core.pagination import iterate_offset, iterate_token
from ...core.stream import Stream
from .models import (
    AdminListResponse,
    DeviceClient,
    DeviceClientListResponse,
    DeviceDetailResponse,
    DeviceListResponse,
    DeviceSummary,
    UpdateDeviceNameReq,
    UpdateNetworkReq,
    UpdateWirelessReq,
    WorkspaceListResponse,
)


class AdminsApi:
    def __init__(self, transport: Transport) -> None:
        self._transport = transport

    def list(
        self,
        workspace_id: str,
        *,
        timeout: float | None = None,
    ) -> AdminListResponse:
        """GET /v1/mobility/workspaces/{workspaceID}/admins"""
        return self._transport.request(
            "GET",
            f"/v1/mobility/workspaces/{segment(workspace_id)}/admins",
            decode=AdminListResponse.from_raw,
            timeout=timeout,
        )


class DevicesApi:
    def __init__(self, transport: Transport) -> None:
        self._transport = transport

    def list(
        self,
        workspace_id: str,
        *,
        limit: int | None = None,
        offset: int | None = None,
        timeout: float | None = None,
    ) -> DeviceListResponse:
        """GET /v1/mobility/workspaces/{workspaceID}/devices"""
        return self._transport.request(
            "GET",
            f"/v1/mobility/workspaces/{segment(workspace_id)}/devices",
            query={"limit": limit, "offset": offset},
            decode=DeviceListResponse.from_raw,
            timeout=timeout,
        )

    def iter_all(
        self,
        workspace_id: str,
        *,
        limit: int | None = None,
        timeout: float | None = None,
    ) -> Iterator[DeviceSummary]:
        """Yield every item, requesting further pages only when they are needed."""
        return iterate_offset(
            lambda cursor: self.list(
                workspace_id, limit=200 if limit is None else limit, offset=cursor, timeout=timeout
            ),
            total="total",
        )

    def get(
        self,
        device_id: str,
        workspace_id: str,
        *,
        timeout: float | None = None,
    ) -> DeviceDetailResponse:
        """GET /v1/mobility/workspaces/{workspaceID}/devices/{deviceID}"""
        return self._transport.request(
            "GET",
            f"/v1/mobility/workspaces/{segment(workspace_id)}/devices/{segment(device_id)}",
            decode=DeviceDetailResponse.from_raw,
            timeout=timeout,
        )

    def update_name(
        self,
        device_id: str,
        workspace_id: str,
        *,
        body: UpdateDeviceNameReq,
        timeout: float | None = None,
    ) -> None:
        """PUT /v1/mobility/workspaces/{workspaceID}/devices/{deviceID}"""
        return self._transport.request(
            "PUT",
            f"/v1/mobility/workspaces/{segment(workspace_id)}/devices/{segment(device_id)}",
            body=body,
            empty=True,
            timeout=timeout,
        )

    def list_clients(
        self,
        device_id: str,
        workspace_id: str,
        *,
        limit: int | None = None,
        offset: int | None = None,
        timeout: float | None = None,
    ) -> DeviceClientListResponse:
        """GET /v1/mobility/workspaces/{workspaceID}/devices/{deviceID}/clients"""
        return self._transport.request(
            "GET",
            f"/v1/mobility/workspaces/{segment(workspace_id)}/devices/{segment(device_id)}/clients",
            query={"limit": limit, "offset": offset},
            decode=DeviceClientListResponse.from_raw,
            timeout=timeout,
        )

    def iter_clients(
        self,
        device_id: str,
        workspace_id: str,
        *,
        limit: int | None = None,
        timeout: float | None = None,
    ) -> Iterator[DeviceClient]:
        """Yield every item, requesting further pages only when they are needed."""
        return iterate_offset(
            lambda cursor: self.list_clients(
                device_id, workspace_id, limit=200 if limit is None else limit, offset=cursor, timeout=timeout
            ),
            total="total",
        )

    def update_network(
        self,
        device_id: str,
        workspace_id: str,
        *,
        body: UpdateNetworkReq,
        timeout: float | None = None,
    ) -> None:
        """PUT /v1/mobility/workspaces/{workspaceID}/devices/{deviceID}/network"""
        return self._transport.request(
            "PUT",
            f"/v1/mobility/workspaces/{segment(workspace_id)}/devices/{segment(device_id)}/network",
            body=body,
            empty=True,
            timeout=timeout,
        )

    def update_wireless(
        self,
        device_id: str,
        workspace_id: str,
        *,
        body: UpdateWirelessReq,
        timeout: float | None = None,
    ) -> None:
        """PUT /v1/mobility/workspaces/{workspaceID}/devices/{deviceID}/wireless"""
        return self._transport.request(
            "PUT",
            f"/v1/mobility/workspaces/{segment(workspace_id)}/devices/{segment(device_id)}/wireless",
            body=body,
            empty=True,
            timeout=timeout,
        )


class WorkspacesApi:
    def __init__(self, transport: Transport) -> None:
        self._transport = transport

    def list(
        self,
        *,
        timeout: float | None = None,
    ) -> WorkspaceListResponse:
        """GET /v1/mobility/workspaces"""
        return self._transport.request(
            "GET",
            f"/v1/mobility/workspaces",
            decode=WorkspaceListResponse.from_raw,
            timeout=timeout,
        )


class MobilityApi:
    """Every documented Mobility operation, grouped by resource."""

    def __init__(self, transport: Transport) -> None:
        self._transport = transport
        self.admins = AdminsApi(transport)
        self.devices = DevicesApi(transport)
        self.workspaces = WorkspacesApi(transport)

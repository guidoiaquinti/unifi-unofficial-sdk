# Code generated from the official UniFi Mobility API v1.0.0. DO NOT EDIT.
from __future__ import annotations

from collections.abc import AsyncIterator
from typing import Any, List

from ...core import Download, AsyncTransport, Upload
from ...core.http import segment
from ...core.model import list_of, map_of, open_enum
from ...core.pagination import iterate_offset_async, iterate_token_async
from ...core.stream import AsyncStream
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


class AsyncAdminsApi:
    def __init__(self, transport: AsyncTransport) -> None:
        self._transport = transport

    async def list(
        self,
        workspace_id: str,
        *,
        timeout: float | None = None,
    ) -> AdminListResponse:
        """GET /v1/mobility/workspaces/{workspaceID}/admins"""
        return await self._transport.request(
            "GET",
            f"/v1/mobility/workspaces/{segment(workspace_id)}/admins",
            decode=AdminListResponse.from_raw,
            timeout=timeout,
        )


class AsyncDevicesApi:
    def __init__(self, transport: AsyncTransport) -> None:
        self._transport = transport

    async def list(
        self,
        workspace_id: str,
        *,
        limit: int | None = None,
        offset: int | None = None,
        timeout: float | None = None,
    ) -> DeviceListResponse:
        """GET /v1/mobility/workspaces/{workspaceID}/devices"""
        return await self._transport.request(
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
    ) -> AsyncIterator[DeviceSummary]:
        """Yield every item, requesting further pages only when they are needed."""
        return iterate_offset_async(
            lambda cursor: self.list(
                workspace_id, limit=200 if limit is None else limit, offset=cursor, timeout=timeout
            ),
            total="total",
        )

    async def get(
        self,
        device_id: str,
        workspace_id: str,
        *,
        timeout: float | None = None,
    ) -> DeviceDetailResponse:
        """GET /v1/mobility/workspaces/{workspaceID}/devices/{deviceID}"""
        return await self._transport.request(
            "GET",
            f"/v1/mobility/workspaces/{segment(workspace_id)}/devices/{segment(device_id)}",
            decode=DeviceDetailResponse.from_raw,
            timeout=timeout,
        )

    async def update_name(
        self,
        device_id: str,
        workspace_id: str,
        *,
        body: UpdateDeviceNameReq,
        timeout: float | None = None,
    ) -> None:
        """PUT /v1/mobility/workspaces/{workspaceID}/devices/{deviceID}"""
        return await self._transport.request(
            "PUT",
            f"/v1/mobility/workspaces/{segment(workspace_id)}/devices/{segment(device_id)}",
            body=body,
            empty=True,
            timeout=timeout,
        )

    async def list_clients(
        self,
        device_id: str,
        workspace_id: str,
        *,
        limit: int | None = None,
        offset: int | None = None,
        timeout: float | None = None,
    ) -> DeviceClientListResponse:
        """GET /v1/mobility/workspaces/{workspaceID}/devices/{deviceID}/clients"""
        return await self._transport.request(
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
    ) -> AsyncIterator[DeviceClient]:
        """Yield every item, requesting further pages only when they are needed."""
        return iterate_offset_async(
            lambda cursor: self.list_clients(
                device_id, workspace_id, limit=200 if limit is None else limit, offset=cursor, timeout=timeout
            ),
            total="total",
        )

    async def update_network(
        self,
        device_id: str,
        workspace_id: str,
        *,
        body: UpdateNetworkReq,
        timeout: float | None = None,
    ) -> None:
        """PUT /v1/mobility/workspaces/{workspaceID}/devices/{deviceID}/network"""
        return await self._transport.request(
            "PUT",
            f"/v1/mobility/workspaces/{segment(workspace_id)}/devices/{segment(device_id)}/network",
            body=body,
            empty=True,
            timeout=timeout,
        )

    async def update_wireless(
        self,
        device_id: str,
        workspace_id: str,
        *,
        body: UpdateWirelessReq,
        timeout: float | None = None,
    ) -> None:
        """PUT /v1/mobility/workspaces/{workspaceID}/devices/{deviceID}/wireless"""
        return await self._transport.request(
            "PUT",
            f"/v1/mobility/workspaces/{segment(workspace_id)}/devices/{segment(device_id)}/wireless",
            body=body,
            empty=True,
            timeout=timeout,
        )


class AsyncWorkspacesApi:
    def __init__(self, transport: AsyncTransport) -> None:
        self._transport = transport

    async def list(
        self,
        *,
        timeout: float | None = None,
    ) -> WorkspaceListResponse:
        """GET /v1/mobility/workspaces"""
        return await self._transport.request(
            "GET",
            f"/v1/mobility/workspaces",
            decode=WorkspaceListResponse.from_raw,
            timeout=timeout,
        )


class AsyncMobilityApi:
    """Every documented Mobility operation, grouped by resource."""

    def __init__(self, transport: AsyncTransport) -> None:
        self._transport = transport
        self.admins = AsyncAdminsApi(transport)
        self.devices = AsyncDevicesApi(transport)
        self.workspaces = AsyncWorkspacesApi(transport)

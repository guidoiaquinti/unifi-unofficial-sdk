# Code generated from the official UniFi InnerSpace API v1.3.23. DO NOT EDIT.
from __future__ import annotations

from collections.abc import AsyncIterator
from typing import Any, List

from ...core import Download, AsyncTransport, Upload
from ...core.http import segment
from ...core.model import list_of, map_of, open_enum
from ...core.pagination import iterate_offset_async, iterate_token_async
from ...core.stream import AsyncStream
from .models import AccessPointList, FloorPlanList, GetProjectMode, Inventory, ProjectResponse, SwitchList


class AsyncAccessPointsApi:
    def __init__(self, transport: AsyncTransport) -> None:
        self._transport = transport

    async def list(
        self,
        *,
        site_id: str | None = None,
        timeout: float | None = None,
    ) -> AccessPointList:
        """GET /v1/access_points"""
        return await self._transport.request(
            "GET",
            f"/v1/access_points",
            query={"siteId": site_id},
            decode=AccessPointList.from_raw,
            timeout=timeout,
        )


class AsyncAssetsApi:
    def __init__(self, transport: AsyncTransport) -> None:
        self._transport = transport

    async def get(
        self,
        filename: str,
        plan_id: str,
        *,
        timeout: float | None = None,
    ) -> Download:
        """GET /v1/assets/{planId}/{filename}"""
        return await self._transport.request(
            "GET",
            f"/v1/assets/{segment(plan_id)}/{segment(filename)}",
            binary=True,
            timeout=timeout,
        )


class AsyncFloorPlansApi:
    def __init__(self, transport: AsyncTransport) -> None:
        self._transport = transport

    async def list(
        self,
        *,
        site_id: str | None = None,
        timeout: float | None = None,
    ) -> FloorPlanList:
        """GET /v1/floor_plans"""
        return await self._transport.request(
            "GET",
            f"/v1/floor_plans",
            query={"siteId": site_id},
            decode=FloorPlanList.from_raw,
            timeout=timeout,
        )


class AsyncInventoryApi:
    def __init__(self, transport: AsyncTransport) -> None:
        self._transport = transport

    async def get(
        self,
        *,
        site_id: str | None = None,
        timeout: float | None = None,
    ) -> Inventory:
        """GET /v1/inventory"""
        return await self._transport.request(
            "GET",
            f"/v1/inventory",
            query={"siteId": site_id},
            decode=Inventory.from_raw,
            timeout=timeout,
        )


class AsyncProjectApi:
    def __init__(self, transport: AsyncTransport) -> None:
        self._transport = transport

    async def get(
        self,
        *,
        mode: GetProjectMode | str | None = None,
        timeout: float | None = None,
    ) -> ProjectResponse:
        """GET /v1/project"""
        return await self._transport.request(
            "GET",
            f"/v1/project",
            query={"mode": mode},
            decode=ProjectResponse.from_raw,
            timeout=timeout,
        )


class AsyncSwitchesApi:
    def __init__(self, transport: AsyncTransport) -> None:
        self._transport = transport

    async def list(
        self,
        *,
        site_id: str | None = None,
        timeout: float | None = None,
    ) -> SwitchList:
        """GET /v1/switches"""
        return await self._transport.request(
            "GET",
            f"/v1/switches",
            query={"siteId": site_id},
            decode=SwitchList.from_raw,
            timeout=timeout,
        )


class AsyncInnerspaceApi:
    """Every documented InnerSpace operation, grouped by resource."""

    def __init__(self, transport: AsyncTransport) -> None:
        self._transport = transport
        self.access_points = AsyncAccessPointsApi(transport)
        self.assets = AsyncAssetsApi(transport)
        self.floor_plans = AsyncFloorPlansApi(transport)
        self.inventory = AsyncInventoryApi(transport)
        self.project = AsyncProjectApi(transport)
        self.switches = AsyncSwitchesApi(transport)

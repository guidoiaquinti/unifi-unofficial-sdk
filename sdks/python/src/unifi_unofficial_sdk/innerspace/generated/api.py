# Code generated from the official UniFi InnerSpace API v1.3.23. DO NOT EDIT.
from __future__ import annotations

from collections.abc import Iterator
from typing import Any, List

from ...core import Download, Transport, Upload
from ...core.http import segment
from ...core.model import list_of, map_of, open_enum
from ...core.pagination import iterate_offset, iterate_token
from ...core.stream import Stream
from .models import AccessPointList, FloorPlanList, GetProjectMode, Inventory, ProjectResponse, SwitchList


class AccessPointsApi:
    def __init__(self, transport: Transport) -> None:
        self._transport = transport

    def list(
        self,
        *,
        site_id: str | None = None,
        timeout: float | None = None,
    ) -> AccessPointList:
        """GET /v1/access_points"""
        return self._transport.request(
            "GET",
            f"/v1/access_points",
            query={"siteId": site_id},
            decode=AccessPointList.from_raw,
            timeout=timeout,
        )


class AssetsApi:
    def __init__(self, transport: Transport) -> None:
        self._transport = transport

    def get(
        self,
        filename: str,
        plan_id: str,
        *,
        timeout: float | None = None,
    ) -> Download:
        """GET /v1/assets/{planId}/{filename}"""
        return self._transport.request(
            "GET",
            f"/v1/assets/{segment(plan_id)}/{segment(filename)}",
            binary=True,
            timeout=timeout,
        )


class FloorPlansApi:
    def __init__(self, transport: Transport) -> None:
        self._transport = transport

    def list(
        self,
        *,
        site_id: str | None = None,
        timeout: float | None = None,
    ) -> FloorPlanList:
        """GET /v1/floor_plans"""
        return self._transport.request(
            "GET",
            f"/v1/floor_plans",
            query={"siteId": site_id},
            decode=FloorPlanList.from_raw,
            timeout=timeout,
        )


class InventoryApi:
    def __init__(self, transport: Transport) -> None:
        self._transport = transport

    def get(
        self,
        *,
        site_id: str | None = None,
        timeout: float | None = None,
    ) -> Inventory:
        """GET /v1/inventory"""
        return self._transport.request(
            "GET",
            f"/v1/inventory",
            query={"siteId": site_id},
            decode=Inventory.from_raw,
            timeout=timeout,
        )


class ProjectApi:
    def __init__(self, transport: Transport) -> None:
        self._transport = transport

    def get(
        self,
        *,
        mode: GetProjectMode | str | None = None,
        timeout: float | None = None,
    ) -> ProjectResponse:
        """GET /v1/project"""
        return self._transport.request(
            "GET",
            f"/v1/project",
            query={"mode": mode},
            decode=ProjectResponse.from_raw,
            timeout=timeout,
        )


class SwitchesApi:
    def __init__(self, transport: Transport) -> None:
        self._transport = transport

    def list(
        self,
        *,
        site_id: str | None = None,
        timeout: float | None = None,
    ) -> SwitchList:
        """GET /v1/switches"""
        return self._transport.request(
            "GET",
            f"/v1/switches",
            query={"siteId": site_id},
            decode=SwitchList.from_raw,
            timeout=timeout,
        )


class InnerspaceApi:
    """Every documented InnerSpace operation, grouped by resource."""

    def __init__(self, transport: Transport) -> None:
        self._transport = transport
        self.access_points = AccessPointsApi(transport)
        self.assets = AssetsApi(transport)
        self.floor_plans = FloorPlansApi(transport)
        self.inventory = InventoryApi(transport)
        self.project = ProjectApi(transport)
        self.switches = SwitchesApi(transport)

# Code generated from the official UniFi Site Manager API v1.0.0. DO NOT EDIT.
from __future__ import annotations

from collections.abc import AsyncIterator
from typing import Any, List

from ...core import Download, AsyncTransport, Upload
from ...core.http import segment
from ...core.model import list_of, map_of, open_enum
from ...core.pagination import iterate_offset_async, iterate_token_async
from ...core.stream import AsyncStream
from .models import (
    Host,
    HostDevices,
    HostDevicesPage,
    HostPage,
    HostResponse,
    IspMetricsQuery,
    IspMetricsQueryResponse,
    IspMetricsResponse,
    SdWanConfigListResponse,
    SdWanConfigResponse,
    SdWanConfigStatusResponse,
    Site,
    SitePage,
    WhoamiResponse,
)


class AsyncDevicesApi:
    def __init__(self, transport: AsyncTransport) -> None:
        self._transport = transport

    async def list(
        self,
        *,
        host_ids: List[str] | None = None,
        next_token: str | None = None,
        page_size: str | None = None,
        time: str | None = None,
        timeout: float | None = None,
    ) -> HostDevicesPage:
        """GET /v1/devices"""
        return await self._transport.request(
            "GET",
            f"/v1/devices",
            query={"hostIds[]": host_ids, "nextToken": next_token, "pageSize": page_size, "time": time},
            decode=HostDevicesPage.from_raw,
            timeout=timeout,
        )

    def iter_all(
        self,
        *,
        host_ids: List[str] | None = None,
        page_size: str | None = None,
        time: str | None = None,
        timeout: float | None = None,
    ) -> AsyncIterator[HostDevices]:
        """Yield every item, requesting further pages only when they are needed."""
        return iterate_token_async(
            lambda cursor: self.list(
                host_ids=host_ids, page_size=page_size, time=time, next_token=cursor, timeout=timeout
            )
        )


class AsyncHostsApi:
    def __init__(self, transport: AsyncTransport) -> None:
        self._transport = transport

    async def list(
        self,
        *,
        next_token: str | None = None,
        page_size: str | None = None,
        timeout: float | None = None,
    ) -> HostPage:
        """GET /v1/hosts"""
        return await self._transport.request(
            "GET",
            f"/v1/hosts",
            query={"nextToken": next_token, "pageSize": page_size},
            decode=HostPage.from_raw,
            timeout=timeout,
        )

    def iter_all(
        self,
        *,
        page_size: str | None = None,
        timeout: float | None = None,
    ) -> AsyncIterator[Host]:
        """Yield every item, requesting further pages only when they are needed."""
        return iterate_token_async(lambda cursor: self.list(page_size=page_size, next_token=cursor, timeout=timeout))

    async def get(
        self,
        id: str,
        *,
        timeout: float | None = None,
    ) -> HostResponse:
        """GET /v1/hosts/{id}"""
        return await self._transport.request(
            "GET",
            f"/v1/hosts/{segment(id)}",
            decode=HostResponse.from_raw,
            timeout=timeout,
        )


class AsyncIspMetricsApi:
    def __init__(self, transport: AsyncTransport) -> None:
        self._transport = transport

    async def get(
        self,
        type: str,
        *,
        begin_timestamp: str | None = None,
        duration: str | None = None,
        end_timestamp: str | None = None,
        timeout: float | None = None,
    ) -> IspMetricsResponse:
        """GET /v1/isp-metrics/{type}"""
        return await self._transport.request(
            "GET",
            f"/v1/isp-metrics/{segment(type)}",
            query={"beginTimestamp": begin_timestamp, "duration": duration, "endTimestamp": end_timestamp},
            decode=IspMetricsResponse.from_raw,
            timeout=timeout,
        )

    async def query(
        self,
        type: str,
        *,
        body: IspMetricsQuery | None = None,
        timeout: float | None = None,
    ) -> IspMetricsQueryResponse:
        """POST /v1/isp-metrics/{type}/query"""
        return await self._transport.request(
            "POST",
            f"/v1/isp-metrics/{segment(type)}/query",
            body=body,
            decode=IspMetricsQueryResponse.from_raw,
            timeout=timeout,
        )


class AsyncSdWanConfigsApi:
    def __init__(self, transport: AsyncTransport) -> None:
        self._transport = transport

    async def list(
        self,
        *,
        timeout: float | None = None,
    ) -> SdWanConfigListResponse:
        """GET /v1/sd-wan-configs"""
        return await self._transport.request(
            "GET",
            f"/v1/sd-wan-configs",
            decode=SdWanConfigListResponse.from_raw,
            timeout=timeout,
        )

    async def get(
        self,
        id: str,
        *,
        timeout: float | None = None,
    ) -> SdWanConfigResponse:
        """GET /v1/sd-wan-configs/{id}"""
        return await self._transport.request(
            "GET",
            f"/v1/sd-wan-configs/{segment(id)}",
            decode=SdWanConfigResponse.from_raw,
            timeout=timeout,
        )

    async def get_status(
        self,
        id: str,
        *,
        timeout: float | None = None,
    ) -> SdWanConfigStatusResponse:
        """GET /v1/sd-wan-configs/{id}/status"""
        return await self._transport.request(
            "GET",
            f"/v1/sd-wan-configs/{segment(id)}/status",
            decode=SdWanConfigStatusResponse.from_raw,
            timeout=timeout,
        )


class AsyncSitesApi:
    def __init__(self, transport: AsyncTransport) -> None:
        self._transport = transport

    async def list(
        self,
        *,
        next_token: str | None = None,
        page_size: str | None = None,
        timeout: float | None = None,
    ) -> SitePage:
        """GET /v1/sites"""
        return await self._transport.request(
            "GET",
            f"/v1/sites",
            query={"nextToken": next_token, "pageSize": page_size},
            decode=SitePage.from_raw,
            timeout=timeout,
        )

    def iter_all(
        self,
        *,
        page_size: str | None = None,
        timeout: float | None = None,
    ) -> AsyncIterator[Site]:
        """Yield every item, requesting further pages only when they are needed."""
        return iterate_token_async(lambda cursor: self.list(page_size=page_size, next_token=cursor, timeout=timeout))


class AsyncWhoamiApi:
    def __init__(self, transport: AsyncTransport) -> None:
        self._transport = transport

    async def get(
        self,
        *,
        timeout: float | None = None,
    ) -> WhoamiResponse:
        """GET /v1/whoami"""
        return await self._transport.request(
            "GET",
            f"/v1/whoami",
            decode=WhoamiResponse.from_raw,
            timeout=timeout,
        )


class AsyncSiteManagerApi:
    """Every documented Site Manager operation, grouped by resource."""

    def __init__(self, transport: AsyncTransport) -> None:
        self._transport = transport
        self.devices = AsyncDevicesApi(transport)
        self.hosts = AsyncHostsApi(transport)
        self.isp_metrics = AsyncIspMetricsApi(transport)
        self.sd_wan_configs = AsyncSdWanConfigsApi(transport)
        self.sites = AsyncSitesApi(transport)
        self.whoami = AsyncWhoamiApi(transport)

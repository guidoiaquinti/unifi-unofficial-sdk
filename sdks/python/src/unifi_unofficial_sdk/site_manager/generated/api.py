# Code generated from the official UniFi Site Manager API v1.0.0. DO NOT EDIT.
from __future__ import annotations

from collections.abc import Iterator
from typing import Any, List

from ...core import Download, Transport, Upload
from ...core.http import segment
from ...core.model import list_of, map_of, open_enum
from ...core.pagination import iterate_offset, iterate_token
from ...core.stream import Stream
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


class DevicesApi:
    def __init__(self, transport: Transport) -> None:
        self._transport = transport

    def list(
        self,
        *,
        host_ids: List[str] | None = None,
        next_token: str | None = None,
        page_size: str | None = None,
        time: str | None = None,
        timeout: float | None = None,
    ) -> HostDevicesPage:
        """GET /v1/devices"""
        return self._transport.request(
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
    ) -> Iterator[HostDevices]:
        """Yield every item, requesting further pages only when they are needed."""
        return iterate_token(
            lambda cursor: self.list(
                host_ids=host_ids, page_size=page_size, time=time, next_token=cursor, timeout=timeout
            )
        )


class HostsApi:
    def __init__(self, transport: Transport) -> None:
        self._transport = transport

    def list(
        self,
        *,
        next_token: str | None = None,
        page_size: str | None = None,
        timeout: float | None = None,
    ) -> HostPage:
        """GET /v1/hosts"""
        return self._transport.request(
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
    ) -> Iterator[Host]:
        """Yield every item, requesting further pages only when they are needed."""
        return iterate_token(lambda cursor: self.list(page_size=page_size, next_token=cursor, timeout=timeout))

    def get(
        self,
        id: str,
        *,
        timeout: float | None = None,
    ) -> HostResponse:
        """GET /v1/hosts/{id}"""
        return self._transport.request(
            "GET",
            f"/v1/hosts/{segment(id)}",
            decode=HostResponse.from_raw,
            timeout=timeout,
        )


class IspMetricsApi:
    def __init__(self, transport: Transport) -> None:
        self._transport = transport

    def get(
        self,
        type: str,
        *,
        begin_timestamp: str | None = None,
        duration: str | None = None,
        end_timestamp: str | None = None,
        timeout: float | None = None,
    ) -> IspMetricsResponse:
        """GET /v1/isp-metrics/{type}"""
        return self._transport.request(
            "GET",
            f"/v1/isp-metrics/{segment(type)}",
            query={"beginTimestamp": begin_timestamp, "duration": duration, "endTimestamp": end_timestamp},
            decode=IspMetricsResponse.from_raw,
            timeout=timeout,
        )

    def query(
        self,
        type: str,
        *,
        body: IspMetricsQuery | None = None,
        timeout: float | None = None,
    ) -> IspMetricsQueryResponse:
        """POST /v1/isp-metrics/{type}/query"""
        return self._transport.request(
            "POST",
            f"/v1/isp-metrics/{segment(type)}/query",
            body=body,
            decode=IspMetricsQueryResponse.from_raw,
            timeout=timeout,
        )


class SdWanConfigsApi:
    def __init__(self, transport: Transport) -> None:
        self._transport = transport

    def list(
        self,
        *,
        timeout: float | None = None,
    ) -> SdWanConfigListResponse:
        """GET /v1/sd-wan-configs"""
        return self._transport.request(
            "GET",
            f"/v1/sd-wan-configs",
            decode=SdWanConfigListResponse.from_raw,
            timeout=timeout,
        )

    def get(
        self,
        id: str,
        *,
        timeout: float | None = None,
    ) -> SdWanConfigResponse:
        """GET /v1/sd-wan-configs/{id}"""
        return self._transport.request(
            "GET",
            f"/v1/sd-wan-configs/{segment(id)}",
            decode=SdWanConfigResponse.from_raw,
            timeout=timeout,
        )

    def get_status(
        self,
        id: str,
        *,
        timeout: float | None = None,
    ) -> SdWanConfigStatusResponse:
        """GET /v1/sd-wan-configs/{id}/status"""
        return self._transport.request(
            "GET",
            f"/v1/sd-wan-configs/{segment(id)}/status",
            decode=SdWanConfigStatusResponse.from_raw,
            timeout=timeout,
        )


class SitesApi:
    def __init__(self, transport: Transport) -> None:
        self._transport = transport

    def list(
        self,
        *,
        next_token: str | None = None,
        page_size: str | None = None,
        timeout: float | None = None,
    ) -> SitePage:
        """GET /v1/sites"""
        return self._transport.request(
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
    ) -> Iterator[Site]:
        """Yield every item, requesting further pages only when they are needed."""
        return iterate_token(lambda cursor: self.list(page_size=page_size, next_token=cursor, timeout=timeout))


class WhoamiApi:
    def __init__(self, transport: Transport) -> None:
        self._transport = transport

    def get(
        self,
        *,
        timeout: float | None = None,
    ) -> WhoamiResponse:
        """GET /v1/whoami"""
        return self._transport.request(
            "GET",
            f"/v1/whoami",
            decode=WhoamiResponse.from_raw,
            timeout=timeout,
        )


class SiteManagerApi:
    """Every documented Site Manager operation, grouped by resource."""

    def __init__(self, transport: Transport) -> None:
        self._transport = transport
        self.devices = DevicesApi(transport)
        self.hosts = HostsApi(transport)
        self.isp_metrics = IspMetricsApi(transport)
        self.sd_wan_configs = SdWanConfigsApi(transport)
        self.sites = SitesApi(transport)
        self.whoami = WhoamiApi(transport)

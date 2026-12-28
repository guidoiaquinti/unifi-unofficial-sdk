# Code generated from the official UniFi Site Manager API v1.0.0. DO NOT EDIT.
from __future__ import annotations

from enum import Enum
from typing import Any, Union

from ...core import Download, Model, UnknownVariant
from ...core.model import UNSET, Unset, decode_variant, list_of, map_of, open_enum

API_VERSION = "v1.0.0"


class Device(Model):
    """Device object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        adoption_time: str | None | Unset = UNSET,
        firmware_status: str | Unset = UNSET,
        id: str | Unset = UNSET,
        ip: str | Unset = UNSET,
        is_console: bool | None | Unset = UNSET,
        is_managed: bool | None | Unset = UNSET,
        mac: str | Unset = UNSET,
        model: str | Unset = UNSET,
        name: str | Unset = UNSET,
        note: str | None | Unset = UNSET,
        product_line: str | None | Unset = UNSET,
        shortname: str | Unset = UNSET,
        startup_time: str | None | Unset = UNSET,
        status: str | Unset = UNSET,
        uidb: Any | Unset = UNSET,
        update_available: str | None | Unset = UNSET,
        version: str | Unset = UNSET,
    ) -> None:
        super().__init__(
            {
                "adoptionTime": adoption_time,
                "firmwareStatus": firmware_status,
                "id": id,
                "ip": ip,
                "isConsole": is_console,
                "isManaged": is_managed,
                "mac": mac,
                "model": model,
                "name": name,
                "note": note,
                "productLine": product_line,
                "shortname": shortname,
                "startupTime": startup_time,
                "status": status,
                "uidb": uidb,
                "updateAvailable": update_available,
                "version": version,
            }
        )

    @property
    def adoption_time(self) -> str | None:
        return self._optional("adoptionTime")

    @property
    def firmware_status(self) -> str | None:
        return self._optional("firmwareStatus")

    @property
    def id(self) -> str | None:
        return self._optional("id")

    @property
    def ip(self) -> str | None:
        return self._optional("ip")

    @property
    def is_console(self) -> bool | None:
        return self._optional("isConsole")

    @property
    def is_managed(self) -> bool | None:
        return self._optional("isManaged")

    @property
    def mac(self) -> str | None:
        return self._optional("mac")

    @property
    def model(self) -> str | None:
        return self._optional("model")

    @property
    def name(self) -> str | None:
        return self._optional("name")

    @property
    def note(self) -> str | None:
        return self._optional("note")

    @property
    def product_line(self) -> str | None:
        return self._optional("productLine")

    @property
    def shortname(self) -> str | None:
        return self._optional("shortname")

    @property
    def startup_time(self) -> str | None:
        return self._optional("startupTime")

    @property
    def status(self) -> str | None:
        return self._optional("status")

    @property
    def uidb(self) -> Any:
        return self._optional("uidb")

    @property
    def update_available(self) -> str | None:
        return self._optional("updateAvailable")

    @property
    def version(self) -> str | None:
        return self._optional("version")


class Host(Model):
    """Host object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        hardware_id: str | Unset = UNSET,
        id: str | Unset = UNSET,
        ip_address: str | Unset = UNSET,
        is_blocked: bool | Unset = UNSET,
        last_connection_state_change: str | Unset = UNSET,
        latest_backup_time: str | Unset = UNSET,
        owner: bool | Unset = UNSET,
        registration_time: str | Unset = UNSET,
        reported_state: Any | Unset = UNSET,
        type: str | Unset = UNSET,
        user_data: Any | Unset = UNSET,
    ) -> None:
        super().__init__(
            {
                "hardwareId": hardware_id,
                "id": id,
                "ipAddress": ip_address,
                "isBlocked": is_blocked,
                "lastConnectionStateChange": last_connection_state_change,
                "latestBackupTime": latest_backup_time,
                "owner": owner,
                "registrationTime": registration_time,
                "reportedState": reported_state,
                "type": type,
                "userData": user_data,
            }
        )

    @property
    def hardware_id(self) -> str | None:
        return self._optional("hardwareId")

    @property
    def id(self) -> str | None:
        return self._optional("id")

    @property
    def ip_address(self) -> str | None:
        return self._optional("ipAddress")

    @property
    def is_blocked(self) -> bool | None:
        return self._optional("isBlocked")

    @property
    def last_connection_state_change(self) -> str | None:
        return self._optional("lastConnectionStateChange")

    @property
    def latest_backup_time(self) -> str | None:
        return self._optional("latestBackupTime")

    @property
    def owner(self) -> bool | None:
        return self._optional("owner")

    @property
    def registration_time(self) -> str | None:
        return self._optional("registrationTime")

    @property
    def reported_state(self) -> Any:
        return self._optional("reportedState")

    @property
    def type(self) -> str | None:
        return self._optional("type")

    @property
    def user_data(self) -> Any:
        return self._optional("userData")


class HostDevices(Model):
    """HostDevices object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        devices: list[Device | None] | Unset = UNSET,
        host_id: str | Unset = UNSET,
        host_name: str | Unset = UNSET,
        updated_at: str | Unset = UNSET,
    ) -> None:
        super().__init__(
            {
                "devices": devices,
                "hostId": host_id,
                "hostName": host_name,
                "updatedAt": updated_at,
            }
        )

    @property
    def devices(self) -> list[Device | None] | None:
        return self._optional("devices", list_of(Device.from_raw))

    @property
    def host_id(self) -> str | None:
        return self._optional("hostId")

    @property
    def host_name(self) -> str | None:
        return self._optional("hostName")

    @property
    def updated_at(self) -> str | None:
        return self._optional("updatedAt")


class HostDevicesPage(Model):
    """HostDevicesPage object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        code: Any | Unset = UNSET,
        data: list[HostDevices | None] | Unset = UNSET,
        http_status_code: int | Unset = UNSET,
        next_token: str | Unset = UNSET,
        trace_id: str | Unset = UNSET,
    ) -> None:
        super().__init__(
            {
                "code": code,
                "data": data,
                "httpStatusCode": http_status_code,
                "nextToken": next_token,
                "traceId": trace_id,
            }
        )

    @property
    def code(self) -> Any:
        return self._optional("code")

    @property
    def data(self) -> list[HostDevices | None] | None:
        return self._optional("data", list_of(HostDevices.from_raw))

    @property
    def http_status_code(self) -> int | None:
        return self._optional("httpStatusCode")

    @property
    def next_token(self) -> str | None:
        return self._optional("nextToken")

    @property
    def trace_id(self) -> str | None:
        return self._optional("traceId")


class HostPage(Model):
    """HostPage object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        code: Any | Unset = UNSET,
        data: list[Host] | Unset = UNSET,
        http_status_code: int | Unset = UNSET,
        next_token: str | Unset = UNSET,
        trace_id: str | Unset = UNSET,
    ) -> None:
        super().__init__(
            {
                "code": code,
                "data": data,
                "httpStatusCode": http_status_code,
                "nextToken": next_token,
                "traceId": trace_id,
            }
        )

    @property
    def code(self) -> Any:
        return self._optional("code")

    @property
    def data(self) -> list[Host] | None:
        return self._optional("data", list_of(Host.from_raw))

    @property
    def http_status_code(self) -> int | None:
        return self._optional("httpStatusCode")

    @property
    def next_token(self) -> str | None:
        return self._optional("nextToken")

    @property
    def trace_id(self) -> str | None:
        return self._optional("traceId")


class HostResponse(Model):
    """HostResponse object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        data: Host | Unset = UNSET,
        http_status_code: int | Unset = UNSET,
        trace_id: str | Unset = UNSET,
    ) -> None:
        super().__init__(
            {
                "data": data,
                "httpStatusCode": http_status_code,
                "traceId": trace_id,
            }
        )

    @property
    def data(self) -> Host | None:
        return self._optional("data", Host.from_raw)

    @property
    def http_status_code(self) -> int | None:
        return self._optional("httpStatusCode")

    @property
    def trace_id(self) -> str | None:
        return self._optional("traceId")


class IspMetrics(Model):
    """IspMetrics object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        host_id: str | Unset = UNSET,
        metric_type: str | Unset = UNSET,
        periods: list[IspMetricsPeriod | None] | Unset = UNSET,
        site_id: str | Unset = UNSET,
    ) -> None:
        super().__init__(
            {
                "hostId": host_id,
                "metricType": metric_type,
                "periods": periods,
                "siteId": site_id,
            }
        )

    @property
    def host_id(self) -> str | None:
        return self._optional("hostId")

    @property
    def metric_type(self) -> str | None:
        return self._optional("metricType")

    @property
    def periods(self) -> list[IspMetricsPeriod | None] | None:
        return self._optional("periods", list_of(IspMetricsPeriod.from_raw))

    @property
    def site_id(self) -> str | None:
        return self._optional("siteId")


class IspMetricsPeriod(Model):
    """IspMetricsPeriod object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        data: IspMetricsPeriodData | Unset = UNSET,
        metric_time: str | Unset = UNSET,
        version: str | Unset = UNSET,
    ) -> None:
        super().__init__(
            {
                "data": data,
                "metricTime": metric_time,
                "version": version,
            }
        )

    @property
    def data(self) -> IspMetricsPeriodData | None:
        return self._optional("data", IspMetricsPeriodData.from_raw)

    @property
    def metric_time(self) -> str | None:
        return self._optional("metricTime")

    @property
    def version(self) -> str | None:
        return self._optional("version")


class IspMetricsPeriodData(Model):
    """IspMetricsPeriodData object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        wan: IspMetricsPeriodDataWan | Unset = UNSET,
    ) -> None:
        super().__init__(
            {
                "wan": wan,
            }
        )

    @property
    def wan(self) -> IspMetricsPeriodDataWan | None:
        return self._optional("wan", IspMetricsPeriodDataWan.from_raw)


class IspMetricsPeriodDataWan(Model):
    """IspMetricsPeriodDataWan object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        avg_latency: int | Unset = UNSET,
        download_kbps: int | Unset = UNSET,
        downtime: int | Unset = UNSET,
        isp_asn: str | Unset = UNSET,
        isp_name: str | Unset = UNSET,
        max_latency: int | Unset = UNSET,
        packet_loss: int | Unset = UNSET,
        upload_kbps: int | Unset = UNSET,
        uptime: int | Unset = UNSET,
    ) -> None:
        super().__init__(
            {
                "avgLatency": avg_latency,
                "download_kbps": download_kbps,
                "downtime": downtime,
                "ispAsn": isp_asn,
                "ispName": isp_name,
                "maxLatency": max_latency,
                "packetLoss": packet_loss,
                "upload_kbps": upload_kbps,
                "uptime": uptime,
            }
        )

    @property
    def avg_latency(self) -> int | None:
        return self._optional("avgLatency")

    @property
    def download_kbps(self) -> int | None:
        return self._optional("download_kbps")

    @property
    def downtime(self) -> int | None:
        return self._optional("downtime")

    @property
    def isp_asn(self) -> str | None:
        return self._optional("ispAsn")

    @property
    def isp_name(self) -> str | None:
        return self._optional("ispName")

    @property
    def max_latency(self) -> int | None:
        return self._optional("maxLatency")

    @property
    def packet_loss(self) -> int | None:
        return self._optional("packetLoss")

    @property
    def upload_kbps(self) -> int | None:
        return self._optional("upload_kbps")

    @property
    def uptime(self) -> int | None:
        return self._optional("uptime")


class IspMetricsQuery(Model):
    """IspMetricsQuery object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        sites: list[IspMetricsQuerySite | None] | Unset = UNSET,
    ) -> None:
        super().__init__(
            {
                "sites": sites,
            }
        )

    @property
    def sites(self) -> list[IspMetricsQuerySite | None] | None:
        return self._optional("sites", list_of(IspMetricsQuerySite.from_raw))


class IspMetricsQueryResponse(Model):
    """IspMetricsQueryResponse object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        data: IspMetricsQueryResult | None | Unset = UNSET,
        http_status_code: int | Unset = UNSET,
        trace_id: str | Unset = UNSET,
    ) -> None:
        super().__init__(
            {
                "data": data,
                "httpStatusCode": http_status_code,
                "traceId": trace_id,
            }
        )

    @property
    def data(self) -> IspMetricsQueryResult | None:
        return self._optional("data", IspMetricsQueryResult.from_raw)

    @property
    def http_status_code(self) -> int | None:
        return self._optional("httpStatusCode")

    @property
    def trace_id(self) -> str | None:
        return self._optional("traceId")


class IspMetricsQueryResult(Model):
    """IspMetricsQueryResult object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        message: str | None | Unset = UNSET,
        metrics: list[IspMetrics | None] | Unset = UNSET,
        status: str | None | Unset = UNSET,
    ) -> None:
        super().__init__(
            {
                "message": message,
                "metrics": metrics,
                "status": status,
            }
        )

    @property
    def message(self) -> str | None:
        return self._optional("message")

    @property
    def metrics(self) -> list[IspMetrics | None] | None:
        return self._optional("metrics", list_of(IspMetrics.from_raw))

    @property
    def status(self) -> str | None:
        return self._optional("status")


class IspMetricsQuerySite(Model):
    """IspMetricsQuerySite object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        host_id: str,
        site_id: str,
        begin_timestamp: str | Unset = UNSET,
        end_timestamp: str | Unset = UNSET,
    ) -> None:
        super().__init__(
            {
                "beginTimestamp": begin_timestamp,
                "endTimestamp": end_timestamp,
                "hostId": host_id,
                "siteId": site_id,
            }
        )

    @property
    def begin_timestamp(self) -> str | None:
        return self._optional("beginTimestamp")

    @property
    def end_timestamp(self) -> str | None:
        return self._optional("endTimestamp")

    @property
    def host_id(self) -> str:
        return self._required("hostId")

    @property
    def site_id(self) -> str:
        return self._required("siteId")


class IspMetricsResponse(Model):
    """IspMetricsResponse object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        data: list[IspMetrics | None] | Unset = UNSET,
        http_status_code: int | Unset = UNSET,
        trace_id: str | Unset = UNSET,
    ) -> None:
        super().__init__(
            {
                "data": data,
                "httpStatusCode": http_status_code,
                "traceId": trace_id,
            }
        )

    @property
    def data(self) -> list[IspMetrics | None] | None:
        return self._optional("data", list_of(IspMetrics.from_raw))

    @property
    def http_status_code(self) -> int | None:
        return self._optional("httpStatusCode")

    @property
    def trace_id(self) -> str | None:
        return self._optional("traceId")


class SdWanConfig(Model):
    """SdWanConfig object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        hubs: list[SdWanConfigHub] | Unset = UNSET,
        id: str | Unset = UNSET,
        name: str | Unset = UNSET,
        settings: SdWanConfigSettings | Unset = UNSET,
        spokes: list[SdWanConfigSpoke] | Unset = UNSET,
        type: SdWanConfigType | str | Unset = UNSET,
        variant: SdWanConfigVariant | str | Unset = UNSET,
    ) -> None:
        super().__init__(
            {
                "hubs": hubs,
                "id": id,
                "name": name,
                "settings": settings,
                "spokes": spokes,
                "type": type,
                "variant": variant,
            }
        )

    @property
    def hubs(self) -> list[SdWanConfigHub] | None:
        return self._optional("hubs", list_of(SdWanConfigHub.from_raw))

    @property
    def id(self) -> str | None:
        return self._optional("id")

    @property
    def name(self) -> str | None:
        return self._optional("name")

    @property
    def settings(self) -> SdWanConfigSettings | None:
        return self._optional("settings", SdWanConfigSettings.from_raw)

    @property
    def spokes(self) -> list[SdWanConfigSpoke] | None:
        return self._optional("spokes", list_of(SdWanConfigSpoke.from_raw))

    @property
    def type(self) -> SdWanConfigType | str | None:
        return self._optional("type", open_enum(SdWanConfigType))

    @property
    def variant(self) -> SdWanConfigVariant | str | None:
        return self._optional("variant", open_enum(SdWanConfigVariant))


class SdWanConfigHub(Model):
    """SdWanConfigHub object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        host_id: str | Unset = UNSET,
        id: str | Unset = UNSET,
        network_ids: list[str] | Unset = UNSET,
        primary_wan: str | Unset = UNSET,
        routes: list[str] | Unset = UNSET,
        site_id: str | Unset = UNSET,
        wan_failover: bool | Unset = UNSET,
    ) -> None:
        super().__init__(
            {
                "hostId": host_id,
                "id": id,
                "networkIds": network_ids,
                "primaryWan": primary_wan,
                "routes": routes,
                "siteId": site_id,
                "wanFailover": wan_failover,
            }
        )

    @property
    def host_id(self) -> str | None:
        return self._optional("hostId")

    @property
    def id(self) -> str | None:
        return self._optional("id")

    @property
    def network_ids(self) -> list[str] | None:
        return self._optional("networkIds")

    @property
    def primary_wan(self) -> str | None:
        return self._optional("primaryWan")

    @property
    def routes(self) -> list[str] | None:
        return self._optional("routes")

    @property
    def site_id(self) -> str | None:
        return self._optional("siteId")

    @property
    def wan_failover(self) -> bool | None:
        return self._optional("wanFailover")


class SdWanConfigListResponse(Model):
    """SdWanConfigListResponse object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        data: list[SdWanConfigSummary] | Unset = UNSET,
        http_status_code: int | Unset = UNSET,
        trace_id: str | Unset = UNSET,
    ) -> None:
        super().__init__(
            {
                "data": data,
                "httpStatusCode": http_status_code,
                "traceId": trace_id,
            }
        )

    @property
    def data(self) -> list[SdWanConfigSummary] | None:
        return self._optional("data", list_of(SdWanConfigSummary.from_raw))

    @property
    def http_status_code(self) -> int | None:
        return self._optional("httpStatusCode")

    @property
    def trace_id(self) -> str | None:
        return self._optional("traceId")


class SdWanConfigResponse(Model):
    """SdWanConfigResponse object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        data: SdWanConfig | None | Unset = UNSET,
        http_status_code: int | Unset = UNSET,
        trace_id: str | Unset = UNSET,
    ) -> None:
        super().__init__(
            {
                "data": data,
                "httpStatusCode": http_status_code,
                "traceId": trace_id,
            }
        )

    @property
    def data(self) -> SdWanConfig | None:
        return self._optional("data", SdWanConfig.from_raw)

    @property
    def http_status_code(self) -> int | None:
        return self._optional("httpStatusCode")

    @property
    def trace_id(self) -> str | None:
        return self._optional("traceId")


class SdWanConfigSettings(Model):
    """SdWanConfigSettings object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        hubs_interconnect: bool | None | Unset = UNSET,
        spoke_standard_settings_enabled: bool | Unset = UNSET,
        spoke_standard_settings_values: SdWanConfigSettingsSpokeStandardSettingsValues | None | Unset = UNSET,
        spoke_to_hub_routing: SdWanConfigSettingsSpokeToHubRouting | str | None | Unset = UNSET,
        spoke_to_hub_tunnels_mode: SdWanConfigSettingsSpokeToHubTunnelsMode | str | Unset = UNSET,
        spokes_auto_scale_and_nat_enabled: bool | Unset = UNSET,
        spokes_auto_scale_and_nat_range: str | None | Unset = UNSET,
        spokes_isolate: bool | Unset = UNSET,
    ) -> None:
        super().__init__(
            {
                "hubsInterconnect": hubs_interconnect,
                "spokeStandardSettingsEnabled": spoke_standard_settings_enabled,
                "spokeStandardSettingsValues": spoke_standard_settings_values,
                "spokeToHubRouting": spoke_to_hub_routing,
                "spokeToHubTunnelsMode": spoke_to_hub_tunnels_mode,
                "spokesAutoScaleAndNatEnabled": spokes_auto_scale_and_nat_enabled,
                "spokesAutoScaleAndNatRange": spokes_auto_scale_and_nat_range,
                "spokesIsolate": spokes_isolate,
            }
        )

    @property
    def hubs_interconnect(self) -> bool | None:
        return self._optional("hubsInterconnect")

    @property
    def spoke_standard_settings_enabled(self) -> bool | None:
        return self._optional("spokeStandardSettingsEnabled")

    @property
    def spoke_standard_settings_values(self) -> SdWanConfigSettingsSpokeStandardSettingsValues | None:
        return self._optional("spokeStandardSettingsValues", SdWanConfigSettingsSpokeStandardSettingsValues.from_raw)

    @property
    def spoke_to_hub_routing(self) -> SdWanConfigSettingsSpokeToHubRouting | str | None:
        return self._optional("spokeToHubRouting", open_enum(SdWanConfigSettingsSpokeToHubRouting))

    @property
    def spoke_to_hub_tunnels_mode(self) -> SdWanConfigSettingsSpokeToHubTunnelsMode | str | None:
        return self._optional("spokeToHubTunnelsMode", open_enum(SdWanConfigSettingsSpokeToHubTunnelsMode))

    @property
    def spokes_auto_scale_and_nat_enabled(self) -> bool | None:
        return self._optional("spokesAutoScaleAndNatEnabled")

    @property
    def spokes_auto_scale_and_nat_range(self) -> str | None:
        return self._optional("spokesAutoScaleAndNatRange")

    @property
    def spokes_isolate(self) -> bool | None:
        return self._optional("spokesIsolate")


class SdWanConfigSettingsSpokeStandardSettingsValues(Model):
    """SdWanConfigSettingsSpokeStandardSettingsValues object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        primary_wan: str | None | Unset = UNSET,
        wan_failover: bool | None | Unset = UNSET,
    ) -> None:
        super().__init__(
            {
                "primaryWan": primary_wan,
                "wanFailover": wan_failover,
            }
        )

    @property
    def primary_wan(self) -> str | None:
        return self._optional("primaryWan")

    @property
    def wan_failover(self) -> bool | None:
        return self._optional("wanFailover")


class SdWanConfigSettingsSpokeToHubRouting(str, Enum):
    """Known values. Newer values are returned as plain strings."""

    CUSTOM = "custom"
    GEO = "geo"


class SdWanConfigSettingsSpokeToHubTunnelsMode(str, Enum):
    """Known values. Newer values are returned as plain strings."""

    MAX_RESILIENCY = "maxResiliency"
    REDUNDANT = "redundant"
    SCALABLE = "scalable"


class SdWanConfigSpoke(Model):
    """SdWanConfigSpoke object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        host_id: str | Unset = UNSET,
        hubs_priority: list[str] | Unset = UNSET,
        id: str | Unset = UNSET,
        network_ids: list[str] | Unset = UNSET,
        primary_wan: str | Unset = UNSET,
        routes: list[str] | Unset = UNSET,
        site_id: str | Unset = UNSET,
        wan_failover: bool | Unset = UNSET,
    ) -> None:
        super().__init__(
            {
                "hostId": host_id,
                "hubsPriority": hubs_priority,
                "id": id,
                "networkIds": network_ids,
                "primaryWan": primary_wan,
                "routes": routes,
                "siteId": site_id,
                "wanFailover": wan_failover,
            }
        )

    @property
    def host_id(self) -> str | None:
        return self._optional("hostId")

    @property
    def hubs_priority(self) -> list[str] | None:
        return self._optional("hubsPriority")

    @property
    def id(self) -> str | None:
        return self._optional("id")

    @property
    def network_ids(self) -> list[str] | None:
        return self._optional("networkIds")

    @property
    def primary_wan(self) -> str | None:
        return self._optional("primaryWan")

    @property
    def routes(self) -> list[str] | None:
        return self._optional("routes")

    @property
    def site_id(self) -> str | None:
        return self._optional("siteId")

    @property
    def wan_failover(self) -> bool | None:
        return self._optional("wanFailover")


class SdWanConfigStatus(Model):
    """SdWanConfigStatus object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        errors: list[dict[str, Any | None]] | Unset = UNSET,
        fingerprint: str | Unset = UNSET,
        generate_status: SdWanConfigStatusGenerateStatus | str | Unset = UNSET,
        hubs: list[SdWanConfigStatusHub] | Unset = UNSET,
        id: str | Unset = UNSET,
        last_generated_at: int | Unset = UNSET,
        spokes: list[SdWanConfigStatusSpoke] | Unset = UNSET,
        updated_at: int | Unset = UNSET,
        warnings: list[dict[str, Any | None]] | Unset = UNSET,
    ) -> None:
        super().__init__(
            {
                "errors": errors,
                "fingerprint": fingerprint,
                "generateStatus": generate_status,
                "hubs": hubs,
                "id": id,
                "lastGeneratedAt": last_generated_at,
                "spokes": spokes,
                "updatedAt": updated_at,
                "warnings": warnings,
            }
        )

    @property
    def errors(self) -> list[dict[str, Any | None]] | None:
        return self._optional("errors")

    @property
    def fingerprint(self) -> str | None:
        return self._optional("fingerprint")

    @property
    def generate_status(self) -> SdWanConfigStatusGenerateStatus | str | None:
        return self._optional("generateStatus", open_enum(SdWanConfigStatusGenerateStatus))

    @property
    def hubs(self) -> list[SdWanConfigStatusHub] | None:
        return self._optional("hubs", list_of(SdWanConfigStatusHub.from_raw))

    @property
    def id(self) -> str | None:
        return self._optional("id")

    @property
    def last_generated_at(self) -> int | None:
        return self._optional("lastGeneratedAt")

    @property
    def spokes(self) -> list[SdWanConfigStatusSpoke] | None:
        return self._optional("spokes", list_of(SdWanConfigStatusSpoke.from_raw))

    @property
    def updated_at(self) -> int | None:
        return self._optional("updatedAt")

    @property
    def warnings(self) -> list[dict[str, Any | None]] | None:
        return self._optional("warnings")


class SdWanConfigStatusGenerateStatus(str, Enum):
    """Known values. Newer values are returned as plain strings."""

    OK = "OK"
    GENERATING = "GENERATING"
    GENERATE_FAILED = "GENERATE_FAILED"


class SdWanConfigStatusHub(Model):
    """SdWanConfigStatusHub object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        apply_status: SdWanConfigStatusHubApplyStatus | str | Unset = UNSET,
        errors: list[dict[str, Any]] | Unset = UNSET,
        host_id: str | Unset = UNSET,
        id: str | Unset = UNSET,
        name: str | Unset = UNSET,
        networks: list[SdWanConfigStatusHubNetwork] | Unset = UNSET,
        number_of_tunnels_used_by_other_features: int | Unset = UNSET,
        primary_wan_status: SdWanConfigStatusHubPrimaryWanStatus | Unset = UNSET,
        routes: list[SdWanConfigStatusHubRoute] | Unset = UNSET,
        secondary_wan_status: SdWanConfigStatusHubSecondaryWanStatus | Unset = UNSET,
        site_id: str | Unset = UNSET,
        warnings: list[dict[str, Any]] | Unset = UNSET,
    ) -> None:
        super().__init__(
            {
                "applyStatus": apply_status,
                "errors": errors,
                "hostId": host_id,
                "id": id,
                "name": name,
                "networks": networks,
                "numberOfTunnelsUsedByOtherFeatures": number_of_tunnels_used_by_other_features,
                "primaryWanStatus": primary_wan_status,
                "routes": routes,
                "secondaryWanStatus": secondary_wan_status,
                "siteId": site_id,
                "warnings": warnings,
            }
        )

    @property
    def apply_status(self) -> SdWanConfigStatusHubApplyStatus | str | None:
        return self._optional("applyStatus", open_enum(SdWanConfigStatusHubApplyStatus))

    @property
    def errors(self) -> list[dict[str, Any]] | None:
        return self._optional("errors")

    @property
    def host_id(self) -> str | None:
        return self._optional("hostId")

    @property
    def id(self) -> str | None:
        return self._optional("id")

    @property
    def name(self) -> str | None:
        return self._optional("name")

    @property
    def networks(self) -> list[SdWanConfigStatusHubNetwork] | None:
        return self._optional("networks", list_of(SdWanConfigStatusHubNetwork.from_raw))

    @property
    def number_of_tunnels_used_by_other_features(self) -> int | None:
        return self._optional("numberOfTunnelsUsedByOtherFeatures")

    @property
    def primary_wan_status(self) -> SdWanConfigStatusHubPrimaryWanStatus | None:
        return self._optional("primaryWanStatus", SdWanConfigStatusHubPrimaryWanStatus.from_raw)

    @property
    def routes(self) -> list[SdWanConfigStatusHubRoute] | None:
        return self._optional("routes", list_of(SdWanConfigStatusHubRoute.from_raw))

    @property
    def secondary_wan_status(self) -> SdWanConfigStatusHubSecondaryWanStatus | None:
        return self._optional("secondaryWanStatus", SdWanConfigStatusHubSecondaryWanStatus.from_raw)

    @property
    def site_id(self) -> str | None:
        return self._optional("siteId")

    @property
    def warnings(self) -> list[dict[str, Any]] | None:
        return self._optional("warnings")


class SdWanConfigStatusHubApplyStatus(str, Enum):
    """Known values. Newer values are returned as plain strings."""

    OK = "ok"
    CREATING = "creating"
    UPDATING = "updating"
    REMOVING = "removing"
    CREATE_FAILED = "createFailed"
    UPDATE_FAILED = "updateFailed"
    REMOVE_FAILED = "removeFailed"


class SdWanConfigStatusHubNetwork(Model):
    """SdWanConfigStatusHubNetwork object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        errors: list[dict[str, Any]] | Unset = UNSET,
        name: str | Unset = UNSET,
        network_id: str | Unset = UNSET,
        warnings: list[dict[str, Any]] | Unset = UNSET,
    ) -> None:
        super().__init__(
            {
                "errors": errors,
                "name": name,
                "networkId": network_id,
                "warnings": warnings,
            }
        )

    @property
    def errors(self) -> list[dict[str, Any]] | None:
        return self._optional("errors")

    @property
    def name(self) -> str | None:
        return self._optional("name")

    @property
    def network_id(self) -> str | None:
        return self._optional("networkId")

    @property
    def warnings(self) -> list[dict[str, Any]] | None:
        return self._optional("warnings")


class SdWanConfigStatusHubPrimaryWanStatus(Model):
    """SdWanConfigStatusHubPrimaryWanStatus object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        internet_issues: list[dict[str, Any | None]] | Unset = UNSET,
        ip: str | Unset = UNSET,
        latency: float | None | Unset = UNSET,
        wan_id: str | Unset = UNSET,
    ) -> None:
        super().__init__(
            {
                "internetIssues": internet_issues,
                "ip": ip,
                "latency": latency,
                "wanId": wan_id,
            }
        )

    @property
    def internet_issues(self) -> list[dict[str, Any | None]] | None:
        return self._optional("internetIssues")

    @property
    def ip(self) -> str | None:
        return self._optional("ip")

    @property
    def latency(self) -> float | None:
        return self._optional("latency")

    @property
    def wan_id(self) -> str | None:
        return self._optional("wanId")


class SdWanConfigStatusHubRoute(Model):
    """SdWanConfigStatusHubRoute object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        errors: list[dict[str, Any]] | Unset = UNSET,
        route_value: str | Unset = UNSET,
        warnings: list[dict[str, Any]] | Unset = UNSET,
    ) -> None:
        super().__init__(
            {
                "errors": errors,
                "routeValue": route_value,
                "warnings": warnings,
            }
        )

    @property
    def errors(self) -> list[dict[str, Any]] | None:
        return self._optional("errors")

    @property
    def route_value(self) -> str | None:
        return self._optional("routeValue")

    @property
    def warnings(self) -> list[dict[str, Any]] | None:
        return self._optional("warnings")


class SdWanConfigStatusHubSecondaryWanStatus(Model):
    """SdWanConfigStatusHubSecondaryWanStatus object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        internet_issues: list[dict[str, Any | None]] | Unset = UNSET,
        ip: str | Unset = UNSET,
        latency: float | None | Unset = UNSET,
        wan_id: str | Unset = UNSET,
    ) -> None:
        super().__init__(
            {
                "internetIssues": internet_issues,
                "ip": ip,
                "latency": latency,
                "wanId": wan_id,
            }
        )

    @property
    def internet_issues(self) -> list[dict[str, Any | None]] | None:
        return self._optional("internetIssues")

    @property
    def ip(self) -> str | None:
        return self._optional("ip")

    @property
    def latency(self) -> float | None:
        return self._optional("latency")

    @property
    def wan_id(self) -> str | None:
        return self._optional("wanId")


class SdWanConfigStatusResponse(Model):
    """SdWanConfigStatusResponse object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        data: SdWanConfigStatus | None | Unset = UNSET,
        http_status_code: int | Unset = UNSET,
        trace_id: str | Unset = UNSET,
    ) -> None:
        super().__init__(
            {
                "data": data,
                "httpStatusCode": http_status_code,
                "traceId": trace_id,
            }
        )

    @property
    def data(self) -> SdWanConfigStatus | None:
        return self._optional("data", SdWanConfigStatus.from_raw)

    @property
    def http_status_code(self) -> int | None:
        return self._optional("httpStatusCode")

    @property
    def trace_id(self) -> str | None:
        return self._optional("traceId")


class SdWanConfigStatusSpoke(Model):
    """SdWanConfigStatusSpoke object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        apply_status: SdWanConfigStatusSpokeApplyStatus | str | Unset = UNSET,
        connections: list[SdWanConfigStatusSpokeConnection] | Unset = UNSET,
        errors: list[dict[str, Any]] | Unset = UNSET,
        host_id: str | Unset = UNSET,
        id: str | Unset = UNSET,
        name: str | Unset = UNSET,
        networks: list[SdWanConfigStatusSpokeNetwork] | Unset = UNSET,
        number_of_tunnels_used_by_other_features: int | Unset = UNSET,
        primary_wan_status: SdWanConfigStatusSpokePrimaryWanStatus | Unset = UNSET,
        routes: list[SdWanConfigStatusSpokeRoute] | Unset = UNSET,
        secondary_wan_status: SdWanConfigStatusSpokeSecondaryWanStatus | Unset = UNSET,
        site_id: str | Unset = UNSET,
        warnings: list[dict[str, Any]] | Unset = UNSET,
    ) -> None:
        super().__init__(
            {
                "applyStatus": apply_status,
                "connections": connections,
                "errors": errors,
                "hostId": host_id,
                "id": id,
                "name": name,
                "networks": networks,
                "numberOfTunnelsUsedByOtherFeatures": number_of_tunnels_used_by_other_features,
                "primaryWanStatus": primary_wan_status,
                "routes": routes,
                "secondaryWanStatus": secondary_wan_status,
                "siteId": site_id,
                "warnings": warnings,
            }
        )

    @property
    def apply_status(self) -> SdWanConfigStatusSpokeApplyStatus | str | None:
        return self._optional("applyStatus", open_enum(SdWanConfigStatusSpokeApplyStatus))

    @property
    def connections(self) -> list[SdWanConfigStatusSpokeConnection] | None:
        return self._optional("connections", list_of(SdWanConfigStatusSpokeConnection.from_raw))

    @property
    def errors(self) -> list[dict[str, Any]] | None:
        return self._optional("errors")

    @property
    def host_id(self) -> str | None:
        return self._optional("hostId")

    @property
    def id(self) -> str | None:
        return self._optional("id")

    @property
    def name(self) -> str | None:
        return self._optional("name")

    @property
    def networks(self) -> list[SdWanConfigStatusSpokeNetwork] | None:
        return self._optional("networks", list_of(SdWanConfigStatusSpokeNetwork.from_raw))

    @property
    def number_of_tunnels_used_by_other_features(self) -> int | None:
        return self._optional("numberOfTunnelsUsedByOtherFeatures")

    @property
    def primary_wan_status(self) -> SdWanConfigStatusSpokePrimaryWanStatus | None:
        return self._optional("primaryWanStatus", SdWanConfigStatusSpokePrimaryWanStatus.from_raw)

    @property
    def routes(self) -> list[SdWanConfigStatusSpokeRoute] | None:
        return self._optional("routes", list_of(SdWanConfigStatusSpokeRoute.from_raw))

    @property
    def secondary_wan_status(self) -> SdWanConfigStatusSpokeSecondaryWanStatus | None:
        return self._optional("secondaryWanStatus", SdWanConfigStatusSpokeSecondaryWanStatus.from_raw)

    @property
    def site_id(self) -> str | None:
        return self._optional("siteId")

    @property
    def warnings(self) -> list[dict[str, Any]] | None:
        return self._optional("warnings")


class SdWanConfigStatusSpokeApplyStatus(str, Enum):
    """Known values. Newer values are returned as plain strings."""

    OK = "ok"
    CREATING = "creating"
    UPDATING = "updating"
    REMOVING = "removing"
    CREATE_FAILED = "createFailed"
    UPDATE_FAILED = "updateFailed"
    REMOVE_FAILED = "removeFailed"


class SdWanConfigStatusSpokeConnection(Model):
    """SdWanConfigStatusSpokeConnection object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        hub_id: str | Unset = UNSET,
        tunnels: list[SdWanConfigStatusSpokeConnectionTunnel] | Unset = UNSET,
    ) -> None:
        super().__init__(
            {
                "hubId": hub_id,
                "tunnels": tunnels,
            }
        )

    @property
    def hub_id(self) -> str | None:
        return self._optional("hubId")

    @property
    def tunnels(self) -> list[SdWanConfigStatusSpokeConnectionTunnel] | None:
        return self._optional("tunnels", list_of(SdWanConfigStatusSpokeConnectionTunnel.from_raw))


class SdWanConfigStatusSpokeConnectionTunnel(Model):
    """SdWanConfigStatusSpokeConnectionTunnel object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        hub_wan_id: str | Unset = UNSET,
        spoke_wan_id: str | Unset = UNSET,
        status: SdWanConfigStatusSpokeConnectionTunnelStatus | str | Unset = UNSET,
    ) -> None:
        super().__init__(
            {
                "hubWanId": hub_wan_id,
                "spokeWanId": spoke_wan_id,
                "status": status,
            }
        )

    @property
    def hub_wan_id(self) -> str | None:
        return self._optional("hubWanId")

    @property
    def spoke_wan_id(self) -> str | None:
        return self._optional("spokeWanId")

    @property
    def status(self) -> SdWanConfigStatusSpokeConnectionTunnelStatus | str | None:
        return self._optional("status", open_enum(SdWanConfigStatusSpokeConnectionTunnelStatus))


class SdWanConfigStatusSpokeConnectionTunnelStatus(str, Enum):
    """Known values. Newer values are returned as plain strings."""

    CONNECTED = "connected"
    DISCONNECTED = "disconnected"
    PENDING = "pending"


class SdWanConfigStatusSpokeNetwork(Model):
    """SdWanConfigStatusSpokeNetwork object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        errors: list[dict[str, Any | None]] | Unset = UNSET,
        name: str | Unset = UNSET,
        network_id: str | Unset = UNSET,
        warnings: list[dict[str, Any | None]] | Unset = UNSET,
    ) -> None:
        super().__init__(
            {
                "errors": errors,
                "name": name,
                "networkId": network_id,
                "warnings": warnings,
            }
        )

    @property
    def errors(self) -> list[dict[str, Any | None]] | None:
        return self._optional("errors")

    @property
    def name(self) -> str | None:
        return self._optional("name")

    @property
    def network_id(self) -> str | None:
        return self._optional("networkId")

    @property
    def warnings(self) -> list[dict[str, Any | None]] | None:
        return self._optional("warnings")


class SdWanConfigStatusSpokePrimaryWanStatus(Model):
    """SdWanConfigStatusSpokePrimaryWanStatus object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        internet_issues: list[dict[str, Any | None]] | Unset = UNSET,
        ip: str | Unset = UNSET,
        latency: float | None | Unset = UNSET,
        wan_id: str | Unset = UNSET,
    ) -> None:
        super().__init__(
            {
                "internetIssues": internet_issues,
                "ip": ip,
                "latency": latency,
                "wanId": wan_id,
            }
        )

    @property
    def internet_issues(self) -> list[dict[str, Any | None]] | None:
        return self._optional("internetIssues")

    @property
    def ip(self) -> str | None:
        return self._optional("ip")

    @property
    def latency(self) -> float | None:
        return self._optional("latency")

    @property
    def wan_id(self) -> str | None:
        return self._optional("wanId")


class SdWanConfigStatusSpokeRoute(Model):
    """SdWanConfigStatusSpokeRoute object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        errors: list[dict[str, Any]] | Unset = UNSET,
        route_value: str | Unset = UNSET,
        warnings: list[dict[str, Any]] | Unset = UNSET,
    ) -> None:
        super().__init__(
            {
                "errors": errors,
                "routeValue": route_value,
                "warnings": warnings,
            }
        )

    @property
    def errors(self) -> list[dict[str, Any]] | None:
        return self._optional("errors")

    @property
    def route_value(self) -> str | None:
        return self._optional("routeValue")

    @property
    def warnings(self) -> list[dict[str, Any]] | None:
        return self._optional("warnings")


class SdWanConfigStatusSpokeSecondaryWanStatus(Model):
    """SdWanConfigStatusSpokeSecondaryWanStatus object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        internet_issues: list[dict[str, Any | None]] | Unset = UNSET,
        ip: str | Unset = UNSET,
        latency: float | None | Unset = UNSET,
        wan_id: str | Unset = UNSET,
    ) -> None:
        super().__init__(
            {
                "internetIssues": internet_issues,
                "ip": ip,
                "latency": latency,
                "wanId": wan_id,
            }
        )

    @property
    def internet_issues(self) -> list[dict[str, Any | None]] | None:
        return self._optional("internetIssues")

    @property
    def ip(self) -> str | None:
        return self._optional("ip")

    @property
    def latency(self) -> float | None:
        return self._optional("latency")

    @property
    def wan_id(self) -> str | None:
        return self._optional("wanId")


class SdWanConfigSummary(Model):
    """SdWanConfigSummary object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        id: str | Unset = UNSET,
        name: str | Unset = UNSET,
        type: SdWanConfigType | str | Unset = UNSET,
    ) -> None:
        super().__init__(
            {
                "id": id,
                "name": name,
                "type": type,
            }
        )

    @property
    def id(self) -> str | None:
        return self._optional("id")

    @property
    def name(self) -> str | None:
        return self._optional("name")

    @property
    def type(self) -> SdWanConfigType | str | None:
        return self._optional("type", open_enum(SdWanConfigType))


class SdWanConfigType(str, Enum):
    """Known values. Newer values are returned as plain strings."""

    SDWAN_HBSP = "sdwan-hbsp"


class SdWanConfigVariant(str, Enum):
    """Known values. Newer values are returned as plain strings."""

    DISTRIBUTED = "distributed"
    FAILOVER = "failover"
    SINGLE = "single"


class Site(Model):
    """Site object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        host_id: str | Unset = UNSET,
        is_owner: bool | Unset = UNSET,
        meta: Any | Unset = UNSET,
        permission: str | Unset = UNSET,
        site_id: str | Unset = UNSET,
        statistics: Any | Unset = UNSET,
    ) -> None:
        super().__init__(
            {
                "hostId": host_id,
                "isOwner": is_owner,
                "meta": meta,
                "permission": permission,
                "siteId": site_id,
                "statistics": statistics,
            }
        )

    @property
    def host_id(self) -> str | None:
        return self._optional("hostId")

    @property
    def is_owner(self) -> bool | None:
        return self._optional("isOwner")

    @property
    def meta(self) -> Any:
        return self._optional("meta")

    @property
    def permission(self) -> str | None:
        return self._optional("permission")

    @property
    def site_id(self) -> str | None:
        return self._optional("siteId")

    @property
    def statistics(self) -> Any:
        return self._optional("statistics")


class SitePage(Model):
    """SitePage object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        code: Any | Unset = UNSET,
        data: list[Site | None] | Unset = UNSET,
        http_status_code: int | Unset = UNSET,
        next_token: str | Unset = UNSET,
        trace_id: str | Unset = UNSET,
    ) -> None:
        super().__init__(
            {
                "code": code,
                "data": data,
                "httpStatusCode": http_status_code,
                "nextToken": next_token,
                "traceId": trace_id,
            }
        )

    @property
    def code(self) -> Any:
        return self._optional("code")

    @property
    def data(self) -> list[Site | None] | None:
        return self._optional("data", list_of(Site.from_raw))

    @property
    def http_status_code(self) -> int | None:
        return self._optional("httpStatusCode")

    @property
    def next_token(self) -> str | None:
        return self._optional("nextToken")

    @property
    def trace_id(self) -> str | None:
        return self._optional("traceId")


class Whoami(Model):
    """Whoami object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        grants: WhoamiGrants | Unset = UNSET,
        key: WhoamiKey | Unset = UNSET,
        key_grants: list[WhoamiKeyGrant] | Unset = UNSET,
        principal: WhoamiPrincipal | Unset = UNSET,
        reach: list[WhoamiReach] | Unset = UNSET,
    ) -> None:
        super().__init__(
            {
                "grants": grants,
                "key": key,
                "keyGrants": key_grants,
                "principal": principal,
                "reach": reach,
            }
        )

    @property
    def grants(self) -> WhoamiGrants | None:
        return self._optional("grants", WhoamiGrants.from_raw)

    @property
    def key(self) -> WhoamiKey | None:
        return self._optional("key", WhoamiKey.from_raw)

    @property
    def key_grants(self) -> list[WhoamiKeyGrant] | None:
        return self._optional("keyGrants", list_of(WhoamiKeyGrant.from_raw))

    @property
    def principal(self) -> WhoamiPrincipal | None:
        return self._optional("principal", WhoamiPrincipal.from_raw)

    @property
    def reach(self) -> list[WhoamiReach] | None:
        return self._optional("reach", list_of(WhoamiReach.from_raw))


class WhoamiGrants(Model):
    """WhoamiGrants object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        app_scope: list[str] | Unset = UNSET,
        hosts: WhoamiGrantsHosts | Unset = UNSET,
        scope: list[str] | Unset = UNSET,
        subscriber_groups: WhoamiGrantsSubscriberGroups | Unset = UNSET,
    ) -> None:
        super().__init__(
            {
                "appScope": app_scope,
                "hosts": hosts,
                "scope": scope,
                "subscriberGroups": subscriber_groups,
            }
        )

    @property
    def app_scope(self) -> list[str] | None:
        return self._optional("appScope")

    @property
    def hosts(self) -> WhoamiGrantsHosts | None:
        return self._optional("hosts", WhoamiGrantsHosts.from_raw)

    @property
    def scope(self) -> list[str] | None:
        return self._optional("scope")

    @property
    def subscriber_groups(self) -> WhoamiGrantsSubscriberGroups | None:
        return self._optional("subscriberGroups", WhoamiGrantsSubscriberGroups.from_raw)


class WhoamiGrantsHosts(Model):
    """WhoamiGrantsHosts object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        count: int | Unset = UNSET,
        wildcard: bool | Unset = UNSET,
    ) -> None:
        super().__init__(
            {
                "count": count,
                "wildcard": wildcard,
            }
        )

    @property
    def count(self) -> int | None:
        return self._optional("count")

    @property
    def wildcard(self) -> bool | None:
        return self._optional("wildcard")


class WhoamiGrantsSubscriberGroups(Model):
    """WhoamiGrantsSubscriberGroups object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        count: int | Unset = UNSET,
        wildcard: bool | Unset = UNSET,
    ) -> None:
        super().__init__(
            {
                "count": count,
                "wildcard": wildcard,
            }
        )

    @property
    def count(self) -> int | None:
        return self._optional("count")

    @property
    def wildcard(self) -> bool | None:
        return self._optional("wildcard")


class WhoamiKey(Model):
    """WhoamiKey object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        expires_at: str | None | Unset = UNSET,
        id: str | Unset = UNSET,
        type: WhoamiKeyType | str | Unset = UNSET,
    ) -> None:
        super().__init__(
            {
                "expiresAt": expires_at,
                "id": id,
                "type": type,
            }
        )

    @property
    def expires_at(self) -> str | None:
        return self._optional("expiresAt")

    @property
    def id(self) -> str | None:
        return self._optional("id")

    @property
    def type(self) -> WhoamiKeyType | str | None:
        return self._optional("type", open_enum(WhoamiKeyType))


class WhoamiKeyGrant(Model):
    """WhoamiKeyGrant object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        access: WhoamiKeyGrantAccess | str | Unset = UNSET,
        apps: list[str] | Unset = UNSET,
        hosts: WhoamiKeyGrantHosts | None | Unset = UNSET,
        scope: list[str] | Unset = UNSET,
        subscriber_groups: WhoamiKeyGrantSubscriberGroups | None | Unset = UNSET,
        surface: WhoamiKeyGrantSurface | str | Unset = UNSET,
    ) -> None:
        super().__init__(
            {
                "access": access,
                "apps": apps,
                "hosts": hosts,
                "scope": scope,
                "subscriberGroups": subscriber_groups,
                "surface": surface,
            }
        )

    @property
    def access(self) -> WhoamiKeyGrantAccess | str | None:
        return self._optional("access", open_enum(WhoamiKeyGrantAccess))

    @property
    def apps(self) -> list[str] | None:
        return self._optional("apps")

    @property
    def hosts(self) -> WhoamiKeyGrantHosts | None:
        return self._optional("hosts", WhoamiKeyGrantHosts.from_raw)

    @property
    def scope(self) -> list[str] | None:
        return self._optional("scope")

    @property
    def subscriber_groups(self) -> WhoamiKeyGrantSubscriberGroups | None:
        return self._optional("subscriberGroups", WhoamiKeyGrantSubscriberGroups.from_raw)

    @property
    def surface(self) -> WhoamiKeyGrantSurface | str | None:
        return self._optional("surface", open_enum(WhoamiKeyGrantSurface))


class WhoamiKeyGrantAccess(str, Enum):
    """Known values. Newer values are returned as plain strings."""

    READ = "read"
    FULL = "full"


class WhoamiKeyGrantHosts(Model):
    """WhoamiKeyGrantHosts object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        count: int | Unset = UNSET,
        wildcard: bool | Unset = UNSET,
    ) -> None:
        super().__init__(
            {
                "count": count,
                "wildcard": wildcard,
            }
        )

    @property
    def count(self) -> int | None:
        return self._optional("count")

    @property
    def wildcard(self) -> bool | None:
        return self._optional("wildcard")


class WhoamiKeyGrantSubscriberGroups(Model):
    """WhoamiKeyGrantSubscriberGroups object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        count: int | Unset = UNSET,
        wildcard: bool | Unset = UNSET,
    ) -> None:
        super().__init__(
            {
                "count": count,
                "wildcard": wildcard,
            }
        )

    @property
    def count(self) -> int | None:
        return self._optional("count")

    @property
    def wildcard(self) -> bool | None:
        return self._optional("wildcard")


class WhoamiKeyGrantSurface(str, Enum):
    """Known values. Newer values are returned as plain strings."""

    SITE_MANAGER = "site-manager"
    CONNECTOR = "connector"
    MOBILITY = "mobility"
    CARRIER = "carrier"


class WhoamiKeyType(str, Enum):
    """Known values. Newer values are returned as plain strings."""

    SITE_MANAGER = "SITE_MANAGER"
    ORG = "ORG"
    MOBILITY = "MOBILITY"
    ISP = "ISP"


class WhoamiPrincipal(Model):
    """WhoamiPrincipal object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        org_id: str | None | Unset = UNSET,
        user_id: str | None | Unset = UNSET,
    ) -> None:
        super().__init__(
            {
                "orgId": org_id,
                "userId": user_id,
            }
        )

    @property
    def org_id(self) -> str | None:
        return self._optional("orgId")

    @property
    def user_id(self) -> str | None:
        return self._optional("userId")


class WhoamiReach(Model):
    """WhoamiReach object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        allowed: bool | Unset = UNSET,
        applications: list[str] | Unset = UNSET,
        reason: str | Unset = UNSET,
        surface: WhoamiReachSurface | str | Unset = UNSET,
        verbs: list[str] | Unset = UNSET,
        writes: bool | None | Unset = UNSET,
    ) -> None:
        super().__init__(
            {
                "allowed": allowed,
                "applications": applications,
                "reason": reason,
                "surface": surface,
                "verbs": verbs,
                "writes": writes,
            }
        )

    @property
    def allowed(self) -> bool | None:
        return self._optional("allowed")

    @property
    def applications(self) -> list[str] | None:
        return self._optional("applications")

    @property
    def reason(self) -> str | None:
        return self._optional("reason")

    @property
    def surface(self) -> WhoamiReachSurface | str | None:
        return self._optional("surface", open_enum(WhoamiReachSurface))

    @property
    def verbs(self) -> list[str] | None:
        return self._optional("verbs")

    @property
    def writes(self) -> bool | None:
        return self._optional("writes")


class WhoamiReachSurface(str, Enum):
    """Known values. Newer values are returned as plain strings."""

    SITE_MANAGER = "site-manager"
    CONNECTOR = "connector"
    MOBILITY = "mobility"
    CARRIER = "carrier"


class WhoamiResponse(Model):
    """WhoamiResponse object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        data: Whoami | Unset = UNSET,
        http_status_code: int | Unset = UNSET,
        trace_id: str | Unset = UNSET,
    ) -> None:
        super().__init__(
            {
                "data": data,
                "httpStatusCode": http_status_code,
                "traceId": trace_id,
            }
        )

    @property
    def data(self) -> Whoami | None:
        return self._optional("data", Whoami.from_raw)

    @property
    def http_status_code(self) -> int | None:
        return self._optional("httpStatusCode")

    @property
    def trace_id(self) -> str | None:
        return self._optional("traceId")

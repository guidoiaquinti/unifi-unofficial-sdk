# Code generated from the official UniFi Mobility API v1.0.0. DO NOT EDIT.
from __future__ import annotations

from enum import Enum
from typing import Any, Union

from ...core import Download, Model, UnknownVariant
from ...core.model import UNSET, Unset, decode_variant, list_of, map_of, open_enum

API_VERSION = "v1.0.0"


class AdminListResponse(Model):
    """AdminListResponse object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        data: list[AdminSummary],
        http_status_code: int,
        trace_id: str,
        limit: int | Unset = UNSET,
        offset: int | Unset = UNSET,
        total: int | Unset = UNSET,
    ) -> None:
        super().__init__(
            {
                "data": data,
                "httpStatusCode": http_status_code,
                "limit": limit,
                "offset": offset,
                "total": total,
                "traceId": trace_id,
            }
        )

    @property
    def data(self) -> list[AdminSummary]:
        return self._required("data", list_of(AdminSummary.from_raw))

    @property
    def http_status_code(self) -> int:
        return self._required("httpStatusCode")

    @property
    def limit(self) -> int | None:
        return self._optional("limit")

    @property
    def offset(self) -> int | None:
        return self._optional("offset")

    @property
    def total(self) -> int | None:
        return self._optional("total")

    @property
    def trace_id(self) -> str:
        return self._required("traceId")


class AdminPermission(Model):
    """AdminPermission object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        umr: AdminPermissionUmr | str | Unset = UNSET,
    ) -> None:
        super().__init__(
            {
                "umr": umr,
            }
        )

    @property
    def umr(self) -> AdminPermissionUmr | str | None:
        return self._optional("umr", open_enum(AdminPermissionUmr))


class AdminPermissionUmr(str, Enum):
    """Known values. Newer values are returned as plain strings."""

    ALL = "ALL"
    VIEW_ONLY = "VIEW_ONLY"
    NONE = "NONE"


class AdminSummary(Model):
    """AdminSummary object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        email: str,
        is_owner: bool,
        name: str,
        permissions: AdminPermission | None,
        status: AdminSummaryStatus | str,
    ) -> None:
        super().__init__(
            {
                "email": email,
                "is_owner": is_owner,
                "name": name,
                "permissions": permissions,
                "status": status,
            }
        )

    @property
    def email(self) -> str:
        return self._required("email")

    @property
    def is_owner(self) -> bool:
        return self._required("is_owner")

    @property
    def name(self) -> str:
        return self._required("name")

    @property
    def permissions(self) -> AdminPermission | None:
        return self._required("permissions", AdminPermission.from_raw)

    @property
    def status(self) -> AdminSummaryStatus | str:
        return self._required("status", open_enum(AdminSummaryStatus))


class AdminSummaryStatus(str, Enum):
    """Known values. Newer values are returned as plain strings."""

    ACTIVE = "ACTIVE"
    PENDING = "PENDING"
    INACTIVE = "INACTIVE"
    DECLINED = "DECLINED"


class DeviceClient(Model):
    """DeviceClient object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        connection_status: DeviceClientConnectionStatus | str,
        ip_address: str,
        is_blocked: bool,
        mac: str,
        name: str,
        type: DeviceClientType | str,
        wifi_experience: int | None | Unset = UNSET,
    ) -> None:
        super().__init__(
            {
                "connection_status": connection_status,
                "ip_address": ip_address,
                "is_blocked": is_blocked,
                "mac": mac,
                "name": name,
                "type": type,
                "wifi_experience": wifi_experience,
            }
        )

    @property
    def connection_status(self) -> DeviceClientConnectionStatus | str:
        return self._required("connection_status", open_enum(DeviceClientConnectionStatus))

    @property
    def ip_address(self) -> str:
        return self._required("ip_address")

    @property
    def is_blocked(self) -> bool:
        return self._required("is_blocked")

    @property
    def mac(self) -> str:
        return self._required("mac")

    @property
    def name(self) -> str:
        return self._required("name")

    @property
    def type(self) -> DeviceClientType | str:
        return self._required("type", open_enum(DeviceClientType))

    @property
    def wifi_experience(self) -> int | None:
        return self._optional("wifi_experience")


class DeviceClientConnectionStatus(str, Enum):
    """Known values. Newer values are returned as plain strings."""

    ONLINE = "ONLINE"
    OFFLINE = "OFFLINE"
    BLOCKED = "BLOCKED"


class DeviceClientListResponse(Model):
    """DeviceClientListResponse object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        data: list[DeviceClient],
        http_status_code: int,
        trace_id: str,
        limit: int | Unset = UNSET,
        offset: int | Unset = UNSET,
        total: int | Unset = UNSET,
    ) -> None:
        super().__init__(
            {
                "data": data,
                "httpStatusCode": http_status_code,
                "limit": limit,
                "offset": offset,
                "total": total,
                "traceId": trace_id,
            }
        )

    @property
    def data(self) -> list[DeviceClient]:
        return self._required("data", list_of(DeviceClient.from_raw))

    @property
    def http_status_code(self) -> int:
        return self._required("httpStatusCode")

    @property
    def limit(self) -> int | None:
        return self._optional("limit")

    @property
    def offset(self) -> int | None:
        return self._optional("offset")

    @property
    def total(self) -> int | None:
        return self._optional("total")

    @property
    def trace_id(self) -> str:
        return self._required("traceId")


class DeviceClientType(str, Enum):
    """Known values. Newer values are returned as plain strings."""

    WIRED = "WIRED"
    WIRELESS = "WIRELESS"


class DeviceDetail(Model):
    """DeviceDetail object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        firmware_version: str,
        id: str,
        mac_address: str,
        model: DeviceSummaryModel | str,
        name: str,
        state: DeviceSummaryState | str,
        cellular_data_limit_bytes: int | Unset = UNSET,
        cellular_data_usage_bytes: int | Unset = UNSET,
        client_count: int | Unset = UNSET,
        ddns_profile_names: list[str] | Unset = UNSET,
        device_mode: DeviceDetailDeviceMode | str | Unset = UNSET,
        enabled_wans: list[DeviceDetailEnabledWan | str] | Unset = UNSET,
        firewall_rule_names: list[str] | Unset = UNSET,
        host_address: str | Unset = UNSET,
        isp: str | Unset = UNSET,
        location: DeviceLocation | Unset = UNSET,
        lte_signal_level: DeviceDetailLteSignalLevel | str | Unset = UNSET,
        memory_usage_percent: int | Unset = UNSET,
        poe_passthrough: bool | Unset = UNSET,
        routing_rule_names: list[str] | Unset = UNSET,
        subscription_plan: DeviceDetailSubscriptionPlan | str | Unset = UNSET,
        subscription_status: DeviceDetailSubscriptionStatus | str | Unset = UNSET,
        tx_power_level: DeviceDetailTxPowerLevel | str | Unset = UNSET,
        uptime_seconds: int | Unset = UNSET,
        vpn_profile_name: str | Unset = UNSET,
        vpn_status: DeviceDetailVpnStatus | str | Unset = UNSET,
        wan_ip: str | Unset = UNSET,
        wan_source: DeviceDetailWanSource | str | Unset = UNSET,
        wifi_enabled: bool | Unset = UNSET,
        wifi_ssid: str | Unset = UNSET,
    ) -> None:
        super().__init__(
            {
                "cellular_data_limit_bytes": cellular_data_limit_bytes,
                "cellular_data_usage_bytes": cellular_data_usage_bytes,
                "client_count": client_count,
                "ddns_profile_names": ddns_profile_names,
                "device_mode": device_mode,
                "enabled_wans": enabled_wans,
                "firewall_rule_names": firewall_rule_names,
                "firmware_version": firmware_version,
                "host_address": host_address,
                "id": id,
                "isp": isp,
                "location": location,
                "lte_signal_level": lte_signal_level,
                "mac_address": mac_address,
                "memory_usage_percent": memory_usage_percent,
                "model": model,
                "name": name,
                "poe_passthrough": poe_passthrough,
                "routing_rule_names": routing_rule_names,
                "state": state,
                "subscription_plan": subscription_plan,
                "subscription_status": subscription_status,
                "tx_power_level": tx_power_level,
                "uptime_seconds": uptime_seconds,
                "vpn_profile_name": vpn_profile_name,
                "vpn_status": vpn_status,
                "wan_ip": wan_ip,
                "wan_source": wan_source,
                "wifi_enabled": wifi_enabled,
                "wifi_ssid": wifi_ssid,
            }
        )

    @property
    def cellular_data_limit_bytes(self) -> int | None:
        return self._optional("cellular_data_limit_bytes")

    @property
    def cellular_data_usage_bytes(self) -> int | None:
        return self._optional("cellular_data_usage_bytes")

    @property
    def client_count(self) -> int | None:
        return self._optional("client_count")

    @property
    def ddns_profile_names(self) -> list[str] | None:
        return self._optional("ddns_profile_names")

    @property
    def device_mode(self) -> DeviceDetailDeviceMode | str | None:
        return self._optional("device_mode", open_enum(DeviceDetailDeviceMode))

    @property
    def enabled_wans(self) -> list[DeviceDetailEnabledWan | str] | None:
        return self._optional("enabled_wans", list_of(open_enum(DeviceDetailEnabledWan)))

    @property
    def firewall_rule_names(self) -> list[str] | None:
        return self._optional("firewall_rule_names")

    @property
    def firmware_version(self) -> str:
        return self._required("firmware_version")

    @property
    def host_address(self) -> str | None:
        return self._optional("host_address")

    @property
    def id(self) -> str:
        return self._required("id")

    @property
    def isp(self) -> str | None:
        return self._optional("isp")

    @property
    def location(self) -> DeviceLocation | None:
        return self._optional("location", DeviceLocation.from_raw)

    @property
    def lte_signal_level(self) -> DeviceDetailLteSignalLevel | str | None:
        return self._optional("lte_signal_level", open_enum(DeviceDetailLteSignalLevel))

    @property
    def mac_address(self) -> str:
        return self._required("mac_address")

    @property
    def memory_usage_percent(self) -> int | None:
        return self._optional("memory_usage_percent")

    @property
    def model(self) -> DeviceSummaryModel | str:
        return self._required("model", open_enum(DeviceSummaryModel))

    @property
    def name(self) -> str:
        return self._required("name")

    @property
    def poe_passthrough(self) -> bool | None:
        return self._optional("poe_passthrough")

    @property
    def routing_rule_names(self) -> list[str] | None:
        return self._optional("routing_rule_names")

    @property
    def state(self) -> DeviceSummaryState | str:
        return self._required("state", open_enum(DeviceSummaryState))

    @property
    def subscription_plan(self) -> DeviceDetailSubscriptionPlan | str | None:
        return self._optional("subscription_plan", open_enum(DeviceDetailSubscriptionPlan))

    @property
    def subscription_status(self) -> DeviceDetailSubscriptionStatus | str | None:
        return self._optional("subscription_status", open_enum(DeviceDetailSubscriptionStatus))

    @property
    def tx_power_level(self) -> DeviceDetailTxPowerLevel | str | None:
        return self._optional("tx_power_level", open_enum(DeviceDetailTxPowerLevel))

    @property
    def uptime_seconds(self) -> int | None:
        return self._optional("uptime_seconds")

    @property
    def vpn_profile_name(self) -> str | None:
        return self._optional("vpn_profile_name")

    @property
    def vpn_status(self) -> DeviceDetailVpnStatus | str | None:
        return self._optional("vpn_status", open_enum(DeviceDetailVpnStatus))

    @property
    def wan_ip(self) -> str | None:
        return self._optional("wan_ip")

    @property
    def wan_source(self) -> DeviceDetailWanSource | str | None:
        return self._optional("wan_source", open_enum(DeviceDetailWanSource))

    @property
    def wifi_enabled(self) -> bool | None:
        return self._optional("wifi_enabled")

    @property
    def wifi_ssid(self) -> str | None:
        return self._optional("wifi_ssid")


class DeviceDetailDeviceMode(str, Enum):
    """Known values. Newer values are returned as plain strings."""

    ROUTER = "ROUTER"
    WANBRIDGE = "WANBRIDGE"
    LTEPASS = "LTEPASS"


class DeviceDetailEnabledWan(str, Enum):
    """Known values. Newer values are returned as plain strings."""

    LTE = "LTE"
    WAN = "WAN"
    WIFIWAN = "WIFIWAN"


class DeviceDetailLteSignalLevel(str, Enum):
    """Known values. Newer values are returned as plain strings."""

    NO_SIGNAL = "NO_SIGNAL"
    POOR = "POOR"
    FAIR = "FAIR"
    STRONG = "STRONG"
    EMPTY = ""


class DeviceDetailResponse(Model):
    """DeviceDetailResponse object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        data: DeviceDetail,
        http_status_code: int,
        trace_id: str,
    ) -> None:
        super().__init__(
            {
                "data": data,
                "httpStatusCode": http_status_code,
                "traceId": trace_id,
            }
        )

    @property
    def data(self) -> DeviceDetail:
        return self._required("data", DeviceDetail.from_raw)

    @property
    def http_status_code(self) -> int:
        return self._required("httpStatusCode")

    @property
    def trace_id(self) -> str:
        return self._required("traceId")


class DeviceDetailSubscriptionPlan(str, Enum):
    """Known values. Newer values are returned as plain strings."""

    FREE_TRIAL = "FREE_TRIAL"
    N1_GB = "1GB"
    N5_GB = "5GB"
    N20_GB = "20GB"
    N2_GB = "2GB"
    CLOUD = "CLOUD"
    EMPTY = ""


class DeviceDetailSubscriptionStatus(str, Enum):
    """Known values. Newer values are returned as plain strings."""

    ACTIVE = "ACTIVE"
    INACTIVE = "INACTIVE"
    PENDING = "PENDING"
    FAILED = "FAILED"


class DeviceDetailTxPowerLevel(str, Enum):
    """Known values. Newer values are returned as plain strings."""

    HIGH = "HIGH"
    MEDIUM = "MEDIUM"
    LOW = "LOW"
    EMPTY = ""


class DeviceDetailVpnStatus(str, Enum):
    """Known values. Newer values are returned as plain strings."""

    CONNECTING = "CONNECTING"
    CONNECTED = "CONNECTED"
    DISCONNECTED = "DISCONNECTED"
    FAILED = "FAILED"
    EMPTY = ""


class DeviceDetailWanSource(str, Enum):
    """Known values. Newer values are returned as plain strings."""

    LTE = "LTE"
    WAN = "WAN"
    WIFIWAN = "WIFIWAN"
    EMPTY = ""


class DeviceListResponse(Model):
    """DeviceListResponse object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        data: list[DeviceSummary],
        http_status_code: int,
        trace_id: str,
        limit: int | Unset = UNSET,
        offset: int | Unset = UNSET,
        total: int | Unset = UNSET,
    ) -> None:
        super().__init__(
            {
                "data": data,
                "httpStatusCode": http_status_code,
                "limit": limit,
                "offset": offset,
                "total": total,
                "traceId": trace_id,
            }
        )

    @property
    def data(self) -> list[DeviceSummary]:
        return self._required("data", list_of(DeviceSummary.from_raw))

    @property
    def http_status_code(self) -> int:
        return self._required("httpStatusCode")

    @property
    def limit(self) -> int | None:
        return self._optional("limit")

    @property
    def offset(self) -> int | None:
        return self._optional("offset")

    @property
    def total(self) -> int | None:
        return self._optional("total")

    @property
    def trace_id(self) -> str:
        return self._required("traceId")


class DeviceLocation(Model):
    """DeviceLocation object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        last_updated: int,
        latitude: float,
        longitude: float,
    ) -> None:
        super().__init__(
            {
                "last_updated": last_updated,
                "latitude": latitude,
                "longitude": longitude,
            }
        )

    @property
    def last_updated(self) -> int:
        return self._required("last_updated")

    @property
    def latitude(self) -> float:
        return self._required("latitude")

    @property
    def longitude(self) -> float:
        return self._required("longitude")


class DeviceSummary(Model):
    """DeviceSummary object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        firmware_version: str,
        id: str,
        mac_address: str,
        model: DeviceSummaryModel | str,
        name: str,
        state: DeviceSummaryState | str,
    ) -> None:
        super().__init__(
            {
                "firmware_version": firmware_version,
                "id": id,
                "mac_address": mac_address,
                "model": model,
                "name": name,
                "state": state,
            }
        )

    @property
    def firmware_version(self) -> str:
        return self._required("firmware_version")

    @property
    def id(self) -> str:
        return self._required("id")

    @property
    def mac_address(self) -> str:
        return self._required("mac_address")

    @property
    def model(self) -> DeviceSummaryModel | str:
        return self._required("model", open_enum(DeviceSummaryModel))

    @property
    def name(self) -> str:
        return self._required("name")

    @property
    def state(self) -> DeviceSummaryState | str:
        return self._required("state", open_enum(DeviceSummaryState))


class DeviceSummaryModel(str, Enum):
    """Known values. Newer values are returned as plain strings."""

    UMR = "UMR"
    UMR_INDUSTRIAL = "UMR Industrial"
    UMR_ULTRA = "UMR Ultra"


class DeviceSummaryState(str, Enum):
    """Known values. Newer values are returned as plain strings."""

    CONNECTED = "CONNECTED"
    DISCONNECTED = "DISCONNECTED"
    ADOPTING = "ADOPTING"
    ADOPTING_TIMEOUT = "ADOPTING_TIMEOUT"
    DOWNLOADING = "DOWNLOADING"
    UPGRADING = "UPGRADING"
    RESTARTING = "RESTARTING"
    FACTORY_RESET = "FACTORY_RESET"
    GETTING_READY = "GETTING_READY"
    RESTORING = "RESTORING"
    NULL = "NULL"
    DELETING = "DELETING"


class UpdateDeviceNameReq(Model):
    """UpdateDeviceNameReq object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        name: str,
    ) -> None:
        super().__init__(
            {
                "name": name,
            }
        )

    @property
    def name(self) -> str:
        return self._required("name")


class UpdateNetworkReq(Model):
    """UpdateNetworkReq object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        dhcp_lease_time: int | None | Unset = UNSET,
        dhcp_mode: UpdateNetworkReqDhcpMode | str | None | Unset = UNSET,
        dhcp_range_start: str | None | Unset = UNSET,
        dhcp_range_stop: str | None | Unset = UNSET,
        host_address: str | None | Unset = UNSET,
    ) -> None:
        super().__init__(
            {
                "dhcp_lease_time": dhcp_lease_time,
                "dhcp_mode": dhcp_mode,
                "dhcp_range_start": dhcp_range_start,
                "dhcp_range_stop": dhcp_range_stop,
                "host_address": host_address,
            }
        )

    @property
    def dhcp_lease_time(self) -> int | None:
        return self._optional("dhcp_lease_time")

    @property
    def dhcp_mode(self) -> UpdateNetworkReqDhcpMode | str | None:
        return self._optional("dhcp_mode", open_enum(UpdateNetworkReqDhcpMode))

    @property
    def dhcp_range_start(self) -> str | None:
        return self._optional("dhcp_range_start")

    @property
    def dhcp_range_stop(self) -> str | None:
        return self._optional("dhcp_range_stop")

    @property
    def host_address(self) -> str | None:
        return self._optional("host_address")


class UpdateNetworkReqDhcpMode(str, Enum):
    """Known values. Newer values are returned as plain strings."""

    DHCP = "dhcp"
    NONE = "none"


class UpdateWirelessReq(Model):
    """UpdateWirelessReq object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        password: str,
        ssid: str,
    ) -> None:
        super().__init__(
            {
                "password": password,
                "ssid": ssid,
            }
        )

    @property
    def password(self) -> str:
        return self._required("password")

    @property
    def ssid(self) -> str:
        return self._required("ssid")


class WorkspaceListResponse(Model):
    """WorkspaceListResponse object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        data: list[WorkspaceSummary],
        http_status_code: int,
        trace_id: str,
        limit: int | Unset = UNSET,
        offset: int | Unset = UNSET,
        total: int | Unset = UNSET,
    ) -> None:
        super().__init__(
            {
                "data": data,
                "httpStatusCode": http_status_code,
                "limit": limit,
                "offset": offset,
                "total": total,
                "traceId": trace_id,
            }
        )

    @property
    def data(self) -> list[WorkspaceSummary]:
        return self._required("data", list_of(WorkspaceSummary.from_raw))

    @property
    def http_status_code(self) -> int:
        return self._required("httpStatusCode")

    @property
    def limit(self) -> int | None:
        return self._optional("limit")

    @property
    def offset(self) -> int | None:
        return self._optional("offset")

    @property
    def total(self) -> int | None:
        return self._optional("total")

    @property
    def trace_id(self) -> str:
        return self._required("traceId")


class WorkspaceSummary(Model):
    """WorkspaceSummary object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        is_owner: bool,
        status: WorkspaceSummaryStatus | str,
        workspace_id: str,
        workspace_name: str,
    ) -> None:
        super().__init__(
            {
                "is_owner": is_owner,
                "status": status,
                "workspace_id": workspace_id,
                "workspace_name": workspace_name,
            }
        )

    @property
    def is_owner(self) -> bool:
        return self._required("is_owner")

    @property
    def status(self) -> WorkspaceSummaryStatus | str:
        return self._required("status", open_enum(WorkspaceSummaryStatus))

    @property
    def workspace_id(self) -> str:
        return self._required("workspace_id")

    @property
    def workspace_name(self) -> str:
        return self._required("workspace_name")


class WorkspaceSummaryStatus(str, Enum):
    """Known values. Newer values are returned as plain strings."""

    ACTIVE = "ACTIVE"
    PENDING = "PENDING"
    INACTIVE = "INACTIVE"
    DECLINED = "DECLINED"

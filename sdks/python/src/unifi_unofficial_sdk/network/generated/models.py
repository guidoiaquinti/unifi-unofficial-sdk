# Code generated from the official UniFi Network API v11.1.65. DO NOT EDIT.
from __future__ import annotations

from enum import Enum
from typing import Any, Union

from ...core import Download, Model, UnknownVariant
from ...core.model import UNSET, Unset, decode_variant, list_of, map_of, open_enum

API_VERSION = "v11.1.65"


def decode_acl_rule(raw: Any) -> AclRule:
    return decode_variant(raw, "type", {"IPV4": IpAclRule, "MAC": MacAclRule})


def decode_acl_rule_device_filter(raw: Any) -> AclRuleDeviceFilter:
    return decode_variant(raw, "type", {"DEVICES": AclRuleDevicesFilter})


class AclRuleDevicesFilter(Model):
    """AclRuleDevicesFilter object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        device_ids: list[str],
        type: str = "DEVICES",
    ) -> None:
        super().__init__(
            {
                "deviceIds": device_ids,
                "type": type,
            }
        )

    @property
    def device_ids(self) -> list[str]:
        return self._required("deviceIds")

    @property
    def type(self) -> str:
        return self._required("type")


def decode_acl_rule_object(raw: Any) -> AclRuleObject:
    return decode_variant(raw, "type", {"IPV4": IpAclRule, "MAC": MacAclRule})


class AclRuleObjectAction(str, Enum):
    """Known values. Newer values are returned as plain strings."""

    ALLOW = "ALLOW"
    BLOCK = "BLOCK"


class AclRuleOrdering(Model):
    """AclRuleOrdering object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        ordered_acl_rule_ids: list[str],
    ) -> None:
        super().__init__(
            {
                "orderedAclRuleIds": ordered_acl_rule_ids,
            }
        )

    @property
    def ordered_acl_rule_ids(self) -> list[str]:
        return self._required("orderedAclRuleIds")


class AclRulePage(Model):
    """AclRulePage object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        count: int,
        data: list[AclRuleObject],
        limit: int,
        offset: int,
        total_count: int,
    ) -> None:
        super().__init__(
            {
                "count": count,
                "data": data,
                "limit": limit,
                "offset": offset,
                "totalCount": total_count,
            }
        )

    @property
    def count(self) -> int:
        return self._required("count")

    @property
    def data(self) -> list[AclRuleObject]:
        return self._required("data", list_of(decode_acl_rule_object))

    @property
    def limit(self) -> int:
        return self._required("limit")

    @property
    def offset(self) -> int:
        return self._required("offset")

    @property
    def total_count(self) -> int:
        return self._required("totalCount")


def decode_acl_rule_update(raw: Any) -> AclRuleUpdate:
    return decode_variant(raw, "type", {"IPV4": IpAclRuleCreateUpdate, "MAC": MacAclRuleCreateUpdate})


class AclRuleUpdateAction(str, Enum):
    """Known values. Newer values are returned as plain strings."""

    ALLOW = "ALLOW"
    BLOCK = "BLOCK"


class AddressIpv4Matching(Model):
    """AddressIpv4Matching object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        value: str,
        type: str = "IP_ADDRESS",
    ) -> None:
        super().__init__(
            {
                "type": type,
                "value": value,
            }
        )

    @property
    def type(self) -> str:
        return self._required("type")

    @property
    def value(self) -> str:
        return self._required("value")


class AddressIpv6Matching(Model):
    """AddressIpv6Matching object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        value: str,
        type: str = "IP_ADDRESS",
    ) -> None:
        super().__init__(
            {
                "type": type,
                "value": value,
            }
        )

    @property
    def type(self) -> str:
        return self._required("type")

    @property
    def value(self) -> str:
        return self._required("value")


class AddressRangeIpv4Matching(Model):
    """AddressRangeIpv4Matching object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        start: str,
        stop: str,
        type: str = "IP_ADDRESS_RANGE",
    ) -> None:
        super().__init__(
            {
                "start": start,
                "stop": stop,
                "type": type,
            }
        )

    @property
    def start(self) -> str:
        return self._required("start")

    @property
    def stop(self) -> str:
        return self._required("stop")

    @property
    def type(self) -> str:
        return self._required("type")


class AdoptedDeviceDetails(Model):
    """AdoptedDeviceDetails object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        configuration_id: str,
        features: DeviceFeatures,
        firmware_updatable: bool,
        id: str,
        interfaces: DevicePhysicalInterfaces,
        ip_address: str,
        mac_address: str,
        model: str,
        name: str,
        state: AdoptedDeviceDetailsState | str,
        supported: bool,
        adopted_at: str | Unset = UNSET,
        firmware_version: str | Unset = UNSET,
        provisioned_at: str | Unset = UNSET,
        uplink: DeviceUplinkInterfaceOverview | Unset = UNSET,
    ) -> None:
        super().__init__(
            {
                "adoptedAt": adopted_at,
                "configurationId": configuration_id,
                "features": features,
                "firmwareUpdatable": firmware_updatable,
                "firmwareVersion": firmware_version,
                "id": id,
                "interfaces": interfaces,
                "ipAddress": ip_address,
                "macAddress": mac_address,
                "model": model,
                "name": name,
                "provisionedAt": provisioned_at,
                "state": state,
                "supported": supported,
                "uplink": uplink,
            }
        )

    @property
    def adopted_at(self) -> str | None:
        return self._optional("adoptedAt")

    @property
    def configuration_id(self) -> str:
        return self._required("configurationId")

    @property
    def features(self) -> DeviceFeatures:
        return self._required("features", DeviceFeatures.from_raw)

    @property
    def firmware_updatable(self) -> bool:
        return self._required("firmwareUpdatable")

    @property
    def firmware_version(self) -> str | None:
        return self._optional("firmwareVersion")

    @property
    def id(self) -> str:
        return self._required("id")

    @property
    def interfaces(self) -> DevicePhysicalInterfaces:
        return self._required("interfaces", DevicePhysicalInterfaces.from_raw)

    @property
    def ip_address(self) -> str:
        return self._required("ipAddress")

    @property
    def mac_address(self) -> str:
        return self._required("macAddress")

    @property
    def model(self) -> str:
        return self._required("model")

    @property
    def name(self) -> str:
        return self._required("name")

    @property
    def provisioned_at(self) -> str | None:
        return self._optional("provisionedAt")

    @property
    def state(self) -> AdoptedDeviceDetailsState | str:
        return self._required("state", open_enum(AdoptedDeviceDetailsState))

    @property
    def supported(self) -> bool:
        return self._required("supported")

    @property
    def uplink(self) -> DeviceUplinkInterfaceOverview | None:
        return self._optional("uplink", DeviceUplinkInterfaceOverview.from_raw)


class AdoptedDeviceDetailsState(str, Enum):
    """Known values. Newer values are returned as plain strings."""

    ONLINE = "ONLINE"
    OFFLINE = "OFFLINE"
    PENDING_ADOPTION = "PENDING_ADOPTION"
    UPDATING = "UPDATING"
    GETTING_READY = "GETTING_READY"
    ADOPTING = "ADOPTING"
    DELETING = "DELETING"
    CONNECTION_INTERRUPTED = "CONNECTION_INTERRUPTED"
    ISOLATED = "ISOLATED"
    U5_G_INCORRECT_TOPOLOGY = "U5G_INCORRECT_TOPOLOGY"


class AdoptedDeviceOverview(Model):
    """AdoptedDeviceOverview object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        features: list[AdoptedDeviceOverviewFeature | str],
        firmware_updatable: bool,
        id: str,
        interfaces: list[AdoptedDeviceOverviewInterface | str],
        ip_address: str,
        mac_address: str,
        model: str,
        name: str,
        state: AdoptedDeviceOverviewState | str,
        supported: bool,
        firmware_version: str | Unset = UNSET,
    ) -> None:
        super().__init__(
            {
                "features": features,
                "firmwareUpdatable": firmware_updatable,
                "firmwareVersion": firmware_version,
                "id": id,
                "interfaces": interfaces,
                "ipAddress": ip_address,
                "macAddress": mac_address,
                "model": model,
                "name": name,
                "state": state,
                "supported": supported,
            }
        )

    @property
    def features(self) -> list[AdoptedDeviceOverviewFeature | str]:
        return self._required("features", list_of(open_enum(AdoptedDeviceOverviewFeature)))

    @property
    def firmware_updatable(self) -> bool:
        return self._required("firmwareUpdatable")

    @property
    def firmware_version(self) -> str | None:
        return self._optional("firmwareVersion")

    @property
    def id(self) -> str:
        return self._required("id")

    @property
    def interfaces(self) -> list[AdoptedDeviceOverviewInterface | str]:
        return self._required("interfaces", list_of(open_enum(AdoptedDeviceOverviewInterface)))

    @property
    def ip_address(self) -> str:
        return self._required("ipAddress")

    @property
    def mac_address(self) -> str:
        return self._required("macAddress")

    @property
    def model(self) -> str:
        return self._required("model")

    @property
    def name(self) -> str:
        return self._required("name")

    @property
    def state(self) -> AdoptedDeviceOverviewState | str:
        return self._required("state", open_enum(AdoptedDeviceOverviewState))

    @property
    def supported(self) -> bool:
        return self._required("supported")


class AdoptedDeviceOverviewFeature(str, Enum):
    """Known values. Newer values are returned as plain strings."""

    SWITCHING = "switching"
    ACCESS_POINT = "accessPoint"
    GATEWAY = "gateway"


class AdoptedDeviceOverviewInterface(str, Enum):
    """Known values. Newer values are returned as plain strings."""

    PORTS = "ports"
    RADIOS = "radios"


class AdoptedDeviceOverviewPage(Model):
    """AdoptedDeviceOverviewPage object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        count: int,
        data: list[AdoptedDeviceOverview],
        limit: int,
        offset: int,
        total_count: int,
    ) -> None:
        super().__init__(
            {
                "count": count,
                "data": data,
                "limit": limit,
                "offset": offset,
                "totalCount": total_count,
            }
        )

    @property
    def count(self) -> int:
        return self._required("count")

    @property
    def data(self) -> list[AdoptedDeviceOverview]:
        return self._required("data", list_of(AdoptedDeviceOverview.from_raw))

    @property
    def limit(self) -> int:
        return self._required("limit")

    @property
    def offset(self) -> int:
        return self._required("offset")

    @property
    def total_count(self) -> int:
        return self._required("totalCount")


class AdoptedDeviceOverviewState(str, Enum):
    """Known values. Newer values are returned as plain strings."""

    ONLINE = "ONLINE"
    OFFLINE = "OFFLINE"
    PENDING_ADOPTION = "PENDING_ADOPTION"
    UPDATING = "UPDATING"
    GETTING_READY = "GETTING_READY"
    ADOPTING = "ADOPTING"
    DELETING = "DELETING"
    CONNECTION_INTERRUPTED = "CONNECTION_INTERRUPTED"
    ISOLATED = "ISOLATED"
    U5_G_INCORRECT_TOPOLOGY = "U5G_INCORRECT_TOPOLOGY"


class ApplicationInfo(Model):
    """ApplicationInfo object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        application_version: str,
    ) -> None:
        super().__init__(
            {
                "applicationVersion": application_version,
            }
        )

    @property
    def application_version(self) -> str:
        return self._required("applicationVersion")


def decode_blackout_schedule_configuration_per_day(raw: Any) -> BlackoutScheduleConfigurationPerDay:
    return decode_variant(
        raw,
        "type",
        {
            "ALL_DAY": WifiBlackoutScheduleConfigurationPerAllDay,
            "TIME_RANGE": WifiBlackoutScheduleConfigurationPerDayWithTimeRange,
        },
    )


class BlackoutScheduleConfigurationPerDayDay(str, Enum):
    """Known values. Newer values are returned as plain strings."""

    SUN = "SUN"
    MON = "MON"
    TUE = "TUE"
    WED = "WED"
    THU = "THU"
    FRI = "FRI"
    SAT = "SAT"


def decode_broadcasting_device_filter(raw: Any) -> BroadcastingDeviceFilter:
    return decode_variant(raw, "type", {"DEVICES": WifiDevicesFilter, "DEVICE_TAGS": WifiDeviceTagsFilter})


def decode_client_action_request(raw: Any) -> ClientActionRequest:
    return decode_variant(
        raw,
        "action",
        {
            "AUTHORIZE_GUEST_ACCESS": GuestAccessAuthorizationRequest,
            "UNAUTHORIZE_GUEST_ACCESS": GuestAccessUnauthorizationRequest,
        },
    )


def decode_client_action_response(raw: Any) -> ClientActionResponse:
    return decode_variant(
        raw,
        "action",
        {
            "AUTHORIZE_GUEST_ACCESS": GuestAccessAuthorizationResponse,
            "UNAUTHORIZE_GUEST_ACCESS": GuestAccessUnauthorizationResponse,
        },
    )


def decode_client_details(raw: Any) -> ClientDetails:
    return decode_variant(
        raw,
        "type",
        {
            "TELEPORT": TeleportClientConnectionDetails,
            "VPN": VpnClientConnectionDetails,
            "WIRED": WiredClientDetails,
            "WIRELESS": WirelessClientDetails,
        },
    )


def decode_client_overview(raw: Any) -> ClientOverview:
    return decode_variant(
        raw,
        "type",
        {
            "TELEPORT": TeleportClientConnectionOverview,
            "VPN": VpnClientConnectionOverview,
            "WIRED": WiredClientOverview,
            "WIRELESS": WirelessClientOverview,
        },
    )


class ClientOverviewPage(Model):
    """ClientOverviewPage object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        count: int,
        data: list[ClientOverview],
        limit: int,
        offset: int,
        total_count: int,
    ) -> None:
        super().__init__(
            {
                "count": count,
                "data": data,
                "limit": limit,
                "offset": offset,
                "totalCount": total_count,
            }
        )

    @property
    def count(self) -> int:
        return self._required("count")

    @property
    def data(self) -> list[ClientOverview]:
        return self._required("data", list_of(decode_client_overview))

    @property
    def limit(self) -> int:
        return self._required("limit")

    @property
    def offset(self) -> int:
        return self._required("offset")

    @property
    def total_count(self) -> int:
        return self._required("totalCount")


class CountryDefinition(Model):
    """CountryDefinition object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        code: str,
        name: str,
    ) -> None:
        super().__init__(
            {
                "code": code,
                "name": name,
            }
        )

    @property
    def code(self) -> str:
        return self._required("code")

    @property
    def name(self) -> str:
        return self._required("name")


class CountryDefinitionPage(Model):
    """CountryDefinitionPage object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        count: int,
        data: list[CountryDefinition],
        limit: int,
        offset: int,
        total_count: int,
    ) -> None:
        super().__init__(
            {
                "count": count,
                "data": data,
                "limit": limit,
                "offset": offset,
                "totalCount": total_count,
            }
        )

    @property
    def count(self) -> int:
        return self._required("count")

    @property
    def data(self) -> list[CountryDefinition]:
        return self._required("data", list_of(CountryDefinition.from_raw))

    @property
    def limit(self) -> int:
        return self._required("limit")

    @property
    def offset(self) -> int:
        return self._required("offset")

    @property
    def total_count(self) -> int:
        return self._required("totalCount")


def decode_create_or_update_dns_policy(raw: Any) -> CreateOrUpdateDnsPolicy:
    return decode_variant(
        raw,
        "type",
        {
            "AAAA_RECORD": DnsAaaaRecordCreateUpdate,
            "A_RECORD": DnsARecordCreateUpdate,
            "CNAME_RECORD": DnsCnameRecordCreateUpdate,
            "FORWARD_DOMAIN": DnsForwardDomainPolicyCreateUpdate,
            "MX_RECORD": DnsMxRecordCreateUpdate,
            "SRV_RECORD": DnsSrvRecordCreateUpdate,
            "TXT_RECORD": DnsTxtRecordCreateUpdate,
        },
    )


class CreateOrUpdateFirewallPolicy(Model):
    """CreateOrUpdateFirewallPolicy object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        action: FirewallPolicyAction,
        destination: FirewallPolicyDestination,
        enabled: bool,
        ip_protocol_scope: FirewallPolicyIpProtocolScope,
        logging_enabled: bool,
        name: str,
        source: FirewallPolicySource,
        connection_state_filter: list[CreateOrUpdateFirewallPolicyConnectionStateFilter | str] | Unset = UNSET,
        description: str | Unset = UNSET,
        ipsec_filter: CreateOrUpdateFirewallPolicyIpsecFilter | str | Unset = UNSET,
        report_flow_enabled: bool | Unset = UNSET,
        schedule: FirewallSchedule | Unset = UNSET,
    ) -> None:
        super().__init__(
            {
                "action": action,
                "connectionStateFilter": connection_state_filter,
                "description": description,
                "destination": destination,
                "enabled": enabled,
                "ipProtocolScope": ip_protocol_scope,
                "ipsecFilter": ipsec_filter,
                "loggingEnabled": logging_enabled,
                "name": name,
                "reportFlowEnabled": report_flow_enabled,
                "schedule": schedule,
                "source": source,
            }
        )

    @property
    def action(self) -> FirewallPolicyAction:
        return self._required("action", decode_firewall_policy_action)

    @property
    def connection_state_filter(self) -> list[CreateOrUpdateFirewallPolicyConnectionStateFilter | str] | None:
        return self._optional(
            "connectionStateFilter", list_of(open_enum(CreateOrUpdateFirewallPolicyConnectionStateFilter))
        )

    @property
    def description(self) -> str | None:
        return self._optional("description")

    @property
    def destination(self) -> FirewallPolicyDestination:
        return self._required("destination", FirewallPolicyDestination.from_raw)

    @property
    def enabled(self) -> bool:
        return self._required("enabled")

    @property
    def ip_protocol_scope(self) -> FirewallPolicyIpProtocolScope:
        return self._required("ipProtocolScope", decode_firewall_policy_ip_protocol_scope)

    @property
    def ipsec_filter(self) -> CreateOrUpdateFirewallPolicyIpsecFilter | str | None:
        return self._optional("ipsecFilter", open_enum(CreateOrUpdateFirewallPolicyIpsecFilter))

    @property
    def logging_enabled(self) -> bool:
        return self._required("loggingEnabled")

    @property
    def name(self) -> str:
        return self._required("name")

    @property
    def report_flow_enabled(self) -> bool | None:
        return self._optional("reportFlowEnabled")

    @property
    def schedule(self) -> FirewallSchedule | None:
        return self._optional("schedule", decode_firewall_schedule)

    @property
    def source(self) -> FirewallPolicySource:
        return self._required("source", FirewallPolicySource.from_raw)


class CreateOrUpdateFirewallPolicyConnectionStateFilter(str, Enum):
    """Known values. Newer values are returned as plain strings."""

    NEW = "NEW"
    INVALID = "INVALID"
    ESTABLISHED = "ESTABLISHED"
    RELATED = "RELATED"


class CreateOrUpdateFirewallPolicyIpsecFilter(str, Enum):
    """Known values. Newer values are returned as plain strings."""

    MATCH_ENCRYPTED = "MATCH_ENCRYPTED"
    MATCH_NOT_ENCRYPTED = "MATCH_NOT_ENCRYPTED"


class CreateOrUpdateFirewallZone(Model):
    """CreateOrUpdateFirewallZone object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        name: str,
        network_ids: list[str],
    ) -> None:
        super().__init__(
            {
                "name": name,
                "networkIds": network_ids,
            }
        )

    @property
    def name(self) -> str:
        return self._required("name")

    @property
    def network_ids(self) -> list[str]:
        return self._required("networkIds")


def decode_create_or_update_network(raw: Any) -> CreateOrUpdateNetwork:
    return decode_variant(
        raw,
        "management",
        {
            "GATEWAY": GatewayManagedNetworkCreateUpdate,
            "SWITCH": SwitchManagedNetworkCreateUpdate,
            "UNMANAGED": UnmanagedNetworkCreateUpdate,
        },
    )


def decode_create_or_update_traffic_matching_list(raw: Any) -> CreateOrUpdateTrafficMatchingList:
    return decode_variant(
        raw,
        "type",
        {
            "IPV4_ADDRESSES": IpV4TrafficMatchingListCreateUpdate,
            "IPV6_ADDRESSES": IpV6TrafficMatchingListCreateUpdate,
            "PORTS": PortTrafficMatchingListCreateUpdate,
        },
    )


class DefaultClientAccessDetails(Model):
    """DefaultClientAccessDetails object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        type: str = "DEFAULT",
    ) -> None:
        super().__init__(
            {
                "type": type,
            }
        )

    @property
    def type(self) -> str:
        return self._required("type")


class DefaultClientAccessOverview(Model):
    """DefaultClientAccessOverview object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        type: str = "DEFAULT",
    ) -> None:
        super().__init__(
            {
                "type": type,
            }
        )

    @property
    def type(self) -> str:
        return self._required("type")


class DerivedEntityMetadata(Model):
    """DerivedEntityMetadata object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        origin: str = "DERIVED",
    ) -> None:
        super().__init__(
            {
                "origin": origin,
            }
        )

    @property
    def origin(self) -> str:
        return self._required("origin")


def decode_device_action_request(raw: Any) -> DeviceActionRequest:
    return decode_variant(raw, "action", {"RESTART": DeviceRestartRequest})


class DeviceAdoptionRequest(Model):
    """DeviceAdoptionRequest object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        ignore_device_limit: bool,
        mac_address: str,
    ) -> None:
        super().__init__(
            {
                "ignoreDeviceLimit": ignore_device_limit,
                "macAddress": mac_address,
            }
        )

    @property
    def ignore_device_limit(self) -> bool:
        return self._required("ignoreDeviceLimit")

    @property
    def mac_address(self) -> str:
        return self._required("macAddress")


class DeviceFeatures(Model):
    """DeviceFeatures object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        access_point: Any | Unset = UNSET,
        switching: SwitchingFeatureOverview | Unset = UNSET,
    ) -> None:
        super().__init__(
            {
                "accessPoint": access_point,
                "switching": switching,
            }
        )

    @property
    def access_point(self) -> Any:
        return self._optional("accessPoint")

    @property
    def switching(self) -> SwitchingFeatureOverview | None:
        return self._optional("switching", SwitchingFeatureOverview.from_raw)


class DevicePendingAdoption(Model):
    """DevicePendingAdoption object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        adoption_target_site_ids: list[str],
        features: list[DevicePendingAdoptionFeature | str],
        firmware_updatable: bool,
        ip_address: str,
        mac_address: str,
        model: str,
        state: DevicePendingAdoptionState | str,
        supported: bool,
        firmware_version: str | Unset = UNSET,
    ) -> None:
        super().__init__(
            {
                "adoptionTargetSiteIds": adoption_target_site_ids,
                "features": features,
                "firmwareUpdatable": firmware_updatable,
                "firmwareVersion": firmware_version,
                "ipAddress": ip_address,
                "macAddress": mac_address,
                "model": model,
                "state": state,
                "supported": supported,
            }
        )

    @property
    def adoption_target_site_ids(self) -> list[str]:
        return self._required("adoptionTargetSiteIds")

    @property
    def features(self) -> list[DevicePendingAdoptionFeature | str]:
        return self._required("features", list_of(open_enum(DevicePendingAdoptionFeature)))

    @property
    def firmware_updatable(self) -> bool:
        return self._required("firmwareUpdatable")

    @property
    def firmware_version(self) -> str | None:
        return self._optional("firmwareVersion")

    @property
    def ip_address(self) -> str:
        return self._required("ipAddress")

    @property
    def mac_address(self) -> str:
        return self._required("macAddress")

    @property
    def model(self) -> str:
        return self._required("model")

    @property
    def state(self) -> DevicePendingAdoptionState | str:
        return self._required("state", open_enum(DevicePendingAdoptionState))

    @property
    def supported(self) -> bool:
        return self._required("supported")


class DevicePendingAdoptionFeature(str, Enum):
    """Known values. Newer values are returned as plain strings."""

    SWITCHING = "switching"
    ACCESS_POINT = "accessPoint"
    GATEWAY = "gateway"


class DevicePendingAdoptionPage(Model):
    """DevicePendingAdoptionPage object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        count: int,
        data: list[DevicePendingAdoption],
        limit: int,
        offset: int,
        total_count: int,
    ) -> None:
        super().__init__(
            {
                "count": count,
                "data": data,
                "limit": limit,
                "offset": offset,
                "totalCount": total_count,
            }
        )

    @property
    def count(self) -> int:
        return self._required("count")

    @property
    def data(self) -> list[DevicePendingAdoption]:
        return self._required("data", list_of(DevicePendingAdoption.from_raw))

    @property
    def limit(self) -> int:
        return self._required("limit")

    @property
    def offset(self) -> int:
        return self._required("offset")

    @property
    def total_count(self) -> int:
        return self._required("totalCount")


class DevicePendingAdoptionState(str, Enum):
    """Known values. Newer values are returned as plain strings."""

    ONLINE = "ONLINE"
    OFFLINE = "OFFLINE"
    PENDING_ADOPTION = "PENDING_ADOPTION"
    UPDATING = "UPDATING"
    GETTING_READY = "GETTING_READY"
    ADOPTING = "ADOPTING"
    DELETING = "DELETING"
    CONNECTION_INTERRUPTED = "CONNECTION_INTERRUPTED"
    ISOLATED = "ISOLATED"
    U5_G_INCORRECT_TOPOLOGY = "U5G_INCORRECT_TOPOLOGY"


class DevicePhysicalInterfaces(Model):
    """DevicePhysicalInterfaces object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        ports: list[PortOverview] | Unset = UNSET,
        radios: list[WirelessRadioOverview] | Unset = UNSET,
    ) -> None:
        super().__init__(
            {
                "ports": ports,
                "radios": radios,
            }
        )

    @property
    def ports(self) -> list[PortOverview] | None:
        return self._optional("ports", list_of(PortOverview.from_raw))

    @property
    def radios(self) -> list[WirelessRadioOverview] | None:
        return self._optional("radios", list_of(WirelessRadioOverview.from_raw))


class DeviceRestartRequest(Model):
    """DeviceRestartRequest object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        action: str = "RESTART",
    ) -> None:
        super().__init__(
            {
                "action": action,
            }
        )

    @property
    def action(self) -> str:
        return self._required("action")


class DeviceTag(Model):
    """DeviceTag object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        device_ids: list[str],
        id: str,
        metadata: UserOrOrchestratedEntityMetadata,
        name: str,
    ) -> None:
        super().__init__(
            {
                "deviceIds": device_ids,
                "id": id,
                "metadata": metadata,
                "name": name,
            }
        )

    @property
    def device_ids(self) -> list[str]:
        return self._required("deviceIds")

    @property
    def id(self) -> str:
        return self._required("id")

    @property
    def metadata(self) -> UserOrOrchestratedEntityMetadata:
        return self._required("metadata", decode_user_or_orchestrated_entity_metadata)

    @property
    def name(self) -> str:
        return self._required("name")


class DeviceTagPage(Model):
    """DeviceTagPage object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        count: int,
        data: list[DeviceTag],
        limit: int,
        offset: int,
        total_count: int,
    ) -> None:
        super().__init__(
            {
                "count": count,
                "data": data,
                "limit": limit,
                "offset": offset,
                "totalCount": total_count,
            }
        )

    @property
    def count(self) -> int:
        return self._required("count")

    @property
    def data(self) -> list[DeviceTag]:
        return self._required("data", list_of(DeviceTag.from_raw))

    @property
    def limit(self) -> int:
        return self._required("limit")

    @property
    def offset(self) -> int:
        return self._required("offset")

    @property
    def total_count(self) -> int:
        return self._required("totalCount")


class DeviceUplinkInterfaceOverview(Model):
    """DeviceUplinkInterfaceOverview object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        device_id: str,
    ) -> None:
        super().__init__(
            {
                "deviceId": device_id,
            }
        )

    @property
    def device_id(self) -> str:
        return self._required("deviceId")


class DhcpConfigurationForIpv6Network(Model):
    """DhcpConfigurationForIpv6Network object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        ip_address_suffix_range: Ipv6AddressSuffixRangeSelector,
        lease_time_seconds: int,
    ) -> None:
        super().__init__(
            {
                "ipAddressSuffixRange": ip_address_suffix_range,
                "leaseTimeSeconds": lease_time_seconds,
            }
        )

    @property
    def ip_address_suffix_range(self) -> Ipv6AddressSuffixRangeSelector:
        return self._required("ipAddressSuffixRange", Ipv6AddressSuffixRangeSelector.from_raw)

    @property
    def lease_time_seconds(self) -> int:
        return self._required("leaseTimeSeconds")


class DnsARecord(Model):
    """DnsARecord object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        domain: str,
        enabled: bool,
        id: str,
        ipv4_address: str,
        metadata: UserDefinedEntityMetadata,
        ttl_seconds: int,
        type: str = "A_RECORD",
    ) -> None:
        super().__init__(
            {
                "domain": domain,
                "enabled": enabled,
                "id": id,
                "ipv4Address": ipv4_address,
                "metadata": metadata,
                "ttlSeconds": ttl_seconds,
                "type": type,
            }
        )

    @property
    def domain(self) -> str:
        return self._required("domain")

    @property
    def enabled(self) -> bool:
        return self._required("enabled")

    @property
    def id(self) -> str:
        return self._required("id")

    @property
    def ipv4_address(self) -> str:
        return self._required("ipv4Address")

    @property
    def metadata(self) -> UserDefinedEntityMetadata:
        return self._required("metadata", UserDefinedEntityMetadata.from_raw)

    @property
    def ttl_seconds(self) -> int:
        return self._required("ttlSeconds")

    @property
    def type(self) -> str:
        return self._required("type")


class DnsARecordCreateUpdate(Model):
    """DnsARecordCreateUpdate object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        domain: str,
        enabled: bool,
        ipv4_address: str,
        ttl_seconds: int,
        type: str = "A_RECORD",
    ) -> None:
        super().__init__(
            {
                "domain": domain,
                "enabled": enabled,
                "ipv4Address": ipv4_address,
                "ttlSeconds": ttl_seconds,
                "type": type,
            }
        )

    @property
    def domain(self) -> str:
        return self._required("domain")

    @property
    def enabled(self) -> bool:
        return self._required("enabled")

    @property
    def ipv4_address(self) -> str:
        return self._required("ipv4Address")

    @property
    def ttl_seconds(self) -> int:
        return self._required("ttlSeconds")

    @property
    def type(self) -> str:
        return self._required("type")


class DnsAaaaRecord(Model):
    """DnsAaaaRecord object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        domain: str,
        enabled: bool,
        id: str,
        ipv6_address: str,
        metadata: UserDefinedEntityMetadata,
        ttl_seconds: int,
        type: str = "AAAA_RECORD",
    ) -> None:
        super().__init__(
            {
                "domain": domain,
                "enabled": enabled,
                "id": id,
                "ipv6Address": ipv6_address,
                "metadata": metadata,
                "ttlSeconds": ttl_seconds,
                "type": type,
            }
        )

    @property
    def domain(self) -> str:
        return self._required("domain")

    @property
    def enabled(self) -> bool:
        return self._required("enabled")

    @property
    def id(self) -> str:
        return self._required("id")

    @property
    def ipv6_address(self) -> str:
        return self._required("ipv6Address")

    @property
    def metadata(self) -> UserDefinedEntityMetadata:
        return self._required("metadata", UserDefinedEntityMetadata.from_raw)

    @property
    def ttl_seconds(self) -> int:
        return self._required("ttlSeconds")

    @property
    def type(self) -> str:
        return self._required("type")


class DnsAaaaRecordCreateUpdate(Model):
    """DnsAaaaRecordCreateUpdate object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        domain: str,
        enabled: bool,
        ipv6_address: str,
        ttl_seconds: int,
        type: str = "AAAA_RECORD",
    ) -> None:
        super().__init__(
            {
                "domain": domain,
                "enabled": enabled,
                "ipv6Address": ipv6_address,
                "ttlSeconds": ttl_seconds,
                "type": type,
            }
        )

    @property
    def domain(self) -> str:
        return self._required("domain")

    @property
    def enabled(self) -> bool:
        return self._required("enabled")

    @property
    def ipv6_address(self) -> str:
        return self._required("ipv6Address")

    @property
    def ttl_seconds(self) -> int:
        return self._required("ttlSeconds")

    @property
    def type(self) -> str:
        return self._required("type")


def decode_dns_assistance_configuration(raw: Any) -> DnsAssistanceConfiguration:
    return decode_variant(
        raw, "mode", {"AUTO": WifiDnsAssistanceAutoConfiguration, "MANUAL": WifiDnsAssistanceManualConfiguration}
    )


class DnsCnameRecord(Model):
    """DnsCnameRecord object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        domain: str,
        enabled: bool,
        id: str,
        metadata: UserDefinedEntityMetadata,
        target_domain: str,
        ttl_seconds: int,
        type: str = "CNAME_RECORD",
    ) -> None:
        super().__init__(
            {
                "domain": domain,
                "enabled": enabled,
                "id": id,
                "metadata": metadata,
                "targetDomain": target_domain,
                "ttlSeconds": ttl_seconds,
                "type": type,
            }
        )

    @property
    def domain(self) -> str:
        return self._required("domain")

    @property
    def enabled(self) -> bool:
        return self._required("enabled")

    @property
    def id(self) -> str:
        return self._required("id")

    @property
    def metadata(self) -> UserDefinedEntityMetadata:
        return self._required("metadata", UserDefinedEntityMetadata.from_raw)

    @property
    def target_domain(self) -> str:
        return self._required("targetDomain")

    @property
    def ttl_seconds(self) -> int:
        return self._required("ttlSeconds")

    @property
    def type(self) -> str:
        return self._required("type")


class DnsCnameRecordCreateUpdate(Model):
    """DnsCnameRecordCreateUpdate object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        domain: str,
        enabled: bool,
        target_domain: str,
        ttl_seconds: int,
        type: str = "CNAME_RECORD",
    ) -> None:
        super().__init__(
            {
                "domain": domain,
                "enabled": enabled,
                "targetDomain": target_domain,
                "ttlSeconds": ttl_seconds,
                "type": type,
            }
        )

    @property
    def domain(self) -> str:
        return self._required("domain")

    @property
    def enabled(self) -> bool:
        return self._required("enabled")

    @property
    def target_domain(self) -> str:
        return self._required("targetDomain")

    @property
    def ttl_seconds(self) -> int:
        return self._required("ttlSeconds")

    @property
    def type(self) -> str:
        return self._required("type")


class DnsForwardDomainPolicy(Model):
    """DnsForwardDomainPolicy object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        domain: str,
        enabled: bool,
        id: str,
        ip_address: str,
        metadata: UserDefinedEntityMetadata,
        type: str = "FORWARD_DOMAIN",
    ) -> None:
        super().__init__(
            {
                "domain": domain,
                "enabled": enabled,
                "id": id,
                "ipAddress": ip_address,
                "metadata": metadata,
                "type": type,
            }
        )

    @property
    def domain(self) -> str:
        return self._required("domain")

    @property
    def enabled(self) -> bool:
        return self._required("enabled")

    @property
    def id(self) -> str:
        return self._required("id")

    @property
    def ip_address(self) -> str:
        return self._required("ipAddress")

    @property
    def metadata(self) -> UserDefinedEntityMetadata:
        return self._required("metadata", UserDefinedEntityMetadata.from_raw)

    @property
    def type(self) -> str:
        return self._required("type")


class DnsForwardDomainPolicyCreateUpdate(Model):
    """DnsForwardDomainPolicyCreateUpdate object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        domain: str,
        enabled: bool,
        ip_address: str,
        type: str = "FORWARD_DOMAIN",
    ) -> None:
        super().__init__(
            {
                "domain": domain,
                "enabled": enabled,
                "ipAddress": ip_address,
                "type": type,
            }
        )

    @property
    def domain(self) -> str:
        return self._required("domain")

    @property
    def enabled(self) -> bool:
        return self._required("enabled")

    @property
    def ip_address(self) -> str:
        return self._required("ipAddress")

    @property
    def type(self) -> str:
        return self._required("type")


class DnsMxRecord(Model):
    """DnsMxRecord object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        domain: str,
        enabled: bool,
        id: str,
        mail_server_domain: str,
        metadata: UserDefinedEntityMetadata,
        priority: int,
        type: str = "MX_RECORD",
    ) -> None:
        super().__init__(
            {
                "domain": domain,
                "enabled": enabled,
                "id": id,
                "mailServerDomain": mail_server_domain,
                "metadata": metadata,
                "priority": priority,
                "type": type,
            }
        )

    @property
    def domain(self) -> str:
        return self._required("domain")

    @property
    def enabled(self) -> bool:
        return self._required("enabled")

    @property
    def id(self) -> str:
        return self._required("id")

    @property
    def mail_server_domain(self) -> str:
        return self._required("mailServerDomain")

    @property
    def metadata(self) -> UserDefinedEntityMetadata:
        return self._required("metadata", UserDefinedEntityMetadata.from_raw)

    @property
    def priority(self) -> int:
        return self._required("priority")

    @property
    def type(self) -> str:
        return self._required("type")


class DnsMxRecordCreateUpdate(Model):
    """DnsMxRecordCreateUpdate object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        domain: str,
        enabled: bool,
        mail_server_domain: str,
        priority: int,
        type: str = "MX_RECORD",
    ) -> None:
        super().__init__(
            {
                "domain": domain,
                "enabled": enabled,
                "mailServerDomain": mail_server_domain,
                "priority": priority,
                "type": type,
            }
        )

    @property
    def domain(self) -> str:
        return self._required("domain")

    @property
    def enabled(self) -> bool:
        return self._required("enabled")

    @property
    def mail_server_domain(self) -> str:
        return self._required("mailServerDomain")

    @property
    def priority(self) -> int:
        return self._required("priority")

    @property
    def type(self) -> str:
        return self._required("type")


def decode_dns_policy(raw: Any) -> DnsPolicy:
    return decode_variant(
        raw,
        "type",
        {
            "AAAA_RECORD": DnsAaaaRecord,
            "A_RECORD": DnsARecord,
            "CNAME_RECORD": DnsCnameRecord,
            "FORWARD_DOMAIN": DnsForwardDomainPolicy,
            "MX_RECORD": DnsMxRecord,
            "SRV_RECORD": DnsSrvRecord,
            "TXT_RECORD": DnsTxtRecord,
        },
    )


class DnsPolicyPage(Model):
    """DnsPolicyPage object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        count: int,
        data: list[DnsPolicy],
        limit: int,
        offset: int,
        total_count: int,
    ) -> None:
        super().__init__(
            {
                "count": count,
                "data": data,
                "limit": limit,
                "offset": offset,
                "totalCount": total_count,
            }
        )

    @property
    def count(self) -> int:
        return self._required("count")

    @property
    def data(self) -> list[DnsPolicy]:
        return self._required("data", list_of(decode_dns_policy))

    @property
    def limit(self) -> int:
        return self._required("limit")

    @property
    def offset(self) -> int:
        return self._required("offset")

    @property
    def total_count(self) -> int:
        return self._required("totalCount")


class DnsSrvRecord(Model):
    """DnsSrvRecord object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        domain: str,
        enabled: bool,
        id: str,
        metadata: UserDefinedEntityMetadata,
        port: int,
        priority: int,
        protocol: str,
        server_domain: str,
        service: str,
        weight: int,
        type: str = "SRV_RECORD",
    ) -> None:
        super().__init__(
            {
                "domain": domain,
                "enabled": enabled,
                "id": id,
                "metadata": metadata,
                "port": port,
                "priority": priority,
                "protocol": protocol,
                "serverDomain": server_domain,
                "service": service,
                "type": type,
                "weight": weight,
            }
        )

    @property
    def domain(self) -> str:
        return self._required("domain")

    @property
    def enabled(self) -> bool:
        return self._required("enabled")

    @property
    def id(self) -> str:
        return self._required("id")

    @property
    def metadata(self) -> UserDefinedEntityMetadata:
        return self._required("metadata", UserDefinedEntityMetadata.from_raw)

    @property
    def port(self) -> int:
        return self._required("port")

    @property
    def priority(self) -> int:
        return self._required("priority")

    @property
    def protocol(self) -> str:
        return self._required("protocol")

    @property
    def server_domain(self) -> str:
        return self._required("serverDomain")

    @property
    def service(self) -> str:
        return self._required("service")

    @property
    def type(self) -> str:
        return self._required("type")

    @property
    def weight(self) -> int:
        return self._required("weight")


class DnsSrvRecordCreateUpdate(Model):
    """DnsSrvRecordCreateUpdate object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        domain: str,
        enabled: bool,
        port: int,
        priority: int,
        protocol: str,
        server_domain: str,
        service: str,
        weight: int,
        type: str = "SRV_RECORD",
    ) -> None:
        super().__init__(
            {
                "domain": domain,
                "enabled": enabled,
                "port": port,
                "priority": priority,
                "protocol": protocol,
                "serverDomain": server_domain,
                "service": service,
                "type": type,
                "weight": weight,
            }
        )

    @property
    def domain(self) -> str:
        return self._required("domain")

    @property
    def enabled(self) -> bool:
        return self._required("enabled")

    @property
    def port(self) -> int:
        return self._required("port")

    @property
    def priority(self) -> int:
        return self._required("priority")

    @property
    def protocol(self) -> str:
        return self._required("protocol")

    @property
    def server_domain(self) -> str:
        return self._required("serverDomain")

    @property
    def service(self) -> str:
        return self._required("service")

    @property
    def type(self) -> str:
        return self._required("type")

    @property
    def weight(self) -> int:
        return self._required("weight")


class DnsTxtRecord(Model):
    """DnsTxtRecord object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        domain: str,
        enabled: bool,
        id: str,
        metadata: UserDefinedEntityMetadata,
        text: str,
        type: str = "TXT_RECORD",
    ) -> None:
        super().__init__(
            {
                "domain": domain,
                "enabled": enabled,
                "id": id,
                "metadata": metadata,
                "text": text,
                "type": type,
            }
        )

    @property
    def domain(self) -> str:
        return self._required("domain")

    @property
    def enabled(self) -> bool:
        return self._required("enabled")

    @property
    def id(self) -> str:
        return self._required("id")

    @property
    def metadata(self) -> UserDefinedEntityMetadata:
        return self._required("metadata", UserDefinedEntityMetadata.from_raw)

    @property
    def text(self) -> str:
        return self._required("text")

    @property
    def type(self) -> str:
        return self._required("type")


class DnsTxtRecordCreateUpdate(Model):
    """DnsTxtRecordCreateUpdate object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        domain: str,
        enabled: bool,
        text: str,
        type: str = "TXT_RECORD",
    ) -> None:
        super().__init__(
            {
                "domain": domain,
                "enabled": enabled,
                "text": text,
                "type": type,
            }
        )

    @property
    def domain(self) -> str:
        return self._required("domain")

    @property
    def enabled(self) -> bool:
        return self._required("enabled")

    @property
    def text(self) -> str:
        return self._required("text")

    @property
    def type(self) -> str:
        return self._required("type")


class DpiApplication(Model):
    """DpiApplication object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        id: int,
        name: str,
    ) -> None:
        super().__init__(
            {
                "id": id,
                "name": name,
            }
        )

    @property
    def id(self) -> int:
        return self._required("id")

    @property
    def name(self) -> str:
        return self._required("name")


class DpiApplicationPage(Model):
    """DpiApplicationPage object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        count: int,
        data: list[DpiApplication],
        limit: int,
        offset: int,
        total_count: int,
    ) -> None:
        super().__init__(
            {
                "count": count,
                "data": data,
                "limit": limit,
                "offset": offset,
                "totalCount": total_count,
            }
        )

    @property
    def count(self) -> int:
        return self._required("count")

    @property
    def data(self) -> list[DpiApplication]:
        return self._required("data", list_of(DpiApplication.from_raw))

    @property
    def limit(self) -> int:
        return self._required("limit")

    @property
    def offset(self) -> int:
        return self._required("offset")

    @property
    def total_count(self) -> int:
        return self._required("totalCount")


class DpiCategory(Model):
    """DpiCategory object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        id: int,
        name: str,
    ) -> None:
        super().__init__(
            {
                "id": id,
                "name": name,
            }
        )

    @property
    def id(self) -> int:
        return self._required("id")

    @property
    def name(self) -> str:
        return self._required("name")


class DpiCategoryPage(Model):
    """DpiCategoryPage object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        count: int,
        data: list[DpiCategory],
        limit: int,
        offset: int,
        total_count: int,
    ) -> None:
        super().__init__(
            {
                "count": count,
                "data": data,
                "limit": limit,
                "offset": offset,
                "totalCount": total_count,
            }
        )

    @property
    def count(self) -> int:
        return self._required("count")

    @property
    def data(self) -> list[DpiCategory]:
        return self._required("data", list_of(DpiCategory.from_raw))

    @property
    def limit(self) -> int:
        return self._required("limit")

    @property
    def offset(self) -> int:
        return self._required("offset")

    @property
    def total_count(self) -> int:
        return self._required("totalCount")


class FirewallPolicy(Model):
    """FirewallPolicy object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        action: FirewallPolicyAction,
        destination: FirewallPolicyDestination,
        enabled: bool,
        id: str,
        index: int,
        ip_protocol_scope: FirewallPolicyIpProtocolScope,
        logging_enabled: bool,
        metadata: UserOrSystemDefinedOrDerivedEntityMetadata,
        name: str,
        report_flow_enabled: bool,
        source: FirewallPolicySource,
        connection_state_filter: list[FirewallPolicyConnectionStateFilter | str] | Unset = UNSET,
        description: str | Unset = UNSET,
        ipsec_filter: FirewallPolicyIpsecFilter | str | Unset = UNSET,
        schedule: FirewallSchedule | Unset = UNSET,
    ) -> None:
        super().__init__(
            {
                "action": action,
                "connectionStateFilter": connection_state_filter,
                "description": description,
                "destination": destination,
                "enabled": enabled,
                "id": id,
                "index": index,
                "ipProtocolScope": ip_protocol_scope,
                "ipsecFilter": ipsec_filter,
                "loggingEnabled": logging_enabled,
                "metadata": metadata,
                "name": name,
                "reportFlowEnabled": report_flow_enabled,
                "schedule": schedule,
                "source": source,
            }
        )

    @property
    def action(self) -> FirewallPolicyAction:
        return self._required("action", decode_firewall_policy_action)

    @property
    def connection_state_filter(self) -> list[FirewallPolicyConnectionStateFilter | str] | None:
        return self._optional("connectionStateFilter", list_of(open_enum(FirewallPolicyConnectionStateFilter)))

    @property
    def description(self) -> str | None:
        return self._optional("description")

    @property
    def destination(self) -> FirewallPolicyDestination:
        return self._required("destination", FirewallPolicyDestination.from_raw)

    @property
    def enabled(self) -> bool:
        return self._required("enabled")

    @property
    def id(self) -> str:
        return self._required("id")

    @property
    def index(self) -> int:
        return self._required("index")

    @property
    def ip_protocol_scope(self) -> FirewallPolicyIpProtocolScope:
        return self._required("ipProtocolScope", decode_firewall_policy_ip_protocol_scope)

    @property
    def ipsec_filter(self) -> FirewallPolicyIpsecFilter | str | None:
        return self._optional("ipsecFilter", open_enum(FirewallPolicyIpsecFilter))

    @property
    def logging_enabled(self) -> bool:
        return self._required("loggingEnabled")

    @property
    def metadata(self) -> UserOrSystemDefinedOrDerivedEntityMetadata:
        return self._required("metadata", decode_user_or_system_defined_or_derived_entity_metadata)

    @property
    def name(self) -> str:
        return self._required("name")

    @property
    def report_flow_enabled(self) -> bool:
        return self._required("reportFlowEnabled")

    @property
    def schedule(self) -> FirewallSchedule | None:
        return self._optional("schedule", decode_firewall_schedule)

    @property
    def source(self) -> FirewallPolicySource:
        return self._required("source", FirewallPolicySource.from_raw)


def decode_firewall_policy_action(raw: Any) -> FirewallPolicyAction:
    return decode_variant(
        raw,
        "type",
        {"ALLOW": FirewallPolicyActionAllow, "BLOCK": FirewallPolicyActionBlock, "REJECT": FirewallPolicyActionReject},
    )


class FirewallPolicyActionAllow(Model):
    """FirewallPolicyActionAllow object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        allow_return_traffic: bool,
        type: str = "ALLOW",
    ) -> None:
        super().__init__(
            {
                "allowReturnTraffic": allow_return_traffic,
                "type": type,
            }
        )

    @property
    def allow_return_traffic(self) -> bool:
        return self._required("allowReturnTraffic")

    @property
    def type(self) -> str:
        return self._required("type")


class FirewallPolicyActionBlock(Model):
    """FirewallPolicyActionBlock object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        type: str = "BLOCK",
    ) -> None:
        super().__init__(
            {
                "type": type,
            }
        )

    @property
    def type(self) -> str:
        return self._required("type")


class FirewallPolicyActionReject(Model):
    """FirewallPolicyActionReject object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        type: str = "REJECT",
    ) -> None:
        super().__init__(
            {
                "type": type,
            }
        )

    @property
    def type(self) -> str:
        return self._required("type")


class FirewallPolicyApplicationCategoryFilter(Model):
    """FirewallPolicyApplicationCategoryFilter object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        application_category_ids: list[int],
    ) -> None:
        super().__init__(
            {
                "applicationCategoryIds": application_category_ids,
            }
        )

    @property
    def application_category_ids(self) -> list[int]:
        return self._required("applicationCategoryIds")


class FirewallPolicyApplicationFilter(Model):
    """FirewallPolicyApplicationFilter object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        application_ids: list[int],
    ) -> None:
        super().__init__(
            {
                "applicationIds": application_ids,
            }
        )

    @property
    def application_ids(self) -> list[int]:
        return self._required("applicationIds")


class FirewallPolicyConnectionStateFilter(str, Enum):
    """Known values. Newer values are returned as plain strings."""

    NEW = "NEW"
    INVALID = "INVALID"
    ESTABLISHED = "ESTABLISHED"
    RELATED = "RELATED"


class FirewallPolicyDestination(Model):
    """FirewallPolicyDestination object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        zone_id: str,
        traffic_filter: FirewallPolicyDestinationTrafficFilter | Unset = UNSET,
    ) -> None:
        super().__init__(
            {
                "trafficFilter": traffic_filter,
                "zoneId": zone_id,
            }
        )

    @property
    def traffic_filter(self) -> FirewallPolicyDestinationTrafficFilter | None:
        return self._optional("trafficFilter", decode_firewall_policy_destination_traffic_filter)

    @property
    def zone_id(self) -> str:
        return self._required("zoneId")


class FirewallPolicyDestinationApplicationCategoryFilter(Model):
    """FirewallPolicyDestinationApplicationCategoryFilter object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        application_category_filter: FirewallPolicyApplicationCategoryFilter,
        port_filter: FirewallPolicyPortFilter | Unset = UNSET,
        type: str = "APPLICATION_CATEGORY",
    ) -> None:
        super().__init__(
            {
                "applicationCategoryFilter": application_category_filter,
                "portFilter": port_filter,
                "type": type,
            }
        )

    @property
    def application_category_filter(self) -> FirewallPolicyApplicationCategoryFilter:
        return self._required("applicationCategoryFilter", FirewallPolicyApplicationCategoryFilter.from_raw)

    @property
    def port_filter(self) -> FirewallPolicyPortFilter | None:
        return self._optional("portFilter", decode_firewall_policy_port_filter)

    @property
    def type(self) -> str:
        return self._required("type")


class FirewallPolicyDestinationApplicationFilter(Model):
    """FirewallPolicyDestinationApplicationFilter object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        application_filter: FirewallPolicyApplicationFilter,
        port_filter: FirewallPolicyPortFilter | Unset = UNSET,
        type: str = "APPLICATION",
    ) -> None:
        super().__init__(
            {
                "applicationFilter": application_filter,
                "portFilter": port_filter,
                "type": type,
            }
        )

    @property
    def application_filter(self) -> FirewallPolicyApplicationFilter:
        return self._required("applicationFilter", FirewallPolicyApplicationFilter.from_raw)

    @property
    def port_filter(self) -> FirewallPolicyPortFilter | None:
        return self._optional("portFilter", decode_firewall_policy_port_filter)

    @property
    def type(self) -> str:
        return self._required("type")


class FirewallPolicyDestinationDomainFilter(Model):
    """FirewallPolicyDestinationDomainFilter object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        domain_filter: FirewallPolicyDomainFilter,
        port_filter: FirewallPolicyPortFilter | Unset = UNSET,
        type: str = "DOMAIN",
    ) -> None:
        super().__init__(
            {
                "domainFilter": domain_filter,
                "portFilter": port_filter,
                "type": type,
            }
        )

    @property
    def domain_filter(self) -> FirewallPolicyDomainFilter:
        return self._required("domainFilter", decode_firewall_policy_domain_filter)

    @property
    def port_filter(self) -> FirewallPolicyPortFilter | None:
        return self._optional("portFilter", decode_firewall_policy_port_filter)

    @property
    def type(self) -> str:
        return self._required("type")


class FirewallPolicyDestinationIpAddressFilter(Model):
    """FirewallPolicyDestinationIpAddressFilter object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        ip_address_filter: FirewallPolicyIpAddressFilter,
        port_filter: FirewallPolicyPortFilter | Unset = UNSET,
        type: str = "IP_ADDRESS",
    ) -> None:
        super().__init__(
            {
                "ipAddressFilter": ip_address_filter,
                "portFilter": port_filter,
                "type": type,
            }
        )

    @property
    def ip_address_filter(self) -> FirewallPolicyIpAddressFilter:
        return self._required("ipAddressFilter", decode_firewall_policy_ip_address_filter)

    @property
    def port_filter(self) -> FirewallPolicyPortFilter | None:
        return self._optional("portFilter", decode_firewall_policy_port_filter)

    @property
    def type(self) -> str:
        return self._required("type")


class FirewallPolicyDestinationIpv6IidFilter(Model):
    """FirewallPolicyDestinationIpv6IidFilter object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        ipv6_iid_filter: FirewallPolicyIpv6InterfaceIdentifierFilter,
        port_filter: FirewallPolicyPortFilter | Unset = UNSET,
        type: str = "IPV6_IID",
    ) -> None:
        super().__init__(
            {
                "ipv6IidFilter": ipv6_iid_filter,
                "portFilter": port_filter,
                "type": type,
            }
        )

    @property
    def ipv6_iid_filter(self) -> FirewallPolicyIpv6InterfaceIdentifierFilter:
        return self._required("ipv6IidFilter", FirewallPolicyIpv6InterfaceIdentifierFilter.from_raw)

    @property
    def port_filter(self) -> FirewallPolicyPortFilter | None:
        return self._optional("portFilter", decode_firewall_policy_port_filter)

    @property
    def type(self) -> str:
        return self._required("type")


class FirewallPolicyDestinationNetworkFilter(Model):
    """FirewallPolicyDestinationNetworkFilter object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        network_filter: FirewallPolicyNetworkFilter,
        port_filter: FirewallPolicyPortFilter | Unset = UNSET,
        type: str = "NETWORK",
    ) -> None:
        super().__init__(
            {
                "networkFilter": network_filter,
                "portFilter": port_filter,
                "type": type,
            }
        )

    @property
    def network_filter(self) -> FirewallPolicyNetworkFilter:
        return self._required("networkFilter", FirewallPolicyNetworkFilter.from_raw)

    @property
    def port_filter(self) -> FirewallPolicyPortFilter | None:
        return self._optional("portFilter", decode_firewall_policy_port_filter)

    @property
    def type(self) -> str:
        return self._required("type")


class FirewallPolicyDestinationPortFilter(Model):
    """FirewallPolicyDestinationPortFilter object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        port_filter: FirewallPolicyPortFilter,
        type: str = "PORT",
    ) -> None:
        super().__init__(
            {
                "portFilter": port_filter,
                "type": type,
            }
        )

    @property
    def port_filter(self) -> FirewallPolicyPortFilter:
        return self._required("portFilter", decode_firewall_policy_port_filter)

    @property
    def type(self) -> str:
        return self._required("type")


class FirewallPolicyDestinationRegionFilter(Model):
    """FirewallPolicyDestinationRegionFilter object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        region_filter: FirewallPolicyRegionFilter,
        port_filter: FirewallPolicyPortFilter | Unset = UNSET,
        type: str = "REGION",
    ) -> None:
        super().__init__(
            {
                "portFilter": port_filter,
                "regionFilter": region_filter,
                "type": type,
            }
        )

    @property
    def port_filter(self) -> FirewallPolicyPortFilter | None:
        return self._optional("portFilter", decode_firewall_policy_port_filter)

    @property
    def region_filter(self) -> FirewallPolicyRegionFilter:
        return self._required("regionFilter", FirewallPolicyRegionFilter.from_raw)

    @property
    def type(self) -> str:
        return self._required("type")


class FirewallPolicyDestinationSiteToSiteVpnTunnelFilter(Model):
    """FirewallPolicyDestinationSiteToSiteVpnTunnelFilter object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        site_to_site_vpn_tunnel_filter: FirewallPolicySiteToSiteVpnTunnelFilter,
        port_filter: FirewallPolicyPortFilter | Unset = UNSET,
        type: str = "SITE_TO_SITE_VPN_TUNNEL",
    ) -> None:
        super().__init__(
            {
                "portFilter": port_filter,
                "siteToSiteVpnTunnelFilter": site_to_site_vpn_tunnel_filter,
                "type": type,
            }
        )

    @property
    def port_filter(self) -> FirewallPolicyPortFilter | None:
        return self._optional("portFilter", decode_firewall_policy_port_filter)

    @property
    def site_to_site_vpn_tunnel_filter(self) -> FirewallPolicySiteToSiteVpnTunnelFilter:
        return self._required("siteToSiteVpnTunnelFilter", FirewallPolicySiteToSiteVpnTunnelFilter.from_raw)

    @property
    def type(self) -> str:
        return self._required("type")


def decode_firewall_policy_destination_traffic_filter(raw: Any) -> FirewallPolicyDestinationTrafficFilter:
    return decode_variant(
        raw,
        "type",
        {
            "APPLICATION": FirewallPolicyDestinationApplicationFilter,
            "APPLICATION_CATEGORY": FirewallPolicyDestinationApplicationCategoryFilter,
            "DOMAIN": FirewallPolicyDestinationDomainFilter,
            "IPV6_IID": FirewallPolicyDestinationIpv6IidFilter,
            "IP_ADDRESS": FirewallPolicyDestinationIpAddressFilter,
            "NETWORK": FirewallPolicyDestinationNetworkFilter,
            "PORT": FirewallPolicyDestinationPortFilter,
            "REGION": FirewallPolicyDestinationRegionFilter,
            "SITE_TO_SITE_VPN_TUNNEL": FirewallPolicyDestinationSiteToSiteVpnTunnelFilter,
            "VPN_SERVER": FirewallPolicyDestinationVpnServerFilter,
        },
    )


class FirewallPolicyDestinationVpnServerFilter(Model):
    """FirewallPolicyDestinationVpnServerFilter object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        vpn_server_filter: FirewallPolicyVpnServerFilter,
        port_filter: FirewallPolicyPortFilter | Unset = UNSET,
        type: str = "VPN_SERVER",
    ) -> None:
        super().__init__(
            {
                "portFilter": port_filter,
                "type": type,
                "vpnServerFilter": vpn_server_filter,
            }
        )

    @property
    def port_filter(self) -> FirewallPolicyPortFilter | None:
        return self._optional("portFilter", decode_firewall_policy_port_filter)

    @property
    def type(self) -> str:
        return self._required("type")

    @property
    def vpn_server_filter(self) -> FirewallPolicyVpnServerFilter:
        return self._required("vpnServerFilter", FirewallPolicyVpnServerFilter.from_raw)


def decode_firewall_policy_domain_filter(raw: Any) -> FirewallPolicyDomainFilter:
    return decode_variant(raw, "type", {"DOMAINS": FirewallPolicySpecificDomainFilter})


def decode_firewall_policy_ip_address_filter(raw: Any) -> FirewallPolicyIpAddressFilter:
    return decode_variant(
        raw,
        "type",
        {
            "IP_ADDRESSES": FirewallPolicySpecificIpAddressFilter,
            "TRAFFIC_MATCHING_LIST": FirewallPolicyIpAddressTrafficMatchingListFilter,
        },
    )


class FirewallPolicyIpAddressTrafficMatchingListFilter(Model):
    """FirewallPolicyIpAddressTrafficMatchingListFilter object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        match_opposite: bool,
        traffic_matching_list_id: str,
        type: str = "TRAFFIC_MATCHING_LIST",
    ) -> None:
        super().__init__(
            {
                "matchOpposite": match_opposite,
                "trafficMatchingListId": traffic_matching_list_id,
                "type": type,
            }
        )

    @property
    def match_opposite(self) -> bool:
        return self._required("matchOpposite")

    @property
    def traffic_matching_list_id(self) -> str:
        return self._required("trafficMatchingListId")

    @property
    def type(self) -> str:
        return self._required("type")


class FirewallPolicyIpMatchingIpAddress(Model):
    """FirewallPolicyIpMatchingIpAddress object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        value: str,
        type: str = "IP_ADDRESS",
    ) -> None:
        super().__init__(
            {
                "type": type,
                "value": value,
            }
        )

    @property
    def type(self) -> str:
        return self._required("type")

    @property
    def value(self) -> str:
        return self._required("value")


class FirewallPolicyIpMatchingRange(Model):
    """FirewallPolicyIpMatchingRange object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        start: str,
        stop: str,
        type: str = "IP_ADDRESS_RANGE",
    ) -> None:
        super().__init__(
            {
                "start": start,
                "stop": stop,
                "type": type,
            }
        )

    @property
    def start(self) -> str:
        return self._required("start")

    @property
    def stop(self) -> str:
        return self._required("stop")

    @property
    def type(self) -> str:
        return self._required("type")


class FirewallPolicyIpMatchingSubnet(Model):
    """FirewallPolicyIpMatchingSubnet object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        value: str,
        type: str = "SUBNET",
    ) -> None:
        super().__init__(
            {
                "type": type,
                "value": value,
            }
        )

    @property
    def type(self) -> str:
        return self._required("type")

    @property
    def value(self) -> str:
        return self._required("value")


def decode_firewall_policy_ip_protocol_scope(raw: Any) -> FirewallPolicyIpProtocolScope:
    return decode_variant(
        raw,
        "ipVersion",
        {
            "IPV4": FirewallPolicyIpv4ProtocolScope,
            "IPV4_AND_IPV6": FirewallPolicyIpv4AndIpv6ProtocolScope,
            "IPV6": FirewallPolicyIpv6ProtocolScope,
        },
    )


class FirewallPolicyIpsecFilter(str, Enum):
    """Known values. Newer values are returned as plain strings."""

    MATCH_ENCRYPTED = "MATCH_ENCRYPTED"
    MATCH_NOT_ENCRYPTED = "MATCH_NOT_ENCRYPTED"


def decode_firewall_policy_ipv4_and_ipv6_named_protocol(raw: Any) -> FirewallPolicyIpv4AndIpv6NamedProtocol:
    return decode_variant(
        raw,
        "name",
        {
            "AH": FirewallPolicyIpv4AndIpv6NamedProtocolDefault,
            "DCCP": FirewallPolicyIpv4AndIpv6NamedProtocolDefault,
            "EIGRP": FirewallPolicyIpv4AndIpv6NamedProtocolDefault,
            "ESP": FirewallPolicyIpv4AndIpv6NamedProtocolDefault,
            "GRE": FirewallPolicyIpv4AndIpv6NamedProtocolDefault,
            "IPCOMP": FirewallPolicyIpv4AndIpv6NamedProtocolDefault,
            "ISIS": FirewallPolicyIpv4AndIpv6NamedProtocolDefault,
            "L2TP": FirewallPolicyIpv4AndIpv6NamedProtocolDefault,
            "MANET": FirewallPolicyIpv4AndIpv6NamedProtocolDefault,
            "MOBILITY_HEADER": FirewallPolicyIpv4AndIpv6NamedProtocolDefault,
            "MPLS_IN_IP": FirewallPolicyIpv4AndIpv6NamedProtocolDefault,
            "OSPF": FirewallPolicyIpv4AndIpv6NamedProtocolDefault,
            "PIM": FirewallPolicyIpv4AndIpv6NamedProtocolDefault,
            "RSVP": FirewallPolicyIpv4AndIpv6NamedProtocolDefault,
            "SCTP": FirewallPolicyIpv4AndIpv6NamedProtocolDefault,
            "SHIM6": FirewallPolicyIpv4AndIpv6NamedProtocolDefault,
            "TCP": FirewallPolicyIpv4AndIpv6NamedProtocolDefault,
            "UDP": FirewallPolicyIpv4AndIpv6NamedProtocolDefault,
            "VRRP": FirewallPolicyIpv4AndIpv6NamedProtocolDefault,
        },
    )


class FirewallPolicyIpv4AndIpv6NamedProtocolDefault(Model):
    """FirewallPolicyIpv4AndIpv6NamedProtocolDefault object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        name: FirewallPolicyIpv4AndIpv6NamedProtocolName | str,
    ) -> None:
        super().__init__(
            {
                "name": name,
            }
        )

    @property
    def name(self) -> FirewallPolicyIpv4AndIpv6NamedProtocolName | str:
        return self._required("name", open_enum(FirewallPolicyIpv4AndIpv6NamedProtocolName))


class FirewallPolicyIpv4AndIpv6NamedProtocolFilter(Model):
    """FirewallPolicyIpv4AndIpv6NamedProtocolFilter object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        match_opposite: bool,
        protocol: FirewallPolicyIpv4AndIpv6NamedProtocol,
        type: str = "NAMED_PROTOCOL",
    ) -> None:
        super().__init__(
            {
                "matchOpposite": match_opposite,
                "protocol": protocol,
                "type": type,
            }
        )

    @property
    def match_opposite(self) -> bool:
        return self._required("matchOpposite")

    @property
    def protocol(self) -> FirewallPolicyIpv4AndIpv6NamedProtocol:
        return self._required("protocol", decode_firewall_policy_ipv4_and_ipv6_named_protocol)

    @property
    def type(self) -> str:
        return self._required("type")


class FirewallPolicyIpv4AndIpv6NamedProtocolName(str, Enum):
    """Known values. Newer values are returned as plain strings."""

    AH = "ah"
    AX_25 = "ax.25"
    DCCP = "dccp"
    DDP = "ddp"
    EGP = "egp"
    EIGRP = "eigrp"
    ENCAP = "encap"
    ESP = "esp"
    ETHERIP = "etherip"
    FC = "fc"
    GGP = "ggp"
    GRE = "gre"
    HIP = "hip"
    HMP = "hmp"
    ICMP = "icmp"
    ICMPV6 = "icmpv6"
    IDPR_CMTP = "idpr-cmtp"
    IDRP = "idrp"
    IGMP = "igmp"
    IGP = "igp"
    IP = "ip"
    IPCOMP = "ipcomp"
    IPENCAP = "ipencap"
    IPIP = "ipip"
    IPV6 = "ipv6"
    IPV6_FRAG = "ipv6-frag"
    IPV6_NONXT = "ipv6-nonxt"
    IPV6_OPTS = "ipv6-opts"
    IPV6_ROUTE = "ipv6-route"
    ISIS = "isis"
    ISO_TP4 = "iso-tp4"
    L2_TP = "l2tp"
    MANET = "manet"
    MOBILITY_HEADER = "mobility-header"
    MPLS_IN_IP = "mpls-in-ip"
    OSPF = "ospf"
    PIM = "pim"
    PUP = "pup"
    RDP = "rdp"
    ROHC = "rohc"
    RSPF = "rspf"
    RSVP = "rsvp"
    SCTP = "sctp"
    SHIM6 = "shim6"
    SKIP = "skip"
    ST = "st"
    TCP = "tcp"
    TCP_UDP = "tcp_udp"
    UDP = "udp"
    UDPLITE = "udplite"
    VMTP = "vmtp"
    VRRP = "vrrp"
    WESP = "wesp"
    XNS_IDP = "xns-idp"
    XTP = "xtp"


def decode_firewall_policy_ipv4_and_ipv6_protocol(raw: Any) -> FirewallPolicyIpv4AndIpv6Protocol:
    return decode_variant(
        raw,
        "type",
        {
            "NAMED_PROTOCOL": FirewallPolicyIpv4AndIpv6NamedProtocolFilter,
            "PRESET": FirewallPolicyIpv4AndIpv6ProtocolPresetFilter,
            "PROTOCOL_NUMBER": FirewallPolicyIpv4AndIpv6ProtocolNumber,
        },
    )


class FirewallPolicyIpv4AndIpv6ProtocolNumber(Model):
    """FirewallPolicyIpv4AndIpv6ProtocolNumber object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        match_opposite: bool,
        protocol_number: int,
        type: str = "PROTOCOL_NUMBER",
    ) -> None:
        super().__init__(
            {
                "matchOpposite": match_opposite,
                "protocolNumber": protocol_number,
                "type": type,
            }
        )

    @property
    def match_opposite(self) -> bool:
        return self._required("matchOpposite")

    @property
    def protocol_number(self) -> int:
        return self._required("protocolNumber")

    @property
    def type(self) -> str:
        return self._required("type")


def decode_firewall_policy_ipv4_and_ipv6_protocol_preset(raw: Any) -> FirewallPolicyIpv4AndIpv6ProtocolPreset:
    return decode_variant(raw, "name", {"TCP_UDP": FirewallPolicyIpv4AndIpv6ProtocolPresetTcpUdp})


class FirewallPolicyIpv4AndIpv6ProtocolPresetFilter(Model):
    """FirewallPolicyIpv4AndIpv6ProtocolPresetFilter object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        preset: FirewallPolicyIpv4AndIpv6ProtocolPreset,
        type: str = "PRESET",
    ) -> None:
        super().__init__(
            {
                "preset": preset,
                "type": type,
            }
        )

    @property
    def preset(self) -> FirewallPolicyIpv4AndIpv6ProtocolPreset:
        return self._required("preset", decode_firewall_policy_ipv4_and_ipv6_protocol_preset)

    @property
    def type(self) -> str:
        return self._required("type")


class FirewallPolicyIpv4AndIpv6ProtocolPresetTcpUdp(Model):
    """FirewallPolicyIpv4AndIpv6ProtocolPresetTcpUdp object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        name: str = "TCP_UDP",
    ) -> None:
        super().__init__(
            {
                "name": name,
            }
        )

    @property
    def name(self) -> str:
        return self._required("name")


class FirewallPolicyIpv4AndIpv6ProtocolScope(Model):
    """FirewallPolicyIpv4AndIpv6ProtocolScope object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        ip_version: str = "IPV4_AND_IPV6",
        protocol_filter: FirewallPolicyIpv4AndIpv6Protocol | Unset = UNSET,
    ) -> None:
        super().__init__(
            {
                "ipVersion": ip_version,
                "protocolFilter": protocol_filter,
            }
        )

    @property
    def ip_version(self) -> str:
        return self._required("ipVersion")

    @property
    def protocol_filter(self) -> FirewallPolicyIpv4AndIpv6Protocol | None:
        return self._optional("protocolFilter", decode_firewall_policy_ipv4_and_ipv6_protocol)


def decode_firewall_policy_ipv4_named_protocol(raw: Any) -> FirewallPolicyIpv4NamedProtocol:
    return decode_variant(
        raw,
        "name",
        {
            "AH": FirewallPolicyIpv4NamedProtocolDefault,
            "AX_25": FirewallPolicyIpv4NamedProtocolDefault,
            "DCCP": FirewallPolicyIpv4NamedProtocolDefault,
            "DDP": FirewallPolicyIpv4NamedProtocolDefault,
            "EGP": FirewallPolicyIpv4NamedProtocolDefault,
            "EIGRP": FirewallPolicyIpv4NamedProtocolDefault,
            "ENCAP": FirewallPolicyIpv4NamedProtocolDefault,
            "ESP": FirewallPolicyIpv4NamedProtocolDefault,
            "ETHERIP": FirewallPolicyIpv4NamedProtocolDefault,
            "FC": FirewallPolicyIpv4NamedProtocolDefault,
            "GGP": FirewallPolicyIpv4NamedProtocolDefault,
            "GRE": FirewallPolicyIpv4NamedProtocolDefault,
            "HIP": FirewallPolicyIpv4NamedProtocolDefault,
            "HMP": FirewallPolicyIpv4NamedProtocolDefault,
            "ICMP": FirewallPolicyIpv4NamedProtocolIcmp,
            "IDPR_CMTP": FirewallPolicyIpv4NamedProtocolDefault,
            "IDRP": FirewallPolicyIpv4NamedProtocolDefault,
            "IGMP": FirewallPolicyIpv4NamedProtocolDefault,
            "IGP": FirewallPolicyIpv4NamedProtocolDefault,
            "IP": FirewallPolicyIpv4NamedProtocolDefault,
            "IPCOMP": FirewallPolicyIpv4NamedProtocolDefault,
            "IPENCAP": FirewallPolicyIpv4NamedProtocolDefault,
            "IPIP": FirewallPolicyIpv4NamedProtocolDefault,
            "ISIS": FirewallPolicyIpv4NamedProtocolDefault,
            "ISO_TP4": FirewallPolicyIpv4NamedProtocolDefault,
            "L2TP": FirewallPolicyIpv4NamedProtocolDefault,
            "MANET": FirewallPolicyIpv4NamedProtocolDefault,
            "MOBILITY_HEADER": FirewallPolicyIpv4NamedProtocolDefault,
            "MPLS_IN_IP": FirewallPolicyIpv4NamedProtocolDefault,
            "OSPF": FirewallPolicyIpv4NamedProtocolDefault,
            "PIM": FirewallPolicyIpv4NamedProtocolDefault,
            "PUP": FirewallPolicyIpv4NamedProtocolDefault,
            "RDP": FirewallPolicyIpv4NamedProtocolDefault,
            "ROHC": FirewallPolicyIpv4NamedProtocolDefault,
            "RSPF": FirewallPolicyIpv4NamedProtocolDefault,
            "RSVP": FirewallPolicyIpv4NamedProtocolDefault,
            "SCTP": FirewallPolicyIpv4NamedProtocolDefault,
            "SHIM6": FirewallPolicyIpv4NamedProtocolDefault,
            "SKIP": FirewallPolicyIpv4NamedProtocolDefault,
            "ST": FirewallPolicyIpv4NamedProtocolDefault,
            "TCP": FirewallPolicyIpv4NamedProtocolDefault,
            "UDP": FirewallPolicyIpv4NamedProtocolDefault,
            "UDPLITE": FirewallPolicyIpv4NamedProtocolDefault,
            "VMTP": FirewallPolicyIpv4NamedProtocolDefault,
            "VRRP": FirewallPolicyIpv4NamedProtocolDefault,
            "WESP": FirewallPolicyIpv4NamedProtocolDefault,
            "XNS_IDP": FirewallPolicyIpv4NamedProtocolDefault,
            "XTP": FirewallPolicyIpv4NamedProtocolDefault,
        },
    )


class FirewallPolicyIpv4NamedProtocolDefault(Model):
    """FirewallPolicyIpv4NamedProtocolDefault object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        name: FirewallPolicyIpv4NamedProtocolName | str | Unset = UNSET,
    ) -> None:
        super().__init__(
            {
                "name": name,
            }
        )

    @property
    def name(self) -> FirewallPolicyIpv4NamedProtocolName | str | None:
        return self._optional("name", open_enum(FirewallPolicyIpv4NamedProtocolName))


class FirewallPolicyIpv4NamedProtocolFilter(Model):
    """FirewallPolicyIpv4NamedProtocolFilter object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        match_opposite: bool,
        protocol: FirewallPolicyIpv4NamedProtocol,
        type: str = "NAMED_PROTOCOL",
    ) -> None:
        super().__init__(
            {
                "matchOpposite": match_opposite,
                "protocol": protocol,
                "type": type,
            }
        )

    @property
    def match_opposite(self) -> bool:
        return self._required("matchOpposite")

    @property
    def protocol(self) -> FirewallPolicyIpv4NamedProtocol:
        return self._required("protocol", decode_firewall_policy_ipv4_named_protocol)

    @property
    def type(self) -> str:
        return self._required("type")


class FirewallPolicyIpv4NamedProtocolIcmp(Model):
    """FirewallPolicyIpv4NamedProtocolIcmp object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        name: FirewallPolicyIpv4NamedProtocolName | str = "ICMP",
        typename_filter: FirewallPolicyIpv4NamedProtocolIcmpTypenameFilter | str | Unset = UNSET,
    ) -> None:
        super().__init__(
            {
                "name": name,
                "typenameFilter": typename_filter,
            }
        )

    @property
    def name(self) -> FirewallPolicyIpv4NamedProtocolName | str | None:
        return self._optional("name", open_enum(FirewallPolicyIpv4NamedProtocolName))

    @property
    def typename_filter(self) -> FirewallPolicyIpv4NamedProtocolIcmpTypenameFilter | str | None:
        return self._optional("typenameFilter", open_enum(FirewallPolicyIpv4NamedProtocolIcmpTypenameFilter))


class FirewallPolicyIpv4NamedProtocolIcmpTypenameFilter(str, Enum):
    """Known values. Newer values are returned as plain strings."""

    ADDRESS_MASK_REPLY = "ADDRESS_MASK_REPLY"
    ADDRESS_MASK_REQUEST = "ADDRESS_MASK_REQUEST"
    COMMUNICATION_PROHIBITED = "COMMUNICATION_PROHIBITED"
    DESTINATION_UNREACHABLE = "DESTINATION_UNREACHABLE"
    ECHO_REPLY = "ECHO_REPLY"
    ECHO_REQUEST = "ECHO_REQUEST"
    FRAGMENTATION_NEEDED = "FRAGMENTATION_NEEDED"
    HOST_PRECEDENCE_VIOLATION = "HOST_PRECEDENCE_VIOLATION"
    HOST_PROHIBITED = "HOST_PROHIBITED"
    HOST_REDIRECT = "HOST_REDIRECT"
    HOST_UNKNOWN = "HOST_UNKNOWN"
    HOST_UNREACHABLE = "HOST_UNREACHABLE"
    IP_HEADER_BAD = "IP_HEADER_BAD"
    NETWORK_PROHIBITED = "NETWORK_PROHIBITED"
    NETWORK_REDIRECT = "NETWORK_REDIRECT"
    NETWORK_UNKNOWN = "NETWORK_UNKNOWN"
    NETWORK_UNREACHABLE = "NETWORK_UNREACHABLE"
    PARAMETER_PROBLEM = "PARAMETER_PROBLEM"
    PORT_UNREACHABLE = "PORT_UNREACHABLE"
    PRECEDENCE_CUTOFF = "PRECEDENCE_CUTOFF"
    PROTOCOL_UNREACHABLE = "PROTOCOL_UNREACHABLE"
    REDIRECT = "REDIRECT"
    REQUIRED_OPTION_MISSING = "REQUIRED_OPTION_MISSING"
    ROUTER_ADVERTISEMENT = "ROUTER_ADVERTISEMENT"
    ROUTER_SOLICITATION = "ROUTER_SOLICITATION"
    SOURCE_QUENCH = "SOURCE_QUENCH"
    SOURCE_ROUTE_FAILED = "SOURCE_ROUTE_FAILED"
    TIME_EXCEEDED = "TIME_EXCEEDED"
    TIMESTAMP_REPLY = "TIMESTAMP_REPLY"
    TIMESTAMP_REQUEST = "TIMESTAMP_REQUEST"
    TOS_HOST_REDIRECT = "TOS_HOST_REDIRECT"
    TOS_HOST_UNREACHABLE = "TOS_HOST_UNREACHABLE"
    TOS_NETWORK_REDIRECT = "TOS_NETWORK_REDIRECT"
    TOS_NETWORK_UNREACHABLE = "TOS_NETWORK_UNREACHABLE"
    TTL_ZERO_DURING_REASSEMBLY = "TTL_ZERO_DURING_REASSEMBLY"
    TTL_ZERO_DURING_TRANSIT = "TTL_ZERO_DURING_TRANSIT"


class FirewallPolicyIpv4NamedProtocolName(str, Enum):
    """Known values. Newer values are returned as plain strings."""

    AH = "ah"
    AX_25 = "ax.25"
    DCCP = "dccp"
    DDP = "ddp"
    EGP = "egp"
    EIGRP = "eigrp"
    ENCAP = "encap"
    ESP = "esp"
    ETHERIP = "etherip"
    FC = "fc"
    GGP = "ggp"
    GRE = "gre"
    HIP = "hip"
    HMP = "hmp"
    ICMP = "icmp"
    ICMPV6 = "icmpv6"
    IDPR_CMTP = "idpr-cmtp"
    IDRP = "idrp"
    IGMP = "igmp"
    IGP = "igp"
    IP = "ip"
    IPCOMP = "ipcomp"
    IPENCAP = "ipencap"
    IPIP = "ipip"
    IPV6 = "ipv6"
    IPV6_FRAG = "ipv6-frag"
    IPV6_NONXT = "ipv6-nonxt"
    IPV6_OPTS = "ipv6-opts"
    IPV6_ROUTE = "ipv6-route"
    ISIS = "isis"
    ISO_TP4 = "iso-tp4"
    L2_TP = "l2tp"
    MANET = "manet"
    MOBILITY_HEADER = "mobility-header"
    MPLS_IN_IP = "mpls-in-ip"
    OSPF = "ospf"
    PIM = "pim"
    PUP = "pup"
    RDP = "rdp"
    ROHC = "rohc"
    RSPF = "rspf"
    RSVP = "rsvp"
    SCTP = "sctp"
    SHIM6 = "shim6"
    SKIP = "skip"
    ST = "st"
    TCP = "tcp"
    TCP_UDP = "tcp_udp"
    UDP = "udp"
    UDPLITE = "udplite"
    VMTP = "vmtp"
    VRRP = "vrrp"
    WESP = "wesp"
    XNS_IDP = "xns-idp"
    XTP = "xtp"


def decode_firewall_policy_ipv4_protocol(raw: Any) -> FirewallPolicyIpv4Protocol:
    return decode_variant(
        raw,
        "type",
        {
            "NAMED_PROTOCOL": FirewallPolicyIpv4NamedProtocolFilter,
            "PRESET": FirewallPolicyIpv4ProtocolPresetFilter,
            "PROTOCOL_NUMBER": FirewallPolicyIpv4ProtocolNumber,
        },
    )


class FirewallPolicyIpv4ProtocolNumber(Model):
    """FirewallPolicyIpv4ProtocolNumber object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        match_opposite: bool,
        protocol_number: int,
        type: str = "PROTOCOL_NUMBER",
    ) -> None:
        super().__init__(
            {
                "matchOpposite": match_opposite,
                "protocolNumber": protocol_number,
                "type": type,
            }
        )

    @property
    def match_opposite(self) -> bool:
        return self._required("matchOpposite")

    @property
    def protocol_number(self) -> int:
        return self._required("protocolNumber")

    @property
    def type(self) -> str:
        return self._required("type")


def decode_firewall_policy_ipv4_protocol_preset(raw: Any) -> FirewallPolicyIpv4ProtocolPreset:
    return decode_variant(raw, "name", {"TCP_UDP": FirewallPolicyIpv4ProtocolPresetTcpUdp})


class FirewallPolicyIpv4ProtocolPresetFilter(Model):
    """FirewallPolicyIpv4ProtocolPresetFilter object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        preset: FirewallPolicyIpv4ProtocolPreset,
        type: str = "PRESET",
    ) -> None:
        super().__init__(
            {
                "preset": preset,
                "type": type,
            }
        )

    @property
    def preset(self) -> FirewallPolicyIpv4ProtocolPreset:
        return self._required("preset", decode_firewall_policy_ipv4_protocol_preset)

    @property
    def type(self) -> str:
        return self._required("type")


class FirewallPolicyIpv4ProtocolPresetTcpUdp(Model):
    """FirewallPolicyIpv4ProtocolPresetTcpUdp object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        name: str = "TCP_UDP",
    ) -> None:
        super().__init__(
            {
                "name": name,
            }
        )

    @property
    def name(self) -> str:
        return self._required("name")


class FirewallPolicyIpv4ProtocolScope(Model):
    """FirewallPolicyIpv4ProtocolScope object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        ip_version: str = "IPV4",
        protocol_filter: FirewallPolicyIpv4Protocol | Unset = UNSET,
    ) -> None:
        super().__init__(
            {
                "ipVersion": ip_version,
                "protocolFilter": protocol_filter,
            }
        )

    @property
    def ip_version(self) -> str:
        return self._required("ipVersion")

    @property
    def protocol_filter(self) -> FirewallPolicyIpv4Protocol | None:
        return self._optional("protocolFilter", decode_firewall_policy_ipv4_protocol)


class FirewallPolicyIpv6InterfaceIdentifierFilter(Model):
    """FirewallPolicyIpv6InterfaceIdentifierFilter object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        ipv6_iid: str,
        match_opposite: bool,
    ) -> None:
        super().__init__(
            {
                "ipv6Iid": ipv6_iid,
                "matchOpposite": match_opposite,
            }
        )

    @property
    def ipv6_iid(self) -> str:
        return self._required("ipv6Iid")

    @property
    def match_opposite(self) -> bool:
        return self._required("matchOpposite")


def decode_firewall_policy_ipv6_named_protocol(raw: Any) -> FirewallPolicyIpv6NamedProtocol:
    return decode_variant(
        raw,
        "name",
        {
            "AH": FirewallPolicyIpv6NamedProtocolDefault,
            "DCCP": FirewallPolicyIpv6NamedProtocolDefault,
            "EIGRP": FirewallPolicyIpv6NamedProtocolDefault,
            "ESP": FirewallPolicyIpv6NamedProtocolDefault,
            "GRE": FirewallPolicyIpv6NamedProtocolDefault,
            "ICMPV6": FirewallPolicyIpv6NamedProtocolIcmpv6,
            "IPCOMP": FirewallPolicyIpv6NamedProtocolDefault,
            "IPV6": FirewallPolicyIpv6NamedProtocolDefault,
            "IPV6_FRAG": FirewallPolicyIpv6NamedProtocolDefault,
            "IPV6_NONXT": FirewallPolicyIpv6NamedProtocolDefault,
            "IPV6_OPTS": FirewallPolicyIpv6NamedProtocolDefault,
            "IPV6_ROUTE": FirewallPolicyIpv6NamedProtocolDefault,
            "ISIS": FirewallPolicyIpv6NamedProtocolDefault,
            "L2TP": FirewallPolicyIpv6NamedProtocolDefault,
            "MANET": FirewallPolicyIpv6NamedProtocolDefault,
            "MOBILITY_HEADER": FirewallPolicyIpv6NamedProtocolDefault,
            "MPLS_IN_IP": FirewallPolicyIpv6NamedProtocolDefault,
            "OSPF": FirewallPolicyIpv6NamedProtocolDefault,
            "PIM": FirewallPolicyIpv6NamedProtocolDefault,
            "RSVP": FirewallPolicyIpv6NamedProtocolDefault,
            "SCTP": FirewallPolicyIpv6NamedProtocolDefault,
            "SHIM6": FirewallPolicyIpv6NamedProtocolDefault,
            "TCP": FirewallPolicyIpv6NamedProtocolDefault,
            "UDP": FirewallPolicyIpv6NamedProtocolDefault,
            "VRRP": FirewallPolicyIpv6NamedProtocolDefault,
        },
    )


class FirewallPolicyIpv6NamedProtocolDefault(Model):
    """FirewallPolicyIpv6NamedProtocolDefault object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        name: FirewallPolicyIpv6NamedProtocolName | str | Unset = UNSET,
    ) -> None:
        super().__init__(
            {
                "name": name,
            }
        )

    @property
    def name(self) -> FirewallPolicyIpv6NamedProtocolName | str | None:
        return self._optional("name", open_enum(FirewallPolicyIpv6NamedProtocolName))


class FirewallPolicyIpv6NamedProtocolFilter(Model):
    """FirewallPolicyIpv6NamedProtocolFilter object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        match_opposite: bool,
        protocol: FirewallPolicyIpv6NamedProtocol,
        type: str = "NAMED_PROTOCOL",
    ) -> None:
        super().__init__(
            {
                "matchOpposite": match_opposite,
                "protocol": protocol,
                "type": type,
            }
        )

    @property
    def match_opposite(self) -> bool:
        return self._required("matchOpposite")

    @property
    def protocol(self) -> FirewallPolicyIpv6NamedProtocol:
        return self._required("protocol", decode_firewall_policy_ipv6_named_protocol)

    @property
    def type(self) -> str:
        return self._required("type")


class FirewallPolicyIpv6NamedProtocolIcmpv6(Model):
    """FirewallPolicyIpv6NamedProtocolIcmpv6 object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        name: FirewallPolicyIpv6NamedProtocolName | str = "ICMPV6",
        typename_filter: FirewallPolicyIpv6NamedProtocolIcmpv6TypenameFilter | str | Unset = UNSET,
    ) -> None:
        super().__init__(
            {
                "name": name,
                "typenameFilter": typename_filter,
            }
        )

    @property
    def name(self) -> FirewallPolicyIpv6NamedProtocolName | str | None:
        return self._optional("name", open_enum(FirewallPolicyIpv6NamedProtocolName))

    @property
    def typename_filter(self) -> FirewallPolicyIpv6NamedProtocolIcmpv6TypenameFilter | str | None:
        return self._optional("typenameFilter", open_enum(FirewallPolicyIpv6NamedProtocolIcmpv6TypenameFilter))


class FirewallPolicyIpv6NamedProtocolIcmpv6TypenameFilter(str, Enum):
    """Known values. Newer values are returned as plain strings."""

    ADDRESS_UNREACHABLE = "ADDRESS_UNREACHABLE"
    BAD_HEADER = "BAD_HEADER"
    BEYOND_SCOPE = "BEYOND_SCOPE"
    COMMUNICATION_PROHIBITED = "COMMUNICATION_PROHIBITED"
    DESTINATION_UNREACHABLE = "DESTINATION_UNREACHABLE"
    ECHO_REPLY = "ECHO_REPLY"
    ECHO_REQUEST = "ECHO_REQUEST"
    FAILED_POLICY = "FAILED_POLICY"
    NEIGHBOR_ADVERTISEMENT = "NEIGHBOR_ADVERTISEMENT"
    NEIGHBOR_SOLICITATION = "NEIGHBOR_SOLICITATION"
    NO_ROUTE = "NO_ROUTE"
    PACKET_TOO_BIG = "PACKET_TOO_BIG"
    PARAMETER_PROBLEM = "PARAMETER_PROBLEM"
    PORT_UNREACHABLE = "PORT_UNREACHABLE"
    REDIRECT = "REDIRECT"
    REJECT_ROUTE = "REJECT_ROUTE"
    ROUTER_ADVERTISEMENT = "ROUTER_ADVERTISEMENT"
    ROUTER_SOLICITATION = "ROUTER_SOLICITATION"
    TIME_EXCEEDED = "TIME_EXCEEDED"
    TTL_ZERO_DURING_REASSEMBLY = "TTL_ZERO_DURING_REASSEMBLY"
    TTL_ZERO_DURING_TRANSIT = "TTL_ZERO_DURING_TRANSIT"
    UNKNOWN_HEADER_TYPE = "UNKNOWN_HEADER_TYPE"
    UNKNOWN_OPTION = "UNKNOWN_OPTION"


class FirewallPolicyIpv6NamedProtocolName(str, Enum):
    """Known values. Newer values are returned as plain strings."""

    AH = "ah"
    AX_25 = "ax.25"
    DCCP = "dccp"
    DDP = "ddp"
    EGP = "egp"
    EIGRP = "eigrp"
    ENCAP = "encap"
    ESP = "esp"
    ETHERIP = "etherip"
    FC = "fc"
    GGP = "ggp"
    GRE = "gre"
    HIP = "hip"
    HMP = "hmp"
    ICMP = "icmp"
    ICMPV6 = "icmpv6"
    IDPR_CMTP = "idpr-cmtp"
    IDRP = "idrp"
    IGMP = "igmp"
    IGP = "igp"
    IP = "ip"
    IPCOMP = "ipcomp"
    IPENCAP = "ipencap"
    IPIP = "ipip"
    IPV6 = "ipv6"
    IPV6_FRAG = "ipv6-frag"
    IPV6_NONXT = "ipv6-nonxt"
    IPV6_OPTS = "ipv6-opts"
    IPV6_ROUTE = "ipv6-route"
    ISIS = "isis"
    ISO_TP4 = "iso-tp4"
    L2_TP = "l2tp"
    MANET = "manet"
    MOBILITY_HEADER = "mobility-header"
    MPLS_IN_IP = "mpls-in-ip"
    OSPF = "ospf"
    PIM = "pim"
    PUP = "pup"
    RDP = "rdp"
    ROHC = "rohc"
    RSPF = "rspf"
    RSVP = "rsvp"
    SCTP = "sctp"
    SHIM6 = "shim6"
    SKIP = "skip"
    ST = "st"
    TCP = "tcp"
    TCP_UDP = "tcp_udp"
    UDP = "udp"
    UDPLITE = "udplite"
    VMTP = "vmtp"
    VRRP = "vrrp"
    WESP = "wesp"
    XNS_IDP = "xns-idp"
    XTP = "xtp"


def decode_firewall_policy_ipv6_protocol(raw: Any) -> FirewallPolicyIpv6Protocol:
    return decode_variant(
        raw,
        "type",
        {
            "NAMED_PROTOCOL": FirewallPolicyIpv6NamedProtocolFilter,
            "PRESET": FirewallPolicyIpv6ProtocolPresetFilter,
            "PROTOCOL_NUMBER": FirewallPolicyIpv4ProtocolNumber,
        },
    )


def decode_firewall_policy_ipv6_protocol_preset(raw: Any) -> FirewallPolicyIpv6ProtocolPreset:
    return decode_variant(raw, "name", {"TCP_UDP": FirewallPolicyIpv6ProtocolPresetTcpUdp})


class FirewallPolicyIpv6ProtocolPresetFilter(Model):
    """FirewallPolicyIpv6ProtocolPresetFilter object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        preset: FirewallPolicyIpv6ProtocolPreset,
        type: str = "PRESET",
    ) -> None:
        super().__init__(
            {
                "preset": preset,
                "type": type,
            }
        )

    @property
    def preset(self) -> FirewallPolicyIpv6ProtocolPreset:
        return self._required("preset", decode_firewall_policy_ipv6_protocol_preset)

    @property
    def type(self) -> str:
        return self._required("type")


class FirewallPolicyIpv6ProtocolPresetTcpUdp(Model):
    """FirewallPolicyIpv6ProtocolPresetTcpUdp object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        name: str = "TCP_UDP",
    ) -> None:
        super().__init__(
            {
                "name": name,
            }
        )

    @property
    def name(self) -> str:
        return self._required("name")


class FirewallPolicyIpv6ProtocolScope(Model):
    """FirewallPolicyIpv6ProtocolScope object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        ip_version: str = "IPV6",
        protocol_filter: FirewallPolicyIpv6Protocol | Unset = UNSET,
    ) -> None:
        super().__init__(
            {
                "ipVersion": ip_version,
                "protocolFilter": protocol_filter,
            }
        )

    @property
    def ip_version(self) -> str:
        return self._required("ipVersion")

    @property
    def protocol_filter(self) -> FirewallPolicyIpv6Protocol | None:
        return self._optional("protocolFilter", decode_firewall_policy_ipv6_protocol)


class FirewallPolicyMacAddressFilter(Model):
    """FirewallPolicyMacAddressFilter object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        mac_addresses: list[str],
    ) -> None:
        super().__init__(
            {
                "macAddresses": mac_addresses,
            }
        )

    @property
    def mac_addresses(self) -> list[str]:
        return self._required("macAddresses")


class FirewallPolicyNetworkFilter(Model):
    """FirewallPolicyNetworkFilter object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        match_opposite: bool,
        network_ids: list[str],
    ) -> None:
        super().__init__(
            {
                "matchOpposite": match_opposite,
                "networkIds": network_ids,
            }
        )

    @property
    def match_opposite(self) -> bool:
        return self._required("matchOpposite")

    @property
    def network_ids(self) -> list[str]:
        return self._required("networkIds")


class FirewallPolicyOrdering(Model):
    """FirewallPolicyOrdering object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        ordered_firewall_policy_ids: OrderedFirewallPolicyIds,
    ) -> None:
        super().__init__(
            {
                "orderedFirewallPolicyIds": ordered_firewall_policy_ids,
            }
        )

    @property
    def ordered_firewall_policy_ids(self) -> OrderedFirewallPolicyIds:
        return self._required("orderedFirewallPolicyIds", OrderedFirewallPolicyIds.from_raw)


class FirewallPolicyPage(Model):
    """FirewallPolicyPage object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        count: int,
        data: list[FirewallPolicy],
        limit: int,
        offset: int,
        total_count: int,
    ) -> None:
        super().__init__(
            {
                "count": count,
                "data": data,
                "limit": limit,
                "offset": offset,
                "totalCount": total_count,
            }
        )

    @property
    def count(self) -> int:
        return self._required("count")

    @property
    def data(self) -> list[FirewallPolicy]:
        return self._required("data", list_of(FirewallPolicy.from_raw))

    @property
    def limit(self) -> int:
        return self._required("limit")

    @property
    def offset(self) -> int:
        return self._required("offset")

    @property
    def total_count(self) -> int:
        return self._required("totalCount")


def decode_firewall_policy_port_filter(raw: Any) -> FirewallPolicyPortFilter:
    return decode_variant(
        raw,
        "type",
        {"PORTS": FirewallPolicyPortValueFilter, "TRAFFIC_MATCHING_LIST": FirewallPolicyPortReferenceFilter},
    )


class FirewallPolicyPortReferenceFilter(Model):
    """FirewallPolicyPortReferenceFilter object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        match_opposite: bool,
        traffic_matching_list_id: str,
        type: str = "TRAFFIC_MATCHING_LIST",
    ) -> None:
        super().__init__(
            {
                "matchOpposite": match_opposite,
                "trafficMatchingListId": traffic_matching_list_id,
                "type": type,
            }
        )

    @property
    def match_opposite(self) -> bool:
        return self._required("matchOpposite")

    @property
    def traffic_matching_list_id(self) -> str:
        return self._required("trafficMatchingListId")

    @property
    def type(self) -> str:
        return self._required("type")


class FirewallPolicyPortValueFilter(Model):
    """FirewallPolicyPortValueFilter object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        items: list[PortMatching],
        match_opposite: bool,
        type: str = "PORTS",
    ) -> None:
        super().__init__(
            {
                "items": items,
                "matchOpposite": match_opposite,
                "type": type,
            }
        )

    @property
    def items(self) -> list[PortMatching]:
        return self._required("items", list_of(decode_port_matching))

    @property
    def match_opposite(self) -> bool:
        return self._required("matchOpposite")

    @property
    def type(self) -> str:
        return self._required("type")


class FirewallPolicyRegionFilter(Model):
    """FirewallPolicyRegionFilter object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        regions: list[FirewallPolicyRegionFilterRegion | str],
    ) -> None:
        super().__init__(
            {
                "regions": regions,
            }
        )

    @property
    def regions(self) -> list[FirewallPolicyRegionFilterRegion | str]:
        return self._required("regions", list_of(open_enum(FirewallPolicyRegionFilterRegion)))


class FirewallPolicyRegionFilterRegion(str, Enum):
    """Known values. Newer values are returned as plain strings."""

    AD = "AD"
    AE = "AE"
    AF = "AF"
    AG = "AG"
    AI = "AI"
    AL = "AL"
    AM = "AM"
    AO = "AO"
    AQ = "AQ"
    AR = "AR"
    AS = "AS"
    AT = "AT"
    AU = "AU"
    AW = "AW"
    AX = "AX"
    AZ = "AZ"
    BA = "BA"
    BB = "BB"
    BD = "BD"
    BE = "BE"
    BF = "BF"
    BG = "BG"
    BH = "BH"
    BI = "BI"
    BJ = "BJ"
    BL = "BL"
    BM = "BM"
    BN = "BN"
    BO = "BO"
    BQ = "BQ"
    BR = "BR"
    BS = "BS"
    BT = "BT"
    BW = "BW"
    BY = "BY"
    BZ = "BZ"
    CA = "CA"
    CC = "CC"
    CD = "CD"
    CF = "CF"
    CG = "CG"
    CH = "CH"
    CI = "CI"
    CK = "CK"
    CL = "CL"
    CM = "CM"
    CN = "CN"
    CO = "CO"
    CR = "CR"
    CU = "CU"
    CV = "CV"
    CW = "CW"
    CX = "CX"
    CY = "CY"
    CZ = "CZ"
    DE = "DE"
    DJ = "DJ"
    DK = "DK"
    DM = "DM"
    DO = "DO"
    DZ = "DZ"
    EC = "EC"
    EE = "EE"
    EG = "EG"
    EH = "EH"
    ER = "ER"
    ES = "ES"
    ET = "ET"
    FI = "FI"
    FJ = "FJ"
    FK = "FK"
    FM = "FM"
    FO = "FO"
    FR = "FR"
    GA = "GA"
    GB = "GB"
    GD = "GD"
    GE = "GE"
    GF = "GF"
    GG = "GG"
    GH = "GH"
    GI = "GI"
    GL = "GL"
    GM = "GM"
    GN = "GN"
    GP = "GP"
    GQ = "GQ"
    GR = "GR"
    GS = "GS"
    GT = "GT"
    GU = "GU"
    GW = "GW"
    GY = "GY"
    HK = "HK"
    HN = "HN"
    HR = "HR"
    HT = "HT"
    HU = "HU"
    ID = "ID"
    IE = "IE"
    IL = "IL"
    IM = "IM"
    IN = "IN"
    IO = "IO"
    IQ = "IQ"
    IR = "IR"
    IS = "IS"
    IT = "IT"
    JE = "JE"
    JM = "JM"
    JO = "JO"
    JP = "JP"
    KE = "KE"
    KG = "KG"
    KH = "KH"
    KI = "KI"
    KM = "KM"
    KN = "KN"
    KP = "KP"
    KR = "KR"
    KW = "KW"
    KY = "KY"
    KZ = "KZ"
    LA = "LA"
    LB = "LB"
    LC = "LC"
    LI = "LI"
    LK = "LK"
    LR = "LR"
    LS = "LS"
    LT = "LT"
    LU = "LU"
    LV = "LV"
    LY = "LY"
    MA = "MA"
    MC = "MC"
    MD = "MD"
    ME = "ME"
    MF = "MF"
    MG = "MG"
    MH = "MH"
    MK = "MK"
    ML = "ML"
    MM = "MM"
    MN = "MN"
    MO = "MO"
    MP = "MP"
    MQ = "MQ"
    MR = "MR"
    MS = "MS"
    MT = "MT"
    MU = "MU"
    MV = "MV"
    MW = "MW"
    MX = "MX"
    MY = "MY"
    MZ = "MZ"
    NA = "NA"
    NC = "NC"
    NE = "NE"
    NF = "NF"
    NG = "NG"
    NI = "NI"
    NL = "NL"
    NO = "NO"
    NP = "NP"
    NR = "NR"
    NU = "NU"
    NZ = "NZ"
    OM = "OM"
    PA = "PA"
    PE = "PE"
    PF = "PF"
    PG = "PG"
    PH = "PH"
    PK = "PK"
    PL = "PL"
    PM = "PM"
    PN = "PN"
    PR = "PR"
    PS = "PS"
    PT = "PT"
    PW = "PW"
    PY = "PY"
    QA = "QA"
    RE = "RE"
    RO = "RO"
    RS = "RS"
    RU = "RU"
    RW = "RW"
    SA = "SA"
    SB = "SB"
    SC = "SC"
    SD = "SD"
    SE = "SE"
    SG = "SG"
    SH = "SH"
    SI = "SI"
    SJ = "SJ"
    SK = "SK"
    SL = "SL"
    SM = "SM"
    SN = "SN"
    SO = "SO"
    SR = "SR"
    SS = "SS"
    ST = "ST"
    SV = "SV"
    SX = "SX"
    SY = "SY"
    SZ = "SZ"
    TC = "TC"
    TD = "TD"
    TF = "TF"
    TG = "TG"
    TH = "TH"
    TJ = "TJ"
    TK = "TK"
    TL = "TL"
    TM = "TM"
    TN = "TN"
    TO = "TO"
    TR = "TR"
    TT = "TT"
    TV = "TV"
    TW = "TW"
    TZ = "TZ"
    UA = "UA"
    UG = "UG"
    UM = "UM"
    US = "US"
    UY = "UY"
    UZ = "UZ"
    VA = "VA"
    VC = "VC"
    VE = "VE"
    VG = "VG"
    VI = "VI"
    VN = "VN"
    VU = "VU"
    WF = "WF"
    WS = "WS"
    XK = "XK"
    YE = "YE"
    YT = "YT"
    ZA = "ZA"
    ZM = "ZM"
    ZW = "ZW"


class FirewallPolicySiteToSiteVpnTunnelFilter(Model):
    """FirewallPolicySiteToSiteVpnTunnelFilter object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        site_to_site_vpn_tunnel_id: str,
    ) -> None:
        super().__init__(
            {
                "siteToSiteVpnTunnelId": site_to_site_vpn_tunnel_id,
            }
        )

    @property
    def site_to_site_vpn_tunnel_id(self) -> str:
        return self._required("siteToSiteVpnTunnelId")


class FirewallPolicySource(Model):
    """FirewallPolicySource object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        zone_id: str,
        traffic_filter: FirewallPolicySourceTrafficFilter | Unset = UNSET,
    ) -> None:
        super().__init__(
            {
                "trafficFilter": traffic_filter,
                "zoneId": zone_id,
            }
        )

    @property
    def traffic_filter(self) -> FirewallPolicySourceTrafficFilter | None:
        return self._optional("trafficFilter", decode_firewall_policy_source_traffic_filter)

    @property
    def zone_id(self) -> str:
        return self._required("zoneId")


class FirewallPolicySourceDomainFilter(Model):
    """FirewallPolicySourceDomainFilter object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        domain_filter: FirewallPolicyDomainFilter,
        port_filter: FirewallPolicyPortFilter | Unset = UNSET,
        type: str = "DOMAIN",
    ) -> None:
        super().__init__(
            {
                "domainFilter": domain_filter,
                "portFilter": port_filter,
                "type": type,
            }
        )

    @property
    def domain_filter(self) -> FirewallPolicyDomainFilter:
        return self._required("domainFilter", decode_firewall_policy_domain_filter)

    @property
    def port_filter(self) -> FirewallPolicyPortFilter | None:
        return self._optional("portFilter", decode_firewall_policy_port_filter)

    @property
    def type(self) -> str:
        return self._required("type")


class FirewallPolicySourceIpAddressFilter(Model):
    """FirewallPolicySourceIpAddressFilter object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        ip_address_filter: FirewallPolicyIpAddressFilter,
        mac_address_filter: str | Unset = UNSET,
        port_filter: FirewallPolicyPortFilter | Unset = UNSET,
        type: str = "IP_ADDRESS",
    ) -> None:
        super().__init__(
            {
                "ipAddressFilter": ip_address_filter,
                "macAddressFilter": mac_address_filter,
                "portFilter": port_filter,
                "type": type,
            }
        )

    @property
    def ip_address_filter(self) -> FirewallPolicyIpAddressFilter:
        return self._required("ipAddressFilter", decode_firewall_policy_ip_address_filter)

    @property
    def mac_address_filter(self) -> str | None:
        return self._optional("macAddressFilter")

    @property
    def port_filter(self) -> FirewallPolicyPortFilter | None:
        return self._optional("portFilter", decode_firewall_policy_port_filter)

    @property
    def type(self) -> str:
        return self._required("type")


class FirewallPolicySourceIpv6IidFilter(Model):
    """FirewallPolicySourceIpv6IidFilter object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        ipv6_iid_filter: FirewallPolicyIpv6InterfaceIdentifierFilter,
        mac_address_filter: str | Unset = UNSET,
        port_filter: FirewallPolicyPortFilter | Unset = UNSET,
        type: str = "IPV6_IID",
    ) -> None:
        super().__init__(
            {
                "ipv6IidFilter": ipv6_iid_filter,
                "macAddressFilter": mac_address_filter,
                "portFilter": port_filter,
                "type": type,
            }
        )

    @property
    def ipv6_iid_filter(self) -> FirewallPolicyIpv6InterfaceIdentifierFilter:
        return self._required("ipv6IidFilter", FirewallPolicyIpv6InterfaceIdentifierFilter.from_raw)

    @property
    def mac_address_filter(self) -> str | None:
        return self._optional("macAddressFilter")

    @property
    def port_filter(self) -> FirewallPolicyPortFilter | None:
        return self._optional("portFilter", decode_firewall_policy_port_filter)

    @property
    def type(self) -> str:
        return self._required("type")


class FirewallPolicySourceMacAddressFilter(Model):
    """FirewallPolicySourceMacAddressFilter object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        mac_address_filter: FirewallPolicyMacAddressFilter,
        port_filter: FirewallPolicyPortFilter | Unset = UNSET,
        type: str = "MAC_ADDRESS",
    ) -> None:
        super().__init__(
            {
                "macAddressFilter": mac_address_filter,
                "portFilter": port_filter,
                "type": type,
            }
        )

    @property
    def mac_address_filter(self) -> FirewallPolicyMacAddressFilter:
        return self._required("macAddressFilter", FirewallPolicyMacAddressFilter.from_raw)

    @property
    def port_filter(self) -> FirewallPolicyPortFilter | None:
        return self._optional("portFilter", decode_firewall_policy_port_filter)

    @property
    def type(self) -> str:
        return self._required("type")


class FirewallPolicySourceNetworkFilter(Model):
    """FirewallPolicySourceNetworkFilter object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        network_filter: FirewallPolicyNetworkFilter,
        mac_address_filter: str | Unset = UNSET,
        port_filter: FirewallPolicyPortFilter | Unset = UNSET,
        type: str = "NETWORK",
    ) -> None:
        super().__init__(
            {
                "macAddressFilter": mac_address_filter,
                "networkFilter": network_filter,
                "portFilter": port_filter,
                "type": type,
            }
        )

    @property
    def mac_address_filter(self) -> str | None:
        return self._optional("macAddressFilter")

    @property
    def network_filter(self) -> FirewallPolicyNetworkFilter:
        return self._required("networkFilter", FirewallPolicyNetworkFilter.from_raw)

    @property
    def port_filter(self) -> FirewallPolicyPortFilter | None:
        return self._optional("portFilter", decode_firewall_policy_port_filter)

    @property
    def type(self) -> str:
        return self._required("type")


class FirewallPolicySourcePortFilter(Model):
    """FirewallPolicySourcePortFilter object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        port_filter: FirewallPolicyPortFilter,
        type: str = "PORT",
    ) -> None:
        super().__init__(
            {
                "portFilter": port_filter,
                "type": type,
            }
        )

    @property
    def port_filter(self) -> FirewallPolicyPortFilter:
        return self._required("portFilter", decode_firewall_policy_port_filter)

    @property
    def type(self) -> str:
        return self._required("type")


class FirewallPolicySourceRegionFilter(Model):
    """FirewallPolicySourceRegionFilter object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        region_filter: FirewallPolicyRegionFilter,
        port_filter: FirewallPolicyPortFilter | Unset = UNSET,
        type: str = "REGION",
    ) -> None:
        super().__init__(
            {
                "portFilter": port_filter,
                "regionFilter": region_filter,
                "type": type,
            }
        )

    @property
    def port_filter(self) -> FirewallPolicyPortFilter | None:
        return self._optional("portFilter", decode_firewall_policy_port_filter)

    @property
    def region_filter(self) -> FirewallPolicyRegionFilter:
        return self._required("regionFilter", FirewallPolicyRegionFilter.from_raw)

    @property
    def type(self) -> str:
        return self._required("type")


class FirewallPolicySourceSiteToSiteVpnTunnelFilter(Model):
    """FirewallPolicySourceSiteToSiteVpnTunnelFilter object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        site_to_site_vpn_tunnel_filter: FirewallPolicySiteToSiteVpnTunnelFilter,
        port_filter: FirewallPolicyPortFilter | Unset = UNSET,
        type: str = "SITE_TO_SITE_VPN_TUNNEL",
    ) -> None:
        super().__init__(
            {
                "portFilter": port_filter,
                "siteToSiteVpnTunnelFilter": site_to_site_vpn_tunnel_filter,
                "type": type,
            }
        )

    @property
    def port_filter(self) -> FirewallPolicyPortFilter | None:
        return self._optional("portFilter", decode_firewall_policy_port_filter)

    @property
    def site_to_site_vpn_tunnel_filter(self) -> FirewallPolicySiteToSiteVpnTunnelFilter:
        return self._required("siteToSiteVpnTunnelFilter", FirewallPolicySiteToSiteVpnTunnelFilter.from_raw)

    @property
    def type(self) -> str:
        return self._required("type")


def decode_firewall_policy_source_traffic_filter(raw: Any) -> FirewallPolicySourceTrafficFilter:
    return decode_variant(
        raw,
        "type",
        {
            "DOMAIN": FirewallPolicySourceDomainFilter,
            "IPV6_IID": FirewallPolicySourceIpv6IidFilter,
            "IP_ADDRESS": FirewallPolicySourceIpAddressFilter,
            "MAC_ADDRESS": FirewallPolicySourceMacAddressFilter,
            "NETWORK": FirewallPolicySourceNetworkFilter,
            "PORT": FirewallPolicySourcePortFilter,
            "REGION": FirewallPolicySourceRegionFilter,
            "SITE_TO_SITE_VPN_TUNNEL": FirewallPolicySourceSiteToSiteVpnTunnelFilter,
            "VPN_SERVER": FirewallPolicySourceVpnServerFilter,
        },
    )


class FirewallPolicySourceVpnServerFilter(Model):
    """FirewallPolicySourceVpnServerFilter object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        vpn_server_filter: FirewallPolicyVpnServerFilter,
        port_filter: FirewallPolicyPortFilter | Unset = UNSET,
        type: str = "VPN_SERVER",
    ) -> None:
        super().__init__(
            {
                "portFilter": port_filter,
                "type": type,
                "vpnServerFilter": vpn_server_filter,
            }
        )

    @property
    def port_filter(self) -> FirewallPolicyPortFilter | None:
        return self._optional("portFilter", decode_firewall_policy_port_filter)

    @property
    def type(self) -> str:
        return self._required("type")

    @property
    def vpn_server_filter(self) -> FirewallPolicyVpnServerFilter:
        return self._required("vpnServerFilter", FirewallPolicyVpnServerFilter.from_raw)


class FirewallPolicySpecificDomainFilter(Model):
    """FirewallPolicySpecificDomainFilter object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        domains: list[str],
        type: str = "DOMAINS",
    ) -> None:
        super().__init__(
            {
                "domains": domains,
                "type": type,
            }
        )

    @property
    def domains(self) -> list[str]:
        return self._required("domains")

    @property
    def type(self) -> str:
        return self._required("type")


class FirewallPolicySpecificIpAddressFilter(Model):
    """FirewallPolicySpecificIpAddressFilter object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        items: list[IpMatching],
        match_opposite: bool,
        type: str = "IP_ADDRESSES",
    ) -> None:
        super().__init__(
            {
                "items": items,
                "matchOpposite": match_opposite,
                "type": type,
            }
        )

    @property
    def items(self) -> list[IpMatching]:
        return self._required("items", list_of(decode_ip_matching))

    @property
    def match_opposite(self) -> bool:
        return self._required("matchOpposite")

    @property
    def type(self) -> str:
        return self._required("type")


class FirewallPolicyVpnServerFilter(Model):
    """FirewallPolicyVpnServerFilter object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        match_opposite: bool,
        vpn_server_ids: list[str],
    ) -> None:
        super().__init__(
            {
                "matchOpposite": match_opposite,
                "vpnServerIds": vpn_server_ids,
            }
        )

    @property
    def match_opposite(self) -> bool:
        return self._required("matchOpposite")

    @property
    def vpn_server_ids(self) -> list[str]:
        return self._required("vpnServerIds")


def decode_firewall_schedule(raw: Any) -> FirewallSchedule:
    return decode_variant(
        raw,
        "mode",
        {
            "CUSTOM": FirewallScheduleCustom,
            "EVERY_DAY": FirewallScheduleEveryDay,
            "EVERY_WEEK": FirewallScheduleEveryWeek,
            "ONE_TIME_ONLY": FirewallScheduleOneTimeOnly,
        },
    )


class FirewallScheduleCustom(Model):
    """FirewallScheduleCustom object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        repeat_on_days: list[FirewallScheduleCustomRepeatOnDay | str],
        start_date: str,
        stop_date: str,
        mode: str = "CUSTOM",
        time_filter: FirewallScheduleTime | Unset = UNSET,
    ) -> None:
        super().__init__(
            {
                "mode": mode,
                "repeatOnDays": repeat_on_days,
                "startDate": start_date,
                "stopDate": stop_date,
                "timeFilter": time_filter,
            }
        )

    @property
    def mode(self) -> str:
        return self._required("mode")

    @property
    def repeat_on_days(self) -> list[FirewallScheduleCustomRepeatOnDay | str]:
        return self._required("repeatOnDays", list_of(open_enum(FirewallScheduleCustomRepeatOnDay)))

    @property
    def start_date(self) -> str:
        return self._required("startDate")

    @property
    def stop_date(self) -> str:
        return self._required("stopDate")

    @property
    def time_filter(self) -> FirewallScheduleTime | None:
        return self._optional("timeFilter", FirewallScheduleTime.from_raw)


class FirewallScheduleCustomRepeatOnDay(str, Enum):
    """Known values. Newer values are returned as plain strings."""

    MONDAY = "MONDAY"
    TUESDAY = "TUESDAY"
    WEDNESDAY = "WEDNESDAY"
    THURSDAY = "THURSDAY"
    FRIDAY = "FRIDAY"
    SATURDAY = "SATURDAY"
    SUNDAY = "SUNDAY"


class FirewallScheduleEveryDay(Model):
    """FirewallScheduleEveryDay object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        time_filter: FirewallScheduleTime,
        mode: str = "EVERY_DAY",
    ) -> None:
        super().__init__(
            {
                "mode": mode,
                "timeFilter": time_filter,
            }
        )

    @property
    def mode(self) -> str:
        return self._required("mode")

    @property
    def time_filter(self) -> FirewallScheduleTime:
        return self._required("timeFilter", FirewallScheduleTime.from_raw)


class FirewallScheduleEveryWeek(Model):
    """FirewallScheduleEveryWeek object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        repeat_on_days: list[FirewallScheduleEveryWeekRepeatOnDay | str],
        mode: str = "EVERY_WEEK",
        time_filter: FirewallScheduleTime | Unset = UNSET,
    ) -> None:
        super().__init__(
            {
                "mode": mode,
                "repeatOnDays": repeat_on_days,
                "timeFilter": time_filter,
            }
        )

    @property
    def mode(self) -> str:
        return self._required("mode")

    @property
    def repeat_on_days(self) -> list[FirewallScheduleEveryWeekRepeatOnDay | str]:
        return self._required("repeatOnDays", list_of(open_enum(FirewallScheduleEveryWeekRepeatOnDay)))

    @property
    def time_filter(self) -> FirewallScheduleTime | None:
        return self._optional("timeFilter", FirewallScheduleTime.from_raw)


class FirewallScheduleEveryWeekRepeatOnDay(str, Enum):
    """Known values. Newer values are returned as plain strings."""

    MONDAY = "MONDAY"
    TUESDAY = "TUESDAY"
    WEDNESDAY = "WEDNESDAY"
    THURSDAY = "THURSDAY"
    FRIDAY = "FRIDAY"
    SATURDAY = "SATURDAY"
    SUNDAY = "SUNDAY"


class FirewallScheduleOneTimeOnly(Model):
    """FirewallScheduleOneTimeOnly object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        date: str,
        time_filter: FirewallScheduleTime,
        mode: str = "ONE_TIME_ONLY",
    ) -> None:
        super().__init__(
            {
                "date": date,
                "mode": mode,
                "timeFilter": time_filter,
            }
        )

    @property
    def date(self) -> str:
        return self._required("date")

    @property
    def mode(self) -> str:
        return self._required("mode")

    @property
    def time_filter(self) -> FirewallScheduleTime:
        return self._required("timeFilter", FirewallScheduleTime.from_raw)


class FirewallScheduleTime(Model):
    """FirewallScheduleTime object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        start_time: str,
        stop_time: str,
    ) -> None:
        super().__init__(
            {
                "startTime": start_time,
                "stopTime": stop_time,
            }
        )

    @property
    def start_time(self) -> str:
        return self._required("startTime")

    @property
    def stop_time(self) -> str:
        return self._required("stopTime")


class FirewallZone(Model):
    """FirewallZone object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        id: str,
        metadata: UserOrSystemDefinedEntityMetadata,
        name: str,
        network_ids: list[str],
    ) -> None:
        super().__init__(
            {
                "id": id,
                "metadata": metadata,
                "name": name,
                "networkIds": network_ids,
            }
        )

    @property
    def id(self) -> str:
        return self._required("id")

    @property
    def metadata(self) -> UserOrSystemDefinedEntityMetadata:
        return self._required("metadata", decode_user_or_system_defined_entity_metadata)

    @property
    def name(self) -> str:
        return self._required("name")

    @property
    def network_ids(self) -> list[str]:
        return self._required("networkIds")


class FirewallZonesPage(Model):
    """FirewallZonesPage object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        count: int,
        data: list[FirewallZone],
        limit: int,
        offset: int,
        total_count: int,
    ) -> None:
        super().__init__(
            {
                "count": count,
                "data": data,
                "limit": limit,
                "offset": offset,
                "totalCount": total_count,
            }
        )

    @property
    def count(self) -> int:
        return self._required("count")

    @property
    def data(self) -> list[FirewallZone]:
        return self._required("data", list_of(FirewallZone.from_raw))

    @property
    def limit(self) -> int:
        return self._required("limit")

    @property
    def offset(self) -> int:
        return self._required("offset")

    @property
    def total_count(self) -> int:
        return self._required("totalCount")


class GatewayManagedIpv4Configuration(Model):
    """GatewayManagedIpv4Configuration object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        auto_scale_enabled: bool,
        host_ip_address: str,
        prefix_length: int,
        additional_host_ip_subnets: list[str] | Unset = UNSET,
        dhcp_configuration: GatewayManagedIpv4DhcpConfiguration | Unset = UNSET,
        nat_outbound_ip_address_configuration: list[WanNatOutboundConfiguration] | Unset = UNSET,
    ) -> None:
        super().__init__(
            {
                "additionalHostIpSubnets": additional_host_ip_subnets,
                "autoScaleEnabled": auto_scale_enabled,
                "dhcpConfiguration": dhcp_configuration,
                "hostIpAddress": host_ip_address,
                "natOutboundIpAddressConfiguration": nat_outbound_ip_address_configuration,
                "prefixLength": prefix_length,
            }
        )

    @property
    def additional_host_ip_subnets(self) -> list[str] | None:
        return self._optional("additionalHostIpSubnets")

    @property
    def auto_scale_enabled(self) -> bool:
        return self._required("autoScaleEnabled")

    @property
    def dhcp_configuration(self) -> GatewayManagedIpv4DhcpConfiguration | None:
        return self._optional("dhcpConfiguration", decode_gateway_managed_ipv4_dhcp_configuration)

    @property
    def host_ip_address(self) -> str:
        return self._required("hostIpAddress")

    @property
    def nat_outbound_ip_address_configuration(self) -> list[WanNatOutboundConfiguration] | None:
        return self._optional("natOutboundIpAddressConfiguration", list_of(decode_wan_nat_outbound_configuration))

    @property
    def prefix_length(self) -> int:
        return self._required("prefixLength")


def decode_gateway_managed_ipv4_dhcp_configuration(raw: Any) -> GatewayManagedIpv4DhcpConfiguration:
    return decode_variant(
        raw, "mode", {"RELAY": Ipv4DhcpRelayConfiguration, "SERVER": GatewayManagedIpv4DhcpServerConfiguration}
    )


class GatewayManagedIpv4DhcpServerConfiguration(Model):
    """GatewayManagedIpv4DhcpServerConfiguration object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        ip_address_range: IpAddressRange,
        lease_time_seconds: int,
        ping_conflict_detection_enabled: bool,
        dns_server_ip_addresses_override: list[str] | Unset = UNSET,
        domain_name: str | Unset = UNSET,
        gateway_ip_address_override: str | Unset = UNSET,
        mode: str = "SERVER",
        ntp_server_ip_addresses: list[str] | Unset = UNSET,
        option43_value: str | Unset = UNSET,
        pxe_configuration: PxeConfiguration | Unset = UNSET,
        tftp_server_address: str | Unset = UNSET,
        time_offset_seconds: int | Unset = UNSET,
        wins_server_ip_addresses: list[str] | Unset = UNSET,
        wpad_url: str | Unset = UNSET,
    ) -> None:
        super().__init__(
            {
                "dnsServerIpAddressesOverride": dns_server_ip_addresses_override,
                "domainName": domain_name,
                "gatewayIpAddressOverride": gateway_ip_address_override,
                "ipAddressRange": ip_address_range,
                "leaseTimeSeconds": lease_time_seconds,
                "mode": mode,
                "ntpServerIpAddresses": ntp_server_ip_addresses,
                "option43Value": option43_value,
                "pingConflictDetectionEnabled": ping_conflict_detection_enabled,
                "pxeConfiguration": pxe_configuration,
                "tftpServerAddress": tftp_server_address,
                "timeOffsetSeconds": time_offset_seconds,
                "winsServerIpAddresses": wins_server_ip_addresses,
                "wpadUrl": wpad_url,
            }
        )

    @property
    def dns_server_ip_addresses_override(self) -> list[str] | None:
        return self._optional("dnsServerIpAddressesOverride")

    @property
    def domain_name(self) -> str | None:
        return self._optional("domainName")

    @property
    def gateway_ip_address_override(self) -> str | None:
        return self._optional("gatewayIpAddressOverride")

    @property
    def ip_address_range(self) -> IpAddressRange:
        return self._required("ipAddressRange", IpAddressRange.from_raw)

    @property
    def lease_time_seconds(self) -> int:
        return self._required("leaseTimeSeconds")

    @property
    def mode(self) -> str:
        return self._required("mode")

    @property
    def ntp_server_ip_addresses(self) -> list[str] | None:
        return self._optional("ntpServerIpAddresses")

    @property
    def option43_value(self) -> str | None:
        return self._optional("option43Value")

    @property
    def ping_conflict_detection_enabled(self) -> bool:
        return self._required("pingConflictDetectionEnabled")

    @property
    def pxe_configuration(self) -> PxeConfiguration | None:
        return self._optional("pxeConfiguration", PxeConfiguration.from_raw)

    @property
    def tftp_server_address(self) -> str | None:
        return self._optional("tftpServerAddress")

    @property
    def time_offset_seconds(self) -> int | None:
        return self._optional("timeOffsetSeconds")

    @property
    def wins_server_ip_addresses(self) -> list[str] | None:
        return self._optional("winsServerIpAddresses")

    @property
    def wpad_url(self) -> str | None:
        return self._optional("wpadUrl")


class GatewayManagedNetworkCreateUpdate(Model):
    """GatewayManagedNetworkCreateUpdate object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        cellular_backup_enabled: bool,
        enabled: bool,
        internet_access_enabled: bool,
        ipv4_configuration: GatewayManagedIpv4Configuration,
        isolation_enabled: bool,
        name: str,
        vlan_id: int,
        dhcp_guarding: NetworkDhcpGuarding | Unset = UNSET,
        ipv6_configuration: NetworkIpv6Configuration | Unset = UNSET,
        management: str = "GATEWAY",
        mdns_forwarding_enabled: bool | Unset = UNSET,
        zone_id: str | Unset = UNSET,
    ) -> None:
        super().__init__(
            {
                "cellularBackupEnabled": cellular_backup_enabled,
                "dhcpGuarding": dhcp_guarding,
                "enabled": enabled,
                "internetAccessEnabled": internet_access_enabled,
                "ipv4Configuration": ipv4_configuration,
                "ipv6Configuration": ipv6_configuration,
                "isolationEnabled": isolation_enabled,
                "management": management,
                "mdnsForwardingEnabled": mdns_forwarding_enabled,
                "name": name,
                "vlanId": vlan_id,
                "zoneId": zone_id,
            }
        )

    @property
    def cellular_backup_enabled(self) -> bool:
        return self._required("cellularBackupEnabled")

    @property
    def dhcp_guarding(self) -> NetworkDhcpGuarding | None:
        return self._optional("dhcpGuarding", NetworkDhcpGuarding.from_raw)

    @property
    def enabled(self) -> bool:
        return self._required("enabled")

    @property
    def internet_access_enabled(self) -> bool:
        return self._required("internetAccessEnabled")

    @property
    def ipv4_configuration(self) -> GatewayManagedIpv4Configuration:
        return self._required("ipv4Configuration", GatewayManagedIpv4Configuration.from_raw)

    @property
    def ipv6_configuration(self) -> NetworkIpv6Configuration | None:
        return self._optional("ipv6Configuration", decode_network_ipv6_configuration)

    @property
    def isolation_enabled(self) -> bool:
        return self._required("isolationEnabled")

    @property
    def management(self) -> str:
        return self._required("management")

    @property
    def mdns_forwarding_enabled(self) -> bool | None:
        return self._optional("mdnsForwardingEnabled")

    @property
    def name(self) -> str:
        return self._required("name")

    @property
    def vlan_id(self) -> int:
        return self._required("vlanId")

    @property
    def zone_id(self) -> str | None:
        return self._optional("zoneId")


class GatewayManagedNetworkDetails(Model):
    """GatewayManagedNetworkDetails object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        cellular_backup_enabled: bool,
        default: bool,
        enabled: bool,
        id: str,
        internet_access_enabled: bool,
        ipv4_configuration: GatewayManagedIpv4Configuration,
        isolation_enabled: bool,
        mdns_forwarding_enabled: bool,
        metadata: UserOrSystemDefinedOrOrchestratedEntityMetadata,
        name: str,
        vlan_id: int,
        dhcp_guarding: NetworkDhcpGuarding | Unset = UNSET,
        ipv6_configuration: NetworkIpv6Configuration | Unset = UNSET,
        management: str = "GATEWAY",
        zone_id: str | Unset = UNSET,
    ) -> None:
        super().__init__(
            {
                "cellularBackupEnabled": cellular_backup_enabled,
                "default": default,
                "dhcpGuarding": dhcp_guarding,
                "enabled": enabled,
                "id": id,
                "internetAccessEnabled": internet_access_enabled,
                "ipv4Configuration": ipv4_configuration,
                "ipv6Configuration": ipv6_configuration,
                "isolationEnabled": isolation_enabled,
                "management": management,
                "mdnsForwardingEnabled": mdns_forwarding_enabled,
                "metadata": metadata,
                "name": name,
                "vlanId": vlan_id,
                "zoneId": zone_id,
            }
        )

    @property
    def cellular_backup_enabled(self) -> bool:
        return self._required("cellularBackupEnabled")

    @property
    def default(self) -> bool:
        return self._required("default")

    @property
    def dhcp_guarding(self) -> NetworkDhcpGuarding | None:
        return self._optional("dhcpGuarding", NetworkDhcpGuarding.from_raw)

    @property
    def enabled(self) -> bool:
        return self._required("enabled")

    @property
    def id(self) -> str:
        return self._required("id")

    @property
    def internet_access_enabled(self) -> bool:
        return self._required("internetAccessEnabled")

    @property
    def ipv4_configuration(self) -> GatewayManagedIpv4Configuration:
        return self._required("ipv4Configuration", GatewayManagedIpv4Configuration.from_raw)

    @property
    def ipv6_configuration(self) -> NetworkIpv6Configuration | None:
        return self._optional("ipv6Configuration", decode_network_ipv6_configuration)

    @property
    def isolation_enabled(self) -> bool:
        return self._required("isolationEnabled")

    @property
    def management(self) -> str:
        return self._required("management")

    @property
    def mdns_forwarding_enabled(self) -> bool:
        return self._required("mdnsForwardingEnabled")

    @property
    def metadata(self) -> UserOrSystemDefinedOrOrchestratedEntityMetadata:
        return self._required("metadata", decode_user_or_system_defined_or_orchestrated_entity_metadata)

    @property
    def name(self) -> str:
        return self._required("name")

    @property
    def vlan_id(self) -> int:
        return self._required("vlanId")

    @property
    def zone_id(self) -> str | None:
        return self._optional("zoneId")


class GatewayManagedNetworkOverview(Model):
    """GatewayManagedNetworkOverview object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        default: bool,
        enabled: bool,
        id: str,
        metadata: UserOrSystemDefinedOrOrchestratedEntityMetadata,
        name: str,
        vlan_id: int,
        management: str = "GATEWAY",
        zone_id: str | Unset = UNSET,
    ) -> None:
        super().__init__(
            {
                "default": default,
                "enabled": enabled,
                "id": id,
                "management": management,
                "metadata": metadata,
                "name": name,
                "vlanId": vlan_id,
                "zoneId": zone_id,
            }
        )

    @property
    def default(self) -> bool:
        return self._required("default")

    @property
    def enabled(self) -> bool:
        return self._required("enabled")

    @property
    def id(self) -> str:
        return self._required("id")

    @property
    def management(self) -> str:
        return self._required("management")

    @property
    def metadata(self) -> UserOrSystemDefinedOrOrchestratedEntityMetadata:
        return self._required("metadata", decode_user_or_system_defined_or_orchestrated_entity_metadata)

    @property
    def name(self) -> str:
        return self._required("name")

    @property
    def vlan_id(self) -> int:
        return self._required("vlanId")

    @property
    def zone_id(self) -> str | None:
        return self._optional("zoneId")


class GuestAccessAuthorizationRequest(Model):
    """GuestAccessAuthorizationRequest object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        action: str = "AUTHORIZE_GUEST_ACCESS",
        data_usage_limit_m_bytes: int | Unset = UNSET,
        rx_rate_limit_kbps: int | Unset = UNSET,
        time_limit_minutes: int | Unset = UNSET,
        tx_rate_limit_kbps: int | Unset = UNSET,
    ) -> None:
        super().__init__(
            {
                "action": action,
                "dataUsageLimitMBytes": data_usage_limit_m_bytes,
                "rxRateLimitKbps": rx_rate_limit_kbps,
                "timeLimitMinutes": time_limit_minutes,
                "txRateLimitKbps": tx_rate_limit_kbps,
            }
        )

    @property
    def action(self) -> str:
        return self._required("action")

    @property
    def data_usage_limit_m_bytes(self) -> int | None:
        return self._optional("dataUsageLimitMBytes")

    @property
    def rx_rate_limit_kbps(self) -> int | None:
        return self._optional("rxRateLimitKbps")

    @property
    def time_limit_minutes(self) -> int | None:
        return self._optional("timeLimitMinutes")

    @property
    def tx_rate_limit_kbps(self) -> int | None:
        return self._optional("txRateLimitKbps")


class GuestAccessAuthorizationResponse(Model):
    """GuestAccessAuthorizationResponse object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        granted_authorization: GuestAuthorizationDetails,
        action: str = "AUTHORIZE_GUEST_ACCESS",
        revoked_authorization: GuestAuthorizationDetails | Unset = UNSET,
    ) -> None:
        super().__init__(
            {
                "action": action,
                "grantedAuthorization": granted_authorization,
                "revokedAuthorization": revoked_authorization,
            }
        )

    @property
    def action(self) -> str:
        return self._required("action")

    @property
    def granted_authorization(self) -> GuestAuthorizationDetails:
        return self._required("grantedAuthorization", GuestAuthorizationDetails.from_raw)

    @property
    def revoked_authorization(self) -> GuestAuthorizationDetails | None:
        return self._optional("revokedAuthorization", GuestAuthorizationDetails.from_raw)


class GuestAccessDetails(Model):
    """GuestAccessDetails object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        authorized: bool,
        authorization: GuestAuthorizationDetails | Unset = UNSET,
        type: str = "GUEST",
    ) -> None:
        super().__init__(
            {
                "authorization": authorization,
                "authorized": authorized,
                "type": type,
            }
        )

    @property
    def authorization(self) -> GuestAuthorizationDetails | None:
        return self._optional("authorization", GuestAuthorizationDetails.from_raw)

    @property
    def authorized(self) -> bool:
        return self._required("authorized")

    @property
    def type(self) -> str:
        return self._required("type")


class GuestAccessOverview(Model):
    """GuestAccessOverview object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        authorized: bool,
        type: str = "GUEST",
    ) -> None:
        super().__init__(
            {
                "authorized": authorized,
                "type": type,
            }
        )

    @property
    def authorized(self) -> bool:
        return self._required("authorized")

    @property
    def type(self) -> str:
        return self._required("type")


class GuestAccessUnauthorizationRequest(Model):
    """GuestAccessUnauthorizationRequest object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        action: str = "UNAUTHORIZE_GUEST_ACCESS",
    ) -> None:
        super().__init__(
            {
                "action": action,
            }
        )

    @property
    def action(self) -> str:
        return self._required("action")


class GuestAccessUnauthorizationResponse(Model):
    """GuestAccessUnauthorizationResponse object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        revoked_authorization: GuestAuthorizationDetails,
        action: str = "UNAUTHORIZE_GUEST_ACCESS",
    ) -> None:
        super().__init__(
            {
                "action": action,
                "revokedAuthorization": revoked_authorization,
            }
        )

    @property
    def action(self) -> str:
        return self._required("action")

    @property
    def revoked_authorization(self) -> GuestAuthorizationDetails:
        return self._required("revokedAuthorization", GuestAuthorizationDetails.from_raw)


class GuestAuthorizationDetails(Model):
    """GuestAuthorizationDetails object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        authorization_method: GuestAuthorizationDetailsAuthorizationMethod | str,
        authorized_at: str,
        expires_at: str,
        data_usage_limit_m_bytes: int | Unset = UNSET,
        rx_rate_limit_kbps: int | Unset = UNSET,
        tx_rate_limit_kbps: int | Unset = UNSET,
        usage: GuestAuthorizationUsageDetails | Unset = UNSET,
        voucher_id: str | Unset = UNSET,
    ) -> None:
        super().__init__(
            {
                "authorizationMethod": authorization_method,
                "authorizedAt": authorized_at,
                "dataUsageLimitMBytes": data_usage_limit_m_bytes,
                "expiresAt": expires_at,
                "rxRateLimitKbps": rx_rate_limit_kbps,
                "txRateLimitKbps": tx_rate_limit_kbps,
                "usage": usage,
                "voucherId": voucher_id,
            }
        )

    @property
    def authorization_method(self) -> GuestAuthorizationDetailsAuthorizationMethod | str:
        return self._required("authorizationMethod", open_enum(GuestAuthorizationDetailsAuthorizationMethod))

    @property
    def authorized_at(self) -> str:
        return self._required("authorizedAt")

    @property
    def data_usage_limit_m_bytes(self) -> int | None:
        return self._optional("dataUsageLimitMBytes")

    @property
    def expires_at(self) -> str:
        return self._required("expiresAt")

    @property
    def rx_rate_limit_kbps(self) -> int | None:
        return self._optional("rxRateLimitKbps")

    @property
    def tx_rate_limit_kbps(self) -> int | None:
        return self._optional("txRateLimitKbps")

    @property
    def usage(self) -> GuestAuthorizationUsageDetails | None:
        return self._optional("usage", GuestAuthorizationUsageDetails.from_raw)

    @property
    def voucher_id(self) -> str | None:
        return self._optional("voucherId")


class GuestAuthorizationDetailsAuthorizationMethod(str, Enum):
    """Known values. Newer values are returned as plain strings."""

    VOUCHER = "VOUCHER"
    API = "API"
    OTHER = "OTHER"


class GuestAuthorizationUsageDetails(Model):
    """GuestAuthorizationUsageDetails object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        bytes: int,
        duration_sec: int,
        rx_bytes: int,
        tx_bytes: int,
    ) -> None:
        super().__init__(
            {
                "bytes": bytes,
                "durationSec": duration_sec,
                "rxBytes": rx_bytes,
                "txBytes": tx_bytes,
            }
        )

    @property
    def bytes(self) -> int:
        return self._required("bytes")

    @property
    def duration_sec(self) -> int:
        return self._required("durationSec")

    @property
    def rx_bytes(self) -> int:
        return self._required("rxBytes")

    @property
    def tx_bytes(self) -> int:
        return self._required("txBytes")


class HotspotGuest(Model):
    """HotspotGuest object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        authorization: GuestAuthorizationDetails,
        id: str,
        mac_address: str,
        guest_details: HotspotGuestDetails | Unset = UNSET,
        personal_wifi_password: HotspotGuestPersonalWifiPassword | Unset = UNSET,
    ) -> None:
        super().__init__(
            {
                "authorization": authorization,
                "guestDetails": guest_details,
                "id": id,
                "macAddress": mac_address,
                "personalWifiPassword": personal_wifi_password,
            }
        )

    @property
    def authorization(self) -> GuestAuthorizationDetails:
        return self._required("authorization", GuestAuthorizationDetails.from_raw)

    @property
    def guest_details(self) -> HotspotGuestDetails | None:
        return self._optional("guestDetails", HotspotGuestDetails.from_raw)

    @property
    def id(self) -> str:
        return self._required("id")

    @property
    def mac_address(self) -> str:
        return self._required("macAddress")

    @property
    def personal_wifi_password(self) -> HotspotGuestPersonalWifiPassword | None:
        return self._optional("personalWifiPassword", HotspotGuestPersonalWifiPassword.from_raw)


class HotspotGuestDetails(Model):
    """HotspotGuestDetails object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        email: str | Unset = UNSET,
        first_name: str | Unset = UNSET,
        last_name: str | Unset = UNSET,
        room_number: str | Unset = UNSET,
    ) -> None:
        super().__init__(
            {
                "email": email,
                "firstName": first_name,
                "lastName": last_name,
                "roomNumber": room_number,
            }
        )

    @property
    def email(self) -> str | None:
        return self._optional("email")

    @property
    def first_name(self) -> str | None:
        return self._optional("firstName")

    @property
    def last_name(self) -> str | None:
        return self._optional("lastName")

    @property
    def room_number(self) -> str | None:
        return self._optional("roomNumber")


class HotspotGuestPage(Model):
    """HotspotGuestPage object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        count: int,
        data: list[HotspotGuest],
        limit: int,
        offset: int,
        total_count: int,
    ) -> None:
        super().__init__(
            {
                "count": count,
                "data": data,
                "limit": limit,
                "offset": offset,
                "totalCount": total_count,
            }
        )

    @property
    def count(self) -> int:
        return self._required("count")

    @property
    def data(self) -> list[HotspotGuest]:
        return self._required("data", list_of(HotspotGuest.from_raw))

    @property
    def limit(self) -> int:
        return self._required("limit")

    @property
    def offset(self) -> int:
        return self._required("offset")

    @property
    def total_count(self) -> int:
        return self._required("totalCount")


class HotspotGuestPersonalWifiPassword(Model):
    """HotspotGuestPersonalWifiPassword object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        chosen_by_guest: bool,
        ssid: str,
        password: str | Unset = UNSET,
    ) -> None:
        super().__init__(
            {
                "chosenByGuest": chosen_by_guest,
                "password": password,
                "ssid": ssid,
            }
        )

    @property
    def chosen_by_guest(self) -> bool:
        return self._required("chosenByGuest")

    @property
    def password(self) -> str | None:
        return self._optional("password")

    @property
    def ssid(self) -> str:
        return self._required("ssid")


class HotspotGuestUnauthorizationResult(Model):
    """HotspotGuestUnauthorizationResult object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        unauthorized_guest_device_count: int,
    ) -> None:
        super().__init__(
            {
                "unauthorizedGuestDeviceCount": unauthorized_guest_device_count,
            }
        )

    @property
    def unauthorized_guest_device_count(self) -> int:
        return self._required("unauthorizedGuestDeviceCount")


class HotspotVoucherCreationRequest(Model):
    """HotspotVoucherCreationRequest object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        name: str,
        time_limit_minutes: int,
        authorized_guest_limit: int | Unset = UNSET,
        count: int | Unset = UNSET,
        data_usage_limit_m_bytes: int | Unset = UNSET,
        rx_rate_limit_kbps: int | Unset = UNSET,
        tx_rate_limit_kbps: int | Unset = UNSET,
    ) -> None:
        super().__init__(
            {
                "authorizedGuestLimit": authorized_guest_limit,
                "count": count,
                "dataUsageLimitMBytes": data_usage_limit_m_bytes,
                "name": name,
                "rxRateLimitKbps": rx_rate_limit_kbps,
                "timeLimitMinutes": time_limit_minutes,
                "txRateLimitKbps": tx_rate_limit_kbps,
            }
        )

    @property
    def authorized_guest_limit(self) -> int | None:
        return self._optional("authorizedGuestLimit")

    @property
    def count(self) -> int | None:
        return self._optional("count")

    @property
    def data_usage_limit_m_bytes(self) -> int | None:
        return self._optional("dataUsageLimitMBytes")

    @property
    def name(self) -> str:
        return self._required("name")

    @property
    def rx_rate_limit_kbps(self) -> int | None:
        return self._optional("rxRateLimitKbps")

    @property
    def time_limit_minutes(self) -> int:
        return self._required("timeLimitMinutes")

    @property
    def tx_rate_limit_kbps(self) -> int | None:
        return self._optional("txRateLimitKbps")


class HotspotVoucherDetailPage(Model):
    """HotspotVoucherDetailPage object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        count: int,
        data: list[HotspotVoucherDetails],
        limit: int,
        offset: int,
        total_count: int,
    ) -> None:
        super().__init__(
            {
                "count": count,
                "data": data,
                "limit": limit,
                "offset": offset,
                "totalCount": total_count,
            }
        )

    @property
    def count(self) -> int:
        return self._required("count")

    @property
    def data(self) -> list[HotspotVoucherDetails]:
        return self._required("data", list_of(HotspotVoucherDetails.from_raw))

    @property
    def limit(self) -> int:
        return self._required("limit")

    @property
    def offset(self) -> int:
        return self._required("offset")

    @property
    def total_count(self) -> int:
        return self._required("totalCount")


class HotspotVoucherDetails(Model):
    """HotspotVoucherDetails object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        authorized_guest_count: int,
        code: str,
        created_at: str,
        expired: bool,
        id: str,
        name: str,
        time_limit_minutes: int,
        activated_at: str | Unset = UNSET,
        authorized_guest_limit: int | Unset = UNSET,
        data_usage_limit_m_bytes: int | Unset = UNSET,
        expires_at: str | Unset = UNSET,
        rx_rate_limit_kbps: int | Unset = UNSET,
        tx_rate_limit_kbps: int | Unset = UNSET,
    ) -> None:
        super().__init__(
            {
                "activatedAt": activated_at,
                "authorizedGuestCount": authorized_guest_count,
                "authorizedGuestLimit": authorized_guest_limit,
                "code": code,
                "createdAt": created_at,
                "dataUsageLimitMBytes": data_usage_limit_m_bytes,
                "expired": expired,
                "expiresAt": expires_at,
                "id": id,
                "name": name,
                "rxRateLimitKbps": rx_rate_limit_kbps,
                "timeLimitMinutes": time_limit_minutes,
                "txRateLimitKbps": tx_rate_limit_kbps,
            }
        )

    @property
    def activated_at(self) -> str | None:
        return self._optional("activatedAt")

    @property
    def authorized_guest_count(self) -> int:
        return self._required("authorizedGuestCount")

    @property
    def authorized_guest_limit(self) -> int | None:
        return self._optional("authorizedGuestLimit")

    @property
    def code(self) -> str:
        return self._required("code")

    @property
    def created_at(self) -> str:
        return self._required("createdAt")

    @property
    def data_usage_limit_m_bytes(self) -> int | None:
        return self._optional("dataUsageLimitMBytes")

    @property
    def expired(self) -> bool:
        return self._required("expired")

    @property
    def expires_at(self) -> str | None:
        return self._optional("expiresAt")

    @property
    def id(self) -> str:
        return self._required("id")

    @property
    def name(self) -> str:
        return self._required("name")

    @property
    def rx_rate_limit_kbps(self) -> int | None:
        return self._optional("rxRateLimitKbps")

    @property
    def time_limit_minutes(self) -> int:
        return self._required("timeLimitMinutes")

    @property
    def tx_rate_limit_kbps(self) -> int | None:
        return self._optional("txRateLimitKbps")


class IntegrationBlackoutScheduleConfiguration(Model):
    """IntegrationBlackoutScheduleConfiguration object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        days: list[BlackoutScheduleConfigurationPerDay],
    ) -> None:
        super().__init__(
            {
                "days": days,
            }
        )

    @property
    def days(self) -> list[BlackoutScheduleConfigurationPerDay]:
        return self._required("days", list_of(decode_blackout_schedule_configuration_per_day))


class IntegrationDerivedSiteToSiteTunnelMetadata(Model):
    """IntegrationDerivedSiteToSiteTunnelMetadata object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        source: IntegrationDerivedSiteToSiteTunnelMetadataSource | str,
        origin: str = "DERIVED",
    ) -> None:
        super().__init__(
            {
                "origin": origin,
                "source": source,
            }
        )

    @property
    def origin(self) -> str:
        return self._required("origin")

    @property
    def source(self) -> IntegrationDerivedSiteToSiteTunnelMetadataSource | str:
        return self._required("source", open_enum(IntegrationDerivedSiteToSiteTunnelMetadataSource))


class IntegrationDerivedSiteToSiteTunnelMetadataSource(str, Enum):
    """Known values. Newer values are returned as plain strings."""

    SDWAN = "SDWAN"


class IotOptimizedWifiBroadcastCreateUpdate(Model):
    """IotOptimizedWifiBroadcastCreateUpdate object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        channel2_g_locked_to6: bool,
        client_isolation_enabled: bool,
        dtim_period2_g_locked_to3: bool,
        enabled: bool,
        hide_name: bool,
        multicast_to_unicast_conversion_enabled: bool,
        name: str,
        security_configuration: WifiSecurityConfigurationDetailObject,
        uapsd_enabled: bool,
        basic_data_rate_kbps_by_frequency_g_hz: WifiBasicDataRateConfiguration | Unset = UNSET,
        blackout_schedule_configuration: IntegrationBlackoutScheduleConfiguration | Unset = UNSET,
        broadcasting_device_filter: BroadcastingDeviceFilter | Unset = UNSET,
        client_filtering_policy: WifiClientFilteringPolicy | Unset = UNSET,
        mdns_proxy_configuration: MDnsFilteringConfiguration | Unset = UNSET,
        multicast_filtering_policy: MulticastFilteringPolicy | Unset = UNSET,
        network: WifiNetworkReference | Unset = UNSET,
        type: str = "IOT_OPTIMIZED",
    ) -> None:
        super().__init__(
            {
                "basicDataRateKbpsByFrequencyGHz": basic_data_rate_kbps_by_frequency_g_hz,
                "blackoutScheduleConfiguration": blackout_schedule_configuration,
                "broadcastingDeviceFilter": broadcasting_device_filter,
                "channel2gLockedTo6": channel2_g_locked_to6,
                "clientFilteringPolicy": client_filtering_policy,
                "clientIsolationEnabled": client_isolation_enabled,
                "dtimPeriod2gLockedTo3": dtim_period2_g_locked_to3,
                "enabled": enabled,
                "hideName": hide_name,
                "mdnsProxyConfiguration": mdns_proxy_configuration,
                "multicastFilteringPolicy": multicast_filtering_policy,
                "multicastToUnicastConversionEnabled": multicast_to_unicast_conversion_enabled,
                "name": name,
                "network": network,
                "securityConfiguration": security_configuration,
                "type": type,
                "uapsdEnabled": uapsd_enabled,
            }
        )

    @property
    def basic_data_rate_kbps_by_frequency_g_hz(self) -> WifiBasicDataRateConfiguration | None:
        return self._optional("basicDataRateKbpsByFrequencyGHz", WifiBasicDataRateConfiguration.from_raw)

    @property
    def blackout_schedule_configuration(self) -> IntegrationBlackoutScheduleConfiguration | None:
        return self._optional("blackoutScheduleConfiguration", IntegrationBlackoutScheduleConfiguration.from_raw)

    @property
    def broadcasting_device_filter(self) -> BroadcastingDeviceFilter | None:
        return self._optional("broadcastingDeviceFilter", decode_broadcasting_device_filter)

    @property
    def channel2_g_locked_to6(self) -> bool:
        return self._required("channel2gLockedTo6")

    @property
    def client_filtering_policy(self) -> WifiClientFilteringPolicy | None:
        return self._optional("clientFilteringPolicy", WifiClientFilteringPolicy.from_raw)

    @property
    def client_isolation_enabled(self) -> bool:
        return self._required("clientIsolationEnabled")

    @property
    def dtim_period2_g_locked_to3(self) -> bool:
        return self._required("dtimPeriod2gLockedTo3")

    @property
    def enabled(self) -> bool:
        return self._required("enabled")

    @property
    def hide_name(self) -> bool:
        return self._required("hideName")

    @property
    def mdns_proxy_configuration(self) -> MDnsFilteringConfiguration | None:
        return self._optional("mdnsProxyConfiguration", decode_m_dns_filtering_configuration)

    @property
    def multicast_filtering_policy(self) -> MulticastFilteringPolicy | None:
        return self._optional("multicastFilteringPolicy", decode_multicast_filtering_policy)

    @property
    def multicast_to_unicast_conversion_enabled(self) -> bool:
        return self._required("multicastToUnicastConversionEnabled")

    @property
    def name(self) -> str:
        return self._required("name")

    @property
    def network(self) -> WifiNetworkReference | None:
        return self._optional("network", decode_wifi_network_reference)

    @property
    def security_configuration(self) -> WifiSecurityConfigurationDetailObject:
        return self._required("securityConfiguration", decode_wifi_security_configuration_detail_object)

    @property
    def type(self) -> str:
        return self._required("type")

    @property
    def uapsd_enabled(self) -> bool:
        return self._required("uapsdEnabled")


class IotOptimizedWifiBroadcastDetail(Model):
    """IotOptimizedWifiBroadcastDetail object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        channel2_g_locked_to6: bool,
        client_isolation_enabled: bool,
        dtim_period2_g_locked_to3: bool,
        enabled: bool,
        hide_name: bool,
        id: str,
        metadata: UserOrDerivedOrOrchestratedEntityMetadata,
        multicast_to_unicast_conversion_enabled: bool,
        name: str,
        security_configuration: WifiSecurityConfigurationDetailObject,
        uapsd_enabled: bool,
        basic_data_rate_kbps_by_frequency_g_hz: WifiBasicDataRateConfiguration | Unset = UNSET,
        blackout_schedule_configuration: IntegrationBlackoutScheduleConfiguration | Unset = UNSET,
        broadcasting_device_filter: BroadcastingDeviceFilter | Unset = UNSET,
        client_filtering_policy: WifiClientFilteringPolicy | Unset = UNSET,
        mdns_proxy_configuration: MDnsFilteringConfiguration | Unset = UNSET,
        multicast_filtering_policy: MulticastFilteringPolicy | Unset = UNSET,
        network: WifiNetworkReference | Unset = UNSET,
        type: str = "IOT_OPTIMIZED",
    ) -> None:
        super().__init__(
            {
                "basicDataRateKbpsByFrequencyGHz": basic_data_rate_kbps_by_frequency_g_hz,
                "blackoutScheduleConfiguration": blackout_schedule_configuration,
                "broadcastingDeviceFilter": broadcasting_device_filter,
                "channel2gLockedTo6": channel2_g_locked_to6,
                "clientFilteringPolicy": client_filtering_policy,
                "clientIsolationEnabled": client_isolation_enabled,
                "dtimPeriod2gLockedTo3": dtim_period2_g_locked_to3,
                "enabled": enabled,
                "hideName": hide_name,
                "id": id,
                "mdnsProxyConfiguration": mdns_proxy_configuration,
                "metadata": metadata,
                "multicastFilteringPolicy": multicast_filtering_policy,
                "multicastToUnicastConversionEnabled": multicast_to_unicast_conversion_enabled,
                "name": name,
                "network": network,
                "securityConfiguration": security_configuration,
                "type": type,
                "uapsdEnabled": uapsd_enabled,
            }
        )

    @property
    def basic_data_rate_kbps_by_frequency_g_hz(self) -> WifiBasicDataRateConfiguration | None:
        return self._optional("basicDataRateKbpsByFrequencyGHz", WifiBasicDataRateConfiguration.from_raw)

    @property
    def blackout_schedule_configuration(self) -> IntegrationBlackoutScheduleConfiguration | None:
        return self._optional("blackoutScheduleConfiguration", IntegrationBlackoutScheduleConfiguration.from_raw)

    @property
    def broadcasting_device_filter(self) -> BroadcastingDeviceFilter | None:
        return self._optional("broadcastingDeviceFilter", decode_broadcasting_device_filter)

    @property
    def channel2_g_locked_to6(self) -> bool:
        return self._required("channel2gLockedTo6")

    @property
    def client_filtering_policy(self) -> WifiClientFilteringPolicy | None:
        return self._optional("clientFilteringPolicy", WifiClientFilteringPolicy.from_raw)

    @property
    def client_isolation_enabled(self) -> bool:
        return self._required("clientIsolationEnabled")

    @property
    def dtim_period2_g_locked_to3(self) -> bool:
        return self._required("dtimPeriod2gLockedTo3")

    @property
    def enabled(self) -> bool:
        return self._required("enabled")

    @property
    def hide_name(self) -> bool:
        return self._required("hideName")

    @property
    def id(self) -> str:
        return self._required("id")

    @property
    def mdns_proxy_configuration(self) -> MDnsFilteringConfiguration | None:
        return self._optional("mdnsProxyConfiguration", decode_m_dns_filtering_configuration)

    @property
    def metadata(self) -> UserOrDerivedOrOrchestratedEntityMetadata:
        return self._required("metadata", decode_user_or_derived_or_orchestrated_entity_metadata)

    @property
    def multicast_filtering_policy(self) -> MulticastFilteringPolicy | None:
        return self._optional("multicastFilteringPolicy", decode_multicast_filtering_policy)

    @property
    def multicast_to_unicast_conversion_enabled(self) -> bool:
        return self._required("multicastToUnicastConversionEnabled")

    @property
    def name(self) -> str:
        return self._required("name")

    @property
    def network(self) -> WifiNetworkReference | None:
        return self._optional("network", decode_wifi_network_reference)

    @property
    def security_configuration(self) -> WifiSecurityConfigurationDetailObject:
        return self._required("securityConfiguration", decode_wifi_security_configuration_detail_object)

    @property
    def type(self) -> str:
        return self._required("type")

    @property
    def uapsd_enabled(self) -> bool:
        return self._required("uapsdEnabled")


class IotOptimizedWifiBroadcastOverview(Model):
    """IotOptimizedWifiBroadcastOverview object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        enabled: bool,
        id: str,
        metadata: UserOrDerivedOrOrchestratedEntityMetadata,
        name: str,
        security_configuration: WifiSecurityConfigurationOverview,
        broadcasting_device_filter: BroadcastingDeviceFilter | Unset = UNSET,
        network: WifiNetworkReference | Unset = UNSET,
        type: str = "IOT_OPTIMIZED",
    ) -> None:
        super().__init__(
            {
                "broadcastingDeviceFilter": broadcasting_device_filter,
                "enabled": enabled,
                "id": id,
                "metadata": metadata,
                "name": name,
                "network": network,
                "securityConfiguration": security_configuration,
                "type": type,
            }
        )

    @property
    def broadcasting_device_filter(self) -> BroadcastingDeviceFilter | None:
        return self._optional("broadcastingDeviceFilter", decode_broadcasting_device_filter)

    @property
    def enabled(self) -> bool:
        return self._required("enabled")

    @property
    def id(self) -> str:
        return self._required("id")

    @property
    def metadata(self) -> UserOrDerivedOrOrchestratedEntityMetadata:
        return self._required("metadata", decode_user_or_derived_or_orchestrated_entity_metadata)

    @property
    def name(self) -> str:
        return self._required("name")

    @property
    def network(self) -> WifiNetworkReference | None:
        return self._optional("network", decode_wifi_network_reference)

    @property
    def security_configuration(self) -> WifiSecurityConfigurationOverview:
        return self._required("securityConfiguration", decode_wifi_security_configuration_overview)

    @property
    def type(self) -> str:
        return self._required("type")


class IpAclRule(Model):
    """IpAclRule object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        action: AclRuleObjectAction | str,
        enabled: bool,
        id: str,
        index: int,
        metadata: UserDefinedOrDerivedEntityMetadata,
        name: str,
        description: str | Unset = UNSET,
        destination_filter: Any | Unset = UNSET,
        enforcing_device_filter: AclRuleDeviceFilter | Unset = UNSET,
        protocol_filter: list[IpAclRuleProtocolFilter | str] | Unset = UNSET,
        source_filter: Any | Unset = UNSET,
        type: str = "IPV4",
    ) -> None:
        super().__init__(
            {
                "action": action,
                "description": description,
                "destinationFilter": destination_filter,
                "enabled": enabled,
                "enforcingDeviceFilter": enforcing_device_filter,
                "id": id,
                "index": index,
                "metadata": metadata,
                "name": name,
                "protocolFilter": protocol_filter,
                "sourceFilter": source_filter,
                "type": type,
            }
        )

    @property
    def action(self) -> AclRuleObjectAction | str:
        return self._required("action", open_enum(AclRuleObjectAction))

    @property
    def description(self) -> str | None:
        return self._optional("description")

    @property
    def destination_filter(self) -> Any:
        return self._optional("destinationFilter")

    @property
    def enabled(self) -> bool:
        return self._required("enabled")

    @property
    def enforcing_device_filter(self) -> AclRuleDeviceFilter | None:
        return self._optional("enforcingDeviceFilter", decode_acl_rule_device_filter)

    @property
    def id(self) -> str:
        return self._required("id")

    @property
    def index(self) -> int:
        return self._required("index")

    @property
    def metadata(self) -> UserDefinedOrDerivedEntityMetadata:
        return self._required("metadata", decode_user_defined_or_derived_entity_metadata)

    @property
    def name(self) -> str:
        return self._required("name")

    @property
    def protocol_filter(self) -> list[IpAclRuleProtocolFilter | str] | None:
        return self._optional("protocolFilter", list_of(open_enum(IpAclRuleProtocolFilter)))

    @property
    def source_filter(self) -> Any:
        return self._optional("sourceFilter")

    @property
    def type(self) -> str:
        return self._required("type")


class IpAclRuleCreateUpdate(Model):
    """IpAclRuleCreateUpdate object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        action: AclRuleUpdateAction | str,
        enabled: bool,
        name: str,
        description: str | Unset = UNSET,
        destination_filter: IpAclRuleEndpoint | Unset = UNSET,
        enforcing_device_filter: AclRuleDeviceFilter | Unset = UNSET,
        index: int | Unset = UNSET,
        protocol_filter: list[IpAclRuleCreateUpdateProtocolFilter | str] | Unset = UNSET,
        source_filter: IpAclRuleEndpoint | Unset = UNSET,
        type: str = "IPV4",
    ) -> None:
        super().__init__(
            {
                "action": action,
                "description": description,
                "destinationFilter": destination_filter,
                "enabled": enabled,
                "enforcingDeviceFilter": enforcing_device_filter,
                "index": index,
                "name": name,
                "protocolFilter": protocol_filter,
                "sourceFilter": source_filter,
                "type": type,
            }
        )

    @property
    def action(self) -> AclRuleUpdateAction | str:
        return self._required("action", open_enum(AclRuleUpdateAction))

    @property
    def description(self) -> str | None:
        return self._optional("description")

    @property
    def destination_filter(self) -> IpAclRuleEndpoint | None:
        return self._optional("destinationFilter", decode_ip_acl_rule_endpoint)

    @property
    def enabled(self) -> bool:
        return self._required("enabled")

    @property
    def enforcing_device_filter(self) -> AclRuleDeviceFilter | None:
        return self._optional("enforcingDeviceFilter", decode_acl_rule_device_filter)

    @property
    def index(self) -> int | None:
        return self._optional("index")

    @property
    def name(self) -> str:
        return self._required("name")

    @property
    def protocol_filter(self) -> list[IpAclRuleCreateUpdateProtocolFilter | str] | None:
        return self._optional("protocolFilter", list_of(open_enum(IpAclRuleCreateUpdateProtocolFilter)))

    @property
    def source_filter(self) -> IpAclRuleEndpoint | None:
        return self._optional("sourceFilter", decode_ip_acl_rule_endpoint)

    @property
    def type(self) -> str:
        return self._required("type")


class IpAclRuleCreateUpdateProtocolFilter(str, Enum):
    """Known values. Newer values are returned as plain strings."""

    TCP = "TCP"
    UDP = "UDP"


def decode_ip_acl_rule_endpoint(raw: Any) -> IpAclRuleEndpoint:
    return decode_variant(
        raw,
        "type",
        {
            "IP_ADDRESSES_OR_SUBNETS": IpAclRuleSubnetEndpointFilter,
            "NETWORKS": IpAclRuleNetworkEndpointFilter,
            "PORTS": IpAclRulePortEndpointFilter,
        },
    )


class IpAclRuleNetworkEndpointFilter(Model):
    """IpAclRuleNetworkEndpointFilter object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        network_ids: list[str],
        port_filter: list[int] | Unset = UNSET,
        type: str = "NETWORKS",
    ) -> None:
        super().__init__(
            {
                "networkIds": network_ids,
                "portFilter": port_filter,
                "type": type,
            }
        )

    @property
    def network_ids(self) -> list[str]:
        return self._required("networkIds")

    @property
    def port_filter(self) -> list[int] | None:
        return self._optional("portFilter")

    @property
    def type(self) -> str:
        return self._required("type")


class IpAclRulePortEndpointFilter(Model):
    """IpAclRulePortEndpointFilter object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        port_filter: list[int],
        type: str = "PORTS",
    ) -> None:
        super().__init__(
            {
                "portFilter": port_filter,
                "type": type,
            }
        )

    @property
    def port_filter(self) -> list[int]:
        return self._required("portFilter")

    @property
    def type(self) -> str:
        return self._required("type")


class IpAclRuleProtocolFilter(str, Enum):
    """Known values. Newer values are returned as plain strings."""

    TCP = "TCP"
    UDP = "UDP"


class IpAclRuleSubnetEndpointFilter(Model):
    """IpAclRuleSubnetEndpointFilter object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        ip_addresses_or_subnets: list[str],
        port_filter: list[int] | Unset = UNSET,
        type: str = "IP_ADDRESSES_OR_SUBNETS",
    ) -> None:
        super().__init__(
            {
                "ipAddressesOrSubnets": ip_addresses_or_subnets,
                "portFilter": port_filter,
                "type": type,
            }
        )

    @property
    def ip_addresses_or_subnets(self) -> list[str]:
        return self._required("ipAddressesOrSubnets")

    @property
    def port_filter(self) -> list[int] | None:
        return self._optional("portFilter")

    @property
    def type(self) -> str:
        return self._required("type")


class IpAddressRange(Model):
    """IpAddressRange object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        start: str,
        stop: str,
    ) -> None:
        super().__init__(
            {
                "start": start,
                "stop": stop,
            }
        )

    @property
    def start(self) -> str:
        return self._required("start")

    @property
    def stop(self) -> str:
        return self._required("stop")


class IpAddressRangeSelector(Model):
    """IpAddressRangeSelector object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        start: str,
        stop: str,
        type: str = "IP_ADDRESS_RANGE",
    ) -> None:
        super().__init__(
            {
                "start": start,
                "stop": stop,
                "type": type,
            }
        )

    @property
    def start(self) -> str:
        return self._required("start")

    @property
    def stop(self) -> str:
        return self._required("stop")

    @property
    def type(self) -> str:
        return self._required("type")


def decode_ip_address_selector(raw: Any) -> IpAddressSelector:
    return decode_variant(
        raw, "type", {"IP_ADDRESS": SingleIpAddressSelector, "IP_ADDRESS_RANGE": IpAddressRangeSelector}
    )


def decode_ip_matching(raw: Any) -> IpMatching:
    return decode_variant(
        raw,
        "type",
        {
            "IP_ADDRESS": FirewallPolicyIpMatchingIpAddress,
            "IP_ADDRESS_RANGE": FirewallPolicyIpMatchingRange,
            "SUBNET": FirewallPolicyIpMatchingSubnet,
        },
    )


class IpV4TrafficMatchingList(Model):
    """IpV4TrafficMatchingList object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        id: str,
        items: list[Ipv4Matching],
        name: str,
        type: str = "IPV4_ADDRESSES",
    ) -> None:
        super().__init__(
            {
                "id": id,
                "items": items,
                "name": name,
                "type": type,
            }
        )

    @property
    def id(self) -> str:
        return self._required("id")

    @property
    def items(self) -> list[Ipv4Matching]:
        return self._required("items", list_of(decode_ipv4_matching))

    @property
    def name(self) -> str:
        return self._required("name")

    @property
    def type(self) -> str:
        return self._required("type")


class IpV4TrafficMatchingListCreateUpdate(Model):
    """IpV4TrafficMatchingListCreateUpdate object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        items: list[Ipv4Matching],
        name: str,
        type: str = "IPV4_ADDRESSES",
    ) -> None:
        super().__init__(
            {
                "items": items,
                "name": name,
                "type": type,
            }
        )

    @property
    def items(self) -> list[Ipv4Matching]:
        return self._required("items", list_of(decode_ipv4_matching))

    @property
    def name(self) -> str:
        return self._required("name")

    @property
    def type(self) -> str:
        return self._required("type")


class IpV6TrafficMatchingList(Model):
    """IpV6TrafficMatchingList object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        id: str,
        items: list[Ipv6Matching],
        name: str,
        type: str = "IPV6_ADDRESSES",
    ) -> None:
        super().__init__(
            {
                "id": id,
                "items": items,
                "name": name,
                "type": type,
            }
        )

    @property
    def id(self) -> str:
        return self._required("id")

    @property
    def items(self) -> list[Ipv6Matching]:
        return self._required("items", list_of(decode_ipv6_matching))

    @property
    def name(self) -> str:
        return self._required("name")

    @property
    def type(self) -> str:
        return self._required("type")


class IpV6TrafficMatchingListCreateUpdate(Model):
    """IpV6TrafficMatchingListCreateUpdate object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        items: list[Ipv6Matching],
        name: str,
        type: str = "IPV6_ADDRESSES",
    ) -> None:
        super().__init__(
            {
                "items": items,
                "name": name,
                "type": type,
            }
        )

    @property
    def items(self) -> list[Ipv6Matching]:
        return self._required("items", list_of(decode_ipv6_matching))

    @property
    def name(self) -> str:
        return self._required("name")

    @property
    def type(self) -> str:
        return self._required("type")


class Ipv4DhcpRelayConfiguration(Model):
    """Ipv4DhcpRelayConfiguration object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        dhcp_server_ip_addresses: list[str],
        mode: str = "RELAY",
    ) -> None:
        super().__init__(
            {
                "dhcpServerIpAddresses": dhcp_server_ip_addresses,
                "mode": mode,
            }
        )

    @property
    def dhcp_server_ip_addresses(self) -> list[str]:
        return self._required("dhcpServerIpAddresses")

    @property
    def mode(self) -> str:
        return self._required("mode")


class Ipv4DhcpServerConfiguration(Model):
    """Ipv4DhcpServerConfiguration object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        ip_address_range: IpAddressRange,
        lease_time_seconds: int,
        dns_server_ip_addresses_override: list[str] | Unset = UNSET,
        domain_name: str | Unset = UNSET,
        gateway_ip_address_override: str | Unset = UNSET,
        mode: str = "SERVER",
    ) -> None:
        super().__init__(
            {
                "dnsServerIpAddressesOverride": dns_server_ip_addresses_override,
                "domainName": domain_name,
                "gatewayIpAddressOverride": gateway_ip_address_override,
                "ipAddressRange": ip_address_range,
                "leaseTimeSeconds": lease_time_seconds,
                "mode": mode,
            }
        )

    @property
    def dns_server_ip_addresses_override(self) -> list[str] | None:
        return self._optional("dnsServerIpAddressesOverride")

    @property
    def domain_name(self) -> str | None:
        return self._optional("domainName")

    @property
    def gateway_ip_address_override(self) -> str | None:
        return self._optional("gatewayIpAddressOverride")

    @property
    def ip_address_range(self) -> IpAddressRange:
        return self._required("ipAddressRange", IpAddressRange.from_raw)

    @property
    def lease_time_seconds(self) -> int:
        return self._required("leaseTimeSeconds")

    @property
    def mode(self) -> str:
        return self._required("mode")


def decode_ipv4_matching(raw: Any) -> Ipv4Matching:
    return decode_variant(
        raw,
        "type",
        {"IP_ADDRESS": AddressIpv4Matching, "IP_ADDRESS_RANGE": AddressRangeIpv4Matching, "SUBNET": SubnetIpv4Matching},
    )


class Ipv6AddressSuffixRangeSelector(Model):
    """Ipv6AddressSuffixRangeSelector object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        start: str,
        stop: str,
    ) -> None:
        super().__init__(
            {
                "start": start,
                "stop": stop,
            }
        )

    @property
    def start(self) -> str:
        return self._required("start")

    @property
    def stop(self) -> str:
        return self._required("stop")


class Ipv6ClientAddressAssignment(Model):
    """Ipv6ClientAddressAssignment object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        slaac_enabled: bool,
        dhcp_configuration: DhcpConfigurationForIpv6Network | Unset = UNSET,
    ) -> None:
        super().__init__(
            {
                "dhcpConfiguration": dhcp_configuration,
                "slaacEnabled": slaac_enabled,
            }
        )

    @property
    def dhcp_configuration(self) -> DhcpConfigurationForIpv6Network | None:
        return self._optional("dhcpConfiguration", DhcpConfigurationForIpv6Network.from_raw)

    @property
    def slaac_enabled(self) -> bool:
        return self._required("slaacEnabled")


def decode_ipv6_matching(raw: Any) -> Ipv6Matching:
    return decode_variant(raw, "type", {"IP_ADDRESS": AddressIpv6Matching, "SUBNET": SubnetIpv6Matching})


class Ipv6StaticConfiguration(Model):
    """Ipv6StaticConfiguration object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        client_address_assignment: Ipv6ClientAddressAssignment,
        host_ip_address: str,
        prefix_length: int,
        additional_host_ip_subnets: list[str] | Unset = UNSET,
        dns_server_ip_addresses_override: list[str] | Unset = UNSET,
        interface_type: str = "STATIC",
        router_advertisement: RouterAdvertisementConfiguration | Unset = UNSET,
    ) -> None:
        super().__init__(
            {
                "additionalHostIpSubnets": additional_host_ip_subnets,
                "clientAddressAssignment": client_address_assignment,
                "dnsServerIpAddressesOverride": dns_server_ip_addresses_override,
                "hostIpAddress": host_ip_address,
                "interfaceType": interface_type,
                "prefixLength": prefix_length,
                "routerAdvertisement": router_advertisement,
            }
        )

    @property
    def additional_host_ip_subnets(self) -> list[str] | None:
        return self._optional("additionalHostIpSubnets")

    @property
    def client_address_assignment(self) -> Ipv6ClientAddressAssignment:
        return self._required("clientAddressAssignment", Ipv6ClientAddressAssignment.from_raw)

    @property
    def dns_server_ip_addresses_override(self) -> list[str] | None:
        return self._optional("dnsServerIpAddressesOverride")

    @property
    def host_ip_address(self) -> str:
        return self._required("hostIpAddress")

    @property
    def interface_type(self) -> str:
        return self._required("interfaceType")

    @property
    def prefix_length(self) -> int:
        return self._required("prefixLength")

    @property
    def router_advertisement(self) -> RouterAdvertisementConfiguration | None:
        return self._optional("routerAdvertisement", RouterAdvertisementConfiguration.from_raw)


class L2TpServerOverview(Model):
    """L2TpServerOverview object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        enabled: bool,
        id: str,
        metadata: UserDefinedOrDerivedEntityMetadata,
        name: str,
        type: str = "L2TP",
    ) -> None:
        super().__init__(
            {
                "enabled": enabled,
                "id": id,
                "metadata": metadata,
                "name": name,
                "type": type,
            }
        )

    @property
    def enabled(self) -> bool:
        return self._required("enabled")

    @property
    def id(self) -> str:
        return self._required("id")

    @property
    def metadata(self) -> UserDefinedOrDerivedEntityMetadata:
        return self._required("metadata", decode_user_defined_or_derived_entity_metadata)

    @property
    def name(self) -> str:
        return self._required("name")

    @property
    def type(self) -> str:
        return self._required("type")


def decode_lag_details(raw: Any) -> LagDetails:
    return decode_variant(
        raw, "type", {"LOCAL": LocalLagGlobal, "MULTI_CHASSIS": McLagGlobal, "SWITCH_STACK": SwitchStackLagGlobal}
    )


class LagMember(Model):
    """LagMember object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        device_id: str,
        port_idxs: list[int],
    ) -> None:
        super().__init__(
            {
                "deviceId": device_id,
                "portIdxs": port_idxs,
            }
        )

    @property
    def device_id(self) -> str:
        return self._required("deviceId")

    @property
    def port_idxs(self) -> list[int]:
        return self._required("portIdxs")


class LagPage(Model):
    """LagPage object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        count: int,
        data: list[LagDetails],
        limit: int,
        offset: int,
        total_count: int,
    ) -> None:
        super().__init__(
            {
                "count": count,
                "data": data,
                "limit": limit,
                "offset": offset,
                "totalCount": total_count,
            }
        )

    @property
    def count(self) -> int:
        return self._required("count")

    @property
    def data(self) -> list[LagDetails]:
        return self._required("data", list_of(decode_lag_details))

    @property
    def limit(self) -> int:
        return self._required("limit")

    @property
    def offset(self) -> int:
        return self._required("offset")

    @property
    def total_count(self) -> int:
        return self._required("totalCount")


class LatestStatisticsForADevice(Model):
    """LatestStatisticsForADevice object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        interfaces: LatestStatisticsForDeviceInterfaces,
        cpu_utilization_pct: float | Unset = UNSET,
        last_heartbeat_at: str | Unset = UNSET,
        load_average15_min: float | Unset = UNSET,
        load_average1_min: float | Unset = UNSET,
        load_average5_min: float | Unset = UNSET,
        memory_utilization_pct: float | Unset = UNSET,
        next_heartbeat_at: str | Unset = UNSET,
        uplink: LatestStatisticsForADeviceUplinkInterface | Unset = UNSET,
        uptime_sec: int | Unset = UNSET,
    ) -> None:
        super().__init__(
            {
                "cpuUtilizationPct": cpu_utilization_pct,
                "interfaces": interfaces,
                "lastHeartbeatAt": last_heartbeat_at,
                "loadAverage15Min": load_average15_min,
                "loadAverage1Min": load_average1_min,
                "loadAverage5Min": load_average5_min,
                "memoryUtilizationPct": memory_utilization_pct,
                "nextHeartbeatAt": next_heartbeat_at,
                "uplink": uplink,
                "uptimeSec": uptime_sec,
            }
        )

    @property
    def cpu_utilization_pct(self) -> float | None:
        return self._optional("cpuUtilizationPct")

    @property
    def interfaces(self) -> LatestStatisticsForDeviceInterfaces:
        return self._required("interfaces", LatestStatisticsForDeviceInterfaces.from_raw)

    @property
    def last_heartbeat_at(self) -> str | None:
        return self._optional("lastHeartbeatAt")

    @property
    def load_average15_min(self) -> float | None:
        return self._optional("loadAverage15Min")

    @property
    def load_average1_min(self) -> float | None:
        return self._optional("loadAverage1Min")

    @property
    def load_average5_min(self) -> float | None:
        return self._optional("loadAverage5Min")

    @property
    def memory_utilization_pct(self) -> float | None:
        return self._optional("memoryUtilizationPct")

    @property
    def next_heartbeat_at(self) -> str | None:
        return self._optional("nextHeartbeatAt")

    @property
    def uplink(self) -> LatestStatisticsForADeviceUplinkInterface | None:
        return self._optional("uplink", LatestStatisticsForADeviceUplinkInterface.from_raw)

    @property
    def uptime_sec(self) -> int | None:
        return self._optional("uptimeSec")


class LatestStatisticsForADeviceUplinkInterface(Model):
    """LatestStatisticsForADeviceUplinkInterface object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        rx_rate_bps: int | Unset = UNSET,
        tx_rate_bps: int | Unset = UNSET,
    ) -> None:
        super().__init__(
            {
                "rxRateBps": rx_rate_bps,
                "txRateBps": tx_rate_bps,
            }
        )

    @property
    def rx_rate_bps(self) -> int | None:
        return self._optional("rxRateBps")

    @property
    def tx_rate_bps(self) -> int | None:
        return self._optional("txRateBps")


class LatestStatisticsForDeviceInterfaces(Model):
    """LatestStatisticsForDeviceInterfaces object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        radios: list[LatestStatisticsForWirelessRadio] | Unset = UNSET,
    ) -> None:
        super().__init__(
            {
                "radios": radios,
            }
        )

    @property
    def radios(self) -> list[LatestStatisticsForWirelessRadio] | None:
        return self._optional("radios", list_of(LatestStatisticsForWirelessRadio.from_raw))


class LatestStatisticsForWirelessRadio(Model):
    """LatestStatisticsForWirelessRadio object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        frequency_g_hz: float,
        tx_retries_pct: float | Unset = UNSET,
    ) -> None:
        super().__init__(
            {
                "frequencyGHz": frequency_g_hz,
                "txRetriesPct": tx_retries_pct,
            }
        )

    @property
    def frequency_g_hz(self) -> float:
        return self._required("frequencyGHz")

    @property
    def tx_retries_pct(self) -> float | None:
        return self._optional("txRetriesPct")


def decode_local_client_access_details(raw: Any) -> LocalClientAccessDetails:
    return decode_variant(raw, "type", {"DEFAULT": DefaultClientAccessDetails, "GUEST": GuestAccessDetails})


def decode_local_client_access_overview(raw: Any) -> LocalClientAccessOverview:
    return decode_variant(raw, "type", {"DEFAULT": DefaultClientAccessOverview, "GUEST": GuestAccessOverview})


class LocalLagGlobal(Model):
    """LocalLagGlobal object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        id: str,
        members: list[LagMember],
        metadata: UserDefinedEntityMetadata,
        type: str = "LOCAL",
    ) -> None:
        super().__init__(
            {
                "id": id,
                "members": members,
                "metadata": metadata,
                "type": type,
            }
        )

    @property
    def id(self) -> str:
        return self._required("id")

    @property
    def members(self) -> list[LagMember]:
        return self._required("members", list_of(LagMember.from_raw))

    @property
    def metadata(self) -> UserDefinedEntityMetadata:
        return self._required("metadata", UserDefinedEntityMetadata.from_raw)

    @property
    def type(self) -> str:
        return self._required("type")


class LocalLagLocal(Model):
    """LocalLagLocal object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        id: str,
        metadata: UserDefinedEntityMetadata,
        port_idxs: list[int],
    ) -> None:
        super().__init__(
            {
                "id": id,
                "metadata": metadata,
                "portIdxs": port_idxs,
            }
        )

    @property
    def id(self) -> str:
        return self._required("id")

    @property
    def metadata(self) -> UserDefinedEntityMetadata:
        return self._required("metadata", UserDefinedEntityMetadata.from_raw)

    @property
    def port_idxs(self) -> list[int]:
        return self._required("portIdxs")


def decode_m_dns_filtering_configuration(raw: Any) -> MDnsFilteringConfiguration:
    return decode_variant(
        raw, "mode", {"AUTO": WifiMdnsProxyAutoConfiguration, "CUSTOM": WifiMdnsProxyCustomConfiguration}
    )


def decode_m_dns_proxy_policy(raw: Any) -> MDnsProxyPolicy:
    return decode_variant(raw, "action", {"ALLOW": WifiMdnsProxyAllowPolicy, "BLOCK": WifiMdnsProxyBlockPolicy})


def decode_m_dns_service(raw: Any) -> MDnsService:
    return decode_variant(
        raw, "type", {"CUSTOM": WifiMdnsProxyCustomService, "PREDEFINED": WifiMdnsProxyPredefinedService}
    )


class MacAclRule(Model):
    """MacAclRule object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        action: AclRuleObjectAction | str,
        enabled: bool,
        id: str,
        index: int,
        metadata: UserDefinedOrDerivedEntityMetadata,
        name: str,
        network_id_filter: str,
        description: str | Unset = UNSET,
        destination_filter: Any | Unset = UNSET,
        enforcing_device_filter: AclRuleDeviceFilter | Unset = UNSET,
        source_filter: Any | Unset = UNSET,
        type: str = "MAC",
    ) -> None:
        super().__init__(
            {
                "action": action,
                "description": description,
                "destinationFilter": destination_filter,
                "enabled": enabled,
                "enforcingDeviceFilter": enforcing_device_filter,
                "id": id,
                "index": index,
                "metadata": metadata,
                "name": name,
                "networkIdFilter": network_id_filter,
                "sourceFilter": source_filter,
                "type": type,
            }
        )

    @property
    def action(self) -> AclRuleObjectAction | str:
        return self._required("action", open_enum(AclRuleObjectAction))

    @property
    def description(self) -> str | None:
        return self._optional("description")

    @property
    def destination_filter(self) -> Any:
        return self._optional("destinationFilter")

    @property
    def enabled(self) -> bool:
        return self._required("enabled")

    @property
    def enforcing_device_filter(self) -> AclRuleDeviceFilter | None:
        return self._optional("enforcingDeviceFilter", decode_acl_rule_device_filter)

    @property
    def id(self) -> str:
        return self._required("id")

    @property
    def index(self) -> int:
        return self._required("index")

    @property
    def metadata(self) -> UserDefinedOrDerivedEntityMetadata:
        return self._required("metadata", decode_user_defined_or_derived_entity_metadata)

    @property
    def name(self) -> str:
        return self._required("name")

    @property
    def network_id_filter(self) -> str:
        return self._required("networkIdFilter")

    @property
    def source_filter(self) -> Any:
        return self._optional("sourceFilter")

    @property
    def type(self) -> str:
        return self._required("type")


class MacAclRuleCreateUpdate(Model):
    """MacAclRuleCreateUpdate object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        action: AclRuleUpdateAction | str,
        enabled: bool,
        name: str,
        network_id_filter: str,
        description: str | Unset = UNSET,
        destination_filter: MacAclRuleEndpoint | Unset = UNSET,
        enforcing_device_filter: AclRuleDeviceFilter | Unset = UNSET,
        index: int | Unset = UNSET,
        source_filter: MacAclRuleEndpoint | Unset = UNSET,
        type: str = "MAC",
    ) -> None:
        super().__init__(
            {
                "action": action,
                "description": description,
                "destinationFilter": destination_filter,
                "enabled": enabled,
                "enforcingDeviceFilter": enforcing_device_filter,
                "index": index,
                "name": name,
                "networkIdFilter": network_id_filter,
                "sourceFilter": source_filter,
                "type": type,
            }
        )

    @property
    def action(self) -> AclRuleUpdateAction | str:
        return self._required("action", open_enum(AclRuleUpdateAction))

    @property
    def description(self) -> str | None:
        return self._optional("description")

    @property
    def destination_filter(self) -> MacAclRuleEndpoint | None:
        return self._optional("destinationFilter", decode_mac_acl_rule_endpoint)

    @property
    def enabled(self) -> bool:
        return self._required("enabled")

    @property
    def enforcing_device_filter(self) -> AclRuleDeviceFilter | None:
        return self._optional("enforcingDeviceFilter", decode_acl_rule_device_filter)

    @property
    def index(self) -> int | None:
        return self._optional("index")

    @property
    def name(self) -> str:
        return self._required("name")

    @property
    def network_id_filter(self) -> str:
        return self._required("networkIdFilter")

    @property
    def source_filter(self) -> MacAclRuleEndpoint | None:
        return self._optional("sourceFilter", decode_mac_acl_rule_endpoint)

    @property
    def type(self) -> str:
        return self._required("type")


def decode_mac_acl_rule_endpoint(raw: Any) -> MacAclRuleEndpoint:
    return decode_variant(raw, "type", {"MAC_ADDRESSES": MacAclRuleMacAddressEndpointFilter})


class MacAclRuleMacAddressEndpointFilter(Model):
    """MacAclRuleMacAddressEndpointFilter object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        mac_addresses: list[str],
        prefix_length: int | Unset = UNSET,
        type: str = "MAC_ADDRESSES",
    ) -> None:
        super().__init__(
            {
                "macAddresses": mac_addresses,
                "prefixLength": prefix_length,
                "type": type,
            }
        )

    @property
    def mac_addresses(self) -> list[str]:
        return self._required("macAddresses")

    @property
    def prefix_length(self) -> int | None:
        return self._optional("prefixLength")

    @property
    def type(self) -> str:
        return self._required("type")


class McLagDomain(Model):
    """McLagDomain object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        id: str,
        lags: list[McLagLocal],
        metadata: UserDefinedEntityMetadata,
        name: str,
        peers: list[McLagPeer],
    ) -> None:
        super().__init__(
            {
                "id": id,
                "lags": lags,
                "metadata": metadata,
                "name": name,
                "peers": peers,
            }
        )

    @property
    def id(self) -> str:
        return self._required("id")

    @property
    def lags(self) -> list[McLagLocal]:
        return self._required("lags", list_of(McLagLocal.from_raw))

    @property
    def metadata(self) -> UserDefinedEntityMetadata:
        return self._required("metadata", UserDefinedEntityMetadata.from_raw)

    @property
    def name(self) -> str:
        return self._required("name")

    @property
    def peers(self) -> list[McLagPeer]:
        return self._required("peers", list_of(McLagPeer.from_raw))


class McLagDomainDtoPage(Model):
    """McLagDomainDtoPage object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        count: int,
        data: list[McLagDomain],
        limit: int,
        offset: int,
        total_count: int,
    ) -> None:
        super().__init__(
            {
                "count": count,
                "data": data,
                "limit": limit,
                "offset": offset,
                "totalCount": total_count,
            }
        )

    @property
    def count(self) -> int:
        return self._required("count")

    @property
    def data(self) -> list[McLagDomain]:
        return self._required("data", list_of(McLagDomain.from_raw))

    @property
    def limit(self) -> int:
        return self._required("limit")

    @property
    def offset(self) -> int:
        return self._required("offset")

    @property
    def total_count(self) -> int:
        return self._required("totalCount")


class McLagGlobal(Model):
    """McLagGlobal object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        id: str,
        mc_lag_domain_id: str,
        members: list[LagMember],
        metadata: UserDefinedEntityMetadata,
        type: str = "MULTI_CHASSIS",
    ) -> None:
        super().__init__(
            {
                "id": id,
                "mcLagDomainId": mc_lag_domain_id,
                "members": members,
                "metadata": metadata,
                "type": type,
            }
        )

    @property
    def id(self) -> str:
        return self._required("id")

    @property
    def mc_lag_domain_id(self) -> str:
        return self._required("mcLagDomainId")

    @property
    def members(self) -> list[LagMember]:
        return self._required("members", list_of(LagMember.from_raw))

    @property
    def metadata(self) -> UserDefinedEntityMetadata:
        return self._required("metadata", UserDefinedEntityMetadata.from_raw)

    @property
    def type(self) -> str:
        return self._required("type")


class McLagLocal(Model):
    """McLagLocal object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        id: str,
        members: list[LagMember],
        metadata: UserDefinedEntityMetadata,
    ) -> None:
        super().__init__(
            {
                "id": id,
                "members": members,
                "metadata": metadata,
            }
        )

    @property
    def id(self) -> str:
        return self._required("id")

    @property
    def members(self) -> list[LagMember]:
        return self._required("members", list_of(LagMember.from_raw))

    @property
    def metadata(self) -> UserDefinedEntityMetadata:
        return self._required("metadata", UserDefinedEntityMetadata.from_raw)


class McLagPeer(Model):
    """McLagPeer object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        device_id: str,
        link_port_idxs: list[int],
        role: McLagPeerRole | str,
    ) -> None:
        super().__init__(
            {
                "deviceId": device_id,
                "linkPortIdxs": link_port_idxs,
                "role": role,
            }
        )

    @property
    def device_id(self) -> str:
        return self._required("deviceId")

    @property
    def link_port_idxs(self) -> list[int]:
        return self._required("linkPortIdxs")

    @property
    def role(self) -> McLagPeerRole | str:
        return self._required("role", open_enum(McLagPeerRole))


class McLagPeerRole(str, Enum):
    """Known values. Newer values are returned as plain strings."""

    TOP = "TOP"
    BOTTOM = "BOTTOM"


def decode_multicast_filtering_policy(raw: Any) -> MulticastFilteringPolicy:
    return decode_variant(
        raw, "action", {"ALLOW": WifiMulticastFilteringAllowPolicy, "BLOCK": WifiMulticastFilteringBlockPolicy}
    )


class NatOutboundAutoConfiguration(Model):
    """NatOutboundAutoConfiguration object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        ip_address_selection_mode: NatOutboundAutoConfigurationIpAddressSelectionMode | str,
        wan_interface_id: str,
        type: str = "AUTO",
    ) -> None:
        super().__init__(
            {
                "ipAddressSelectionMode": ip_address_selection_mode,
                "type": type,
                "wanInterfaceId": wan_interface_id,
            }
        )

    @property
    def ip_address_selection_mode(self) -> NatOutboundAutoConfigurationIpAddressSelectionMode | str:
        return self._required("ipAddressSelectionMode", open_enum(NatOutboundAutoConfigurationIpAddressSelectionMode))

    @property
    def type(self) -> str:
        return self._required("type")

    @property
    def wan_interface_id(self) -> str:
        return self._required("wanInterfaceId")


class NatOutboundAutoConfigurationIpAddressSelectionMode(str, Enum):
    """Known values. Newer values are returned as plain strings."""

    MAIN = "MAIN"
    ALL = "ALL"


class NatOutboundStaticConfiguration(Model):
    """NatOutboundStaticConfiguration object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        ip_address_selectors: list[IpAddressSelector],
        wan_interface_id: str,
        type: str = "STATIC",
    ) -> None:
        super().__init__(
            {
                "ipAddressSelectors": ip_address_selectors,
                "type": type,
                "wanInterfaceId": wan_interface_id,
            }
        )

    @property
    def ip_address_selectors(self) -> list[IpAddressSelector]:
        return self._required("ipAddressSelectors", list_of(decode_ip_address_selector))

    @property
    def type(self) -> str:
        return self._required("type")

    @property
    def wan_interface_id(self) -> str:
        return self._required("wanInterfaceId")


def decode_network_details(raw: Any) -> NetworkDetails:
    return decode_variant(
        raw,
        "management",
        {
            "GATEWAY": GatewayManagedNetworkDetails,
            "SWITCH": SwitchManagedNetworkDetails,
            "UNMANAGED": UnmanagedNetworkDetails,
        },
    )


class NetworkDhcpGuarding(Model):
    """NetworkDhcpGuarding object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        trusted_dhcp_server_ip_addresses: list[str],
    ) -> None:
        super().__init__(
            {
                "trustedDhcpServerIpAddresses": trusted_dhcp_server_ip_addresses,
            }
        )

    @property
    def trusted_dhcp_server_ip_addresses(self) -> list[str]:
        return self._required("trustedDhcpServerIpAddresses")


def decode_network_ipv6_configuration(raw: Any) -> NetworkIpv6Configuration:
    return decode_variant(
        raw,
        "interfaceType",
        {"PREFIX_DELEGATION": PrefixDelegationIpv6Configuration, "STATIC": Ipv6StaticConfiguration},
    )


def decode_network_overview(raw: Any) -> NetworkOverview:
    return decode_variant(
        raw,
        "management",
        {
            "GATEWAY": GatewayManagedNetworkOverview,
            "SWITCH": SwitchManagedNetworkOverview,
            "UNMANAGED": UnmanagedNetworkOverview,
        },
    )


class NetworkOverviewPage(Model):
    """NetworkOverviewPage object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        count: int,
        data: list[NetworkOverview],
        limit: int,
        offset: int,
        total_count: int,
    ) -> None:
        super().__init__(
            {
                "count": count,
                "data": data,
                "limit": limit,
                "offset": offset,
                "totalCount": total_count,
            }
        )

    @property
    def count(self) -> int:
        return self._required("count")

    @property
    def data(self) -> list[NetworkOverview]:
        return self._required("data", list_of(decode_network_overview))

    @property
    def limit(self) -> int:
        return self._required("limit")

    @property
    def offset(self) -> int:
        return self._required("offset")

    @property
    def total_count(self) -> int:
        return self._required("totalCount")


class NetworkReferenceDetail(Model):
    """NetworkReferenceDetail object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        reference_id: str,
    ) -> None:
        super().__init__(
            {
                "referenceId": reference_id,
            }
        )

    @property
    def reference_id(self) -> str:
        return self._required("referenceId")


class NetworkReferenceResource(Model):
    """NetworkReferenceResource object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        reference_count: int,
        resource_type: NetworkReferenceResourceResourceType | str,
        references: list[NetworkReferenceDetail] | Unset = UNSET,
    ) -> None:
        super().__init__(
            {
                "referenceCount": reference_count,
                "references": references,
                "resourceType": resource_type,
            }
        )

    @property
    def reference_count(self) -> int:
        return self._required("referenceCount")

    @property
    def references(self) -> list[NetworkReferenceDetail] | None:
        return self._optional("references", list_of(NetworkReferenceDetail.from_raw))

    @property
    def resource_type(self) -> NetworkReferenceResourceResourceType | str:
        return self._required("resourceType", open_enum(NetworkReferenceResourceResourceType))


class NetworkReferenceResourceResourceType(str, Enum):
    """Known values. Newer values are returned as plain strings."""

    CLIENT = "CLIENT"
    DEVICE = "DEVICE"
    STATIC_ROUTE = "STATIC_ROUTE"
    OSPF_ROUTE = "OSPF_ROUTE"
    NEXT_AI = "NEXT_AI"
    WIFI = "WIFI"
    NAT_RULE = "NAT_RULE"
    SD_WAN = "SD_WAN"
    WAN = "WAN"


class NetworkReferences(Model):
    """NetworkReferences object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        reference_resources: list[NetworkReferenceResource],
    ) -> None:
        super().__init__(
            {
                "referenceResources": reference_resources,
            }
        )

    @property
    def reference_resources(self) -> list[NetworkReferenceResource]:
        return self._required("referenceResources", list_of(NetworkReferenceResource.from_raw))


class NumberPortMatching(Model):
    """NumberPortMatching object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        value: int,
        type: str = "PORT_NUMBER",
    ) -> None:
        super().__init__(
            {
                "type": type,
                "value": value,
            }
        )

    @property
    def type(self) -> str:
        return self._required("type")

    @property
    def value(self) -> int:
        return self._required("value")


class NumberRangePortMatching(Model):
    """NumberRangePortMatching object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        start: int,
        stop: int,
        type: str = "PORT_NUMBER_RANGE",
    ) -> None:
        super().__init__(
            {
                "start": start,
                "stop": stop,
                "type": type,
            }
        )

    @property
    def start(self) -> int:
        return self._required("start")

    @property
    def stop(self) -> int:
        return self._required("stop")

    @property
    def type(self) -> str:
        return self._required("type")


class OpenVpnServerOverview(Model):
    """OpenVpnServerOverview object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        enabled: bool,
        id: str,
        metadata: UserDefinedOrDerivedEntityMetadata,
        name: str,
        type: str = "OPENVPN",
    ) -> None:
        super().__init__(
            {
                "enabled": enabled,
                "id": id,
                "metadata": metadata,
                "name": name,
                "type": type,
            }
        )

    @property
    def enabled(self) -> bool:
        return self._required("enabled")

    @property
    def id(self) -> str:
        return self._required("id")

    @property
    def metadata(self) -> UserDefinedOrDerivedEntityMetadata:
        return self._required("metadata", decode_user_defined_or_derived_entity_metadata)

    @property
    def name(self) -> str:
        return self._required("name")

    @property
    def type(self) -> str:
        return self._required("type")


class OrchestratedEntityMetadata(Model):
    """OrchestratedEntityMetadata object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        origin: str = "ORCHESTRATED",
    ) -> None:
        super().__init__(
            {
                "origin": origin,
            }
        )

    @property
    def origin(self) -> str:
        return self._required("origin")


class OrderedFirewallPolicyIds(Model):
    """OrderedFirewallPolicyIds object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        after_system_defined: list[str],
        before_system_defined: list[str],
    ) -> None:
        super().__init__(
            {
                "afterSystemDefined": after_system_defined,
                "beforeSystemDefined": before_system_defined,
            }
        )

    @property
    def after_system_defined(self) -> list[str]:
        return self._required("afterSystemDefined")

    @property
    def before_system_defined(self) -> list[str]:
        return self._required("beforeSystemDefined")


class PatchFirewallPolicy(Model):
    """PatchFirewallPolicy object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        logging_enabled: bool | Unset = UNSET,
        report_flow_enabled: bool | Unset = UNSET,
    ) -> None:
        super().__init__(
            {
                "loggingEnabled": logging_enabled,
                "reportFlowEnabled": report_flow_enabled,
            }
        )

    @property
    def logging_enabled(self) -> bool | None:
        return self._optional("loggingEnabled")

    @property
    def report_flow_enabled(self) -> bool | None:
        return self._optional("reportFlowEnabled")


def decode_port_action_request(raw: Any) -> PortActionRequest:
    return decode_variant(raw, "action", {"POWER_CYCLE": PortPoEPowerCycleRequest})


def decode_port_matching(raw: Any) -> PortMatching:
    return decode_variant(
        raw, "type", {"PORT_NUMBER": NumberPortMatching, "PORT_NUMBER_RANGE": NumberRangePortMatching}
    )


class PortOverview(Model):
    """PortOverview object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        connector: PortOverviewConnector | str,
        idx: int,
        max_speed_mbps: int,
        state: PortOverviewState | str,
        poe: PortPoEOverview | Unset = UNSET,
        speed_mbps: int | Unset = UNSET,
    ) -> None:
        super().__init__(
            {
                "connector": connector,
                "idx": idx,
                "maxSpeedMbps": max_speed_mbps,
                "poe": poe,
                "speedMbps": speed_mbps,
                "state": state,
            }
        )

    @property
    def connector(self) -> PortOverviewConnector | str:
        return self._required("connector", open_enum(PortOverviewConnector))

    @property
    def idx(self) -> int:
        return self._required("idx")

    @property
    def max_speed_mbps(self) -> int:
        return self._required("maxSpeedMbps")

    @property
    def poe(self) -> PortPoEOverview | None:
        return self._optional("poe", PortPoEOverview.from_raw)

    @property
    def speed_mbps(self) -> int | None:
        return self._optional("speedMbps")

    @property
    def state(self) -> PortOverviewState | str:
        return self._required("state", open_enum(PortOverviewState))


class PortOverviewConnector(str, Enum):
    """Known values. Newer values are returned as plain strings."""

    RJ45 = "RJ45"
    SFP = "SFP"
    SFPPLUS = "SFPPLUS"
    SFP28 = "SFP28"
    QSFP28 = "QSFP28"


class PortOverviewState(str, Enum):
    """Known values. Newer values are returned as plain strings."""

    UP = "UP"
    DOWN = "DOWN"
    UNKNOWN = "UNKNOWN"


class PortPoEOverview(Model):
    """PortPoEOverview object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        enabled: bool,
        standard: PortPoEOverviewStandard | str,
        state: PortPoEOverviewState | str,
        type: PortPoEOverviewType | str,
    ) -> None:
        super().__init__(
            {
                "enabled": enabled,
                "standard": standard,
                "state": state,
                "type": type,
            }
        )

    @property
    def enabled(self) -> bool:
        return self._required("enabled")

    @property
    def standard(self) -> PortPoEOverviewStandard | str:
        return self._required("standard", open_enum(PortPoEOverviewStandard))

    @property
    def state(self) -> PortPoEOverviewState | str:
        return self._required("state", open_enum(PortPoEOverviewState))

    @property
    def type(self) -> PortPoEOverviewType | str:
        return self._required("type", open_enum(PortPoEOverviewType))


class PortPoEOverviewStandard(str, Enum):
    """Known values. Newer values are returned as plain strings."""

    N802_3AF = "802.3af"
    N802_3AT = "802.3at"
    N802_3BT = "802.3bt"


class PortPoEOverviewState(str, Enum):
    """Known values. Newer values are returned as plain strings."""

    UP = "UP"
    DOWN = "DOWN"
    LIMITED = "LIMITED"
    UNKNOWN = "UNKNOWN"


class PortPoEOverviewType(str, Enum):
    """Known values. Newer values are returned as plain strings."""

    N1 = "1"
    N2 = "2"
    N3 = "3"
    N4 = "4"


class PortPoEPowerCycleRequest(Model):
    """PortPoEPowerCycleRequest object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        action: str = "POWER_CYCLE",
    ) -> None:
        super().__init__(
            {
                "action": action,
            }
        )

    @property
    def action(self) -> str:
        return self._required("action")


class PortTrafficMatchingList(Model):
    """PortTrafficMatchingList object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        id: str,
        items: list[PortMatching],
        name: str,
        type: str = "PORTS",
    ) -> None:
        super().__init__(
            {
                "id": id,
                "items": items,
                "name": name,
                "type": type,
            }
        )

    @property
    def id(self) -> str:
        return self._required("id")

    @property
    def items(self) -> list[PortMatching]:
        return self._required("items", list_of(decode_port_matching))

    @property
    def name(self) -> str:
        return self._required("name")

    @property
    def type(self) -> str:
        return self._required("type")


class PortTrafficMatchingListCreateUpdate(Model):
    """PortTrafficMatchingListCreateUpdate object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        items: list[PortMatching],
        name: str,
        type: str = "PORTS",
    ) -> None:
        super().__init__(
            {
                "items": items,
                "name": name,
                "type": type,
            }
        )

    @property
    def items(self) -> list[PortMatching]:
        return self._required("items", list_of(decode_port_matching))

    @property
    def name(self) -> str:
        return self._required("name")

    @property
    def type(self) -> str:
        return self._required("type")


class PptpServerOverview(Model):
    """PptpServerOverview object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        enabled: bool,
        id: str,
        metadata: UserDefinedOrDerivedEntityMetadata,
        name: str,
        type: str = "PPTP",
    ) -> None:
        super().__init__(
            {
                "enabled": enabled,
                "id": id,
                "metadata": metadata,
                "name": name,
                "type": type,
            }
        )

    @property
    def enabled(self) -> bool:
        return self._required("enabled")

    @property
    def id(self) -> str:
        return self._required("id")

    @property
    def metadata(self) -> UserDefinedOrDerivedEntityMetadata:
        return self._required("metadata", decode_user_defined_or_derived_entity_metadata)

    @property
    def name(self) -> str:
        return self._required("name")

    @property
    def type(self) -> str:
        return self._required("type")


class PrefixDelegationIpv6Configuration(Model):
    """PrefixDelegationIpv6Configuration object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        client_address_assignment: Ipv6ClientAddressAssignment,
        prefix_delegation_wan_interface_id: str,
        additional_host_ip_subnets: list[str] | Unset = UNSET,
        dns_server_ip_addresses_override: list[str] | Unset = UNSET,
        interface_type: str = "PREFIX_DELEGATION",
        router_advertisement: RouterAdvertisementConfiguration | Unset = UNSET,
    ) -> None:
        super().__init__(
            {
                "additionalHostIpSubnets": additional_host_ip_subnets,
                "clientAddressAssignment": client_address_assignment,
                "dnsServerIpAddressesOverride": dns_server_ip_addresses_override,
                "interfaceType": interface_type,
                "prefixDelegationWanInterfaceId": prefix_delegation_wan_interface_id,
                "routerAdvertisement": router_advertisement,
            }
        )

    @property
    def additional_host_ip_subnets(self) -> list[str] | None:
        return self._optional("additionalHostIpSubnets")

    @property
    def client_address_assignment(self) -> Ipv6ClientAddressAssignment:
        return self._required("clientAddressAssignment", Ipv6ClientAddressAssignment.from_raw)

    @property
    def dns_server_ip_addresses_override(self) -> list[str] | None:
        return self._optional("dnsServerIpAddressesOverride")

    @property
    def interface_type(self) -> str:
        return self._required("interfaceType")

    @property
    def prefix_delegation_wan_interface_id(self) -> str:
        return self._required("prefixDelegationWanInterfaceId")

    @property
    def router_advertisement(self) -> RouterAdvertisementConfiguration | None:
        return self._optional("routerAdvertisement", RouterAdvertisementConfiguration.from_raw)


class PxeConfiguration(Model):
    """PxeConfiguration object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        filename: str,
        server_ip_address: str,
    ) -> None:
        super().__init__(
            {
                "filename": filename,
                "serverIpAddress": server_ip_address,
            }
        )

    @property
    def filename(self) -> str:
        return self._required("filename")

    @property
    def server_ip_address(self) -> str:
        return self._required("serverIpAddress")


class RadiusProfileOverview(Model):
    """RadiusProfileOverview object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        id: str,
        metadata: UserOrSystemDefinedOrDerivedEntityMetadata,
        name: str,
    ) -> None:
        super().__init__(
            {
                "id": id,
                "metadata": metadata,
                "name": name,
            }
        )

    @property
    def id(self) -> str:
        return self._required("id")

    @property
    def metadata(self) -> UserOrSystemDefinedOrDerivedEntityMetadata:
        return self._required("metadata", decode_user_or_system_defined_or_derived_entity_metadata)

    @property
    def name(self) -> str:
        return self._required("name")


class RadiusProfileOverviewPage(Model):
    """RadiusProfileOverviewPage object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        count: int,
        data: list[RadiusProfileOverview],
        limit: int,
        offset: int,
        total_count: int,
    ) -> None:
        super().__init__(
            {
                "count": count,
                "data": data,
                "limit": limit,
                "offset": offset,
                "totalCount": total_count,
            }
        )

    @property
    def count(self) -> int:
        return self._required("count")

    @property
    def data(self) -> list[RadiusProfileOverview]:
        return self._required("data", list_of(RadiusProfileOverview.from_raw))

    @property
    def limit(self) -> int:
        return self._required("limit")

    @property
    def offset(self) -> int:
        return self._required("offset")

    @property
    def total_count(self) -> int:
        return self._required("totalCount")


class RouterAdvertisementConfiguration(Model):
    """RouterAdvertisementConfiguration object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        priority: RouterAdvertisementConfigurationPriority | str,
    ) -> None:
        super().__init__(
            {
                "priority": priority,
            }
        )

    @property
    def priority(self) -> RouterAdvertisementConfigurationPriority | str:
        return self._required("priority", open_enum(RouterAdvertisementConfigurationPriority))


class RouterAdvertisementConfigurationPriority(str, Enum):
    """Known values. Newer values are returned as plain strings."""

    LOW = "LOW"
    MEDIUM = "MEDIUM"
    HIGH = "HIGH"


class SingleIpAddressSelector(Model):
    """SingleIpAddressSelector object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        value: str,
        type: str = "IP_ADDRESS",
    ) -> None:
        super().__init__(
            {
                "type": type,
                "value": value,
            }
        )

    @property
    def type(self) -> str:
        return self._required("type")

    @property
    def value(self) -> str:
        return self._required("value")


class SiteOverview(Model):
    """SiteOverview object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        id: str,
        internal_reference: str,
        name: str,
    ) -> None:
        super().__init__(
            {
                "id": id,
                "internalReference": internal_reference,
                "name": name,
            }
        )

    @property
    def id(self) -> str:
        return self._required("id")

    @property
    def internal_reference(self) -> str:
        return self._required("internalReference")

    @property
    def name(self) -> str:
        return self._required("name")


class SiteOverviewPage(Model):
    """SiteOverviewPage object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        count: int,
        data: list[SiteOverview],
        limit: int,
        offset: int,
        total_count: int,
    ) -> None:
        super().__init__(
            {
                "count": count,
                "data": data,
                "limit": limit,
                "offset": offset,
                "totalCount": total_count,
            }
        )

    @property
    def count(self) -> int:
        return self._required("count")

    @property
    def data(self) -> list[SiteOverview]:
        return self._required("data", list_of(SiteOverview.from_raw))

    @property
    def limit(self) -> int:
        return self._required("limit")

    @property
    def offset(self) -> int:
        return self._required("offset")

    @property
    def total_count(self) -> int:
        return self._required("totalCount")


class SiteToSiteIpsecTunnelOverview(Model):
    """SiteToSiteIpsecTunnelOverview object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        id: str,
        metadata: SiteToSiteVpnTunnelMetadata,
        name: str,
        type: str = "IPSEC",
    ) -> None:
        super().__init__(
            {
                "id": id,
                "metadata": metadata,
                "name": name,
                "type": type,
            }
        )

    @property
    def id(self) -> str:
        return self._required("id")

    @property
    def metadata(self) -> SiteToSiteVpnTunnelMetadata:
        return self._required("metadata", decode_site_to_site_vpn_tunnel_metadata)

    @property
    def name(self) -> str:
        return self._required("name")

    @property
    def type(self) -> str:
        return self._required("type")


class SiteToSiteOpenVpnTunnelOverview(Model):
    """SiteToSiteOpenVpnTunnelOverview object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        id: str,
        metadata: SiteToSiteVpnTunnelMetadata,
        name: str,
        type: str = "OPENVPN",
    ) -> None:
        super().__init__(
            {
                "id": id,
                "metadata": metadata,
                "name": name,
                "type": type,
            }
        )

    @property
    def id(self) -> str:
        return self._required("id")

    @property
    def metadata(self) -> SiteToSiteVpnTunnelMetadata:
        return self._required("metadata", decode_site_to_site_vpn_tunnel_metadata)

    @property
    def name(self) -> str:
        return self._required("name")

    @property
    def type(self) -> str:
        return self._required("type")


def decode_site_to_site_vpn_tunnel_metadata(raw: Any) -> SiteToSiteVpnTunnelMetadata:
    return decode_variant(
        raw,
        "origin",
        {"DERIVED": IntegrationDerivedSiteToSiteTunnelMetadata, "USER_DEFINED": UserDefinedEntityMetadata},
    )


def decode_site_to_site_vpn_tunnel_overview(raw: Any) -> SiteToSiteVpnTunnelOverview:
    return decode_variant(
        raw,
        "type",
        {
            "IPSEC": SiteToSiteIpsecTunnelOverview,
            "OPENVPN": SiteToSiteOpenVpnTunnelOverview,
            "WIREGUARD": SiteToSiteWireguardTunnelOverview,
        },
    )


class SiteToSiteVpnTunnelOverviewPage(Model):
    """SiteToSiteVpnTunnelOverviewPage object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        count: int,
        data: list[SiteToSiteVpnTunnelOverview],
        limit: int,
        offset: int,
        total_count: int,
    ) -> None:
        super().__init__(
            {
                "count": count,
                "data": data,
                "limit": limit,
                "offset": offset,
                "totalCount": total_count,
            }
        )

    @property
    def count(self) -> int:
        return self._required("count")

    @property
    def data(self) -> list[SiteToSiteVpnTunnelOverview]:
        return self._required("data", list_of(decode_site_to_site_vpn_tunnel_overview))

    @property
    def limit(self) -> int:
        return self._required("limit")

    @property
    def offset(self) -> int:
        return self._required("offset")

    @property
    def total_count(self) -> int:
        return self._required("totalCount")


class SiteToSiteWireguardTunnelOverview(Model):
    """SiteToSiteWireguardTunnelOverview object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        id: str,
        metadata: SiteToSiteVpnTunnelMetadata,
        name: str,
        type: str = "WIREGUARD",
    ) -> None:
        super().__init__(
            {
                "id": id,
                "metadata": metadata,
                "name": name,
                "type": type,
            }
        )

    @property
    def id(self) -> str:
        return self._required("id")

    @property
    def metadata(self) -> SiteToSiteVpnTunnelMetadata:
        return self._required("metadata", decode_site_to_site_vpn_tunnel_metadata)

    @property
    def name(self) -> str:
        return self._required("name")

    @property
    def type(self) -> str:
        return self._required("type")


class StandardWifiBroadcastCreateUpdate(Model):
    """StandardWifiBroadcastCreateUpdate object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        advertise_device_name: bool,
        arp_proxy_enabled: bool,
        broadcasting_frequencies_g_hz: list[float],
        bss_transition_enabled: bool,
        channel2_g_locked_to6: bool,
        client_isolation_enabled: bool,
        dtim_period2_g_locked_to3: bool,
        enabled: bool,
        hide_name: bool,
        multicast_to_unicast_conversion_enabled: bool,
        name: str,
        security_configuration: WifiSecurityConfigurationDetailObject,
        uapsd_enabled: bool,
        band_steering_enabled: bool | Unset = UNSET,
        basic_data_rate_kbps_by_frequency_g_hz: WifiBasicDataRateConfiguration | Unset = UNSET,
        blackout_schedule_configuration: IntegrationBlackoutScheduleConfiguration | Unset = UNSET,
        broadcasting_device_filter: BroadcastingDeviceFilter | Unset = UNSET,
        client_filtering_policy: WifiClientFilteringPolicy | Unset = UNSET,
        dns_assistance_configuration: DnsAssistanceConfiguration | Unset = UNSET,
        dtim_period_by_frequency_g_hz_override: WifiDtimPeriodConfiguration | Unset = UNSET,
        handoff_suggestions_configuration: WifiHandoffSuggestionsConfiguration | Unset = UNSET,
        hotspot_configuration: WifiHotspotConfiguration | Unset = UNSET,
        mdns_proxy_configuration: MDnsFilteringConfiguration | Unset = UNSET,
        mlo_enabled: bool | Unset = UNSET,
        multicast_filtering_policy: MulticastFilteringPolicy | Unset = UNSET,
        network: WifiNetworkReference | Unset = UNSET,
        type: str = "STANDARD",
    ) -> None:
        super().__init__(
            {
                "advertiseDeviceName": advertise_device_name,
                "arpProxyEnabled": arp_proxy_enabled,
                "bandSteeringEnabled": band_steering_enabled,
                "basicDataRateKbpsByFrequencyGHz": basic_data_rate_kbps_by_frequency_g_hz,
                "blackoutScheduleConfiguration": blackout_schedule_configuration,
                "broadcastingDeviceFilter": broadcasting_device_filter,
                "broadcastingFrequenciesGHz": broadcasting_frequencies_g_hz,
                "bssTransitionEnabled": bss_transition_enabled,
                "channel2gLockedTo6": channel2_g_locked_to6,
                "clientFilteringPolicy": client_filtering_policy,
                "clientIsolationEnabled": client_isolation_enabled,
                "dnsAssistanceConfiguration": dns_assistance_configuration,
                "dtimPeriod2gLockedTo3": dtim_period2_g_locked_to3,
                "dtimPeriodByFrequencyGHzOverride": dtim_period_by_frequency_g_hz_override,
                "enabled": enabled,
                "handoffSuggestionsConfiguration": handoff_suggestions_configuration,
                "hideName": hide_name,
                "hotspotConfiguration": hotspot_configuration,
                "mdnsProxyConfiguration": mdns_proxy_configuration,
                "mloEnabled": mlo_enabled,
                "multicastFilteringPolicy": multicast_filtering_policy,
                "multicastToUnicastConversionEnabled": multicast_to_unicast_conversion_enabled,
                "name": name,
                "network": network,
                "securityConfiguration": security_configuration,
                "type": type,
                "uapsdEnabled": uapsd_enabled,
            }
        )

    @property
    def advertise_device_name(self) -> bool:
        return self._required("advertiseDeviceName")

    @property
    def arp_proxy_enabled(self) -> bool:
        return self._required("arpProxyEnabled")

    @property
    def band_steering_enabled(self) -> bool | None:
        return self._optional("bandSteeringEnabled")

    @property
    def basic_data_rate_kbps_by_frequency_g_hz(self) -> WifiBasicDataRateConfiguration | None:
        return self._optional("basicDataRateKbpsByFrequencyGHz", WifiBasicDataRateConfiguration.from_raw)

    @property
    def blackout_schedule_configuration(self) -> IntegrationBlackoutScheduleConfiguration | None:
        return self._optional("blackoutScheduleConfiguration", IntegrationBlackoutScheduleConfiguration.from_raw)

    @property
    def broadcasting_device_filter(self) -> BroadcastingDeviceFilter | None:
        return self._optional("broadcastingDeviceFilter", decode_broadcasting_device_filter)

    @property
    def broadcasting_frequencies_g_hz(self) -> list[float]:
        return self._required("broadcastingFrequenciesGHz")

    @property
    def bss_transition_enabled(self) -> bool:
        return self._required("bssTransitionEnabled")

    @property
    def channel2_g_locked_to6(self) -> bool:
        return self._required("channel2gLockedTo6")

    @property
    def client_filtering_policy(self) -> WifiClientFilteringPolicy | None:
        return self._optional("clientFilteringPolicy", WifiClientFilteringPolicy.from_raw)

    @property
    def client_isolation_enabled(self) -> bool:
        return self._required("clientIsolationEnabled")

    @property
    def dns_assistance_configuration(self) -> DnsAssistanceConfiguration | None:
        return self._optional("dnsAssistanceConfiguration", decode_dns_assistance_configuration)

    @property
    def dtim_period2_g_locked_to3(self) -> bool:
        return self._required("dtimPeriod2gLockedTo3")

    @property
    def dtim_period_by_frequency_g_hz_override(self) -> WifiDtimPeriodConfiguration | None:
        return self._optional("dtimPeriodByFrequencyGHzOverride", WifiDtimPeriodConfiguration.from_raw)

    @property
    def enabled(self) -> bool:
        return self._required("enabled")

    @property
    def handoff_suggestions_configuration(self) -> WifiHandoffSuggestionsConfiguration | None:
        return self._optional("handoffSuggestionsConfiguration", WifiHandoffSuggestionsConfiguration.from_raw)

    @property
    def hide_name(self) -> bool:
        return self._required("hideName")

    @property
    def hotspot_configuration(self) -> WifiHotspotConfiguration | None:
        return self._optional("hotspotConfiguration", decode_wifi_hotspot_configuration)

    @property
    def mdns_proxy_configuration(self) -> MDnsFilteringConfiguration | None:
        return self._optional("mdnsProxyConfiguration", decode_m_dns_filtering_configuration)

    @property
    def mlo_enabled(self) -> bool | None:
        return self._optional("mloEnabled")

    @property
    def multicast_filtering_policy(self) -> MulticastFilteringPolicy | None:
        return self._optional("multicastFilteringPolicy", decode_multicast_filtering_policy)

    @property
    def multicast_to_unicast_conversion_enabled(self) -> bool:
        return self._required("multicastToUnicastConversionEnabled")

    @property
    def name(self) -> str:
        return self._required("name")

    @property
    def network(self) -> WifiNetworkReference | None:
        return self._optional("network", decode_wifi_network_reference)

    @property
    def security_configuration(self) -> WifiSecurityConfigurationDetailObject:
        return self._required("securityConfiguration", decode_wifi_security_configuration_detail_object)

    @property
    def type(self) -> str:
        return self._required("type")

    @property
    def uapsd_enabled(self) -> bool:
        return self._required("uapsdEnabled")


class StandardWifiBroadcastDetail(Model):
    """StandardWifiBroadcastDetail object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        advertise_device_name: bool,
        arp_proxy_enabled: bool,
        broadcasting_frequencies_g_hz: list[float],
        bss_transition_enabled: bool,
        channel2_g_locked_to6: bool,
        client_isolation_enabled: bool,
        dtim_period2_g_locked_to3: bool,
        enabled: bool,
        hide_name: bool,
        id: str,
        metadata: UserOrDerivedOrOrchestratedEntityMetadata,
        multicast_to_unicast_conversion_enabled: bool,
        name: str,
        security_configuration: WifiSecurityConfigurationDetailObject,
        uapsd_enabled: bool,
        band_steering_enabled: bool | Unset = UNSET,
        basic_data_rate_kbps_by_frequency_g_hz: WifiBasicDataRateConfiguration | Unset = UNSET,
        blackout_schedule_configuration: IntegrationBlackoutScheduleConfiguration | Unset = UNSET,
        broadcasting_device_filter: BroadcastingDeviceFilter | Unset = UNSET,
        client_filtering_policy: WifiClientFilteringPolicy | Unset = UNSET,
        dns_assistance_configuration: DnsAssistanceConfiguration | Unset = UNSET,
        dtim_period_by_frequency_g_hz_override: WifiDtimPeriodConfiguration | Unset = UNSET,
        handoff_suggestions_configuration: WifiHandoffSuggestionsConfiguration | Unset = UNSET,
        hotspot_configuration: WifiHotspotConfiguration | Unset = UNSET,
        mdns_proxy_configuration: MDnsFilteringConfiguration | Unset = UNSET,
        mlo_enabled: bool | Unset = UNSET,
        multicast_filtering_policy: MulticastFilteringPolicy | Unset = UNSET,
        network: WifiNetworkReference | Unset = UNSET,
        type: str = "STANDARD",
    ) -> None:
        super().__init__(
            {
                "advertiseDeviceName": advertise_device_name,
                "arpProxyEnabled": arp_proxy_enabled,
                "bandSteeringEnabled": band_steering_enabled,
                "basicDataRateKbpsByFrequencyGHz": basic_data_rate_kbps_by_frequency_g_hz,
                "blackoutScheduleConfiguration": blackout_schedule_configuration,
                "broadcastingDeviceFilter": broadcasting_device_filter,
                "broadcastingFrequenciesGHz": broadcasting_frequencies_g_hz,
                "bssTransitionEnabled": bss_transition_enabled,
                "channel2gLockedTo6": channel2_g_locked_to6,
                "clientFilteringPolicy": client_filtering_policy,
                "clientIsolationEnabled": client_isolation_enabled,
                "dnsAssistanceConfiguration": dns_assistance_configuration,
                "dtimPeriod2gLockedTo3": dtim_period2_g_locked_to3,
                "dtimPeriodByFrequencyGHzOverride": dtim_period_by_frequency_g_hz_override,
                "enabled": enabled,
                "handoffSuggestionsConfiguration": handoff_suggestions_configuration,
                "hideName": hide_name,
                "hotspotConfiguration": hotspot_configuration,
                "id": id,
                "mdnsProxyConfiguration": mdns_proxy_configuration,
                "metadata": metadata,
                "mloEnabled": mlo_enabled,
                "multicastFilteringPolicy": multicast_filtering_policy,
                "multicastToUnicastConversionEnabled": multicast_to_unicast_conversion_enabled,
                "name": name,
                "network": network,
                "securityConfiguration": security_configuration,
                "type": type,
                "uapsdEnabled": uapsd_enabled,
            }
        )

    @property
    def advertise_device_name(self) -> bool:
        return self._required("advertiseDeviceName")

    @property
    def arp_proxy_enabled(self) -> bool:
        return self._required("arpProxyEnabled")

    @property
    def band_steering_enabled(self) -> bool | None:
        return self._optional("bandSteeringEnabled")

    @property
    def basic_data_rate_kbps_by_frequency_g_hz(self) -> WifiBasicDataRateConfiguration | None:
        return self._optional("basicDataRateKbpsByFrequencyGHz", WifiBasicDataRateConfiguration.from_raw)

    @property
    def blackout_schedule_configuration(self) -> IntegrationBlackoutScheduleConfiguration | None:
        return self._optional("blackoutScheduleConfiguration", IntegrationBlackoutScheduleConfiguration.from_raw)

    @property
    def broadcasting_device_filter(self) -> BroadcastingDeviceFilter | None:
        return self._optional("broadcastingDeviceFilter", decode_broadcasting_device_filter)

    @property
    def broadcasting_frequencies_g_hz(self) -> list[float]:
        return self._required("broadcastingFrequenciesGHz")

    @property
    def bss_transition_enabled(self) -> bool:
        return self._required("bssTransitionEnabled")

    @property
    def channel2_g_locked_to6(self) -> bool:
        return self._required("channel2gLockedTo6")

    @property
    def client_filtering_policy(self) -> WifiClientFilteringPolicy | None:
        return self._optional("clientFilteringPolicy", WifiClientFilteringPolicy.from_raw)

    @property
    def client_isolation_enabled(self) -> bool:
        return self._required("clientIsolationEnabled")

    @property
    def dns_assistance_configuration(self) -> DnsAssistanceConfiguration | None:
        return self._optional("dnsAssistanceConfiguration", decode_dns_assistance_configuration)

    @property
    def dtim_period2_g_locked_to3(self) -> bool:
        return self._required("dtimPeriod2gLockedTo3")

    @property
    def dtim_period_by_frequency_g_hz_override(self) -> WifiDtimPeriodConfiguration | None:
        return self._optional("dtimPeriodByFrequencyGHzOverride", WifiDtimPeriodConfiguration.from_raw)

    @property
    def enabled(self) -> bool:
        return self._required("enabled")

    @property
    def handoff_suggestions_configuration(self) -> WifiHandoffSuggestionsConfiguration | None:
        return self._optional("handoffSuggestionsConfiguration", WifiHandoffSuggestionsConfiguration.from_raw)

    @property
    def hide_name(self) -> bool:
        return self._required("hideName")

    @property
    def hotspot_configuration(self) -> WifiHotspotConfiguration | None:
        return self._optional("hotspotConfiguration", decode_wifi_hotspot_configuration)

    @property
    def id(self) -> str:
        return self._required("id")

    @property
    def mdns_proxy_configuration(self) -> MDnsFilteringConfiguration | None:
        return self._optional("mdnsProxyConfiguration", decode_m_dns_filtering_configuration)

    @property
    def metadata(self) -> UserOrDerivedOrOrchestratedEntityMetadata:
        return self._required("metadata", decode_user_or_derived_or_orchestrated_entity_metadata)

    @property
    def mlo_enabled(self) -> bool | None:
        return self._optional("mloEnabled")

    @property
    def multicast_filtering_policy(self) -> MulticastFilteringPolicy | None:
        return self._optional("multicastFilteringPolicy", decode_multicast_filtering_policy)

    @property
    def multicast_to_unicast_conversion_enabled(self) -> bool:
        return self._required("multicastToUnicastConversionEnabled")

    @property
    def name(self) -> str:
        return self._required("name")

    @property
    def network(self) -> WifiNetworkReference | None:
        return self._optional("network", decode_wifi_network_reference)

    @property
    def security_configuration(self) -> WifiSecurityConfigurationDetailObject:
        return self._required("securityConfiguration", decode_wifi_security_configuration_detail_object)

    @property
    def type(self) -> str:
        return self._required("type")

    @property
    def uapsd_enabled(self) -> bool:
        return self._required("uapsdEnabled")


class StandardWifiBroadcastOverview(Model):
    """StandardWifiBroadcastOverview object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        broadcasting_frequencies_g_hz: list[float],
        enabled: bool,
        id: str,
        metadata: UserOrDerivedOrOrchestratedEntityMetadata,
        name: str,
        security_configuration: WifiSecurityConfigurationOverview,
        broadcasting_device_filter: BroadcastingDeviceFilter | Unset = UNSET,
        hotspot_configuration: WifiHotspotConfigurationOverview | Unset = UNSET,
        network: WifiNetworkReference | Unset = UNSET,
        type: str = "STANDARD",
    ) -> None:
        super().__init__(
            {
                "broadcastingDeviceFilter": broadcasting_device_filter,
                "broadcastingFrequenciesGHz": broadcasting_frequencies_g_hz,
                "enabled": enabled,
                "hotspotConfiguration": hotspot_configuration,
                "id": id,
                "metadata": metadata,
                "name": name,
                "network": network,
                "securityConfiguration": security_configuration,
                "type": type,
            }
        )

    @property
    def broadcasting_device_filter(self) -> BroadcastingDeviceFilter | None:
        return self._optional("broadcastingDeviceFilter", decode_broadcasting_device_filter)

    @property
    def broadcasting_frequencies_g_hz(self) -> list[float]:
        return self._required("broadcastingFrequenciesGHz")

    @property
    def enabled(self) -> bool:
        return self._required("enabled")

    @property
    def hotspot_configuration(self) -> WifiHotspotConfigurationOverview | None:
        return self._optional("hotspotConfiguration", WifiHotspotConfigurationOverview.from_raw)

    @property
    def id(self) -> str:
        return self._required("id")

    @property
    def metadata(self) -> UserOrDerivedOrOrchestratedEntityMetadata:
        return self._required("metadata", decode_user_or_derived_or_orchestrated_entity_metadata)

    @property
    def name(self) -> str:
        return self._required("name")

    @property
    def network(self) -> WifiNetworkReference | None:
        return self._optional("network", decode_wifi_network_reference)

    @property
    def security_configuration(self) -> WifiSecurityConfigurationOverview:
        return self._required("securityConfiguration", decode_wifi_security_configuration_overview)

    @property
    def type(self) -> str:
        return self._required("type")


class SubnetIpv4Matching(Model):
    """SubnetIpv4Matching object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        value: str,
        type: str = "SUBNET",
    ) -> None:
        super().__init__(
            {
                "type": type,
                "value": value,
            }
        )

    @property
    def type(self) -> str:
        return self._required("type")

    @property
    def value(self) -> str:
        return self._required("value")


class SubnetIpv6Matching(Model):
    """SubnetIpv6Matching object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        value: str,
        type: str = "SUBNET",
    ) -> None:
        super().__init__(
            {
                "type": type,
                "value": value,
            }
        )

    @property
    def type(self) -> str:
        return self._required("type")

    @property
    def value(self) -> str:
        return self._required("value")


class SwitchManagedIpv4Configuration(Model):
    """SwitchManagedIpv4Configuration object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        auto_scale_enabled: bool,
        host_ip_address: str,
        prefix_length: int,
        additional_host_ip_subnets: list[str] | Unset = UNSET,
        dhcp_configuration: SwitchManagedIpv4DhcpConfiguration | Unset = UNSET,
    ) -> None:
        super().__init__(
            {
                "additionalHostIpSubnets": additional_host_ip_subnets,
                "autoScaleEnabled": auto_scale_enabled,
                "dhcpConfiguration": dhcp_configuration,
                "hostIpAddress": host_ip_address,
                "prefixLength": prefix_length,
            }
        )

    @property
    def additional_host_ip_subnets(self) -> list[str] | None:
        return self._optional("additionalHostIpSubnets")

    @property
    def auto_scale_enabled(self) -> bool:
        return self._required("autoScaleEnabled")

    @property
    def dhcp_configuration(self) -> SwitchManagedIpv4DhcpConfiguration | None:
        return self._optional("dhcpConfiguration", decode_switch_managed_ipv4_dhcp_configuration)

    @property
    def host_ip_address(self) -> str:
        return self._required("hostIpAddress")

    @property
    def prefix_length(self) -> int:
        return self._required("prefixLength")


def decode_switch_managed_ipv4_dhcp_configuration(raw: Any) -> SwitchManagedIpv4DhcpConfiguration:
    return decode_variant(raw, "mode", {"RELAY": Ipv4DhcpRelayConfiguration, "SERVER": Ipv4DhcpServerConfiguration})


class SwitchManagedNetworkCreateUpdate(Model):
    """SwitchManagedNetworkCreateUpdate object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        cellular_backup_enabled: bool,
        device_id: str,
        enabled: bool,
        ipv4_configuration: SwitchManagedIpv4Configuration,
        isolation_enabled: bool,
        name: str,
        vlan_id: int,
        dhcp_guarding: NetworkDhcpGuarding | Unset = UNSET,
        management: str = "SWITCH",
    ) -> None:
        super().__init__(
            {
                "cellularBackupEnabled": cellular_backup_enabled,
                "deviceId": device_id,
                "dhcpGuarding": dhcp_guarding,
                "enabled": enabled,
                "ipv4Configuration": ipv4_configuration,
                "isolationEnabled": isolation_enabled,
                "management": management,
                "name": name,
                "vlanId": vlan_id,
            }
        )

    @property
    def cellular_backup_enabled(self) -> bool:
        return self._required("cellularBackupEnabled")

    @property
    def device_id(self) -> str:
        return self._required("deviceId")

    @property
    def dhcp_guarding(self) -> NetworkDhcpGuarding | None:
        return self._optional("dhcpGuarding", NetworkDhcpGuarding.from_raw)

    @property
    def enabled(self) -> bool:
        return self._required("enabled")

    @property
    def ipv4_configuration(self) -> SwitchManagedIpv4Configuration:
        return self._required("ipv4Configuration", SwitchManagedIpv4Configuration.from_raw)

    @property
    def isolation_enabled(self) -> bool:
        return self._required("isolationEnabled")

    @property
    def management(self) -> str:
        return self._required("management")

    @property
    def name(self) -> str:
        return self._required("name")

    @property
    def vlan_id(self) -> int:
        return self._required("vlanId")


class SwitchManagedNetworkDetails(Model):
    """SwitchManagedNetworkDetails object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        cellular_backup_enabled: bool,
        default: bool,
        device_id: str,
        enabled: bool,
        id: str,
        ipv4_configuration: SwitchManagedIpv4Configuration,
        isolation_enabled: bool,
        metadata: UserOrSystemDefinedOrOrchestratedEntityMetadata,
        name: str,
        vlan_id: int,
        dhcp_guarding: NetworkDhcpGuarding | Unset = UNSET,
        management: str = "SWITCH",
    ) -> None:
        super().__init__(
            {
                "cellularBackupEnabled": cellular_backup_enabled,
                "default": default,
                "deviceId": device_id,
                "dhcpGuarding": dhcp_guarding,
                "enabled": enabled,
                "id": id,
                "ipv4Configuration": ipv4_configuration,
                "isolationEnabled": isolation_enabled,
                "management": management,
                "metadata": metadata,
                "name": name,
                "vlanId": vlan_id,
            }
        )

    @property
    def cellular_backup_enabled(self) -> bool:
        return self._required("cellularBackupEnabled")

    @property
    def default(self) -> bool:
        return self._required("default")

    @property
    def device_id(self) -> str:
        return self._required("deviceId")

    @property
    def dhcp_guarding(self) -> NetworkDhcpGuarding | None:
        return self._optional("dhcpGuarding", NetworkDhcpGuarding.from_raw)

    @property
    def enabled(self) -> bool:
        return self._required("enabled")

    @property
    def id(self) -> str:
        return self._required("id")

    @property
    def ipv4_configuration(self) -> SwitchManagedIpv4Configuration:
        return self._required("ipv4Configuration", SwitchManagedIpv4Configuration.from_raw)

    @property
    def isolation_enabled(self) -> bool:
        return self._required("isolationEnabled")

    @property
    def management(self) -> str:
        return self._required("management")

    @property
    def metadata(self) -> UserOrSystemDefinedOrOrchestratedEntityMetadata:
        return self._required("metadata", decode_user_or_system_defined_or_orchestrated_entity_metadata)

    @property
    def name(self) -> str:
        return self._required("name")

    @property
    def vlan_id(self) -> int:
        return self._required("vlanId")


class SwitchManagedNetworkOverview(Model):
    """SwitchManagedNetworkOverview object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        default: bool,
        device_id: str,
        enabled: bool,
        id: str,
        metadata: UserOrSystemDefinedOrOrchestratedEntityMetadata,
        name: str,
        vlan_id: int,
        management: str = "SWITCH",
    ) -> None:
        super().__init__(
            {
                "default": default,
                "deviceId": device_id,
                "enabled": enabled,
                "id": id,
                "management": management,
                "metadata": metadata,
                "name": name,
                "vlanId": vlan_id,
            }
        )

    @property
    def default(self) -> bool:
        return self._required("default")

    @property
    def device_id(self) -> str:
        return self._required("deviceId")

    @property
    def enabled(self) -> bool:
        return self._required("enabled")

    @property
    def id(self) -> str:
        return self._required("id")

    @property
    def management(self) -> str:
        return self._required("management")

    @property
    def metadata(self) -> UserOrSystemDefinedOrOrchestratedEntityMetadata:
        return self._required("metadata", decode_user_or_system_defined_or_orchestrated_entity_metadata)

    @property
    def name(self) -> str:
        return self._required("name")

    @property
    def vlan_id(self) -> int:
        return self._required("vlanId")


class SwitchStack(Model):
    """SwitchStack object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        id: str,
        lags: list[SwitchStackLagLocal],
        metadata: UserDefinedEntityMetadata,
        name: str,
        units: list[SwitchStackUnit],
        device_id: str | Unset = UNSET,
    ) -> None:
        super().__init__(
            {
                "deviceId": device_id,
                "id": id,
                "lags": lags,
                "metadata": metadata,
                "name": name,
                "units": units,
            }
        )

    @property
    def device_id(self) -> str | None:
        return self._optional("deviceId")

    @property
    def id(self) -> str:
        return self._required("id")

    @property
    def lags(self) -> list[SwitchStackLagLocal]:
        return self._required("lags", list_of(SwitchStackLagLocal.from_raw))

    @property
    def metadata(self) -> UserDefinedEntityMetadata:
        return self._required("metadata", UserDefinedEntityMetadata.from_raw)

    @property
    def name(self) -> str:
        return self._required("name")

    @property
    def units(self) -> list[SwitchStackUnit]:
        return self._required("units", list_of(SwitchStackUnit.from_raw))


class SwitchStackDtoPage(Model):
    """SwitchStackDtoPage object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        count: int,
        data: list[SwitchStack],
        limit: int,
        offset: int,
        total_count: int,
    ) -> None:
        super().__init__(
            {
                "count": count,
                "data": data,
                "limit": limit,
                "offset": offset,
                "totalCount": total_count,
            }
        )

    @property
    def count(self) -> int:
        return self._required("count")

    @property
    def data(self) -> list[SwitchStack]:
        return self._required("data", list_of(SwitchStack.from_raw))

    @property
    def limit(self) -> int:
        return self._required("limit")

    @property
    def offset(self) -> int:
        return self._required("offset")

    @property
    def total_count(self) -> int:
        return self._required("totalCount")


class SwitchStackLagGlobal(Model):
    """SwitchStackLagGlobal object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        id: str,
        members: list[SwitchStackLagMember],
        metadata: UserDefinedEntityMetadata,
        switch_stack_id: str,
        type: str = "SWITCH_STACK",
    ) -> None:
        super().__init__(
            {
                "id": id,
                "members": members,
                "metadata": metadata,
                "switchStackId": switch_stack_id,
                "type": type,
            }
        )

    @property
    def id(self) -> str:
        return self._required("id")

    @property
    def members(self) -> list[SwitchStackLagMember]:
        return self._required("members", list_of(SwitchStackLagMember.from_raw))

    @property
    def metadata(self) -> UserDefinedEntityMetadata:
        return self._required("metadata", UserDefinedEntityMetadata.from_raw)

    @property
    def switch_stack_id(self) -> str:
        return self._required("switchStackId")

    @property
    def type(self) -> str:
        return self._required("type")


class SwitchStackLagLocal(Model):
    """SwitchStackLagLocal object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        id: str,
        members: list[SwitchStackLagMember],
        metadata: UserDefinedEntityMetadata,
    ) -> None:
        super().__init__(
            {
                "id": id,
                "members": members,
                "metadata": metadata,
            }
        )

    @property
    def id(self) -> str:
        return self._required("id")

    @property
    def members(self) -> list[SwitchStackLagMember]:
        return self._required("members", list_of(SwitchStackLagMember.from_raw))

    @property
    def metadata(self) -> UserDefinedEntityMetadata:
        return self._required("metadata", UserDefinedEntityMetadata.from_raw)


class SwitchStackLagMember(Model):
    """SwitchStackLagMember object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        port_idxs: list[int],
        unit_id: int,
        unit_mac_address: str,
    ) -> None:
        super().__init__(
            {
                "portIdxs": port_idxs,
                "unitId": unit_id,
                "unitMacAddress": unit_mac_address,
            }
        )

    @property
    def port_idxs(self) -> list[int]:
        return self._required("portIdxs")

    @property
    def unit_id(self) -> int:
        return self._required("unitId")

    @property
    def unit_mac_address(self) -> str:
        return self._required("unitMacAddress")


class SwitchStackUnit(Model):
    """SwitchStackUnit object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        id: int,
        mac_address: str,
        order: int | Unset = UNSET,
        role: SwitchStackUnitRole | str | Unset = UNSET,
    ) -> None:
        super().__init__(
            {
                "id": id,
                "macAddress": mac_address,
                "order": order,
                "role": role,
            }
        )

    @property
    def id(self) -> int:
        return self._required("id")

    @property
    def mac_address(self) -> str:
        return self._required("macAddress")

    @property
    def order(self) -> int | None:
        return self._optional("order")

    @property
    def role(self) -> SwitchStackUnitRole | str | None:
        return self._optional("role", open_enum(SwitchStackUnitRole))


class SwitchStackUnitRole(str, Enum):
    """Known values. Newer values are returned as plain strings."""

    ACTIVE_CONTROLLER = "ACTIVE_CONTROLLER"
    BACKUP_CONTROLLER = "BACKUP_CONTROLLER"
    MEMBER = "MEMBER"


class SwitchingFeatureOverview(Model):
    """SwitchingFeatureOverview object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        lags: list[LocalLagLocal],
    ) -> None:
        super().__init__(
            {
                "lags": lags,
            }
        )

    @property
    def lags(self) -> list[LocalLagLocal]:
        return self._required("lags", list_of(LocalLagLocal.from_raw))


class SystemDefinedEntityMetadata(Model):
    """SystemDefinedEntityMetadata object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        origin: str = "SYSTEM_DEFINED",
    ) -> None:
        super().__init__(
            {
                "origin": origin,
            }
        )

    @property
    def origin(self) -> str:
        return self._required("origin")


def decode_teleport_client_access_details(raw: Any) -> TeleportClientAccessDetails:
    return decode_variant(raw, "type", {"DEFAULT": DefaultClientAccessDetails})


def decode_teleport_client_access_overview(raw: Any) -> TeleportClientAccessOverview:
    return decode_variant(raw, "type", {"DEFAULT": DefaultClientAccessOverview})


class TeleportClientConnectionDetails(Model):
    """TeleportClientConnectionDetails object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        access: TeleportClientAccessDetails,
        id: str,
        name: str,
        connected_at: str | Unset = UNSET,
        ip_address: str | Unset = UNSET,
    ) -> None:
        super().__init__(
            {
                "access": access,
                "connectedAt": connected_at,
                "id": id,
                "ipAddress": ip_address,
                "name": name,
            }
        )

    @property
    def access(self) -> TeleportClientAccessDetails:
        return self._required("access", decode_teleport_client_access_details)

    @property
    def connected_at(self) -> str | None:
        return self._optional("connectedAt")

    @property
    def id(self) -> str:
        return self._required("id")

    @property
    def ip_address(self) -> str | None:
        return self._optional("ipAddress")

    @property
    def name(self) -> str:
        return self._required("name")


class TeleportClientConnectionOverview(Model):
    """TeleportClientConnectionOverview object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        access: TeleportClientAccessOverview,
        id: str,
        name: str,
        connected_at: str | Unset = UNSET,
        ip_address: str | Unset = UNSET,
        type: str = "TELEPORT",
    ) -> None:
        super().__init__(
            {
                "access": access,
                "connectedAt": connected_at,
                "id": id,
                "ipAddress": ip_address,
                "name": name,
                "type": type,
            }
        )

    @property
    def access(self) -> TeleportClientAccessOverview:
        return self._required("access", decode_teleport_client_access_overview)

    @property
    def connected_at(self) -> str | None:
        return self._optional("connectedAt")

    @property
    def id(self) -> str:
        return self._required("id")

    @property
    def ip_address(self) -> str | None:
        return self._optional("ipAddress")

    @property
    def name(self) -> str:
        return self._required("name")

    @property
    def type(self) -> str:
        return self._required("type")


def decode_traffic_matching_list(raw: Any) -> TrafficMatchingList:
    return decode_variant(
        raw,
        "type",
        {
            "IPV4_ADDRESSES": IpV4TrafficMatchingList,
            "IPV6_ADDRESSES": IpV6TrafficMatchingList,
            "PORTS": PortTrafficMatchingList,
        },
    )


class TrafficMatchingListsPage(Model):
    """TrafficMatchingListsPage object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        count: int,
        data: list[TrafficMatchingList],
        limit: int,
        offset: int,
        total_count: int,
    ) -> None:
        super().__init__(
            {
                "count": count,
                "data": data,
                "limit": limit,
                "offset": offset,
                "totalCount": total_count,
            }
        )

    @property
    def count(self) -> int:
        return self._required("count")

    @property
    def data(self) -> list[TrafficMatchingList]:
        return self._required("data", list_of(decode_traffic_matching_list))

    @property
    def limit(self) -> int:
        return self._required("limit")

    @property
    def offset(self) -> int:
        return self._required("offset")

    @property
    def total_count(self) -> int:
        return self._required("totalCount")


class UidVpnServerOverview(Model):
    """UidVpnServerOverview object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        enabled: bool,
        id: str,
        metadata: UserDefinedOrDerivedEntityMetadata,
        name: str,
        type: str = "UID",
    ) -> None:
        super().__init__(
            {
                "enabled": enabled,
                "id": id,
                "metadata": metadata,
                "name": name,
                "type": type,
            }
        )

    @property
    def enabled(self) -> bool:
        return self._required("enabled")

    @property
    def id(self) -> str:
        return self._required("id")

    @property
    def metadata(self) -> UserDefinedOrDerivedEntityMetadata:
        return self._required("metadata", decode_user_defined_or_derived_entity_metadata)

    @property
    def name(self) -> str:
        return self._required("name")

    @property
    def type(self) -> str:
        return self._required("type")


class UnmanagedNetworkCreateUpdate(Model):
    """UnmanagedNetworkCreateUpdate object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        enabled: bool,
        name: str,
        vlan_id: int,
        dhcp_guarding: NetworkDhcpGuarding | Unset = UNSET,
        management: str = "UNMANAGED",
    ) -> None:
        super().__init__(
            {
                "dhcpGuarding": dhcp_guarding,
                "enabled": enabled,
                "management": management,
                "name": name,
                "vlanId": vlan_id,
            }
        )

    @property
    def dhcp_guarding(self) -> NetworkDhcpGuarding | None:
        return self._optional("dhcpGuarding", NetworkDhcpGuarding.from_raw)

    @property
    def enabled(self) -> bool:
        return self._required("enabled")

    @property
    def management(self) -> str:
        return self._required("management")

    @property
    def name(self) -> str:
        return self._required("name")

    @property
    def vlan_id(self) -> int:
        return self._required("vlanId")


class UnmanagedNetworkDetails(Model):
    """UnmanagedNetworkDetails object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        default: bool,
        enabled: bool,
        id: str,
        metadata: UserOrSystemDefinedOrOrchestratedEntityMetadata,
        name: str,
        vlan_id: int,
        dhcp_guarding: NetworkDhcpGuarding | Unset = UNSET,
        management: str = "UNMANAGED",
    ) -> None:
        super().__init__(
            {
                "default": default,
                "dhcpGuarding": dhcp_guarding,
                "enabled": enabled,
                "id": id,
                "management": management,
                "metadata": metadata,
                "name": name,
                "vlanId": vlan_id,
            }
        )

    @property
    def default(self) -> bool:
        return self._required("default")

    @property
    def dhcp_guarding(self) -> NetworkDhcpGuarding | None:
        return self._optional("dhcpGuarding", NetworkDhcpGuarding.from_raw)

    @property
    def enabled(self) -> bool:
        return self._required("enabled")

    @property
    def id(self) -> str:
        return self._required("id")

    @property
    def management(self) -> str:
        return self._required("management")

    @property
    def metadata(self) -> UserOrSystemDefinedOrOrchestratedEntityMetadata:
        return self._required("metadata", decode_user_or_system_defined_or_orchestrated_entity_metadata)

    @property
    def name(self) -> str:
        return self._required("name")

    @property
    def vlan_id(self) -> int:
        return self._required("vlanId")


class UnmanagedNetworkOverview(Model):
    """UnmanagedNetworkOverview object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        default: bool,
        enabled: bool,
        id: str,
        metadata: UserOrSystemDefinedOrOrchestratedEntityMetadata,
        name: str,
        vlan_id: int,
        management: str = "UNMANAGED",
    ) -> None:
        super().__init__(
            {
                "default": default,
                "enabled": enabled,
                "id": id,
                "management": management,
                "metadata": metadata,
                "name": name,
                "vlanId": vlan_id,
            }
        )

    @property
    def default(self) -> bool:
        return self._required("default")

    @property
    def enabled(self) -> bool:
        return self._required("enabled")

    @property
    def id(self) -> str:
        return self._required("id")

    @property
    def management(self) -> str:
        return self._required("management")

    @property
    def metadata(self) -> UserOrSystemDefinedOrOrchestratedEntityMetadata:
        return self._required("metadata", decode_user_or_system_defined_or_orchestrated_entity_metadata)

    @property
    def name(self) -> str:
        return self._required("name")

    @property
    def vlan_id(self) -> int:
        return self._required("vlanId")


class UserDefinedEntityMetadata(Model):
    """UserDefinedEntityMetadata object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        origin: str = "USER_DEFINED",
    ) -> None:
        super().__init__(
            {
                "origin": origin,
            }
        )

    @property
    def origin(self) -> str:
        return self._required("origin")


def decode_user_defined_or_derived_entity_metadata(raw: Any) -> UserDefinedOrDerivedEntityMetadata:
    return decode_variant(raw, "origin", {"DERIVED": DerivedEntityMetadata, "USER_DEFINED": UserDefinedEntityMetadata})


def decode_user_or_derived_or_orchestrated_entity_metadata(raw: Any) -> UserOrDerivedOrOrchestratedEntityMetadata:
    return decode_variant(
        raw,
        "origin",
        {
            "DERIVED": DerivedEntityMetadata,
            "ORCHESTRATED": OrchestratedEntityMetadata,
            "USER_DEFINED": UserDefinedEntityMetadata,
        },
    )


def decode_user_or_orchestrated_entity_metadata(raw: Any) -> UserOrOrchestratedEntityMetadata:
    return decode_variant(
        raw, "origin", {"ORCHESTRATED": OrchestratedEntityMetadata, "USER_DEFINED": UserDefinedEntityMetadata}
    )


def decode_user_or_system_defined_entity_metadata(raw: Any) -> UserOrSystemDefinedEntityMetadata:
    return decode_variant(
        raw, "origin", {"SYSTEM_DEFINED": SystemDefinedEntityMetadata, "USER_DEFINED": UserDefinedEntityMetadata}
    )


def decode_user_or_system_defined_or_derived_entity_metadata(raw: Any) -> UserOrSystemDefinedOrDerivedEntityMetadata:
    return decode_variant(
        raw,
        "origin",
        {
            "DERIVED": DerivedEntityMetadata,
            "SYSTEM_DEFINED": SystemDefinedEntityMetadata,
            "USER_DEFINED": UserDefinedEntityMetadata,
        },
    )


def decode_user_or_system_defined_or_orchestrated_entity_metadata(
    raw: Any,
) -> UserOrSystemDefinedOrOrchestratedEntityMetadata:
    return decode_variant(
        raw,
        "origin",
        {
            "ORCHESTRATED": OrchestratedEntityMetadata,
            "SYSTEM_DEFINED": SystemDefinedEntityMetadata,
            "USER_DEFINED": UserDefinedEntityMetadata,
        },
    )


class VoucherCreationResult(Model):
    """VoucherCreationResult object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        vouchers: list[HotspotVoucherDetails] | Unset = UNSET,
    ) -> None:
        super().__init__(
            {
                "vouchers": vouchers,
            }
        )

    @property
    def vouchers(self) -> list[HotspotVoucherDetails] | None:
        return self._optional("vouchers", list_of(HotspotVoucherDetails.from_raw))


class VoucherDeletionResults(Model):
    """VoucherDeletionResults object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        vouchers_deleted: int | Unset = UNSET,
    ) -> None:
        super().__init__(
            {
                "vouchersDeleted": vouchers_deleted,
            }
        )

    @property
    def vouchers_deleted(self) -> int | None:
        return self._optional("vouchersDeleted")


def decode_vpn_client_access_details(raw: Any) -> VpnClientAccessDetails:
    return decode_variant(raw, "type", {"DEFAULT": DefaultClientAccessDetails})


def decode_vpn_client_access_overview(raw: Any) -> VpnClientAccessOverview:
    return decode_variant(raw, "type", {"DEFAULT": DefaultClientAccessOverview})


class VpnClientConnectionDetails(Model):
    """VpnClientConnectionDetails object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        access: VpnClientAccessDetails,
        id: str,
        name: str,
        connected_at: str | Unset = UNSET,
        ip_address: str | Unset = UNSET,
        type: str = "VPN",
    ) -> None:
        super().__init__(
            {
                "access": access,
                "connectedAt": connected_at,
                "id": id,
                "ipAddress": ip_address,
                "name": name,
                "type": type,
            }
        )

    @property
    def access(self) -> VpnClientAccessDetails:
        return self._required("access", decode_vpn_client_access_details)

    @property
    def connected_at(self) -> str | None:
        return self._optional("connectedAt")

    @property
    def id(self) -> str:
        return self._required("id")

    @property
    def ip_address(self) -> str | None:
        return self._optional("ipAddress")

    @property
    def name(self) -> str:
        return self._required("name")

    @property
    def type(self) -> str:
        return self._required("type")


class VpnClientConnectionOverview(Model):
    """VpnClientConnectionOverview object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        access: VpnClientAccessOverview,
        id: str,
        name: str,
        connected_at: str | Unset = UNSET,
        ip_address: str | Unset = UNSET,
        type: str = "VPN",
    ) -> None:
        super().__init__(
            {
                "access": access,
                "connectedAt": connected_at,
                "id": id,
                "ipAddress": ip_address,
                "name": name,
                "type": type,
            }
        )

    @property
    def access(self) -> VpnClientAccessOverview:
        return self._required("access", decode_vpn_client_access_overview)

    @property
    def connected_at(self) -> str | None:
        return self._optional("connectedAt")

    @property
    def id(self) -> str:
        return self._required("id")

    @property
    def ip_address(self) -> str | None:
        return self._optional("ipAddress")

    @property
    def name(self) -> str:
        return self._required("name")

    @property
    def type(self) -> str:
        return self._required("type")


def decode_vpn_server_overview(raw: Any) -> VpnServerOverview:
    return decode_variant(
        raw,
        "type",
        {
            "L2TP": L2TpServerOverview,
            "OPENVPN": OpenVpnServerOverview,
            "PPTP": PptpServerOverview,
            "UID": UidVpnServerOverview,
            "WIREGUARD": WireguardServerOverview,
        },
    )


class VpnServerOverviewPage(Model):
    """VpnServerOverviewPage object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        count: int,
        data: list[VpnServerOverview],
        limit: int,
        offset: int,
        total_count: int,
    ) -> None:
        super().__init__(
            {
                "count": count,
                "data": data,
                "limit": limit,
                "offset": offset,
                "totalCount": total_count,
            }
        )

    @property
    def count(self) -> int:
        return self._required("count")

    @property
    def data(self) -> list[VpnServerOverview]:
        return self._required("data", list_of(decode_vpn_server_overview))

    @property
    def limit(self) -> int:
        return self._required("limit")

    @property
    def offset(self) -> int:
        return self._required("offset")

    @property
    def total_count(self) -> int:
        return self._required("totalCount")


def decode_wan_nat_outbound_configuration(raw: Any) -> WanNatOutboundConfiguration:
    return decode_variant(raw, "type", {"AUTO": NatOutboundAutoConfiguration, "STATIC": NatOutboundStaticConfiguration})


class WanOverview(Model):
    """WanOverview object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        id: str,
        name: str,
    ) -> None:
        super().__init__(
            {
                "id": id,
                "name": name,
            }
        )

    @property
    def id(self) -> str:
        return self._required("id")

    @property
    def name(self) -> str:
        return self._required("name")


class WanOverviewPage(Model):
    """WanOverviewPage object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        count: int,
        data: list[WanOverview],
        limit: int,
        offset: int,
        total_count: int,
    ) -> None:
        super().__init__(
            {
                "count": count,
                "data": data,
                "limit": limit,
                "offset": offset,
                "totalCount": total_count,
            }
        )

    @property
    def count(self) -> int:
        return self._required("count")

    @property
    def data(self) -> list[WanOverview]:
        return self._required("data", list_of(WanOverview.from_raw))

    @property
    def limit(self) -> int:
        return self._required("limit")

    @property
    def offset(self) -> int:
        return self._required("offset")

    @property
    def total_count(self) -> int:
        return self._required("totalCount")


class WifiBasicDataRateConfiguration(Model):
    """WifiBasicDataRateConfiguration object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        n2_4: WifiBasicDataRateConfigurationN2N4 | str,
        n5: WifiBasicDataRateConfigurationN5 | str,
    ) -> None:
        super().__init__(
            {
                "2.4": n2_4,
                "5": n5,
            }
        )

    @property
    def n2_4(self) -> WifiBasicDataRateConfigurationN2N4 | str:
        return self._required("2.4", open_enum(WifiBasicDataRateConfigurationN2N4))

    @property
    def n5(self) -> WifiBasicDataRateConfigurationN5 | str:
        return self._required("5", open_enum(WifiBasicDataRateConfigurationN5))


class WifiBasicDataRateConfigurationN2N4(str, Enum):
    """Known values. Newer values are returned as plain strings."""

    N1000 = "1000"
    N2000 = "2000"
    N5500 = "5500"
    N6000 = "6000"
    N9000 = "9000"
    N11000 = "11000"
    N12000 = "12000"
    N24000 = "24000"


class WifiBasicDataRateConfigurationN5(str, Enum):
    """Known values. Newer values are returned as plain strings."""

    N6000 = "6000"
    N9000 = "9000"
    N12000 = "12000"
    N24000 = "24000"


class WifiBlackoutScheduleConfigurationPerAllDay(Model):
    """WifiBlackoutScheduleConfigurationPerAllDay object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        day: BlackoutScheduleConfigurationPerDayDay | str,
        type: str = "ALL_DAY",
    ) -> None:
        super().__init__(
            {
                "day": day,
                "type": type,
            }
        )

    @property
    def day(self) -> BlackoutScheduleConfigurationPerDayDay | str:
        return self._required("day", open_enum(BlackoutScheduleConfigurationPerDayDay))

    @property
    def type(self) -> str:
        return self._required("type")


class WifiBlackoutScheduleConfigurationPerDayWithTimeRange(Model):
    """WifiBlackoutScheduleConfigurationPerDayWithTimeRange object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        day: BlackoutScheduleConfigurationPerDayDay | str,
        time_ranges: list[WifiBlackoutScheduleConfigurationTimeRange],
        type: str = "TIME_RANGE",
    ) -> None:
        super().__init__(
            {
                "day": day,
                "timeRanges": time_ranges,
                "type": type,
            }
        )

    @property
    def day(self) -> BlackoutScheduleConfigurationPerDayDay | str:
        return self._required("day", open_enum(BlackoutScheduleConfigurationPerDayDay))

    @property
    def time_ranges(self) -> list[WifiBlackoutScheduleConfigurationTimeRange]:
        return self._required("timeRanges", list_of(WifiBlackoutScheduleConfigurationTimeRange.from_raw))

    @property
    def type(self) -> str:
        return self._required("type")


class WifiBlackoutScheduleConfigurationTimeRange(Model):
    """WifiBlackoutScheduleConfigurationTimeRange object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        end_time: str,
        start_time: str,
    ) -> None:
        super().__init__(
            {
                "endTime": end_time,
                "startTime": start_time,
            }
        )

    @property
    def end_time(self) -> str:
        return self._required("endTime")

    @property
    def start_time(self) -> str:
        return self._required("startTime")


def decode_wifi_broadcast_create_or_update(raw: Any) -> WifiBroadcastCreateOrUpdate:
    return decode_variant(
        raw,
        "type",
        {"IOT_OPTIMIZED": IotOptimizedWifiBroadcastCreateUpdate, "STANDARD": StandardWifiBroadcastCreateUpdate},
    )


def decode_wifi_broadcast_details(raw: Any) -> WifiBroadcastDetails:
    return decode_variant(
        raw, "type", {"IOT_OPTIMIZED": IotOptimizedWifiBroadcastDetail, "STANDARD": StandardWifiBroadcastDetail}
    )


def decode_wifi_broadcast_overview(raw: Any) -> WifiBroadcastOverview:
    return decode_variant(
        raw, "type", {"IOT_OPTIMIZED": IotOptimizedWifiBroadcastOverview, "STANDARD": StandardWifiBroadcastOverview}
    )


class WifiBroadcastPage(Model):
    """WifiBroadcastPage object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        count: int,
        data: list[WifiBroadcastOverview],
        limit: int,
        offset: int,
        total_count: int,
    ) -> None:
        super().__init__(
            {
                "count": count,
                "data": data,
                "limit": limit,
                "offset": offset,
                "totalCount": total_count,
            }
        )

    @property
    def count(self) -> int:
        return self._required("count")

    @property
    def data(self) -> list[WifiBroadcastOverview]:
        return self._required("data", list_of(decode_wifi_broadcast_overview))

    @property
    def limit(self) -> int:
        return self._required("limit")

    @property
    def offset(self) -> int:
        return self._required("offset")

    @property
    def total_count(self) -> int:
        return self._required("totalCount")


class WifiCaptivePortalConfigurationDetail(Model):
    """WifiCaptivePortalConfigurationDetail object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        type: str = "CAPTIVE_PORTAL",
    ) -> None:
        super().__init__(
            {
                "type": type,
            }
        )

    @property
    def type(self) -> str:
        return self._required("type")


class WifiClientFilteringPolicy(Model):
    """WifiClientFilteringPolicy object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        action: WifiClientFilteringPolicyAction | str,
        mac_address_filter: list[str],
    ) -> None:
        super().__init__(
            {
                "action": action,
                "macAddressFilter": mac_address_filter,
            }
        )

    @property
    def action(self) -> WifiClientFilteringPolicyAction | str:
        return self._required("action", open_enum(WifiClientFilteringPolicyAction))

    @property
    def mac_address_filter(self) -> list[str]:
        return self._required("macAddressFilter")


class WifiClientFilteringPolicyAction(str, Enum):
    """Known values. Newer values are returned as plain strings."""

    ALLOW = "ALLOW"
    BLOCK = "BLOCK"


class WifiDerivedNasId(Model):
    """WifiDerivedNasId object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        source: WifiDerivedNasIdSource | str,
        type: str = "DERIVED",
    ) -> None:
        super().__init__(
            {
                "source": source,
                "type": type,
            }
        )

    @property
    def source(self) -> WifiDerivedNasIdSource | str:
        return self._required("source", open_enum(WifiDerivedNasIdSource))

    @property
    def type(self) -> str:
        return self._required("type")


class WifiDerivedNasIdSource(str, Enum):
    """Known values. Newer values are returned as plain strings."""

    DEVICE_MAC_ADDRESS = "DEVICE_MAC_ADDRESS"
    DEVICE_NAME = "DEVICE_NAME"
    SITE_NAME = "SITE_NAME"
    BSSID = "BSSID"


class WifiDeviceTagsFilter(Model):
    """WifiDeviceTagsFilter object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        device_tag_ids: list[str],
        type: str = "DEVICE_TAGS",
    ) -> None:
        super().__init__(
            {
                "deviceTagIds": device_tag_ids,
                "type": type,
            }
        )

    @property
    def device_tag_ids(self) -> list[str]:
        return self._required("deviceTagIds")

    @property
    def type(self) -> str:
        return self._required("type")


class WifiDevicesFilter(Model):
    """WifiDevicesFilter object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        device_ids: list[str],
        type: str = "DEVICES",
    ) -> None:
        super().__init__(
            {
                "deviceIds": device_ids,
                "type": type,
            }
        )

    @property
    def device_ids(self) -> list[str]:
        return self._required("deviceIds")

    @property
    def type(self) -> str:
        return self._required("type")


class WifiDnsAssistanceAutoConfiguration(Model):
    """WifiDnsAssistanceAutoConfiguration object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        mode: str = "AUTO",
    ) -> None:
        super().__init__(
            {
                "mode": mode,
            }
        )

    @property
    def mode(self) -> str:
        return self._required("mode")


class WifiDnsAssistanceManualConfiguration(Model):
    """WifiDnsAssistanceManualConfiguration object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        servers: list[str],
        mode: str = "MANUAL",
    ) -> None:
        super().__init__(
            {
                "mode": mode,
                "servers": servers,
            }
        )

    @property
    def mode(self) -> str:
        return self._required("mode")

    @property
    def servers(self) -> list[str]:
        return self._required("servers")


class WifiDtimPeriodConfiguration(Model):
    """WifiDtimPeriodConfiguration object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        n2_4: int,
        n5: int,
        n6: int,
    ) -> None:
        super().__init__(
            {
                "2.4": n2_4,
                "5": n5,
                "6": n6,
            }
        )

    @property
    def n2_4(self) -> int:
        return self._required("2.4")

    @property
    def n5(self) -> int:
        return self._required("5")

    @property
    def n6(self) -> int:
        return self._required("6")


class WifiEnterpriseRadiusConfiguration(Model):
    """WifiEnterpriseRadiusConfiguration object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        nas_id: WifiRadiusNasIdConfiguration,
        profile_id: str,
        mac_authentication_configuration: WifiRadiusMacAuthenticationConfiguration | Unset = UNSET,
    ) -> None:
        super().__init__(
            {
                "macAuthenticationConfiguration": mac_authentication_configuration,
                "nasId": nas_id,
                "profileId": profile_id,
            }
        )

    @property
    def mac_authentication_configuration(self) -> WifiRadiusMacAuthenticationConfiguration | None:
        return self._optional("macAuthenticationConfiguration", WifiRadiusMacAuthenticationConfiguration.from_raw)

    @property
    def nas_id(self) -> WifiRadiusNasIdConfiguration:
        return self._required("nasId", decode_wifi_radius_nas_id_configuration)

    @property
    def profile_id(self) -> str:
        return self._required("profileId")


class WifiHandoffSuggestionsConfiguration(Model):
    """WifiHandoffSuggestionsConfiguration object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        band5_g_hz_rssi_threshold: int | Unset = UNSET,
        band6_g_hz_rssi_threshold: int | Unset = UNSET,
    ) -> None:
        super().__init__(
            {
                "band5GHzRssiThreshold": band5_g_hz_rssi_threshold,
                "band6GHzRssiThreshold": band6_g_hz_rssi_threshold,
            }
        )

    @property
    def band5_g_hz_rssi_threshold(self) -> int | None:
        return self._optional("band5GHzRssiThreshold")

    @property
    def band6_g_hz_rssi_threshold(self) -> int | None:
        return self._optional("band6GHzRssiThreshold")


def decode_wifi_hotspot_configuration(raw: Any) -> WifiHotspotConfiguration:
    return decode_variant(
        raw,
        "type",
        {"CAPTIVE_PORTAL": WifiCaptivePortalConfigurationDetail, "PASSPOINT": WifiPasspointConfigurationDetail},
    )


class WifiHotspotConfigurationOverview(Model):
    """WifiHotspotConfigurationOverview object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        type: WifiHotspotConfigurationOverviewType | str,
    ) -> None:
        super().__init__(
            {
                "type": type,
            }
        )

    @property
    def type(self) -> WifiHotspotConfigurationOverviewType | str:
        return self._required("type", open_enum(WifiHotspotConfigurationOverviewType))


class WifiHotspotConfigurationOverviewType(str, Enum):
    """Known values. Newer values are returned as plain strings."""

    CAPTIVE_PORTAL = "CAPTIVE_PORTAL"
    PASSPOINT = "PASSPOINT"


class WifiMdnsProxyAllowPolicy(Model):
    """WifiMdnsProxyAllowPolicy object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        action: str = "ALLOW",
        bridging_network_ids: list[str] | Unset = UNSET,
        device_filter: BroadcastingDeviceFilter | Unset = UNSET,
        service_filter: list[MDnsService] | Unset = UNSET,
    ) -> None:
        super().__init__(
            {
                "action": action,
                "bridgingNetworkIds": bridging_network_ids,
                "deviceFilter": device_filter,
                "serviceFilter": service_filter,
            }
        )

    @property
    def action(self) -> str:
        return self._required("action")

    @property
    def bridging_network_ids(self) -> list[str] | None:
        return self._optional("bridgingNetworkIds")

    @property
    def device_filter(self) -> BroadcastingDeviceFilter | None:
        return self._optional("deviceFilter", decode_broadcasting_device_filter)

    @property
    def service_filter(self) -> list[MDnsService] | None:
        return self._optional("serviceFilter", list_of(decode_m_dns_service))


class WifiMdnsProxyAutoConfiguration(Model):
    """WifiMdnsProxyAutoConfiguration object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        mode: str = "AUTO",
    ) -> None:
        super().__init__(
            {
                "mode": mode,
            }
        )

    @property
    def mode(self) -> str:
        return self._required("mode")


class WifiMdnsProxyBlockPolicy(Model):
    """WifiMdnsProxyBlockPolicy object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        action: str = "BLOCK",
        device_filter: BroadcastingDeviceFilter | Unset = UNSET,
    ) -> None:
        super().__init__(
            {
                "action": action,
                "deviceFilter": device_filter,
            }
        )

    @property
    def action(self) -> str:
        return self._required("action")

    @property
    def device_filter(self) -> BroadcastingDeviceFilter | None:
        return self._optional("deviceFilter", decode_broadcasting_device_filter)


class WifiMdnsProxyCustomConfiguration(Model):
    """WifiMdnsProxyCustomConfiguration object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        policies: list[MDnsProxyPolicy],
        mode: str = "CUSTOM",
    ) -> None:
        super().__init__(
            {
                "mode": mode,
                "policies": policies,
            }
        )

    @property
    def mode(self) -> str:
        return self._required("mode")

    @property
    def policies(self) -> list[MDnsProxyPolicy]:
        return self._required("policies", list_of(decode_m_dns_proxy_policy))


class WifiMdnsProxyCustomService(Model):
    """WifiMdnsProxyCustomService object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        name: str,
        type_domain: str,
        type: str = "CUSTOM",
    ) -> None:
        super().__init__(
            {
                "name": name,
                "type": type,
                "typeDomain": type_domain,
            }
        )

    @property
    def name(self) -> str:
        return self._required("name")

    @property
    def type(self) -> str:
        return self._required("type")

    @property
    def type_domain(self) -> str:
        return self._required("typeDomain")


class WifiMdnsProxyPredefinedService(Model):
    """WifiMdnsProxyPredefinedService object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        name: WifiMdnsProxyPredefinedServiceName | str,
        type: str = "PREDEFINED",
    ) -> None:
        super().__init__(
            {
                "name": name,
                "type": type,
            }
        )

    @property
    def name(self) -> WifiMdnsProxyPredefinedServiceName | str:
        return self._required("name", open_enum(WifiMdnsProxyPredefinedServiceName))

    @property
    def type(self) -> str:
        return self._required("type")


class WifiMdnsProxyPredefinedServiceName(str, Enum):
    """Known values. Newer values are returned as plain strings."""

    AMAZON_DEVICES = "AMAZON_DEVICES"
    ANDROID_TV_REMOTE = "ANDROID_TV_REMOTE"
    APPLE_AIR_DROP = "APPLE_AIR_DROP"
    APPLE_AIR_PLAY = "APPLE_AIR_PLAY"
    APPLE_FILE_SHARING = "APPLE_FILE_SHARING"
    APPLE_ICHAT = "APPLE_ICHAT"
    APPLE_ITUNES = "APPLE_ITUNES"
    AQARA = "AQARA"
    BOSE = "BOSE"
    DNS_SERVICE_DISCOVERY = "DNS_SERVICE_DISCOVERY"
    FTP_SERVERS = "FTP_SERVERS"
    GOOGLE_CHROMECAST = "GOOGLE_CHROMECAST"
    HOMEKIT = "HOMEKIT"
    MATTER_NETWORK = "MATTER_NETWORK"
    PHILIPS_HUE = "PHILIPS_HUE"
    PRINTERS = "PRINTERS"
    ROKU = "ROKU"
    SCANNERS = "SCANNERS"
    SHELLY = "SHELLY"
    SONOS = "SONOS"
    SPOTIFY_CONNECT = "SPOTIFY_CONNECT"
    SSH_SERVERS = "SSH_SERVERS"
    TIME_CAPSULE = "TIME_CAPSULE"
    WEB_SERVERS = "WEB_SERVERS"
    WINDOWS_FILE_SHARING_SAMBA = "WINDOWS_FILE_SHARING_SAMBA"


class WifiMulticastFilteringAllowPolicy(Model):
    """WifiMulticastFilteringAllowPolicy object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        source_mac_address_filter: list[str],
        action: str = "ALLOW",
    ) -> None:
        super().__init__(
            {
                "action": action,
                "sourceMacAddressFilter": source_mac_address_filter,
            }
        )

    @property
    def action(self) -> str:
        return self._required("action")

    @property
    def source_mac_address_filter(self) -> list[str]:
        return self._required("sourceMacAddressFilter")


class WifiMulticastFilteringBlockPolicy(Model):
    """WifiMulticastFilteringBlockPolicy object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        action: str = "BLOCK",
    ) -> None:
        super().__init__(
            {
                "action": action,
            }
        )

    @property
    def action(self) -> str:
        return self._required("action")


class WifiNativeNetwork(Model):
    """WifiNativeNetwork object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        type: str = "NATIVE",
    ) -> None:
        super().__init__(
            {
                "type": type,
            }
        )

    @property
    def type(self) -> str:
        return self._required("type")


def decode_wifi_network_reference(raw: Any) -> WifiNetworkReference:
    return decode_variant(raw, "type", {"NATIVE": WifiNativeNetwork, "SPECIFIC": WifiSpecificNetwork})


class WifiNonEnterpriseRadiusConfiguration(Model):
    """WifiNonEnterpriseRadiusConfiguration object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        mac_authentication_configuration: WifiRadiusMacAuthenticationConfiguration,
        nas_id: WifiRadiusNasIdConfiguration,
        profile_id: str,
    ) -> None:
        super().__init__(
            {
                "macAuthenticationConfiguration": mac_authentication_configuration,
                "nasId": nas_id,
                "profileId": profile_id,
            }
        )

    @property
    def mac_authentication_configuration(self) -> WifiRadiusMacAuthenticationConfiguration:
        return self._required("macAuthenticationConfiguration", WifiRadiusMacAuthenticationConfiguration.from_raw)

    @property
    def nas_id(self) -> WifiRadiusNasIdConfiguration:
        return self._required("nasId", decode_wifi_radius_nas_id_configuration)

    @property
    def profile_id(self) -> str:
        return self._required("profileId")


class WifiOpenSecurityConfigurationDetail(Model):
    """WifiOpenSecurityConfigurationDetail object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        encryption: WifiOpenSecurityConfigurationDetailEncryption | str | Unset = UNSET,
        radius_configuration: WifiNonEnterpriseRadiusConfiguration | Unset = UNSET,
        type: str = "OPEN",
    ) -> None:
        super().__init__(
            {
                "encryption": encryption,
                "radiusConfiguration": radius_configuration,
                "type": type,
            }
        )

    @property
    def encryption(self) -> WifiOpenSecurityConfigurationDetailEncryption | str | None:
        return self._optional("encryption", open_enum(WifiOpenSecurityConfigurationDetailEncryption))

    @property
    def radius_configuration(self) -> WifiNonEnterpriseRadiusConfiguration | None:
        return self._optional("radiusConfiguration", WifiNonEnterpriseRadiusConfiguration.from_raw)

    @property
    def type(self) -> str:
        return self._required("type")


class WifiOpenSecurityConfigurationDetailEncryption(str, Enum):
    """Known values. Newer values are returned as plain strings."""

    ENHANCED_OPEN = "ENHANCED_OPEN"
    ENHANCED_OPEN_WITH_TRANSITION = "ENHANCED_OPEN_WITH_TRANSITION"


class WifiOpenSecurityConfigurationOverview(Model):
    """WifiOpenSecurityConfigurationOverview object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        type: str = "OPEN",
    ) -> None:
        super().__init__(
            {
                "type": type,
            }
        )

    @property
    def type(self) -> str:
        return self._required("type")


class WifiPasspointConfigurationDetail(Model):
    """WifiPasspointConfigurationDetail object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        type: str = "PASSPOINT",
    ) -> None:
        super().__init__(
            {
                "type": type,
            }
        )

    @property
    def type(self) -> str:
        return self._required("type")


class WifiPresharedKey(Model):
    """WifiPresharedKey object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        network: WifiNetworkReference,
        passphrase: str,
    ) -> None:
        super().__init__(
            {
                "network": network,
                "passphrase": passphrase,
            }
        )

    @property
    def network(self) -> WifiNetworkReference:
        return self._required("network", decode_wifi_network_reference)

    @property
    def passphrase(self) -> str:
        return self._required("passphrase")


class WifiRadiusMacAuthenticationConfiguration(Model):
    """WifiRadiusMacAuthenticationConfiguration object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        mac_address_format: WifiRadiusMacAuthenticationConfigurationMacAddressFormat | str,
    ) -> None:
        super().__init__(
            {
                "macAddressFormat": mac_address_format,
            }
        )

    @property
    def mac_address_format(self) -> WifiRadiusMacAuthenticationConfigurationMacAddressFormat | str:
        return self._required("macAddressFormat", open_enum(WifiRadiusMacAuthenticationConfigurationMacAddressFormat))


class WifiRadiusMacAuthenticationConfigurationMacAddressFormat(str, Enum):
    """Known values. Newer values are returned as plain strings."""

    UPPERCASE_NOT_SEPARATED = "UPPERCASE_NOT_SEPARATED"
    UPPERCASE_DASH_SEPARATED = "UPPERCASE_DASH_SEPARATED"
    UPPERCASE_COLON_SEPARATED = "UPPERCASE_COLON_SEPARATED"
    LOWERCASE_NOT_SEPARATED = "LOWERCASE_NOT_SEPARATED"
    LOWERCASE_COLON_SEPARATED = "LOWERCASE_COLON_SEPARATED"
    LOWERCASE_DASH_SEPARATED = "LOWERCASE_DASH_SEPARATED"


def decode_wifi_radius_nas_id_configuration(raw: Any) -> WifiRadiusNasIdConfiguration:
    return decode_variant(raw, "type", {"DERIVED": WifiDerivedNasId, "USER_DEFINED": WifiUserDefinedNasId})


class WifiSaeConfiguration(Model):
    """WifiSaeConfiguration object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        anticlogging_threshold_seconds: int,
        sync_time_seconds: int,
    ) -> None:
        super().__init__(
            {
                "anticloggingThresholdSeconds": anticlogging_threshold_seconds,
                "syncTimeSeconds": sync_time_seconds,
            }
        )

    @property
    def anticlogging_threshold_seconds(self) -> int:
        return self._required("anticloggingThresholdSeconds")

    @property
    def sync_time_seconds(self) -> int:
        return self._required("syncTimeSeconds")


def decode_wifi_security_configuration_detail_object(raw: Any) -> WifiSecurityConfigurationDetailObject:
    return decode_variant(
        raw,
        "type",
        {
            "OPEN": WifiOpenSecurityConfigurationDetail,
            "WPA2_ENTERPRISE": WifiWpa2EnterpriseSecurityConfigurationDetail,
            "WPA2_PERSONAL": WifiWpa2PersonalSecurityConfigurationDetail,
            "WPA2_WPA3_ENTERPRISE": WifiWpa2Wpa3EnterpriseSecurityConfigurationDetail,
            "WPA2_WPA3_PERSONAL": WifiWpa2Wpa3PersonalSecurityConfigurationDetail,
            "WPA3_ENTERPRISE": WifiWpa3EnterpriseSecurityConfigurationDetail,
            "WPA3_PERSONAL": WifiWpa3PersonalSecurityConfigurationDetail,
        },
    )


def decode_wifi_security_configuration_overview(raw: Any) -> WifiSecurityConfigurationOverview:
    return decode_variant(
        raw,
        "type",
        {
            "OPEN": WifiOpenSecurityConfigurationOverview,
            "WPA2_ENTERPRISE": WifiWpa2EnterpriseSecurityConfigurationOverview,
            "WPA2_PERSONAL": WifiWpa2PersonalSecurityConfigurationOverview,
            "WPA2_WPA3_ENTERPRISE": WifiWpa2Wpa3EnterpriseSecurityConfigurationOverview,
            "WPA2_WPA3_PERSONAL": WifiWpa2Wpa3PersonalSecurityConfigurationOverview,
            "WPA3_ENTERPRISE": WifiWpa3EnterpriseSecurityConfigurationOverview,
            "WPA3_PERSONAL": WifiWpa3PersonalSecurityConfigurationOverview,
        },
    )


class WifiSpecificNetwork(Model):
    """WifiSpecificNetwork object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        network_id: str,
        type: str = "SPECIFIC",
    ) -> None:
        super().__init__(
            {
                "networkId": network_id,
                "type": type,
            }
        )

    @property
    def network_id(self) -> str:
        return self._required("networkId")

    @property
    def type(self) -> str:
        return self._required("type")


class WifiUserDefinedNasId(Model):
    """WifiUserDefinedNasId object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        value: str,
        type: str = "USER_DEFINED",
    ) -> None:
        super().__init__(
            {
                "type": type,
                "value": value,
            }
        )

    @property
    def type(self) -> str:
        return self._required("type")

    @property
    def value(self) -> str:
        return self._required("value")


class WifiWpa2EnterpriseSecurityConfigurationDetail(Model):
    """WifiWpa2EnterpriseSecurityConfigurationDetail object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        coa_enabled: bool,
        radius_configuration: WifiEnterpriseRadiusConfiguration,
        fast_roaming_enabled: bool | Unset = UNSET,
        group_rekey_interval_seconds: int | Unset = UNSET,
        pmf_mode: WifiWpa2EnterpriseSecurityConfigurationDetailPmfMode | str | Unset = UNSET,
        type: str = "WPA2_ENTERPRISE",
    ) -> None:
        super().__init__(
            {
                "coaEnabled": coa_enabled,
                "fastRoamingEnabled": fast_roaming_enabled,
                "groupRekeyIntervalSeconds": group_rekey_interval_seconds,
                "pmfMode": pmf_mode,
                "radiusConfiguration": radius_configuration,
                "type": type,
            }
        )

    @property
    def coa_enabled(self) -> bool:
        return self._required("coaEnabled")

    @property
    def fast_roaming_enabled(self) -> bool | None:
        return self._optional("fastRoamingEnabled")

    @property
    def group_rekey_interval_seconds(self) -> int | None:
        return self._optional("groupRekeyIntervalSeconds")

    @property
    def pmf_mode(self) -> WifiWpa2EnterpriseSecurityConfigurationDetailPmfMode | str | None:
        return self._optional("pmfMode", open_enum(WifiWpa2EnterpriseSecurityConfigurationDetailPmfMode))

    @property
    def radius_configuration(self) -> WifiEnterpriseRadiusConfiguration:
        return self._required("radiusConfiguration", WifiEnterpriseRadiusConfiguration.from_raw)

    @property
    def type(self) -> str:
        return self._required("type")


class WifiWpa2EnterpriseSecurityConfigurationDetailPmfMode(str, Enum):
    """Known values. Newer values are returned as plain strings."""

    REQUIRED = "REQUIRED"
    OPTIONAL = "OPTIONAL"


class WifiWpa2EnterpriseSecurityConfigurationOverview(Model):
    """WifiWpa2EnterpriseSecurityConfigurationOverview object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        type: str = "WPA2_ENTERPRISE",
    ) -> None:
        super().__init__(
            {
                "type": type,
            }
        )

    @property
    def type(self) -> str:
        return self._required("type")


class WifiWpa2PersonalSecurityConfigurationDetail(Model):
    """WifiWpa2PersonalSecurityConfigurationDetail object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        fast_roaming_enabled: bool | Unset = UNSET,
        group_rekey_interval_seconds: int | Unset = UNSET,
        passphrase: str | Unset = UNSET,
        pmf_mode: WifiWpa2PersonalSecurityConfigurationDetailPmfMode | str | Unset = UNSET,
        preshared_keys: list[WifiPresharedKey] | Unset = UNSET,
        radius_configuration: WifiNonEnterpriseRadiusConfiguration | Unset = UNSET,
        type: str = "WPA2_PERSONAL",
    ) -> None:
        super().__init__(
            {
                "fastRoamingEnabled": fast_roaming_enabled,
                "groupRekeyIntervalSeconds": group_rekey_interval_seconds,
                "passphrase": passphrase,
                "pmfMode": pmf_mode,
                "presharedKeys": preshared_keys,
                "radiusConfiguration": radius_configuration,
                "type": type,
            }
        )

    @property
    def fast_roaming_enabled(self) -> bool | None:
        return self._optional("fastRoamingEnabled")

    @property
    def group_rekey_interval_seconds(self) -> int | None:
        return self._optional("groupRekeyIntervalSeconds")

    @property
    def passphrase(self) -> str | None:
        return self._optional("passphrase")

    @property
    def pmf_mode(self) -> WifiWpa2PersonalSecurityConfigurationDetailPmfMode | str | None:
        return self._optional("pmfMode", open_enum(WifiWpa2PersonalSecurityConfigurationDetailPmfMode))

    @property
    def preshared_keys(self) -> list[WifiPresharedKey] | None:
        return self._optional("presharedKeys", list_of(WifiPresharedKey.from_raw))

    @property
    def radius_configuration(self) -> WifiNonEnterpriseRadiusConfiguration | None:
        return self._optional("radiusConfiguration", WifiNonEnterpriseRadiusConfiguration.from_raw)

    @property
    def type(self) -> str:
        return self._required("type")


class WifiWpa2PersonalSecurityConfigurationDetailPmfMode(str, Enum):
    """Known values. Newer values are returned as plain strings."""

    REQUIRED = "REQUIRED"
    OPTIONAL = "OPTIONAL"


class WifiWpa2PersonalSecurityConfigurationOverview(Model):
    """WifiWpa2PersonalSecurityConfigurationOverview object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        preshared_key_network_ids: list[WifiNetworkReference] | Unset = UNSET,
        type: str = "WPA2_PERSONAL",
    ) -> None:
        super().__init__(
            {
                "presharedKeyNetworkIds": preshared_key_network_ids,
                "type": type,
            }
        )

    @property
    def preshared_key_network_ids(self) -> list[WifiNetworkReference] | None:
        return self._optional("presharedKeyNetworkIds", list_of(decode_wifi_network_reference))

    @property
    def type(self) -> str:
        return self._required("type")


class WifiWpa2Wpa3EnterpriseSecurityConfigurationDetail(Model):
    """WifiWpa2Wpa3EnterpriseSecurityConfigurationDetail object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        coa_enabled: bool,
        pmf_mode: WifiWpa2Wpa3EnterpriseSecurityConfigurationDetailPmfMode | str,
        radius_configuration: WifiEnterpriseRadiusConfiguration,
        wpa3_fast_roaming_enabled: bool,
        fast_roaming_enabled: bool | Unset = UNSET,
        group_rekey_interval_seconds: int | Unset = UNSET,
        type: str = "WPA2_WPA3_ENTERPRISE",
    ) -> None:
        super().__init__(
            {
                "coaEnabled": coa_enabled,
                "fastRoamingEnabled": fast_roaming_enabled,
                "groupRekeyIntervalSeconds": group_rekey_interval_seconds,
                "pmfMode": pmf_mode,
                "radiusConfiguration": radius_configuration,
                "type": type,
                "wpa3FastRoamingEnabled": wpa3_fast_roaming_enabled,
            }
        )

    @property
    def coa_enabled(self) -> bool:
        return self._required("coaEnabled")

    @property
    def fast_roaming_enabled(self) -> bool | None:
        return self._optional("fastRoamingEnabled")

    @property
    def group_rekey_interval_seconds(self) -> int | None:
        return self._optional("groupRekeyIntervalSeconds")

    @property
    def pmf_mode(self) -> WifiWpa2Wpa3EnterpriseSecurityConfigurationDetailPmfMode | str:
        return self._required("pmfMode", open_enum(WifiWpa2Wpa3EnterpriseSecurityConfigurationDetailPmfMode))

    @property
    def radius_configuration(self) -> WifiEnterpriseRadiusConfiguration:
        return self._required("radiusConfiguration", WifiEnterpriseRadiusConfiguration.from_raw)

    @property
    def type(self) -> str:
        return self._required("type")

    @property
    def wpa3_fast_roaming_enabled(self) -> bool:
        return self._required("wpa3FastRoamingEnabled")


class WifiWpa2Wpa3EnterpriseSecurityConfigurationDetailPmfMode(str, Enum):
    """Known values. Newer values are returned as plain strings."""

    REQUIRED = "REQUIRED"
    OPTIONAL = "OPTIONAL"


class WifiWpa2Wpa3EnterpriseSecurityConfigurationOverview(Model):
    """WifiWpa2Wpa3EnterpriseSecurityConfigurationOverview object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        type: str = "WPA2_WPA3_ENTERPRISE",
    ) -> None:
        super().__init__(
            {
                "type": type,
            }
        )

    @property
    def type(self) -> str:
        return self._required("type")


class WifiWpa2Wpa3PersonalSecurityConfigurationDetail(Model):
    """WifiWpa2Wpa3PersonalSecurityConfigurationDetail object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        passphrase: str,
        pmf_mode: WifiWpa2Wpa3PersonalSecurityConfigurationDetailPmfMode | str,
        sae_configuration: WifiSaeConfiguration,
        wpa3_fast_roaming_enabled: bool,
        fast_roaming_enabled: bool | Unset = UNSET,
        group_rekey_interval_seconds: int | Unset = UNSET,
        radius_configuration: WifiNonEnterpriseRadiusConfiguration | Unset = UNSET,
        type: str = "WPA2_WPA3_PERSONAL",
    ) -> None:
        super().__init__(
            {
                "fastRoamingEnabled": fast_roaming_enabled,
                "groupRekeyIntervalSeconds": group_rekey_interval_seconds,
                "passphrase": passphrase,
                "pmfMode": pmf_mode,
                "radiusConfiguration": radius_configuration,
                "saeConfiguration": sae_configuration,
                "type": type,
                "wpa3FastRoamingEnabled": wpa3_fast_roaming_enabled,
            }
        )

    @property
    def fast_roaming_enabled(self) -> bool | None:
        return self._optional("fastRoamingEnabled")

    @property
    def group_rekey_interval_seconds(self) -> int | None:
        return self._optional("groupRekeyIntervalSeconds")

    @property
    def passphrase(self) -> str:
        return self._required("passphrase")

    @property
    def pmf_mode(self) -> WifiWpa2Wpa3PersonalSecurityConfigurationDetailPmfMode | str:
        return self._required("pmfMode", open_enum(WifiWpa2Wpa3PersonalSecurityConfigurationDetailPmfMode))

    @property
    def radius_configuration(self) -> WifiNonEnterpriseRadiusConfiguration | None:
        return self._optional("radiusConfiguration", WifiNonEnterpriseRadiusConfiguration.from_raw)

    @property
    def sae_configuration(self) -> WifiSaeConfiguration:
        return self._required("saeConfiguration", WifiSaeConfiguration.from_raw)

    @property
    def type(self) -> str:
        return self._required("type")

    @property
    def wpa3_fast_roaming_enabled(self) -> bool:
        return self._required("wpa3FastRoamingEnabled")


class WifiWpa2Wpa3PersonalSecurityConfigurationDetailPmfMode(str, Enum):
    """Known values. Newer values are returned as plain strings."""

    REQUIRED = "REQUIRED"
    OPTIONAL = "OPTIONAL"


class WifiWpa2Wpa3PersonalSecurityConfigurationOverview(Model):
    """WifiWpa2Wpa3PersonalSecurityConfigurationOverview object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        type: str = "WPA2_WPA3_PERSONAL",
    ) -> None:
        super().__init__(
            {
                "type": type,
            }
        )

    @property
    def type(self) -> str:
        return self._required("type")


class WifiWpa3EnterpriseSecurityConfigurationDetail(Model):
    """WifiWpa3EnterpriseSecurityConfigurationDetail object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        coa_enabled: bool,
        radius_configuration: WifiEnterpriseRadiusConfiguration,
        security_mode: WifiWpa3EnterpriseSecurityConfigurationDetailSecurityMode | str,
        fast_roaming_enabled: bool | Unset = UNSET,
        group_rekey_interval_seconds: int | Unset = UNSET,
        type: str = "WPA3_ENTERPRISE",
    ) -> None:
        super().__init__(
            {
                "coaEnabled": coa_enabled,
                "fastRoamingEnabled": fast_roaming_enabled,
                "groupRekeyIntervalSeconds": group_rekey_interval_seconds,
                "radiusConfiguration": radius_configuration,
                "securityMode": security_mode,
                "type": type,
            }
        )

    @property
    def coa_enabled(self) -> bool:
        return self._required("coaEnabled")

    @property
    def fast_roaming_enabled(self) -> bool | None:
        return self._optional("fastRoamingEnabled")

    @property
    def group_rekey_interval_seconds(self) -> int | None:
        return self._optional("groupRekeyIntervalSeconds")

    @property
    def radius_configuration(self) -> WifiEnterpriseRadiusConfiguration:
        return self._required("radiusConfiguration", WifiEnterpriseRadiusConfiguration.from_raw)

    @property
    def security_mode(self) -> WifiWpa3EnterpriseSecurityConfigurationDetailSecurityMode | str:
        return self._required("securityMode", open_enum(WifiWpa3EnterpriseSecurityConfigurationDetailSecurityMode))

    @property
    def type(self) -> str:
        return self._required("type")


class WifiWpa3EnterpriseSecurityConfigurationDetailSecurityMode(str, Enum):
    """Known values. Newer values are returned as plain strings."""

    DEFAULT = "DEFAULT"
    HIGH_SECURITY_192_BIT = "HIGH_SECURITY_192_BIT"


class WifiWpa3EnterpriseSecurityConfigurationOverview(Model):
    """WifiWpa3EnterpriseSecurityConfigurationOverview object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        type: str = "WPA3_ENTERPRISE",
    ) -> None:
        super().__init__(
            {
                "type": type,
            }
        )

    @property
    def type(self) -> str:
        return self._required("type")


class WifiWpa3PersonalSecurityConfigurationDetail(Model):
    """WifiWpa3PersonalSecurityConfigurationDetail object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        passphrase: str,
        sae_configuration: WifiSaeConfiguration,
        fast_roaming_enabled: bool | Unset = UNSET,
        group_rekey_interval_seconds: int | Unset = UNSET,
        radius_configuration: WifiNonEnterpriseRadiusConfiguration | Unset = UNSET,
        type: str = "WPA3_PERSONAL",
    ) -> None:
        super().__init__(
            {
                "fastRoamingEnabled": fast_roaming_enabled,
                "groupRekeyIntervalSeconds": group_rekey_interval_seconds,
                "passphrase": passphrase,
                "radiusConfiguration": radius_configuration,
                "saeConfiguration": sae_configuration,
                "type": type,
            }
        )

    @property
    def fast_roaming_enabled(self) -> bool | None:
        return self._optional("fastRoamingEnabled")

    @property
    def group_rekey_interval_seconds(self) -> int | None:
        return self._optional("groupRekeyIntervalSeconds")

    @property
    def passphrase(self) -> str:
        return self._required("passphrase")

    @property
    def radius_configuration(self) -> WifiNonEnterpriseRadiusConfiguration | None:
        return self._optional("radiusConfiguration", WifiNonEnterpriseRadiusConfiguration.from_raw)

    @property
    def sae_configuration(self) -> WifiSaeConfiguration:
        return self._required("saeConfiguration", WifiSaeConfiguration.from_raw)

    @property
    def type(self) -> str:
        return self._required("type")


class WifiWpa3PersonalSecurityConfigurationOverview(Model):
    """WifiWpa3PersonalSecurityConfigurationOverview object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        type: str = "WPA3_PERSONAL",
    ) -> None:
        super().__init__(
            {
                "type": type,
            }
        )

    @property
    def type(self) -> str:
        return self._required("type")


class WiredClientDetails(Model):
    """WiredClientDetails object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        access: LocalClientAccessDetails,
        id: str,
        mac_address: str,
        name: str,
        uplink_device_id: str,
        connected_at: str | Unset = UNSET,
        ip_address: str | Unset = UNSET,
        type: str = "WIRED",
    ) -> None:
        super().__init__(
            {
                "access": access,
                "connectedAt": connected_at,
                "id": id,
                "ipAddress": ip_address,
                "macAddress": mac_address,
                "name": name,
                "type": type,
                "uplinkDeviceId": uplink_device_id,
            }
        )

    @property
    def access(self) -> LocalClientAccessDetails:
        return self._required("access", decode_local_client_access_details)

    @property
    def connected_at(self) -> str | None:
        return self._optional("connectedAt")

    @property
    def id(self) -> str:
        return self._required("id")

    @property
    def ip_address(self) -> str | None:
        return self._optional("ipAddress")

    @property
    def mac_address(self) -> str:
        return self._required("macAddress")

    @property
    def name(self) -> str:
        return self._required("name")

    @property
    def type(self) -> str:
        return self._required("type")

    @property
    def uplink_device_id(self) -> str:
        return self._required("uplinkDeviceId")


class WiredClientOverview(Model):
    """WiredClientOverview object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        access: LocalClientAccessOverview,
        id: str,
        mac_address: str,
        name: str,
        uplink_device_id: str,
        connected_at: str | Unset = UNSET,
        ip_address: str | Unset = UNSET,
        type: str = "WIRED",
    ) -> None:
        super().__init__(
            {
                "access": access,
                "connectedAt": connected_at,
                "id": id,
                "ipAddress": ip_address,
                "macAddress": mac_address,
                "name": name,
                "type": type,
                "uplinkDeviceId": uplink_device_id,
            }
        )

    @property
    def access(self) -> LocalClientAccessOverview:
        return self._required("access", decode_local_client_access_overview)

    @property
    def connected_at(self) -> str | None:
        return self._optional("connectedAt")

    @property
    def id(self) -> str:
        return self._required("id")

    @property
    def ip_address(self) -> str | None:
        return self._optional("ipAddress")

    @property
    def mac_address(self) -> str:
        return self._required("macAddress")

    @property
    def name(self) -> str:
        return self._required("name")

    @property
    def type(self) -> str:
        return self._required("type")

    @property
    def uplink_device_id(self) -> str:
        return self._required("uplinkDeviceId")


class WireguardServerOverview(Model):
    """WireguardServerOverview object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        enabled: bool,
        id: str,
        metadata: UserDefinedOrDerivedEntityMetadata,
        name: str,
        type: str = "WIREGUARD",
    ) -> None:
        super().__init__(
            {
                "enabled": enabled,
                "id": id,
                "metadata": metadata,
                "name": name,
                "type": type,
            }
        )

    @property
    def enabled(self) -> bool:
        return self._required("enabled")

    @property
    def id(self) -> str:
        return self._required("id")

    @property
    def metadata(self) -> UserDefinedOrDerivedEntityMetadata:
        return self._required("metadata", decode_user_defined_or_derived_entity_metadata)

    @property
    def name(self) -> str:
        return self._required("name")

    @property
    def type(self) -> str:
        return self._required("type")


class WirelessClientDetails(Model):
    """WirelessClientDetails object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        access: LocalClientAccessDetails,
        id: str,
        mac_address: str,
        name: str,
        uplink_device_id: str,
        connected_at: str | Unset = UNSET,
        ip_address: str | Unset = UNSET,
        type: str = "WIRELESS",
    ) -> None:
        super().__init__(
            {
                "access": access,
                "connectedAt": connected_at,
                "id": id,
                "ipAddress": ip_address,
                "macAddress": mac_address,
                "name": name,
                "type": type,
                "uplinkDeviceId": uplink_device_id,
            }
        )

    @property
    def access(self) -> LocalClientAccessDetails:
        return self._required("access", decode_local_client_access_details)

    @property
    def connected_at(self) -> str | None:
        return self._optional("connectedAt")

    @property
    def id(self) -> str:
        return self._required("id")

    @property
    def ip_address(self) -> str | None:
        return self._optional("ipAddress")

    @property
    def mac_address(self) -> str:
        return self._required("macAddress")

    @property
    def name(self) -> str:
        return self._required("name")

    @property
    def type(self) -> str:
        return self._required("type")

    @property
    def uplink_device_id(self) -> str:
        return self._required("uplinkDeviceId")


class WirelessClientOverview(Model):
    """WirelessClientOverview object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        access: LocalClientAccessOverview,
        id: str,
        mac_address: str,
        name: str,
        uplink_device_id: str,
        connected_at: str | Unset = UNSET,
        ip_address: str | Unset = UNSET,
        type: str = "WIRELESS",
    ) -> None:
        super().__init__(
            {
                "access": access,
                "connectedAt": connected_at,
                "id": id,
                "ipAddress": ip_address,
                "macAddress": mac_address,
                "name": name,
                "type": type,
                "uplinkDeviceId": uplink_device_id,
            }
        )

    @property
    def access(self) -> LocalClientAccessOverview:
        return self._required("access", decode_local_client_access_overview)

    @property
    def connected_at(self) -> str | None:
        return self._optional("connectedAt")

    @property
    def id(self) -> str:
        return self._required("id")

    @property
    def ip_address(self) -> str | None:
        return self._optional("ipAddress")

    @property
    def mac_address(self) -> str:
        return self._required("macAddress")

    @property
    def name(self) -> str:
        return self._required("name")

    @property
    def type(self) -> str:
        return self._required("type")

    @property
    def uplink_device_id(self) -> str:
        return self._required("uplinkDeviceId")


class WirelessRadioOverview(Model):
    """WirelessRadioOverview object."""

    __slots__ = ()

    def __init__(
        self,
        *,
        channel_width_m_hz: int,
        frequency_g_hz: float,
        tx_power_mode: WirelessRadioOverviewTxPowerMode | str,
        wlan_standard: WirelessRadioOverviewWlanStandard | str,
        channel: int | Unset = UNSET,
    ) -> None:
        super().__init__(
            {
                "channel": channel,
                "channelWidthMHz": channel_width_m_hz,
                "frequencyGHz": frequency_g_hz,
                "txPowerMode": tx_power_mode,
                "wlanStandard": wlan_standard,
            }
        )

    @property
    def channel(self) -> int | None:
        return self._optional("channel")

    @property
    def channel_width_m_hz(self) -> int:
        return self._required("channelWidthMHz")

    @property
    def frequency_g_hz(self) -> float:
        return self._required("frequencyGHz")

    @property
    def tx_power_mode(self) -> WirelessRadioOverviewTxPowerMode | str:
        return self._required("txPowerMode", open_enum(WirelessRadioOverviewTxPowerMode))

    @property
    def wlan_standard(self) -> WirelessRadioOverviewWlanStandard | str:
        return self._required("wlanStandard", open_enum(WirelessRadioOverviewWlanStandard))


class WirelessRadioOverviewTxPowerMode(str, Enum):
    """Known values. Newer values are returned as plain strings."""

    AUTO = "AUTO"
    LOW = "LOW"
    MEDIUM = "MEDIUM"
    HIGH = "HIGH"
    CUSTOM = "CUSTOM"
    DISABLED = "DISABLED"


class WirelessRadioOverviewWlanStandard(str, Enum):
    """Known values. Newer values are returned as plain strings."""

    N802_11A = "802.11a"
    N802_11B = "802.11b"
    N802_11G = "802.11g"
    N802_11N = "802.11n"
    N802_11AC = "802.11ac"
    N802_11AX = "802.11ax"
    N802_11BE = "802.11be"
    N802_11AH = "802.11ah"


AclRule = Union[IpAclRule, MacAclRule, UnknownVariant]
AclRuleDeviceFilter = Union[AclRuleDevicesFilter, UnknownVariant]
AclRuleObject = Union[IpAclRule, MacAclRule, UnknownVariant]
AclRuleUpdate = Union[IpAclRuleCreateUpdate, MacAclRuleCreateUpdate, UnknownVariant]
BlackoutScheduleConfigurationPerDay = Union[
    WifiBlackoutScheduleConfigurationPerAllDay, WifiBlackoutScheduleConfigurationPerDayWithTimeRange, UnknownVariant
]
BroadcastingDeviceFilter = Union[WifiDeviceTagsFilter, WifiDevicesFilter, UnknownVariant]
ClientActionRequest = Union[GuestAccessAuthorizationRequest, GuestAccessUnauthorizationRequest, UnknownVariant]
ClientActionResponse = Union[GuestAccessAuthorizationResponse, GuestAccessUnauthorizationResponse, UnknownVariant]
ClientDetails = Union[
    TeleportClientConnectionDetails,
    VpnClientConnectionDetails,
    WiredClientDetails,
    WirelessClientDetails,
    UnknownVariant,
]
ClientOverview = Union[
    TeleportClientConnectionOverview,
    VpnClientConnectionOverview,
    WiredClientOverview,
    WirelessClientOverview,
    UnknownVariant,
]
CreateOrUpdateDnsPolicy = Union[
    DnsARecordCreateUpdate,
    DnsAaaaRecordCreateUpdate,
    DnsCnameRecordCreateUpdate,
    DnsForwardDomainPolicyCreateUpdate,
    DnsMxRecordCreateUpdate,
    DnsSrvRecordCreateUpdate,
    DnsTxtRecordCreateUpdate,
    UnknownVariant,
]
CreateOrUpdateNetwork = Union[
    GatewayManagedNetworkCreateUpdate, SwitchManagedNetworkCreateUpdate, UnmanagedNetworkCreateUpdate, UnknownVariant
]
CreateOrUpdateTrafficMatchingList = Union[
    IpV4TrafficMatchingListCreateUpdate,
    IpV6TrafficMatchingListCreateUpdate,
    PortTrafficMatchingListCreateUpdate,
    UnknownVariant,
]
DeviceActionRequest = Union[DeviceRestartRequest, UnknownVariant]
DnsAssistanceConfiguration = Union[
    WifiDnsAssistanceAutoConfiguration, WifiDnsAssistanceManualConfiguration, UnknownVariant
]
DnsPolicy = Union[
    DnsARecord,
    DnsAaaaRecord,
    DnsCnameRecord,
    DnsForwardDomainPolicy,
    DnsMxRecord,
    DnsSrvRecord,
    DnsTxtRecord,
    UnknownVariant,
]
FirewallPolicyAction = Union[
    FirewallPolicyActionAllow, FirewallPolicyActionBlock, FirewallPolicyActionReject, UnknownVariant
]
FirewallPolicyDestinationTrafficFilter = Union[
    FirewallPolicyDestinationApplicationCategoryFilter,
    FirewallPolicyDestinationApplicationFilter,
    FirewallPolicyDestinationDomainFilter,
    FirewallPolicyDestinationIpAddressFilter,
    FirewallPolicyDestinationIpv6IidFilter,
    FirewallPolicyDestinationNetworkFilter,
    FirewallPolicyDestinationPortFilter,
    FirewallPolicyDestinationRegionFilter,
    FirewallPolicyDestinationSiteToSiteVpnTunnelFilter,
    FirewallPolicyDestinationVpnServerFilter,
    UnknownVariant,
]
FirewallPolicyDomainFilter = Union[FirewallPolicySpecificDomainFilter, UnknownVariant]
FirewallPolicyIpAddressFilter = Union[
    FirewallPolicyIpAddressTrafficMatchingListFilter, FirewallPolicySpecificIpAddressFilter, UnknownVariant
]
FirewallPolicyIpProtocolScope = Union[
    FirewallPolicyIpv4AndIpv6ProtocolScope,
    FirewallPolicyIpv4ProtocolScope,
    FirewallPolicyIpv6ProtocolScope,
    UnknownVariant,
]
FirewallPolicyIpv4AndIpv6NamedProtocol = Union[FirewallPolicyIpv4AndIpv6NamedProtocolDefault, UnknownVariant]
FirewallPolicyIpv4AndIpv6Protocol = Union[
    FirewallPolicyIpv4AndIpv6NamedProtocolFilter,
    FirewallPolicyIpv4AndIpv6ProtocolNumber,
    FirewallPolicyIpv4AndIpv6ProtocolPresetFilter,
    UnknownVariant,
]
FirewallPolicyIpv4AndIpv6ProtocolPreset = Union[FirewallPolicyIpv4AndIpv6ProtocolPresetTcpUdp, UnknownVariant]
FirewallPolicyIpv4NamedProtocol = Union[
    FirewallPolicyIpv4NamedProtocolDefault, FirewallPolicyIpv4NamedProtocolIcmp, UnknownVariant
]
FirewallPolicyIpv4Protocol = Union[
    FirewallPolicyIpv4NamedProtocolFilter,
    FirewallPolicyIpv4ProtocolNumber,
    FirewallPolicyIpv4ProtocolPresetFilter,
    UnknownVariant,
]
FirewallPolicyIpv4ProtocolPreset = Union[FirewallPolicyIpv4ProtocolPresetTcpUdp, UnknownVariant]
FirewallPolicyIpv6NamedProtocol = Union[
    FirewallPolicyIpv6NamedProtocolDefault, FirewallPolicyIpv6NamedProtocolIcmpv6, UnknownVariant
]
FirewallPolicyIpv6Protocol = Union[
    FirewallPolicyIpv4ProtocolNumber,
    FirewallPolicyIpv6NamedProtocolFilter,
    FirewallPolicyIpv6ProtocolPresetFilter,
    UnknownVariant,
]
FirewallPolicyIpv6ProtocolPreset = Union[FirewallPolicyIpv6ProtocolPresetTcpUdp, UnknownVariant]
FirewallPolicyPortFilter = Union[FirewallPolicyPortReferenceFilter, FirewallPolicyPortValueFilter, UnknownVariant]
FirewallPolicySourceTrafficFilter = Union[
    FirewallPolicySourceDomainFilter,
    FirewallPolicySourceIpAddressFilter,
    FirewallPolicySourceIpv6IidFilter,
    FirewallPolicySourceMacAddressFilter,
    FirewallPolicySourceNetworkFilter,
    FirewallPolicySourcePortFilter,
    FirewallPolicySourceRegionFilter,
    FirewallPolicySourceSiteToSiteVpnTunnelFilter,
    FirewallPolicySourceVpnServerFilter,
    UnknownVariant,
]
FirewallSchedule = Union[
    FirewallScheduleCustom,
    FirewallScheduleEveryDay,
    FirewallScheduleEveryWeek,
    FirewallScheduleOneTimeOnly,
    UnknownVariant,
]
GatewayManagedIpv4DhcpConfiguration = Union[
    GatewayManagedIpv4DhcpServerConfiguration, Ipv4DhcpRelayConfiguration, UnknownVariant
]
IpAclRuleEndpoint = Union[
    IpAclRuleNetworkEndpointFilter, IpAclRulePortEndpointFilter, IpAclRuleSubnetEndpointFilter, UnknownVariant
]
IpAddressSelector = Union[IpAddressRangeSelector, SingleIpAddressSelector, UnknownVariant]
IpMatching = Union[
    FirewallPolicyIpMatchingIpAddress, FirewallPolicyIpMatchingRange, FirewallPolicyIpMatchingSubnet, UnknownVariant
]
Ipv4Matching = Union[AddressIpv4Matching, AddressRangeIpv4Matching, SubnetIpv4Matching, UnknownVariant]
Ipv6Matching = Union[AddressIpv6Matching, SubnetIpv6Matching, UnknownVariant]
LagDetails = Union[LocalLagGlobal, McLagGlobal, SwitchStackLagGlobal, UnknownVariant]
LocalClientAccessDetails = Union[DefaultClientAccessDetails, GuestAccessDetails, UnknownVariant]
LocalClientAccessOverview = Union[DefaultClientAccessOverview, GuestAccessOverview, UnknownVariant]
MDnsFilteringConfiguration = Union[WifiMdnsProxyAutoConfiguration, WifiMdnsProxyCustomConfiguration, UnknownVariant]
MDnsProxyPolicy = Union[WifiMdnsProxyAllowPolicy, WifiMdnsProxyBlockPolicy, UnknownVariant]
MDnsService = Union[WifiMdnsProxyCustomService, WifiMdnsProxyPredefinedService, UnknownVariant]
MacAclRuleEndpoint = Union[MacAclRuleMacAddressEndpointFilter, UnknownVariant]
MulticastFilteringPolicy = Union[WifiMulticastFilteringAllowPolicy, WifiMulticastFilteringBlockPolicy, UnknownVariant]
NetworkDetails = Union[
    GatewayManagedNetworkDetails, SwitchManagedNetworkDetails, UnmanagedNetworkDetails, UnknownVariant
]
NetworkIpv6Configuration = Union[Ipv6StaticConfiguration, PrefixDelegationIpv6Configuration, UnknownVariant]
NetworkOverview = Union[
    GatewayManagedNetworkOverview, SwitchManagedNetworkOverview, UnmanagedNetworkOverview, UnknownVariant
]
PortActionRequest = Union[PortPoEPowerCycleRequest, UnknownVariant]
PortMatching = Union[NumberPortMatching, NumberRangePortMatching, UnknownVariant]
SiteToSiteVpnTunnelMetadata = Union[
    IntegrationDerivedSiteToSiteTunnelMetadata, UserDefinedEntityMetadata, UnknownVariant
]
SiteToSiteVpnTunnelOverview = Union[
    SiteToSiteIpsecTunnelOverview, SiteToSiteOpenVpnTunnelOverview, SiteToSiteWireguardTunnelOverview, UnknownVariant
]
SwitchManagedIpv4DhcpConfiguration = Union[Ipv4DhcpRelayConfiguration, Ipv4DhcpServerConfiguration, UnknownVariant]
TeleportClientAccessDetails = Union[DefaultClientAccessDetails, UnknownVariant]
TeleportClientAccessOverview = Union[DefaultClientAccessOverview, UnknownVariant]
TrafficMatchingList = Union[IpV4TrafficMatchingList, IpV6TrafficMatchingList, PortTrafficMatchingList, UnknownVariant]
UserDefinedOrDerivedEntityMetadata = Union[DerivedEntityMetadata, UserDefinedEntityMetadata, UnknownVariant]
UserOrDerivedOrOrchestratedEntityMetadata = Union[
    DerivedEntityMetadata, OrchestratedEntityMetadata, UserDefinedEntityMetadata, UnknownVariant
]
UserOrOrchestratedEntityMetadata = Union[OrchestratedEntityMetadata, UserDefinedEntityMetadata, UnknownVariant]
UserOrSystemDefinedEntityMetadata = Union[SystemDefinedEntityMetadata, UserDefinedEntityMetadata, UnknownVariant]
UserOrSystemDefinedOrDerivedEntityMetadata = Union[
    DerivedEntityMetadata, SystemDefinedEntityMetadata, UserDefinedEntityMetadata, UnknownVariant
]
UserOrSystemDefinedOrOrchestratedEntityMetadata = Union[
    OrchestratedEntityMetadata, SystemDefinedEntityMetadata, UserDefinedEntityMetadata, UnknownVariant
]
VpnClientAccessDetails = Union[DefaultClientAccessDetails, UnknownVariant]
VpnClientAccessOverview = Union[DefaultClientAccessOverview, UnknownVariant]
VpnServerOverview = Union[
    L2TpServerOverview,
    OpenVpnServerOverview,
    PptpServerOverview,
    UidVpnServerOverview,
    WireguardServerOverview,
    UnknownVariant,
]
WanNatOutboundConfiguration = Union[NatOutboundAutoConfiguration, NatOutboundStaticConfiguration, UnknownVariant]
WifiBroadcastCreateOrUpdate = Union[
    IotOptimizedWifiBroadcastCreateUpdate, StandardWifiBroadcastCreateUpdate, UnknownVariant
]
WifiBroadcastDetails = Union[IotOptimizedWifiBroadcastDetail, StandardWifiBroadcastDetail, UnknownVariant]
WifiBroadcastOverview = Union[IotOptimizedWifiBroadcastOverview, StandardWifiBroadcastOverview, UnknownVariant]
WifiHotspotConfiguration = Union[WifiCaptivePortalConfigurationDetail, WifiPasspointConfigurationDetail, UnknownVariant]
WifiNetworkReference = Union[WifiNativeNetwork, WifiSpecificNetwork, UnknownVariant]
WifiRadiusNasIdConfiguration = Union[WifiDerivedNasId, WifiUserDefinedNasId, UnknownVariant]
WifiSecurityConfigurationDetailObject = Union[
    WifiOpenSecurityConfigurationDetail,
    WifiWpa2EnterpriseSecurityConfigurationDetail,
    WifiWpa2PersonalSecurityConfigurationDetail,
    WifiWpa2Wpa3EnterpriseSecurityConfigurationDetail,
    WifiWpa2Wpa3PersonalSecurityConfigurationDetail,
    WifiWpa3EnterpriseSecurityConfigurationDetail,
    WifiWpa3PersonalSecurityConfigurationDetail,
    UnknownVariant,
]
WifiSecurityConfigurationOverview = Union[
    WifiOpenSecurityConfigurationOverview,
    WifiWpa2EnterpriseSecurityConfigurationOverview,
    WifiWpa2PersonalSecurityConfigurationOverview,
    WifiWpa2Wpa3EnterpriseSecurityConfigurationOverview,
    WifiWpa2Wpa3PersonalSecurityConfigurationOverview,
    WifiWpa3EnterpriseSecurityConfigurationOverview,
    WifiWpa3PersonalSecurityConfigurationOverview,
    UnknownVariant,
]

# Code generated from the official UniFi Network API v11.1.65. DO NOT EDIT.
from __future__ import annotations

from collections.abc import Iterator
from typing import Any, List

from ...core import Download, Transport, Upload
from ...core.http import segment
from ...core.model import list_of, map_of, open_enum
from ...core.pagination import iterate_offset, iterate_token
from ...core.stream import Stream
from .models import (
    AclRule,
    AclRuleObject,
    AclRuleOrdering,
    AclRulePage,
    AclRuleUpdate,
    AdoptedDeviceDetails,
    AdoptedDeviceOverview,
    AdoptedDeviceOverviewPage,
    ApplicationInfo,
    ClientActionRequest,
    ClientActionResponse,
    ClientDetails,
    ClientOverview,
    ClientOverviewPage,
    CountryDefinition,
    CountryDefinitionPage,
    CreateOrUpdateDnsPolicy,
    CreateOrUpdateFirewallPolicy,
    CreateOrUpdateFirewallZone,
    CreateOrUpdateNetwork,
    CreateOrUpdateTrafficMatchingList,
    DeviceActionRequest,
    DeviceAdoptionRequest,
    DevicePendingAdoption,
    DevicePendingAdoptionPage,
    DeviceTag,
    DeviceTagPage,
    DnsPolicy,
    DnsPolicyPage,
    DpiApplication,
    DpiApplicationPage,
    DpiCategory,
    DpiCategoryPage,
    FirewallPolicy,
    FirewallPolicyOrdering,
    FirewallPolicyPage,
    FirewallZone,
    FirewallZonesPage,
    HotspotGuest,
    HotspotGuestPage,
    HotspotGuestPersonalWifiPassword,
    HotspotGuestUnauthorizationResult,
    HotspotVoucherCreationRequest,
    HotspotVoucherDetailPage,
    HotspotVoucherDetails,
    LagDetails,
    LagPage,
    LatestStatisticsForADevice,
    McLagDomain,
    McLagDomainDtoPage,
    NetworkDetails,
    NetworkOverview,
    NetworkOverviewPage,
    NetworkReferences,
    PatchFirewallPolicy,
    PortActionRequest,
    RadiusProfileOverview,
    RadiusProfileOverviewPage,
    SiteOverview,
    SiteOverviewPage,
    SiteToSiteVpnTunnelOverview,
    SiteToSiteVpnTunnelOverviewPage,
    SwitchStack,
    SwitchStackDtoPage,
    TrafficMatchingList,
    TrafficMatchingListsPage,
    VoucherCreationResult,
    VoucherDeletionResults,
    VpnServerOverview,
    VpnServerOverviewPage,
    WanOverview,
    WanOverviewPage,
    WifiBroadcastCreateOrUpdate,
    WifiBroadcastDetails,
    WifiBroadcastOverview,
    WifiBroadcastPage,
    decode_acl_rule,
    decode_acl_rule_object,
    decode_acl_rule_update,
    decode_client_action_request,
    decode_client_action_response,
    decode_client_details,
    decode_client_overview,
    decode_create_or_update_dns_policy,
    decode_create_or_update_network,
    decode_create_or_update_traffic_matching_list,
    decode_device_action_request,
    decode_dns_policy,
    decode_lag_details,
    decode_network_details,
    decode_network_overview,
    decode_port_action_request,
    decode_site_to_site_vpn_tunnel_overview,
    decode_traffic_matching_list,
    decode_vpn_server_overview,
    decode_wifi_broadcast_create_or_update,
    decode_wifi_broadcast_details,
    decode_wifi_broadcast_overview,
)


class AclRulesApi:
    def __init__(self, transport: Transport) -> None:
        self._transport = transport

    def list(
        self,
        site_id: str,
        *,
        filter: str | None = None,
        limit: int | None = None,
        offset: int | None = None,
        timeout: float | None = None,
    ) -> AclRulePage:
        """GET /v1/sites/{siteId}/acl-rules"""
        return self._transport.request(
            "GET",
            f"/v1/sites/{segment(site_id)}/acl-rules",
            query={"filter": filter, "limit": limit, "offset": offset},
            decode=AclRulePage.from_raw,
            timeout=timeout,
        )

    def iter_all(
        self,
        site_id: str,
        *,
        filter: str | None = None,
        limit: int | None = None,
        timeout: float | None = None,
    ) -> Iterator[AclRuleObject]:
        """Yield every item, requesting further pages only when they are needed."""
        return iterate_offset(
            lambda cursor: self.list(
                site_id, filter=filter, limit=200 if limit is None else limit, offset=cursor, timeout=timeout
            ),
            total="totalCount",
        )

    def create(
        self,
        site_id: str,
        *,
        body: AclRuleUpdate,
        timeout: float | None = None,
    ) -> AclRule:
        """POST /v1/sites/{siteId}/acl-rules"""
        return self._transport.request(
            "POST",
            f"/v1/sites/{segment(site_id)}/acl-rules",
            body=body,
            decode=decode_acl_rule,
            timeout=timeout,
        )

    def get_ordering(
        self,
        site_id: str,
        *,
        timeout: float | None = None,
    ) -> AclRuleOrdering:
        """GET /v1/sites/{siteId}/acl-rules/ordering"""
        return self._transport.request(
            "GET",
            f"/v1/sites/{segment(site_id)}/acl-rules/ordering",
            decode=AclRuleOrdering.from_raw,
            timeout=timeout,
        )

    def update_ordering(
        self,
        site_id: str,
        *,
        body: AclRuleOrdering,
        timeout: float | None = None,
    ) -> AclRuleOrdering:
        """PUT /v1/sites/{siteId}/acl-rules/ordering"""
        return self._transport.request(
            "PUT",
            f"/v1/sites/{segment(site_id)}/acl-rules/ordering",
            body=body,
            decode=AclRuleOrdering.from_raw,
            timeout=timeout,
        )

    def delete(
        self,
        acl_rule_id: str,
        site_id: str,
        *,
        timeout: float | None = None,
    ) -> None:
        """DELETE /v1/sites/{siteId}/acl-rules/{aclRuleId}"""
        return self._transport.request(
            "DELETE",
            f"/v1/sites/{segment(site_id)}/acl-rules/{segment(acl_rule_id)}",
            empty=True,
            timeout=timeout,
        )

    def get(
        self,
        acl_rule_id: str,
        site_id: str,
        *,
        timeout: float | None = None,
    ) -> AclRule:
        """GET /v1/sites/{siteId}/acl-rules/{aclRuleId}"""
        return self._transport.request(
            "GET",
            f"/v1/sites/{segment(site_id)}/acl-rules/{segment(acl_rule_id)}",
            decode=decode_acl_rule,
            timeout=timeout,
        )

    def update(
        self,
        acl_rule_id: str,
        site_id: str,
        *,
        body: AclRuleUpdate,
        timeout: float | None = None,
    ) -> AclRule:
        """PUT /v1/sites/{siteId}/acl-rules/{aclRuleId}"""
        return self._transport.request(
            "PUT",
            f"/v1/sites/{segment(site_id)}/acl-rules/{segment(acl_rule_id)}",
            body=body,
            decode=decode_acl_rule,
            timeout=timeout,
        )


class ClientsApi:
    def __init__(self, transport: Transport) -> None:
        self._transport = transport

    def list(
        self,
        site_id: str,
        *,
        filter: str | None = None,
        limit: int | None = None,
        offset: int | None = None,
        timeout: float | None = None,
    ) -> ClientOverviewPage:
        """GET /v1/sites/{siteId}/clients"""
        return self._transport.request(
            "GET",
            f"/v1/sites/{segment(site_id)}/clients",
            query={"filter": filter, "limit": limit, "offset": offset},
            decode=ClientOverviewPage.from_raw,
            timeout=timeout,
        )

    def iter_all(
        self,
        site_id: str,
        *,
        filter: str | None = None,
        limit: int | None = None,
        timeout: float | None = None,
    ) -> Iterator[ClientOverview]:
        """Yield every item, requesting further pages only when they are needed."""
        return iterate_offset(
            lambda cursor: self.list(
                site_id, filter=filter, limit=200 if limit is None else limit, offset=cursor, timeout=timeout
            ),
            total="totalCount",
        )

    def get(
        self,
        client_id: str,
        site_id: str,
        *,
        timeout: float | None = None,
    ) -> ClientDetails:
        """GET /v1/sites/{siteId}/clients/{clientId}"""
        return self._transport.request(
            "GET",
            f"/v1/sites/{segment(site_id)}/clients/{segment(client_id)}",
            decode=decode_client_details,
            timeout=timeout,
        )

    def execute_action(
        self,
        client_id: str,
        site_id: str,
        *,
        body: ClientActionRequest,
        timeout: float | None = None,
    ) -> ClientActionResponse:
        """POST /v1/sites/{siteId}/clients/{clientId}/actions"""
        return self._transport.request(
            "POST",
            f"/v1/sites/{segment(site_id)}/clients/{segment(client_id)}/actions",
            body=body,
            decode=decode_client_action_response,
            timeout=timeout,
        )


class CountriesApi:
    def __init__(self, transport: Transport) -> None:
        self._transport = transport

    def list(
        self,
        *,
        filter: str | None = None,
        limit: int | None = None,
        offset: int | None = None,
        timeout: float | None = None,
    ) -> CountryDefinitionPage:
        """GET /v1/countries"""
        return self._transport.request(
            "GET",
            f"/v1/countries",
            query={"filter": filter, "limit": limit, "offset": offset},
            decode=CountryDefinitionPage.from_raw,
            timeout=timeout,
        )

    def iter_all(
        self,
        *,
        filter: str | None = None,
        limit: int | None = None,
        timeout: float | None = None,
    ) -> Iterator[CountryDefinition]:
        """Yield every item, requesting further pages only when they are needed."""
        return iterate_offset(
            lambda cursor: self.list(
                filter=filter, limit=200 if limit is None else limit, offset=cursor, timeout=timeout
            ),
            total="totalCount",
        )


class DeviceTagsApi:
    def __init__(self, transport: Transport) -> None:
        self._transport = transport

    def list(
        self,
        site_id: str,
        *,
        filter: str | None = None,
        limit: int | None = None,
        offset: int | None = None,
        timeout: float | None = None,
    ) -> DeviceTagPage:
        """GET /v1/sites/{siteId}/device-tags"""
        return self._transport.request(
            "GET",
            f"/v1/sites/{segment(site_id)}/device-tags",
            query={"filter": filter, "limit": limit, "offset": offset},
            decode=DeviceTagPage.from_raw,
            timeout=timeout,
        )

    def iter_all(
        self,
        site_id: str,
        *,
        filter: str | None = None,
        limit: int | None = None,
        timeout: float | None = None,
    ) -> Iterator[DeviceTag]:
        """Yield every item, requesting further pages only when they are needed."""
        return iterate_offset(
            lambda cursor: self.list(
                site_id, filter=filter, limit=200 if limit is None else limit, offset=cursor, timeout=timeout
            ),
            total="totalCount",
        )


class DevicesApi:
    def __init__(self, transport: Transport) -> None:
        self._transport = transport

    def list(
        self,
        site_id: str,
        *,
        filter: str | None = None,
        limit: int | None = None,
        offset: int | None = None,
        timeout: float | None = None,
    ) -> AdoptedDeviceOverviewPage:
        """GET /v1/sites/{siteId}/devices"""
        return self._transport.request(
            "GET",
            f"/v1/sites/{segment(site_id)}/devices",
            query={"filter": filter, "limit": limit, "offset": offset},
            decode=AdoptedDeviceOverviewPage.from_raw,
            timeout=timeout,
        )

    def iter_all(
        self,
        site_id: str,
        *,
        filter: str | None = None,
        limit: int | None = None,
        timeout: float | None = None,
    ) -> Iterator[AdoptedDeviceOverview]:
        """Yield every item, requesting further pages only when they are needed."""
        return iterate_offset(
            lambda cursor: self.list(
                site_id, filter=filter, limit=200 if limit is None else limit, offset=cursor, timeout=timeout
            ),
            total="totalCount",
        )

    def adopt(
        self,
        site_id: str,
        *,
        body: DeviceAdoptionRequest,
        timeout: float | None = None,
    ) -> AdoptedDeviceDetails:
        """POST /v1/sites/{siteId}/devices"""
        return self._transport.request(
            "POST",
            f"/v1/sites/{segment(site_id)}/devices",
            body=body,
            decode=AdoptedDeviceDetails.from_raw,
            timeout=timeout,
        )

    def remove(
        self,
        device_id: str,
        site_id: str,
        *,
        timeout: float | None = None,
    ) -> None:
        """DELETE /v1/sites/{siteId}/devices/{deviceId}"""
        return self._transport.request(
            "DELETE",
            f"/v1/sites/{segment(site_id)}/devices/{segment(device_id)}",
            empty=True,
            timeout=timeout,
        )

    def get(
        self,
        device_id: str,
        site_id: str,
        *,
        timeout: float | None = None,
    ) -> AdoptedDeviceDetails:
        """GET /v1/sites/{siteId}/devices/{deviceId}"""
        return self._transport.request(
            "GET",
            f"/v1/sites/{segment(site_id)}/devices/{segment(device_id)}",
            decode=AdoptedDeviceDetails.from_raw,
            timeout=timeout,
        )

    def execute_action(
        self,
        device_id: str,
        site_id: str,
        *,
        body: DeviceActionRequest,
        timeout: float | None = None,
    ) -> None:
        """POST /v1/sites/{siteId}/devices/{deviceId}/actions"""
        return self._transport.request(
            "POST",
            f"/v1/sites/{segment(site_id)}/devices/{segment(device_id)}/actions",
            body=body,
            empty=True,
            timeout=timeout,
        )

    def execute_port_action(
        self,
        device_id: str,
        port_idx: int,
        site_id: str,
        *,
        body: PortActionRequest,
        timeout: float | None = None,
    ) -> None:
        """POST /v1/sites/{siteId}/devices/{deviceId}/interfaces/ports/{portIdx}/actions"""
        return self._transport.request(
            "POST",
            f"/v1/sites/{segment(site_id)}/devices/{segment(device_id)}/interfaces/ports/{segment(port_idx)}/actions",
            body=body,
            empty=True,
            timeout=timeout,
        )

    def get_latest_statistics(
        self,
        device_id: str,
        site_id: str,
        *,
        timeout: float | None = None,
    ) -> LatestStatisticsForADevice:
        """GET /v1/sites/{siteId}/devices/{deviceId}/statistics/latest"""
        return self._transport.request(
            "GET",
            f"/v1/sites/{segment(site_id)}/devices/{segment(device_id)}/statistics/latest",
            decode=LatestStatisticsForADevice.from_raw,
            timeout=timeout,
        )


class DnsApi:
    def __init__(self, transport: Transport) -> None:
        self._transport = transport

    def list_policies(
        self,
        site_id: str,
        *,
        filter: str | None = None,
        limit: int | None = None,
        offset: int | None = None,
        timeout: float | None = None,
    ) -> DnsPolicyPage:
        """GET /v1/sites/{siteId}/dns/policies"""
        return self._transport.request(
            "GET",
            f"/v1/sites/{segment(site_id)}/dns/policies",
            query={"filter": filter, "limit": limit, "offset": offset},
            decode=DnsPolicyPage.from_raw,
            timeout=timeout,
        )

    def iter_policies(
        self,
        site_id: str,
        *,
        filter: str | None = None,
        limit: int | None = None,
        timeout: float | None = None,
    ) -> Iterator[DnsPolicy]:
        """Yield every item, requesting further pages only when they are needed."""
        return iterate_offset(
            lambda cursor: self.list_policies(
                site_id, filter=filter, limit=200 if limit is None else limit, offset=cursor, timeout=timeout
            ),
            total="totalCount",
        )

    def create_policy(
        self,
        site_id: str,
        *,
        body: CreateOrUpdateDnsPolicy,
        timeout: float | None = None,
    ) -> DnsPolicy:
        """POST /v1/sites/{siteId}/dns/policies"""
        return self._transport.request(
            "POST",
            f"/v1/sites/{segment(site_id)}/dns/policies",
            body=body,
            decode=decode_dns_policy,
            timeout=timeout,
        )

    def delete_policy(
        self,
        dns_policy_id: str,
        site_id: str,
        *,
        timeout: float | None = None,
    ) -> None:
        """DELETE /v1/sites/{siteId}/dns/policies/{dnsPolicyId}"""
        return self._transport.request(
            "DELETE",
            f"/v1/sites/{segment(site_id)}/dns/policies/{segment(dns_policy_id)}",
            empty=True,
            timeout=timeout,
        )

    def get_policy(
        self,
        dns_policy_id: str,
        site_id: str,
        *,
        timeout: float | None = None,
    ) -> DnsPolicy:
        """GET /v1/sites/{siteId}/dns/policies/{dnsPolicyId}"""
        return self._transport.request(
            "GET",
            f"/v1/sites/{segment(site_id)}/dns/policies/{segment(dns_policy_id)}",
            decode=decode_dns_policy,
            timeout=timeout,
        )

    def update_policy(
        self,
        dns_policy_id: str,
        site_id: str,
        *,
        body: CreateOrUpdateDnsPolicy,
        timeout: float | None = None,
    ) -> DnsPolicy:
        """PUT /v1/sites/{siteId}/dns/policies/{dnsPolicyId}"""
        return self._transport.request(
            "PUT",
            f"/v1/sites/{segment(site_id)}/dns/policies/{segment(dns_policy_id)}",
            body=body,
            decode=decode_dns_policy,
            timeout=timeout,
        )


class DpiApi:
    def __init__(self, transport: Transport) -> None:
        self._transport = transport

    def list_applications(
        self,
        *,
        filter: str | None = None,
        limit: int | None = None,
        offset: int | None = None,
        timeout: float | None = None,
    ) -> DpiApplicationPage:
        """GET /v1/dpi/applications"""
        return self._transport.request(
            "GET",
            f"/v1/dpi/applications",
            query={"filter": filter, "limit": limit, "offset": offset},
            decode=DpiApplicationPage.from_raw,
            timeout=timeout,
        )

    def iter_applications(
        self,
        *,
        filter: str | None = None,
        limit: int | None = None,
        timeout: float | None = None,
    ) -> Iterator[DpiApplication]:
        """Yield every item, requesting further pages only when they are needed."""
        return iterate_offset(
            lambda cursor: self.list_applications(
                filter=filter, limit=200 if limit is None else limit, offset=cursor, timeout=timeout
            ),
            total="totalCount",
        )

    def list_categories(
        self,
        *,
        filter: str | None = None,
        limit: int | None = None,
        offset: int | None = None,
        timeout: float | None = None,
    ) -> DpiCategoryPage:
        """GET /v1/dpi/categories"""
        return self._transport.request(
            "GET",
            f"/v1/dpi/categories",
            query={"filter": filter, "limit": limit, "offset": offset},
            decode=DpiCategoryPage.from_raw,
            timeout=timeout,
        )

    def iter_categories(
        self,
        *,
        filter: str | None = None,
        limit: int | None = None,
        timeout: float | None = None,
    ) -> Iterator[DpiCategory]:
        """Yield every item, requesting further pages only when they are needed."""
        return iterate_offset(
            lambda cursor: self.list_categories(
                filter=filter, limit=200 if limit is None else limit, offset=cursor, timeout=timeout
            ),
            total="totalCount",
        )


class FirewallApi:
    def __init__(self, transport: Transport) -> None:
        self._transport = transport

    def list_policies(
        self,
        site_id: str,
        *,
        filter: str | None = None,
        limit: int | None = None,
        offset: int | None = None,
        timeout: float | None = None,
    ) -> FirewallPolicyPage:
        """GET /v1/sites/{siteId}/firewall/policies"""
        return self._transport.request(
            "GET",
            f"/v1/sites/{segment(site_id)}/firewall/policies",
            query={"filter": filter, "limit": limit, "offset": offset},
            decode=FirewallPolicyPage.from_raw,
            timeout=timeout,
        )

    def iter_policies(
        self,
        site_id: str,
        *,
        filter: str | None = None,
        limit: int | None = None,
        timeout: float | None = None,
    ) -> Iterator[FirewallPolicy]:
        """Yield every item, requesting further pages only when they are needed."""
        return iterate_offset(
            lambda cursor: self.list_policies(
                site_id, filter=filter, limit=200 if limit is None else limit, offset=cursor, timeout=timeout
            ),
            total="totalCount",
        )

    def create_policy(
        self,
        site_id: str,
        *,
        body: CreateOrUpdateFirewallPolicy,
        timeout: float | None = None,
    ) -> FirewallPolicy:
        """POST /v1/sites/{siteId}/firewall/policies"""
        return self._transport.request(
            "POST",
            f"/v1/sites/{segment(site_id)}/firewall/policies",
            body=body,
            decode=FirewallPolicy.from_raw,
            timeout=timeout,
        )

    def get_policies_ordering(
        self,
        site_id: str,
        *,
        destination_firewall_zone_id: str,
        source_firewall_zone_id: str,
        timeout: float | None = None,
    ) -> FirewallPolicyOrdering:
        """GET /v1/sites/{siteId}/firewall/policies/ordering"""
        return self._transport.request(
            "GET",
            f"/v1/sites/{segment(site_id)}/firewall/policies/ordering",
            query={
                "destinationFirewallZoneId": destination_firewall_zone_id,
                "sourceFirewallZoneId": source_firewall_zone_id,
            },
            decode=FirewallPolicyOrdering.from_raw,
            timeout=timeout,
        )

    def update_policies_ordering(
        self,
        site_id: str,
        *,
        destination_firewall_zone_id: str,
        source_firewall_zone_id: str,
        body: FirewallPolicyOrdering,
        timeout: float | None = None,
    ) -> FirewallPolicyOrdering:
        """PUT /v1/sites/{siteId}/firewall/policies/ordering"""
        return self._transport.request(
            "PUT",
            f"/v1/sites/{segment(site_id)}/firewall/policies/ordering",
            query={
                "destinationFirewallZoneId": destination_firewall_zone_id,
                "sourceFirewallZoneId": source_firewall_zone_id,
            },
            body=body,
            decode=FirewallPolicyOrdering.from_raw,
            timeout=timeout,
        )

    def delete_policy(
        self,
        firewall_policy_id: str,
        site_id: str,
        *,
        timeout: float | None = None,
    ) -> None:
        """DELETE /v1/sites/{siteId}/firewall/policies/{firewallPolicyId}"""
        return self._transport.request(
            "DELETE",
            f"/v1/sites/{segment(site_id)}/firewall/policies/{segment(firewall_policy_id)}",
            empty=True,
            timeout=timeout,
        )

    def get_policy(
        self,
        firewall_policy_id: str,
        site_id: str,
        *,
        timeout: float | None = None,
    ) -> FirewallPolicy:
        """GET /v1/sites/{siteId}/firewall/policies/{firewallPolicyId}"""
        return self._transport.request(
            "GET",
            f"/v1/sites/{segment(site_id)}/firewall/policies/{segment(firewall_policy_id)}",
            decode=FirewallPolicy.from_raw,
            timeout=timeout,
        )

    def patch_policy(
        self,
        firewall_policy_id: str,
        site_id: str,
        *,
        body: PatchFirewallPolicy,
        timeout: float | None = None,
    ) -> FirewallPolicy:
        """PATCH /v1/sites/{siteId}/firewall/policies/{firewallPolicyId}"""
        return self._transport.request(
            "PATCH",
            f"/v1/sites/{segment(site_id)}/firewall/policies/{segment(firewall_policy_id)}",
            body=body,
            decode=FirewallPolicy.from_raw,
            timeout=timeout,
        )

    def update_policy(
        self,
        firewall_policy_id: str,
        site_id: str,
        *,
        body: CreateOrUpdateFirewallPolicy,
        timeout: float | None = None,
    ) -> FirewallPolicy:
        """PUT /v1/sites/{siteId}/firewall/policies/{firewallPolicyId}"""
        return self._transport.request(
            "PUT",
            f"/v1/sites/{segment(site_id)}/firewall/policies/{segment(firewall_policy_id)}",
            body=body,
            decode=FirewallPolicy.from_raw,
            timeout=timeout,
        )

    def list_zones(
        self,
        site_id: str,
        *,
        filter: str | None = None,
        limit: int | None = None,
        offset: int | None = None,
        timeout: float | None = None,
    ) -> FirewallZonesPage:
        """GET /v1/sites/{siteId}/firewall/zones"""
        return self._transport.request(
            "GET",
            f"/v1/sites/{segment(site_id)}/firewall/zones",
            query={"filter": filter, "limit": limit, "offset": offset},
            decode=FirewallZonesPage.from_raw,
            timeout=timeout,
        )

    def iter_zones(
        self,
        site_id: str,
        *,
        filter: str | None = None,
        limit: int | None = None,
        timeout: float | None = None,
    ) -> Iterator[FirewallZone]:
        """Yield every item, requesting further pages only when they are needed."""
        return iterate_offset(
            lambda cursor: self.list_zones(
                site_id, filter=filter, limit=200 if limit is None else limit, offset=cursor, timeout=timeout
            ),
            total="totalCount",
        )

    def create_zone(
        self,
        site_id: str,
        *,
        body: CreateOrUpdateFirewallZone,
        timeout: float | None = None,
    ) -> FirewallZone:
        """POST /v1/sites/{siteId}/firewall/zones"""
        return self._transport.request(
            "POST",
            f"/v1/sites/{segment(site_id)}/firewall/zones",
            body=body,
            decode=FirewallZone.from_raw,
            timeout=timeout,
        )

    def delete_zone(
        self,
        firewall_zone_id: str,
        site_id: str,
        *,
        timeout: float | None = None,
    ) -> None:
        """DELETE /v1/sites/{siteId}/firewall/zones/{firewallZoneId}"""
        return self._transport.request(
            "DELETE",
            f"/v1/sites/{segment(site_id)}/firewall/zones/{segment(firewall_zone_id)}",
            empty=True,
            timeout=timeout,
        )

    def get_zone(
        self,
        firewall_zone_id: str,
        site_id: str,
        *,
        timeout: float | None = None,
    ) -> FirewallZone:
        """GET /v1/sites/{siteId}/firewall/zones/{firewallZoneId}"""
        return self._transport.request(
            "GET",
            f"/v1/sites/{segment(site_id)}/firewall/zones/{segment(firewall_zone_id)}",
            decode=FirewallZone.from_raw,
            timeout=timeout,
        )

    def update_zone(
        self,
        firewall_zone_id: str,
        site_id: str,
        *,
        body: CreateOrUpdateFirewallZone,
        timeout: float | None = None,
    ) -> FirewallZone:
        """PUT /v1/sites/{siteId}/firewall/zones/{firewallZoneId}"""
        return self._transport.request(
            "PUT",
            f"/v1/sites/{segment(site_id)}/firewall/zones/{segment(firewall_zone_id)}",
            body=body,
            decode=FirewallZone.from_raw,
            timeout=timeout,
        )


class HotspotApi:
    def __init__(self, transport: Transport) -> None:
        self._transport = transport

    def unauthorize_guests(
        self,
        site_id: str,
        *,
        filter: str,
        timeout: float | None = None,
    ) -> HotspotGuestUnauthorizationResult:
        """DELETE /v1/sites/{siteId}/hotspot/guests"""
        return self._transport.request(
            "DELETE",
            f"/v1/sites/{segment(site_id)}/hotspot/guests",
            query={"filter": filter},
            decode=HotspotGuestUnauthorizationResult.from_raw,
            timeout=timeout,
        )

    def list_guests(
        self,
        site_id: str,
        *,
        filter: str | None = None,
        limit: int | None = None,
        offset: int | None = None,
        timeout: float | None = None,
    ) -> HotspotGuestPage:
        """GET /v1/sites/{siteId}/hotspot/guests"""
        return self._transport.request(
            "GET",
            f"/v1/sites/{segment(site_id)}/hotspot/guests",
            query={"filter": filter, "limit": limit, "offset": offset},
            decode=HotspotGuestPage.from_raw,
            timeout=timeout,
        )

    def iter_guests(
        self,
        site_id: str,
        *,
        filter: str | None = None,
        limit: int | None = None,
        timeout: float | None = None,
    ) -> Iterator[HotspotGuest]:
        """Yield every item, requesting further pages only when they are needed."""
        return iterate_offset(
            lambda cursor: self.list_guests(
                site_id, filter=filter, limit=200 if limit is None else limit, offset=cursor, timeout=timeout
            ),
            total="totalCount",
        )

    def unauthorize_guest(
        self,
        guest_id: str,
        site_id: str,
        *,
        timeout: float | None = None,
    ) -> HotspotGuestUnauthorizationResult:
        """DELETE /v1/sites/{siteId}/hotspot/guests/{guestId}"""
        return self._transport.request(
            "DELETE",
            f"/v1/sites/{segment(site_id)}/hotspot/guests/{segment(guest_id)}",
            decode=HotspotGuestUnauthorizationResult.from_raw,
            timeout=timeout,
        )

    def get_guest(
        self,
        guest_id: str,
        site_id: str,
        *,
        timeout: float | None = None,
    ) -> HotspotGuest:
        """GET /v1/sites/{siteId}/hotspot/guests/{guestId}"""
        return self._transport.request(
            "GET",
            f"/v1/sites/{segment(site_id)}/hotspot/guests/{segment(guest_id)}",
            decode=HotspotGuest.from_raw,
            timeout=timeout,
        )

    def revoke_personal_wifi_password(
        self,
        guest_id: str,
        site_id: str,
        *,
        timeout: float | None = None,
    ) -> None:
        """DELETE /v1/sites/{siteId}/hotspot/guests/{guestId}/personal-wifi-password"""
        return self._transport.request(
            "DELETE",
            f"/v1/sites/{segment(site_id)}/hotspot/guests/{segment(guest_id)}/personal-wifi-password",
            empty=True,
            timeout=timeout,
        )

    def issue_personal_wifi_password(
        self,
        guest_id: str,
        site_id: str,
        *,
        timeout: float | None = None,
    ) -> HotspotGuestPersonalWifiPassword:
        """POST /v1/sites/{siteId}/hotspot/guests/{guestId}/personal-wifi-password"""
        return self._transport.request(
            "POST",
            f"/v1/sites/{segment(site_id)}/hotspot/guests/{segment(guest_id)}/personal-wifi-password",
            decode=HotspotGuestPersonalWifiPassword.from_raw,
            timeout=timeout,
        )

    def delete_vouchers(
        self,
        site_id: str,
        *,
        filter: str,
        timeout: float | None = None,
    ) -> VoucherDeletionResults:
        """DELETE /v1/sites/{siteId}/hotspot/vouchers"""
        return self._transport.request(
            "DELETE",
            f"/v1/sites/{segment(site_id)}/hotspot/vouchers",
            query={"filter": filter},
            decode=VoucherDeletionResults.from_raw,
            timeout=timeout,
        )

    def list_vouchers(
        self,
        site_id: str,
        *,
        filter: str | None = None,
        limit: int | None = None,
        offset: int | None = None,
        timeout: float | None = None,
    ) -> HotspotVoucherDetailPage:
        """GET /v1/sites/{siteId}/hotspot/vouchers"""
        return self._transport.request(
            "GET",
            f"/v1/sites/{segment(site_id)}/hotspot/vouchers",
            query={"filter": filter, "limit": limit, "offset": offset},
            decode=HotspotVoucherDetailPage.from_raw,
            timeout=timeout,
        )

    def iter_vouchers(
        self,
        site_id: str,
        *,
        filter: str | None = None,
        limit: int | None = None,
        timeout: float | None = None,
    ) -> Iterator[HotspotVoucherDetails]:
        """Yield every item, requesting further pages only when they are needed."""
        return iterate_offset(
            lambda cursor: self.list_vouchers(
                site_id, filter=filter, limit=1000 if limit is None else limit, offset=cursor, timeout=timeout
            ),
            total="totalCount",
        )

    def create_vouchers(
        self,
        site_id: str,
        *,
        body: HotspotVoucherCreationRequest,
        timeout: float | None = None,
    ) -> VoucherCreationResult:
        """POST /v1/sites/{siteId}/hotspot/vouchers"""
        return self._transport.request(
            "POST",
            f"/v1/sites/{segment(site_id)}/hotspot/vouchers",
            body=body,
            decode=VoucherCreationResult.from_raw,
            timeout=timeout,
        )

    def delete_voucher(
        self,
        site_id: str,
        voucher_id: str,
        *,
        timeout: float | None = None,
    ) -> VoucherDeletionResults:
        """DELETE /v1/sites/{siteId}/hotspot/vouchers/{voucherId}"""
        return self._transport.request(
            "DELETE",
            f"/v1/sites/{segment(site_id)}/hotspot/vouchers/{segment(voucher_id)}",
            decode=VoucherDeletionResults.from_raw,
            timeout=timeout,
        )

    def get_voucher(
        self,
        site_id: str,
        voucher_id: str,
        *,
        timeout: float | None = None,
    ) -> HotspotVoucherDetails:
        """GET /v1/sites/{siteId}/hotspot/vouchers/{voucherId}"""
        return self._transport.request(
            "GET",
            f"/v1/sites/{segment(site_id)}/hotspot/vouchers/{segment(voucher_id)}",
            decode=HotspotVoucherDetails.from_raw,
            timeout=timeout,
        )


class InfoApi:
    def __init__(self, transport: Transport) -> None:
        self._transport = transport

    def get(
        self,
        *,
        timeout: float | None = None,
    ) -> ApplicationInfo:
        """GET /v1/info"""
        return self._transport.request(
            "GET",
            f"/v1/info",
            decode=ApplicationInfo.from_raw,
            timeout=timeout,
        )


class NetworksApi:
    def __init__(self, transport: Transport) -> None:
        self._transport = transport

    def list(
        self,
        site_id: str,
        *,
        filter: str | None = None,
        limit: int | None = None,
        offset: int | None = None,
        timeout: float | None = None,
    ) -> NetworkOverviewPage:
        """GET /v1/sites/{siteId}/networks"""
        return self._transport.request(
            "GET",
            f"/v1/sites/{segment(site_id)}/networks",
            query={"filter": filter, "limit": limit, "offset": offset},
            decode=NetworkOverviewPage.from_raw,
            timeout=timeout,
        )

    def iter_all(
        self,
        site_id: str,
        *,
        filter: str | None = None,
        limit: int | None = None,
        timeout: float | None = None,
    ) -> Iterator[NetworkOverview]:
        """Yield every item, requesting further pages only when they are needed."""
        return iterate_offset(
            lambda cursor: self.list(
                site_id, filter=filter, limit=200 if limit is None else limit, offset=cursor, timeout=timeout
            ),
            total="totalCount",
        )

    def create(
        self,
        site_id: str,
        *,
        body: CreateOrUpdateNetwork,
        timeout: float | None = None,
    ) -> NetworkDetails:
        """POST /v1/sites/{siteId}/networks"""
        return self._transport.request(
            "POST",
            f"/v1/sites/{segment(site_id)}/networks",
            body=body,
            decode=decode_network_details,
            timeout=timeout,
        )

    def delete(
        self,
        network_id: str,
        site_id: str,
        *,
        force: bool | None = None,
        timeout: float | None = None,
    ) -> None:
        """DELETE /v1/sites/{siteId}/networks/{networkId}"""
        return self._transport.request(
            "DELETE",
            f"/v1/sites/{segment(site_id)}/networks/{segment(network_id)}",
            query={"force": force},
            empty=True,
            timeout=timeout,
        )

    def get(
        self,
        network_id: str,
        site_id: str,
        *,
        timeout: float | None = None,
    ) -> NetworkDetails:
        """GET /v1/sites/{siteId}/networks/{networkId}"""
        return self._transport.request(
            "GET",
            f"/v1/sites/{segment(site_id)}/networks/{segment(network_id)}",
            decode=decode_network_details,
            timeout=timeout,
        )

    def update(
        self,
        network_id: str,
        site_id: str,
        *,
        body: CreateOrUpdateNetwork,
        timeout: float | None = None,
    ) -> NetworkDetails:
        """PUT /v1/sites/{siteId}/networks/{networkId}"""
        return self._transport.request(
            "PUT",
            f"/v1/sites/{segment(site_id)}/networks/{segment(network_id)}",
            body=body,
            decode=decode_network_details,
            timeout=timeout,
        )

    def get_references(
        self,
        network_id: str,
        site_id: str,
        *,
        timeout: float | None = None,
    ) -> NetworkReferences:
        """GET /v1/sites/{siteId}/networks/{networkId}/references"""
        return self._transport.request(
            "GET",
            f"/v1/sites/{segment(site_id)}/networks/{segment(network_id)}/references",
            decode=NetworkReferences.from_raw,
            timeout=timeout,
        )


class PendingDevicesApi:
    def __init__(self, transport: Transport) -> None:
        self._transport = transport

    def list(
        self,
        *,
        filter: str | None = None,
        limit: int | None = None,
        offset: int | None = None,
        timeout: float | None = None,
    ) -> DevicePendingAdoptionPage:
        """GET /v1/pending-devices"""
        return self._transport.request(
            "GET",
            f"/v1/pending-devices",
            query={"filter": filter, "limit": limit, "offset": offset},
            decode=DevicePendingAdoptionPage.from_raw,
            timeout=timeout,
        )

    def iter_all(
        self,
        *,
        filter: str | None = None,
        limit: int | None = None,
        timeout: float | None = None,
    ) -> Iterator[DevicePendingAdoption]:
        """Yield every item, requesting further pages only when they are needed."""
        return iterate_offset(
            lambda cursor: self.list(
                filter=filter, limit=200 if limit is None else limit, offset=cursor, timeout=timeout
            ),
            total="totalCount",
        )


class RadiusApi:
    def __init__(self, transport: Transport) -> None:
        self._transport = transport

    def list_profiles(
        self,
        site_id: str,
        *,
        filter: str | None = None,
        limit: int | None = None,
        offset: int | None = None,
        timeout: float | None = None,
    ) -> RadiusProfileOverviewPage:
        """GET /v1/sites/{siteId}/radius/profiles"""
        return self._transport.request(
            "GET",
            f"/v1/sites/{segment(site_id)}/radius/profiles",
            query={"filter": filter, "limit": limit, "offset": offset},
            decode=RadiusProfileOverviewPage.from_raw,
            timeout=timeout,
        )

    def iter_profiles(
        self,
        site_id: str,
        *,
        filter: str | None = None,
        limit: int | None = None,
        timeout: float | None = None,
    ) -> Iterator[RadiusProfileOverview]:
        """Yield every item, requesting further pages only when they are needed."""
        return iterate_offset(
            lambda cursor: self.list_profiles(
                site_id, filter=filter, limit=200 if limit is None else limit, offset=cursor, timeout=timeout
            ),
            total="totalCount",
        )


class SitesApi:
    def __init__(self, transport: Transport) -> None:
        self._transport = transport

    def list(
        self,
        *,
        filter: str | None = None,
        limit: int | None = None,
        offset: int | None = None,
        timeout: float | None = None,
    ) -> SiteOverviewPage:
        """GET /v1/sites"""
        return self._transport.request(
            "GET",
            f"/v1/sites",
            query={"filter": filter, "limit": limit, "offset": offset},
            decode=SiteOverviewPage.from_raw,
            timeout=timeout,
        )

    def iter_all(
        self,
        *,
        filter: str | None = None,
        limit: int | None = None,
        timeout: float | None = None,
    ) -> Iterator[SiteOverview]:
        """Yield every item, requesting further pages only when they are needed."""
        return iterate_offset(
            lambda cursor: self.list(
                filter=filter, limit=200 if limit is None else limit, offset=cursor, timeout=timeout
            ),
            total="totalCount",
        )


class SwitchingApi:
    def __init__(self, transport: Transport) -> None:
        self._transport = transport

    def list_lags(
        self,
        site_id: str,
        *,
        filter: str | None = None,
        limit: int | None = None,
        offset: int | None = None,
        timeout: float | None = None,
    ) -> LagPage:
        """GET /v1/sites/{siteId}/switching/lags"""
        return self._transport.request(
            "GET",
            f"/v1/sites/{segment(site_id)}/switching/lags",
            query={"filter": filter, "limit": limit, "offset": offset},
            decode=LagPage.from_raw,
            timeout=timeout,
        )

    def iter_lags(
        self,
        site_id: str,
        *,
        filter: str | None = None,
        limit: int | None = None,
        timeout: float | None = None,
    ) -> Iterator[LagDetails]:
        """Yield every item, requesting further pages only when they are needed."""
        return iterate_offset(
            lambda cursor: self.list_lags(
                site_id, filter=filter, limit=200 if limit is None else limit, offset=cursor, timeout=timeout
            ),
            total="totalCount",
        )

    def get_lag(
        self,
        lag_id: str,
        site_id: str,
        *,
        timeout: float | None = None,
    ) -> LagDetails:
        """GET /v1/sites/{siteId}/switching/lags/{lagId}"""
        return self._transport.request(
            "GET",
            f"/v1/sites/{segment(site_id)}/switching/lags/{segment(lag_id)}",
            decode=decode_lag_details,
            timeout=timeout,
        )

    def list_mc_lag_domains(
        self,
        site_id: str,
        *,
        filter: str | None = None,
        limit: int | None = None,
        offset: int | None = None,
        timeout: float | None = None,
    ) -> McLagDomainDtoPage:
        """GET /v1/sites/{siteId}/switching/mc-lag-domains"""
        return self._transport.request(
            "GET",
            f"/v1/sites/{segment(site_id)}/switching/mc-lag-domains",
            query={"filter": filter, "limit": limit, "offset": offset},
            decode=McLagDomainDtoPage.from_raw,
            timeout=timeout,
        )

    def iter_mc_lag_domains(
        self,
        site_id: str,
        *,
        filter: str | None = None,
        limit: int | None = None,
        timeout: float | None = None,
    ) -> Iterator[McLagDomain]:
        """Yield every item, requesting further pages only when they are needed."""
        return iterate_offset(
            lambda cursor: self.list_mc_lag_domains(
                site_id, filter=filter, limit=200 if limit is None else limit, offset=cursor, timeout=timeout
            ),
            total="totalCount",
        )

    def get_mc_lag_domain(
        self,
        mc_lag_domain_id: str,
        site_id: str,
        *,
        timeout: float | None = None,
    ) -> McLagDomain:
        """GET /v1/sites/{siteId}/switching/mc-lag-domains/{mcLagDomainId}"""
        return self._transport.request(
            "GET",
            f"/v1/sites/{segment(site_id)}/switching/mc-lag-domains/{segment(mc_lag_domain_id)}",
            decode=McLagDomain.from_raw,
            timeout=timeout,
        )

    def list_switch_stacks(
        self,
        site_id: str,
        *,
        filter: str | None = None,
        limit: int | None = None,
        offset: int | None = None,
        timeout: float | None = None,
    ) -> SwitchStackDtoPage:
        """GET /v1/sites/{siteId}/switching/switch-stacks"""
        return self._transport.request(
            "GET",
            f"/v1/sites/{segment(site_id)}/switching/switch-stacks",
            query={"filter": filter, "limit": limit, "offset": offset},
            decode=SwitchStackDtoPage.from_raw,
            timeout=timeout,
        )

    def iter_switch_stacks(
        self,
        site_id: str,
        *,
        filter: str | None = None,
        limit: int | None = None,
        timeout: float | None = None,
    ) -> Iterator[SwitchStack]:
        """Yield every item, requesting further pages only when they are needed."""
        return iterate_offset(
            lambda cursor: self.list_switch_stacks(
                site_id, filter=filter, limit=200 if limit is None else limit, offset=cursor, timeout=timeout
            ),
            total="totalCount",
        )

    def get_switch_stack(
        self,
        site_id: str,
        switch_stack_id: str,
        *,
        timeout: float | None = None,
    ) -> SwitchStack:
        """GET /v1/sites/{siteId}/switching/switch-stacks/{switchStackId}"""
        return self._transport.request(
            "GET",
            f"/v1/sites/{segment(site_id)}/switching/switch-stacks/{segment(switch_stack_id)}",
            decode=SwitchStack.from_raw,
            timeout=timeout,
        )


class TrafficMatchingListsApi:
    def __init__(self, transport: Transport) -> None:
        self._transport = transport

    def list(
        self,
        site_id: str,
        *,
        filter: str | None = None,
        limit: int | None = None,
        offset: int | None = None,
        timeout: float | None = None,
    ) -> TrafficMatchingListsPage:
        """GET /v1/sites/{siteId}/traffic-matching-lists"""
        return self._transport.request(
            "GET",
            f"/v1/sites/{segment(site_id)}/traffic-matching-lists",
            query={"filter": filter, "limit": limit, "offset": offset},
            decode=TrafficMatchingListsPage.from_raw,
            timeout=timeout,
        )

    def iter_all(
        self,
        site_id: str,
        *,
        filter: str | None = None,
        limit: int | None = None,
        timeout: float | None = None,
    ) -> Iterator[TrafficMatchingList]:
        """Yield every item, requesting further pages only when they are needed."""
        return iterate_offset(
            lambda cursor: self.list(
                site_id, filter=filter, limit=200 if limit is None else limit, offset=cursor, timeout=timeout
            ),
            total="totalCount",
        )

    def create(
        self,
        site_id: str,
        *,
        body: CreateOrUpdateTrafficMatchingList,
        timeout: float | None = None,
    ) -> TrafficMatchingList:
        """POST /v1/sites/{siteId}/traffic-matching-lists"""
        return self._transport.request(
            "POST",
            f"/v1/sites/{segment(site_id)}/traffic-matching-lists",
            body=body,
            decode=decode_traffic_matching_list,
            timeout=timeout,
        )

    def delete(
        self,
        site_id: str,
        traffic_matching_list_id: str,
        *,
        timeout: float | None = None,
    ) -> None:
        """DELETE /v1/sites/{siteId}/traffic-matching-lists/{trafficMatchingListId}"""
        return self._transport.request(
            "DELETE",
            f"/v1/sites/{segment(site_id)}/traffic-matching-lists/{segment(traffic_matching_list_id)}",
            empty=True,
            timeout=timeout,
        )

    def get(
        self,
        site_id: str,
        traffic_matching_list_id: str,
        *,
        timeout: float | None = None,
    ) -> TrafficMatchingList:
        """GET /v1/sites/{siteId}/traffic-matching-lists/{trafficMatchingListId}"""
        return self._transport.request(
            "GET",
            f"/v1/sites/{segment(site_id)}/traffic-matching-lists/{segment(traffic_matching_list_id)}",
            decode=decode_traffic_matching_list,
            timeout=timeout,
        )

    def update(
        self,
        site_id: str,
        traffic_matching_list_id: str,
        *,
        body: CreateOrUpdateTrafficMatchingList,
        timeout: float | None = None,
    ) -> TrafficMatchingList:
        """PUT /v1/sites/{siteId}/traffic-matching-lists/{trafficMatchingListId}"""
        return self._transport.request(
            "PUT",
            f"/v1/sites/{segment(site_id)}/traffic-matching-lists/{segment(traffic_matching_list_id)}",
            body=body,
            decode=decode_traffic_matching_list,
            timeout=timeout,
        )


class VpnApi:
    def __init__(self, transport: Transport) -> None:
        self._transport = transport

    def list_servers(
        self,
        site_id: str,
        *,
        filter: str | None = None,
        limit: int | None = None,
        offset: int | None = None,
        timeout: float | None = None,
    ) -> VpnServerOverviewPage:
        """GET /v1/sites/{siteId}/vpn/servers"""
        return self._transport.request(
            "GET",
            f"/v1/sites/{segment(site_id)}/vpn/servers",
            query={"filter": filter, "limit": limit, "offset": offset},
            decode=VpnServerOverviewPage.from_raw,
            timeout=timeout,
        )

    def iter_servers(
        self,
        site_id: str,
        *,
        filter: str | None = None,
        limit: int | None = None,
        timeout: float | None = None,
    ) -> Iterator[VpnServerOverview]:
        """Yield every item, requesting further pages only when they are needed."""
        return iterate_offset(
            lambda cursor: self.list_servers(
                site_id, filter=filter, limit=200 if limit is None else limit, offset=cursor, timeout=timeout
            ),
            total="totalCount",
        )

    def list_site_to_site_tunnels(
        self,
        site_id: str,
        *,
        filter: str | None = None,
        limit: int | None = None,
        offset: int | None = None,
        timeout: float | None = None,
    ) -> SiteToSiteVpnTunnelOverviewPage:
        """GET /v1/sites/{siteId}/vpn/site-to-site-tunnels"""
        return self._transport.request(
            "GET",
            f"/v1/sites/{segment(site_id)}/vpn/site-to-site-tunnels",
            query={"filter": filter, "limit": limit, "offset": offset},
            decode=SiteToSiteVpnTunnelOverviewPage.from_raw,
            timeout=timeout,
        )

    def iter_site_to_site_tunnels(
        self,
        site_id: str,
        *,
        filter: str | None = None,
        limit: int | None = None,
        timeout: float | None = None,
    ) -> Iterator[SiteToSiteVpnTunnelOverview]:
        """Yield every item, requesting further pages only when they are needed."""
        return iterate_offset(
            lambda cursor: self.list_site_to_site_tunnels(
                site_id, filter=filter, limit=200 if limit is None else limit, offset=cursor, timeout=timeout
            ),
            total="totalCount",
        )


class WansApi:
    def __init__(self, transport: Transport) -> None:
        self._transport = transport

    def list(
        self,
        site_id: str,
        *,
        limit: int | None = None,
        offset: int | None = None,
        timeout: float | None = None,
    ) -> WanOverviewPage:
        """GET /v1/sites/{siteId}/wans"""
        return self._transport.request(
            "GET",
            f"/v1/sites/{segment(site_id)}/wans",
            query={"limit": limit, "offset": offset},
            decode=WanOverviewPage.from_raw,
            timeout=timeout,
        )

    def iter_all(
        self,
        site_id: str,
        *,
        limit: int | None = None,
        timeout: float | None = None,
    ) -> Iterator[WanOverview]:
        """Yield every item, requesting further pages only when they are needed."""
        return iterate_offset(
            lambda cursor: self.list(site_id, limit=200 if limit is None else limit, offset=cursor, timeout=timeout),
            total="totalCount",
        )


class WifiApi:
    def __init__(self, transport: Transport) -> None:
        self._transport = transport

    def list_broadcasts(
        self,
        site_id: str,
        *,
        filter: str | None = None,
        limit: int | None = None,
        offset: int | None = None,
        timeout: float | None = None,
    ) -> WifiBroadcastPage:
        """GET /v1/sites/{siteId}/wifi/broadcasts"""
        return self._transport.request(
            "GET",
            f"/v1/sites/{segment(site_id)}/wifi/broadcasts",
            query={"filter": filter, "limit": limit, "offset": offset},
            decode=WifiBroadcastPage.from_raw,
            timeout=timeout,
        )

    def iter_broadcasts(
        self,
        site_id: str,
        *,
        filter: str | None = None,
        limit: int | None = None,
        timeout: float | None = None,
    ) -> Iterator[WifiBroadcastOverview]:
        """Yield every item, requesting further pages only when they are needed."""
        return iterate_offset(
            lambda cursor: self.list_broadcasts(
                site_id, filter=filter, limit=200 if limit is None else limit, offset=cursor, timeout=timeout
            ),
            total="totalCount",
        )

    def create_broadcast(
        self,
        site_id: str,
        *,
        body: WifiBroadcastCreateOrUpdate,
        timeout: float | None = None,
    ) -> WifiBroadcastDetails:
        """POST /v1/sites/{siteId}/wifi/broadcasts"""
        return self._transport.request(
            "POST",
            f"/v1/sites/{segment(site_id)}/wifi/broadcasts",
            body=body,
            decode=decode_wifi_broadcast_details,
            timeout=timeout,
        )

    def delete_broadcast(
        self,
        site_id: str,
        wifi_broadcast_id: str,
        *,
        force: bool | None = None,
        timeout: float | None = None,
    ) -> None:
        """DELETE /v1/sites/{siteId}/wifi/broadcasts/{wifiBroadcastId}"""
        return self._transport.request(
            "DELETE",
            f"/v1/sites/{segment(site_id)}/wifi/broadcasts/{segment(wifi_broadcast_id)}",
            query={"force": force},
            empty=True,
            timeout=timeout,
        )

    def get_broadcast(
        self,
        site_id: str,
        wifi_broadcast_id: str,
        *,
        timeout: float | None = None,
    ) -> WifiBroadcastDetails:
        """GET /v1/sites/{siteId}/wifi/broadcasts/{wifiBroadcastId}"""
        return self._transport.request(
            "GET",
            f"/v1/sites/{segment(site_id)}/wifi/broadcasts/{segment(wifi_broadcast_id)}",
            decode=decode_wifi_broadcast_details,
            timeout=timeout,
        )

    def update_broadcast(
        self,
        site_id: str,
        wifi_broadcast_id: str,
        *,
        body: WifiBroadcastCreateOrUpdate,
        timeout: float | None = None,
    ) -> WifiBroadcastDetails:
        """PUT /v1/sites/{siteId}/wifi/broadcasts/{wifiBroadcastId}"""
        return self._transport.request(
            "PUT",
            f"/v1/sites/{segment(site_id)}/wifi/broadcasts/{segment(wifi_broadcast_id)}",
            body=body,
            decode=decode_wifi_broadcast_details,
            timeout=timeout,
        )


class NetworkApi:
    """Every documented Network operation, grouped by resource."""

    def __init__(self, transport: Transport) -> None:
        self._transport = transport
        self.acl_rules = AclRulesApi(transport)
        self.clients = ClientsApi(transport)
        self.countries = CountriesApi(transport)
        self.device_tags = DeviceTagsApi(transport)
        self.devices = DevicesApi(transport)
        self.dns = DnsApi(transport)
        self.dpi = DpiApi(transport)
        self.firewall = FirewallApi(transport)
        self.hotspot = HotspotApi(transport)
        self.info = InfoApi(transport)
        self.networks = NetworksApi(transport)
        self.pending_devices = PendingDevicesApi(transport)
        self.radius = RadiusApi(transport)
        self.sites = SitesApi(transport)
        self.switching = SwitchingApi(transport)
        self.traffic_matching_lists = TrafficMatchingListsApi(transport)
        self.vpn = VpnApi(transport)
        self.wans = WansApi(transport)
        self.wifi = WifiApi(transport)

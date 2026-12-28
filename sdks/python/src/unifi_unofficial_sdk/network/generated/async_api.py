# Code generated from the official UniFi Network API v11.1.65. DO NOT EDIT.
from __future__ import annotations

from collections.abc import AsyncIterator
from typing import Any, List

from ...core import Download, AsyncTransport, Upload
from ...core.http import segment
from ...core.model import list_of, map_of, open_enum
from ...core.pagination import iterate_offset_async, iterate_token_async
from ...core.stream import AsyncStream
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


class AsyncAclRulesApi:
    def __init__(self, transport: AsyncTransport) -> None:
        self._transport = transport

    async def list(
        self,
        site_id: str,
        *,
        filter: str | None = None,
        limit: int | None = None,
        offset: int | None = None,
        timeout: float | None = None,
    ) -> AclRulePage:
        """GET /v1/sites/{siteId}/acl-rules"""
        return await self._transport.request(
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
    ) -> AsyncIterator[AclRuleObject]:
        """Yield every item, requesting further pages only when they are needed."""
        return iterate_offset_async(
            lambda cursor: self.list(
                site_id, filter=filter, limit=200 if limit is None else limit, offset=cursor, timeout=timeout
            ),
            total="totalCount",
        )

    async def create(
        self,
        site_id: str,
        *,
        body: AclRuleUpdate,
        timeout: float | None = None,
    ) -> AclRule:
        """POST /v1/sites/{siteId}/acl-rules"""
        return await self._transport.request(
            "POST",
            f"/v1/sites/{segment(site_id)}/acl-rules",
            body=body,
            decode=decode_acl_rule,
            timeout=timeout,
        )

    async def get_ordering(
        self,
        site_id: str,
        *,
        timeout: float | None = None,
    ) -> AclRuleOrdering:
        """GET /v1/sites/{siteId}/acl-rules/ordering"""
        return await self._transport.request(
            "GET",
            f"/v1/sites/{segment(site_id)}/acl-rules/ordering",
            decode=AclRuleOrdering.from_raw,
            timeout=timeout,
        )

    async def update_ordering(
        self,
        site_id: str,
        *,
        body: AclRuleOrdering,
        timeout: float | None = None,
    ) -> AclRuleOrdering:
        """PUT /v1/sites/{siteId}/acl-rules/ordering"""
        return await self._transport.request(
            "PUT",
            f"/v1/sites/{segment(site_id)}/acl-rules/ordering",
            body=body,
            decode=AclRuleOrdering.from_raw,
            timeout=timeout,
        )

    async def delete(
        self,
        acl_rule_id: str,
        site_id: str,
        *,
        timeout: float | None = None,
    ) -> None:
        """DELETE /v1/sites/{siteId}/acl-rules/{aclRuleId}"""
        return await self._transport.request(
            "DELETE",
            f"/v1/sites/{segment(site_id)}/acl-rules/{segment(acl_rule_id)}",
            empty=True,
            timeout=timeout,
        )

    async def get(
        self,
        acl_rule_id: str,
        site_id: str,
        *,
        timeout: float | None = None,
    ) -> AclRule:
        """GET /v1/sites/{siteId}/acl-rules/{aclRuleId}"""
        return await self._transport.request(
            "GET",
            f"/v1/sites/{segment(site_id)}/acl-rules/{segment(acl_rule_id)}",
            decode=decode_acl_rule,
            timeout=timeout,
        )

    async def update(
        self,
        acl_rule_id: str,
        site_id: str,
        *,
        body: AclRuleUpdate,
        timeout: float | None = None,
    ) -> AclRule:
        """PUT /v1/sites/{siteId}/acl-rules/{aclRuleId}"""
        return await self._transport.request(
            "PUT",
            f"/v1/sites/{segment(site_id)}/acl-rules/{segment(acl_rule_id)}",
            body=body,
            decode=decode_acl_rule,
            timeout=timeout,
        )


class AsyncClientsApi:
    def __init__(self, transport: AsyncTransport) -> None:
        self._transport = transport

    async def list(
        self,
        site_id: str,
        *,
        filter: str | None = None,
        limit: int | None = None,
        offset: int | None = None,
        timeout: float | None = None,
    ) -> ClientOverviewPage:
        """GET /v1/sites/{siteId}/clients"""
        return await self._transport.request(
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
    ) -> AsyncIterator[ClientOverview]:
        """Yield every item, requesting further pages only when they are needed."""
        return iterate_offset_async(
            lambda cursor: self.list(
                site_id, filter=filter, limit=200 if limit is None else limit, offset=cursor, timeout=timeout
            ),
            total="totalCount",
        )

    async def get(
        self,
        client_id: str,
        site_id: str,
        *,
        timeout: float | None = None,
    ) -> ClientDetails:
        """GET /v1/sites/{siteId}/clients/{clientId}"""
        return await self._transport.request(
            "GET",
            f"/v1/sites/{segment(site_id)}/clients/{segment(client_id)}",
            decode=decode_client_details,
            timeout=timeout,
        )

    async def execute_action(
        self,
        client_id: str,
        site_id: str,
        *,
        body: ClientActionRequest,
        timeout: float | None = None,
    ) -> ClientActionResponse:
        """POST /v1/sites/{siteId}/clients/{clientId}/actions"""
        return await self._transport.request(
            "POST",
            f"/v1/sites/{segment(site_id)}/clients/{segment(client_id)}/actions",
            body=body,
            decode=decode_client_action_response,
            timeout=timeout,
        )


class AsyncCountriesApi:
    def __init__(self, transport: AsyncTransport) -> None:
        self._transport = transport

    async def list(
        self,
        *,
        filter: str | None = None,
        limit: int | None = None,
        offset: int | None = None,
        timeout: float | None = None,
    ) -> CountryDefinitionPage:
        """GET /v1/countries"""
        return await self._transport.request(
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
    ) -> AsyncIterator[CountryDefinition]:
        """Yield every item, requesting further pages only when they are needed."""
        return iterate_offset_async(
            lambda cursor: self.list(
                filter=filter, limit=200 if limit is None else limit, offset=cursor, timeout=timeout
            ),
            total="totalCount",
        )


class AsyncDeviceTagsApi:
    def __init__(self, transport: AsyncTransport) -> None:
        self._transport = transport

    async def list(
        self,
        site_id: str,
        *,
        filter: str | None = None,
        limit: int | None = None,
        offset: int | None = None,
        timeout: float | None = None,
    ) -> DeviceTagPage:
        """GET /v1/sites/{siteId}/device-tags"""
        return await self._transport.request(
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
    ) -> AsyncIterator[DeviceTag]:
        """Yield every item, requesting further pages only when they are needed."""
        return iterate_offset_async(
            lambda cursor: self.list(
                site_id, filter=filter, limit=200 if limit is None else limit, offset=cursor, timeout=timeout
            ),
            total="totalCount",
        )


class AsyncDevicesApi:
    def __init__(self, transport: AsyncTransport) -> None:
        self._transport = transport

    async def list(
        self,
        site_id: str,
        *,
        filter: str | None = None,
        limit: int | None = None,
        offset: int | None = None,
        timeout: float | None = None,
    ) -> AdoptedDeviceOverviewPage:
        """GET /v1/sites/{siteId}/devices"""
        return await self._transport.request(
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
    ) -> AsyncIterator[AdoptedDeviceOverview]:
        """Yield every item, requesting further pages only when they are needed."""
        return iterate_offset_async(
            lambda cursor: self.list(
                site_id, filter=filter, limit=200 if limit is None else limit, offset=cursor, timeout=timeout
            ),
            total="totalCount",
        )

    async def adopt(
        self,
        site_id: str,
        *,
        body: DeviceAdoptionRequest,
        timeout: float | None = None,
    ) -> AdoptedDeviceDetails:
        """POST /v1/sites/{siteId}/devices"""
        return await self._transport.request(
            "POST",
            f"/v1/sites/{segment(site_id)}/devices",
            body=body,
            decode=AdoptedDeviceDetails.from_raw,
            timeout=timeout,
        )

    async def remove(
        self,
        device_id: str,
        site_id: str,
        *,
        timeout: float | None = None,
    ) -> None:
        """DELETE /v1/sites/{siteId}/devices/{deviceId}"""
        return await self._transport.request(
            "DELETE",
            f"/v1/sites/{segment(site_id)}/devices/{segment(device_id)}",
            empty=True,
            timeout=timeout,
        )

    async def get(
        self,
        device_id: str,
        site_id: str,
        *,
        timeout: float | None = None,
    ) -> AdoptedDeviceDetails:
        """GET /v1/sites/{siteId}/devices/{deviceId}"""
        return await self._transport.request(
            "GET",
            f"/v1/sites/{segment(site_id)}/devices/{segment(device_id)}",
            decode=AdoptedDeviceDetails.from_raw,
            timeout=timeout,
        )

    async def execute_action(
        self,
        device_id: str,
        site_id: str,
        *,
        body: DeviceActionRequest,
        timeout: float | None = None,
    ) -> None:
        """POST /v1/sites/{siteId}/devices/{deviceId}/actions"""
        return await self._transport.request(
            "POST",
            f"/v1/sites/{segment(site_id)}/devices/{segment(device_id)}/actions",
            body=body,
            empty=True,
            timeout=timeout,
        )

    async def execute_port_action(
        self,
        device_id: str,
        port_idx: int,
        site_id: str,
        *,
        body: PortActionRequest,
        timeout: float | None = None,
    ) -> None:
        """POST /v1/sites/{siteId}/devices/{deviceId}/interfaces/ports/{portIdx}/actions"""
        return await self._transport.request(
            "POST",
            f"/v1/sites/{segment(site_id)}/devices/{segment(device_id)}/interfaces/ports/{segment(port_idx)}/actions",
            body=body,
            empty=True,
            timeout=timeout,
        )

    async def get_latest_statistics(
        self,
        device_id: str,
        site_id: str,
        *,
        timeout: float | None = None,
    ) -> LatestStatisticsForADevice:
        """GET /v1/sites/{siteId}/devices/{deviceId}/statistics/latest"""
        return await self._transport.request(
            "GET",
            f"/v1/sites/{segment(site_id)}/devices/{segment(device_id)}/statistics/latest",
            decode=LatestStatisticsForADevice.from_raw,
            timeout=timeout,
        )


class AsyncDnsApi:
    def __init__(self, transport: AsyncTransport) -> None:
        self._transport = transport

    async def list_policies(
        self,
        site_id: str,
        *,
        filter: str | None = None,
        limit: int | None = None,
        offset: int | None = None,
        timeout: float | None = None,
    ) -> DnsPolicyPage:
        """GET /v1/sites/{siteId}/dns/policies"""
        return await self._transport.request(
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
    ) -> AsyncIterator[DnsPolicy]:
        """Yield every item, requesting further pages only when they are needed."""
        return iterate_offset_async(
            lambda cursor: self.list_policies(
                site_id, filter=filter, limit=200 if limit is None else limit, offset=cursor, timeout=timeout
            ),
            total="totalCount",
        )

    async def create_policy(
        self,
        site_id: str,
        *,
        body: CreateOrUpdateDnsPolicy,
        timeout: float | None = None,
    ) -> DnsPolicy:
        """POST /v1/sites/{siteId}/dns/policies"""
        return await self._transport.request(
            "POST",
            f"/v1/sites/{segment(site_id)}/dns/policies",
            body=body,
            decode=decode_dns_policy,
            timeout=timeout,
        )

    async def delete_policy(
        self,
        dns_policy_id: str,
        site_id: str,
        *,
        timeout: float | None = None,
    ) -> None:
        """DELETE /v1/sites/{siteId}/dns/policies/{dnsPolicyId}"""
        return await self._transport.request(
            "DELETE",
            f"/v1/sites/{segment(site_id)}/dns/policies/{segment(dns_policy_id)}",
            empty=True,
            timeout=timeout,
        )

    async def get_policy(
        self,
        dns_policy_id: str,
        site_id: str,
        *,
        timeout: float | None = None,
    ) -> DnsPolicy:
        """GET /v1/sites/{siteId}/dns/policies/{dnsPolicyId}"""
        return await self._transport.request(
            "GET",
            f"/v1/sites/{segment(site_id)}/dns/policies/{segment(dns_policy_id)}",
            decode=decode_dns_policy,
            timeout=timeout,
        )

    async def update_policy(
        self,
        dns_policy_id: str,
        site_id: str,
        *,
        body: CreateOrUpdateDnsPolicy,
        timeout: float | None = None,
    ) -> DnsPolicy:
        """PUT /v1/sites/{siteId}/dns/policies/{dnsPolicyId}"""
        return await self._transport.request(
            "PUT",
            f"/v1/sites/{segment(site_id)}/dns/policies/{segment(dns_policy_id)}",
            body=body,
            decode=decode_dns_policy,
            timeout=timeout,
        )


class AsyncDpiApi:
    def __init__(self, transport: AsyncTransport) -> None:
        self._transport = transport

    async def list_applications(
        self,
        *,
        filter: str | None = None,
        limit: int | None = None,
        offset: int | None = None,
        timeout: float | None = None,
    ) -> DpiApplicationPage:
        """GET /v1/dpi/applications"""
        return await self._transport.request(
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
    ) -> AsyncIterator[DpiApplication]:
        """Yield every item, requesting further pages only when they are needed."""
        return iterate_offset_async(
            lambda cursor: self.list_applications(
                filter=filter, limit=200 if limit is None else limit, offset=cursor, timeout=timeout
            ),
            total="totalCount",
        )

    async def list_categories(
        self,
        *,
        filter: str | None = None,
        limit: int | None = None,
        offset: int | None = None,
        timeout: float | None = None,
    ) -> DpiCategoryPage:
        """GET /v1/dpi/categories"""
        return await self._transport.request(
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
    ) -> AsyncIterator[DpiCategory]:
        """Yield every item, requesting further pages only when they are needed."""
        return iterate_offset_async(
            lambda cursor: self.list_categories(
                filter=filter, limit=200 if limit is None else limit, offset=cursor, timeout=timeout
            ),
            total="totalCount",
        )


class AsyncFirewallApi:
    def __init__(self, transport: AsyncTransport) -> None:
        self._transport = transport

    async def list_policies(
        self,
        site_id: str,
        *,
        filter: str | None = None,
        limit: int | None = None,
        offset: int | None = None,
        timeout: float | None = None,
    ) -> FirewallPolicyPage:
        """GET /v1/sites/{siteId}/firewall/policies"""
        return await self._transport.request(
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
    ) -> AsyncIterator[FirewallPolicy]:
        """Yield every item, requesting further pages only when they are needed."""
        return iterate_offset_async(
            lambda cursor: self.list_policies(
                site_id, filter=filter, limit=200 if limit is None else limit, offset=cursor, timeout=timeout
            ),
            total="totalCount",
        )

    async def create_policy(
        self,
        site_id: str,
        *,
        body: CreateOrUpdateFirewallPolicy,
        timeout: float | None = None,
    ) -> FirewallPolicy:
        """POST /v1/sites/{siteId}/firewall/policies"""
        return await self._transport.request(
            "POST",
            f"/v1/sites/{segment(site_id)}/firewall/policies",
            body=body,
            decode=FirewallPolicy.from_raw,
            timeout=timeout,
        )

    async def get_policies_ordering(
        self,
        site_id: str,
        *,
        destination_firewall_zone_id: str,
        source_firewall_zone_id: str,
        timeout: float | None = None,
    ) -> FirewallPolicyOrdering:
        """GET /v1/sites/{siteId}/firewall/policies/ordering"""
        return await self._transport.request(
            "GET",
            f"/v1/sites/{segment(site_id)}/firewall/policies/ordering",
            query={
                "destinationFirewallZoneId": destination_firewall_zone_id,
                "sourceFirewallZoneId": source_firewall_zone_id,
            },
            decode=FirewallPolicyOrdering.from_raw,
            timeout=timeout,
        )

    async def update_policies_ordering(
        self,
        site_id: str,
        *,
        destination_firewall_zone_id: str,
        source_firewall_zone_id: str,
        body: FirewallPolicyOrdering,
        timeout: float | None = None,
    ) -> FirewallPolicyOrdering:
        """PUT /v1/sites/{siteId}/firewall/policies/ordering"""
        return await self._transport.request(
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

    async def delete_policy(
        self,
        firewall_policy_id: str,
        site_id: str,
        *,
        timeout: float | None = None,
    ) -> None:
        """DELETE /v1/sites/{siteId}/firewall/policies/{firewallPolicyId}"""
        return await self._transport.request(
            "DELETE",
            f"/v1/sites/{segment(site_id)}/firewall/policies/{segment(firewall_policy_id)}",
            empty=True,
            timeout=timeout,
        )

    async def get_policy(
        self,
        firewall_policy_id: str,
        site_id: str,
        *,
        timeout: float | None = None,
    ) -> FirewallPolicy:
        """GET /v1/sites/{siteId}/firewall/policies/{firewallPolicyId}"""
        return await self._transport.request(
            "GET",
            f"/v1/sites/{segment(site_id)}/firewall/policies/{segment(firewall_policy_id)}",
            decode=FirewallPolicy.from_raw,
            timeout=timeout,
        )

    async def patch_policy(
        self,
        firewall_policy_id: str,
        site_id: str,
        *,
        body: PatchFirewallPolicy,
        timeout: float | None = None,
    ) -> FirewallPolicy:
        """PATCH /v1/sites/{siteId}/firewall/policies/{firewallPolicyId}"""
        return await self._transport.request(
            "PATCH",
            f"/v1/sites/{segment(site_id)}/firewall/policies/{segment(firewall_policy_id)}",
            body=body,
            decode=FirewallPolicy.from_raw,
            timeout=timeout,
        )

    async def update_policy(
        self,
        firewall_policy_id: str,
        site_id: str,
        *,
        body: CreateOrUpdateFirewallPolicy,
        timeout: float | None = None,
    ) -> FirewallPolicy:
        """PUT /v1/sites/{siteId}/firewall/policies/{firewallPolicyId}"""
        return await self._transport.request(
            "PUT",
            f"/v1/sites/{segment(site_id)}/firewall/policies/{segment(firewall_policy_id)}",
            body=body,
            decode=FirewallPolicy.from_raw,
            timeout=timeout,
        )

    async def list_zones(
        self,
        site_id: str,
        *,
        filter: str | None = None,
        limit: int | None = None,
        offset: int | None = None,
        timeout: float | None = None,
    ) -> FirewallZonesPage:
        """GET /v1/sites/{siteId}/firewall/zones"""
        return await self._transport.request(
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
    ) -> AsyncIterator[FirewallZone]:
        """Yield every item, requesting further pages only when they are needed."""
        return iterate_offset_async(
            lambda cursor: self.list_zones(
                site_id, filter=filter, limit=200 if limit is None else limit, offset=cursor, timeout=timeout
            ),
            total="totalCount",
        )

    async def create_zone(
        self,
        site_id: str,
        *,
        body: CreateOrUpdateFirewallZone,
        timeout: float | None = None,
    ) -> FirewallZone:
        """POST /v1/sites/{siteId}/firewall/zones"""
        return await self._transport.request(
            "POST",
            f"/v1/sites/{segment(site_id)}/firewall/zones",
            body=body,
            decode=FirewallZone.from_raw,
            timeout=timeout,
        )

    async def delete_zone(
        self,
        firewall_zone_id: str,
        site_id: str,
        *,
        timeout: float | None = None,
    ) -> None:
        """DELETE /v1/sites/{siteId}/firewall/zones/{firewallZoneId}"""
        return await self._transport.request(
            "DELETE",
            f"/v1/sites/{segment(site_id)}/firewall/zones/{segment(firewall_zone_id)}",
            empty=True,
            timeout=timeout,
        )

    async def get_zone(
        self,
        firewall_zone_id: str,
        site_id: str,
        *,
        timeout: float | None = None,
    ) -> FirewallZone:
        """GET /v1/sites/{siteId}/firewall/zones/{firewallZoneId}"""
        return await self._transport.request(
            "GET",
            f"/v1/sites/{segment(site_id)}/firewall/zones/{segment(firewall_zone_id)}",
            decode=FirewallZone.from_raw,
            timeout=timeout,
        )

    async def update_zone(
        self,
        firewall_zone_id: str,
        site_id: str,
        *,
        body: CreateOrUpdateFirewallZone,
        timeout: float | None = None,
    ) -> FirewallZone:
        """PUT /v1/sites/{siteId}/firewall/zones/{firewallZoneId}"""
        return await self._transport.request(
            "PUT",
            f"/v1/sites/{segment(site_id)}/firewall/zones/{segment(firewall_zone_id)}",
            body=body,
            decode=FirewallZone.from_raw,
            timeout=timeout,
        )


class AsyncHotspotApi:
    def __init__(self, transport: AsyncTransport) -> None:
        self._transport = transport

    async def unauthorize_guests(
        self,
        site_id: str,
        *,
        filter: str,
        timeout: float | None = None,
    ) -> HotspotGuestUnauthorizationResult:
        """DELETE /v1/sites/{siteId}/hotspot/guests"""
        return await self._transport.request(
            "DELETE",
            f"/v1/sites/{segment(site_id)}/hotspot/guests",
            query={"filter": filter},
            decode=HotspotGuestUnauthorizationResult.from_raw,
            timeout=timeout,
        )

    async def list_guests(
        self,
        site_id: str,
        *,
        filter: str | None = None,
        limit: int | None = None,
        offset: int | None = None,
        timeout: float | None = None,
    ) -> HotspotGuestPage:
        """GET /v1/sites/{siteId}/hotspot/guests"""
        return await self._transport.request(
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
    ) -> AsyncIterator[HotspotGuest]:
        """Yield every item, requesting further pages only when they are needed."""
        return iterate_offset_async(
            lambda cursor: self.list_guests(
                site_id, filter=filter, limit=200 if limit is None else limit, offset=cursor, timeout=timeout
            ),
            total="totalCount",
        )

    async def unauthorize_guest(
        self,
        guest_id: str,
        site_id: str,
        *,
        timeout: float | None = None,
    ) -> HotspotGuestUnauthorizationResult:
        """DELETE /v1/sites/{siteId}/hotspot/guests/{guestId}"""
        return await self._transport.request(
            "DELETE",
            f"/v1/sites/{segment(site_id)}/hotspot/guests/{segment(guest_id)}",
            decode=HotspotGuestUnauthorizationResult.from_raw,
            timeout=timeout,
        )

    async def get_guest(
        self,
        guest_id: str,
        site_id: str,
        *,
        timeout: float | None = None,
    ) -> HotspotGuest:
        """GET /v1/sites/{siteId}/hotspot/guests/{guestId}"""
        return await self._transport.request(
            "GET",
            f"/v1/sites/{segment(site_id)}/hotspot/guests/{segment(guest_id)}",
            decode=HotspotGuest.from_raw,
            timeout=timeout,
        )

    async def revoke_personal_wifi_password(
        self,
        guest_id: str,
        site_id: str,
        *,
        timeout: float | None = None,
    ) -> None:
        """DELETE /v1/sites/{siteId}/hotspot/guests/{guestId}/personal-wifi-password"""
        return await self._transport.request(
            "DELETE",
            f"/v1/sites/{segment(site_id)}/hotspot/guests/{segment(guest_id)}/personal-wifi-password",
            empty=True,
            timeout=timeout,
        )

    async def issue_personal_wifi_password(
        self,
        guest_id: str,
        site_id: str,
        *,
        timeout: float | None = None,
    ) -> HotspotGuestPersonalWifiPassword:
        """POST /v1/sites/{siteId}/hotspot/guests/{guestId}/personal-wifi-password"""
        return await self._transport.request(
            "POST",
            f"/v1/sites/{segment(site_id)}/hotspot/guests/{segment(guest_id)}/personal-wifi-password",
            decode=HotspotGuestPersonalWifiPassword.from_raw,
            timeout=timeout,
        )

    async def delete_vouchers(
        self,
        site_id: str,
        *,
        filter: str,
        timeout: float | None = None,
    ) -> VoucherDeletionResults:
        """DELETE /v1/sites/{siteId}/hotspot/vouchers"""
        return await self._transport.request(
            "DELETE",
            f"/v1/sites/{segment(site_id)}/hotspot/vouchers",
            query={"filter": filter},
            decode=VoucherDeletionResults.from_raw,
            timeout=timeout,
        )

    async def list_vouchers(
        self,
        site_id: str,
        *,
        filter: str | None = None,
        limit: int | None = None,
        offset: int | None = None,
        timeout: float | None = None,
    ) -> HotspotVoucherDetailPage:
        """GET /v1/sites/{siteId}/hotspot/vouchers"""
        return await self._transport.request(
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
    ) -> AsyncIterator[HotspotVoucherDetails]:
        """Yield every item, requesting further pages only when they are needed."""
        return iterate_offset_async(
            lambda cursor: self.list_vouchers(
                site_id, filter=filter, limit=1000 if limit is None else limit, offset=cursor, timeout=timeout
            ),
            total="totalCount",
        )

    async def create_vouchers(
        self,
        site_id: str,
        *,
        body: HotspotVoucherCreationRequest,
        timeout: float | None = None,
    ) -> VoucherCreationResult:
        """POST /v1/sites/{siteId}/hotspot/vouchers"""
        return await self._transport.request(
            "POST",
            f"/v1/sites/{segment(site_id)}/hotspot/vouchers",
            body=body,
            decode=VoucherCreationResult.from_raw,
            timeout=timeout,
        )

    async def delete_voucher(
        self,
        site_id: str,
        voucher_id: str,
        *,
        timeout: float | None = None,
    ) -> VoucherDeletionResults:
        """DELETE /v1/sites/{siteId}/hotspot/vouchers/{voucherId}"""
        return await self._transport.request(
            "DELETE",
            f"/v1/sites/{segment(site_id)}/hotspot/vouchers/{segment(voucher_id)}",
            decode=VoucherDeletionResults.from_raw,
            timeout=timeout,
        )

    async def get_voucher(
        self,
        site_id: str,
        voucher_id: str,
        *,
        timeout: float | None = None,
    ) -> HotspotVoucherDetails:
        """GET /v1/sites/{siteId}/hotspot/vouchers/{voucherId}"""
        return await self._transport.request(
            "GET",
            f"/v1/sites/{segment(site_id)}/hotspot/vouchers/{segment(voucher_id)}",
            decode=HotspotVoucherDetails.from_raw,
            timeout=timeout,
        )


class AsyncInfoApi:
    def __init__(self, transport: AsyncTransport) -> None:
        self._transport = transport

    async def get(
        self,
        *,
        timeout: float | None = None,
    ) -> ApplicationInfo:
        """GET /v1/info"""
        return await self._transport.request(
            "GET",
            f"/v1/info",
            decode=ApplicationInfo.from_raw,
            timeout=timeout,
        )


class AsyncNetworksApi:
    def __init__(self, transport: AsyncTransport) -> None:
        self._transport = transport

    async def list(
        self,
        site_id: str,
        *,
        filter: str | None = None,
        limit: int | None = None,
        offset: int | None = None,
        timeout: float | None = None,
    ) -> NetworkOverviewPage:
        """GET /v1/sites/{siteId}/networks"""
        return await self._transport.request(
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
    ) -> AsyncIterator[NetworkOverview]:
        """Yield every item, requesting further pages only when they are needed."""
        return iterate_offset_async(
            lambda cursor: self.list(
                site_id, filter=filter, limit=200 if limit is None else limit, offset=cursor, timeout=timeout
            ),
            total="totalCount",
        )

    async def create(
        self,
        site_id: str,
        *,
        body: CreateOrUpdateNetwork,
        timeout: float | None = None,
    ) -> NetworkDetails:
        """POST /v1/sites/{siteId}/networks"""
        return await self._transport.request(
            "POST",
            f"/v1/sites/{segment(site_id)}/networks",
            body=body,
            decode=decode_network_details,
            timeout=timeout,
        )

    async def delete(
        self,
        network_id: str,
        site_id: str,
        *,
        force: bool | None = None,
        timeout: float | None = None,
    ) -> None:
        """DELETE /v1/sites/{siteId}/networks/{networkId}"""
        return await self._transport.request(
            "DELETE",
            f"/v1/sites/{segment(site_id)}/networks/{segment(network_id)}",
            query={"force": force},
            empty=True,
            timeout=timeout,
        )

    async def get(
        self,
        network_id: str,
        site_id: str,
        *,
        timeout: float | None = None,
    ) -> NetworkDetails:
        """GET /v1/sites/{siteId}/networks/{networkId}"""
        return await self._transport.request(
            "GET",
            f"/v1/sites/{segment(site_id)}/networks/{segment(network_id)}",
            decode=decode_network_details,
            timeout=timeout,
        )

    async def update(
        self,
        network_id: str,
        site_id: str,
        *,
        body: CreateOrUpdateNetwork,
        timeout: float | None = None,
    ) -> NetworkDetails:
        """PUT /v1/sites/{siteId}/networks/{networkId}"""
        return await self._transport.request(
            "PUT",
            f"/v1/sites/{segment(site_id)}/networks/{segment(network_id)}",
            body=body,
            decode=decode_network_details,
            timeout=timeout,
        )

    async def get_references(
        self,
        network_id: str,
        site_id: str,
        *,
        timeout: float | None = None,
    ) -> NetworkReferences:
        """GET /v1/sites/{siteId}/networks/{networkId}/references"""
        return await self._transport.request(
            "GET",
            f"/v1/sites/{segment(site_id)}/networks/{segment(network_id)}/references",
            decode=NetworkReferences.from_raw,
            timeout=timeout,
        )


class AsyncPendingDevicesApi:
    def __init__(self, transport: AsyncTransport) -> None:
        self._transport = transport

    async def list(
        self,
        *,
        filter: str | None = None,
        limit: int | None = None,
        offset: int | None = None,
        timeout: float | None = None,
    ) -> DevicePendingAdoptionPage:
        """GET /v1/pending-devices"""
        return await self._transport.request(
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
    ) -> AsyncIterator[DevicePendingAdoption]:
        """Yield every item, requesting further pages only when they are needed."""
        return iterate_offset_async(
            lambda cursor: self.list(
                filter=filter, limit=200 if limit is None else limit, offset=cursor, timeout=timeout
            ),
            total="totalCount",
        )


class AsyncRadiusApi:
    def __init__(self, transport: AsyncTransport) -> None:
        self._transport = transport

    async def list_profiles(
        self,
        site_id: str,
        *,
        filter: str | None = None,
        limit: int | None = None,
        offset: int | None = None,
        timeout: float | None = None,
    ) -> RadiusProfileOverviewPage:
        """GET /v1/sites/{siteId}/radius/profiles"""
        return await self._transport.request(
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
    ) -> AsyncIterator[RadiusProfileOverview]:
        """Yield every item, requesting further pages only when they are needed."""
        return iterate_offset_async(
            lambda cursor: self.list_profiles(
                site_id, filter=filter, limit=200 if limit is None else limit, offset=cursor, timeout=timeout
            ),
            total="totalCount",
        )


class AsyncSitesApi:
    def __init__(self, transport: AsyncTransport) -> None:
        self._transport = transport

    async def list(
        self,
        *,
        filter: str | None = None,
        limit: int | None = None,
        offset: int | None = None,
        timeout: float | None = None,
    ) -> SiteOverviewPage:
        """GET /v1/sites"""
        return await self._transport.request(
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
    ) -> AsyncIterator[SiteOverview]:
        """Yield every item, requesting further pages only when they are needed."""
        return iterate_offset_async(
            lambda cursor: self.list(
                filter=filter, limit=200 if limit is None else limit, offset=cursor, timeout=timeout
            ),
            total="totalCount",
        )


class AsyncSwitchingApi:
    def __init__(self, transport: AsyncTransport) -> None:
        self._transport = transport

    async def list_lags(
        self,
        site_id: str,
        *,
        filter: str | None = None,
        limit: int | None = None,
        offset: int | None = None,
        timeout: float | None = None,
    ) -> LagPage:
        """GET /v1/sites/{siteId}/switching/lags"""
        return await self._transport.request(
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
    ) -> AsyncIterator[LagDetails]:
        """Yield every item, requesting further pages only when they are needed."""
        return iterate_offset_async(
            lambda cursor: self.list_lags(
                site_id, filter=filter, limit=200 if limit is None else limit, offset=cursor, timeout=timeout
            ),
            total="totalCount",
        )

    async def get_lag(
        self,
        lag_id: str,
        site_id: str,
        *,
        timeout: float | None = None,
    ) -> LagDetails:
        """GET /v1/sites/{siteId}/switching/lags/{lagId}"""
        return await self._transport.request(
            "GET",
            f"/v1/sites/{segment(site_id)}/switching/lags/{segment(lag_id)}",
            decode=decode_lag_details,
            timeout=timeout,
        )

    async def list_mc_lag_domains(
        self,
        site_id: str,
        *,
        filter: str | None = None,
        limit: int | None = None,
        offset: int | None = None,
        timeout: float | None = None,
    ) -> McLagDomainDtoPage:
        """GET /v1/sites/{siteId}/switching/mc-lag-domains"""
        return await self._transport.request(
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
    ) -> AsyncIterator[McLagDomain]:
        """Yield every item, requesting further pages only when they are needed."""
        return iterate_offset_async(
            lambda cursor: self.list_mc_lag_domains(
                site_id, filter=filter, limit=200 if limit is None else limit, offset=cursor, timeout=timeout
            ),
            total="totalCount",
        )

    async def get_mc_lag_domain(
        self,
        mc_lag_domain_id: str,
        site_id: str,
        *,
        timeout: float | None = None,
    ) -> McLagDomain:
        """GET /v1/sites/{siteId}/switching/mc-lag-domains/{mcLagDomainId}"""
        return await self._transport.request(
            "GET",
            f"/v1/sites/{segment(site_id)}/switching/mc-lag-domains/{segment(mc_lag_domain_id)}",
            decode=McLagDomain.from_raw,
            timeout=timeout,
        )

    async def list_switch_stacks(
        self,
        site_id: str,
        *,
        filter: str | None = None,
        limit: int | None = None,
        offset: int | None = None,
        timeout: float | None = None,
    ) -> SwitchStackDtoPage:
        """GET /v1/sites/{siteId}/switching/switch-stacks"""
        return await self._transport.request(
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
    ) -> AsyncIterator[SwitchStack]:
        """Yield every item, requesting further pages only when they are needed."""
        return iterate_offset_async(
            lambda cursor: self.list_switch_stacks(
                site_id, filter=filter, limit=200 if limit is None else limit, offset=cursor, timeout=timeout
            ),
            total="totalCount",
        )

    async def get_switch_stack(
        self,
        site_id: str,
        switch_stack_id: str,
        *,
        timeout: float | None = None,
    ) -> SwitchStack:
        """GET /v1/sites/{siteId}/switching/switch-stacks/{switchStackId}"""
        return await self._transport.request(
            "GET",
            f"/v1/sites/{segment(site_id)}/switching/switch-stacks/{segment(switch_stack_id)}",
            decode=SwitchStack.from_raw,
            timeout=timeout,
        )


class AsyncTrafficMatchingListsApi:
    def __init__(self, transport: AsyncTransport) -> None:
        self._transport = transport

    async def list(
        self,
        site_id: str,
        *,
        filter: str | None = None,
        limit: int | None = None,
        offset: int | None = None,
        timeout: float | None = None,
    ) -> TrafficMatchingListsPage:
        """GET /v1/sites/{siteId}/traffic-matching-lists"""
        return await self._transport.request(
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
    ) -> AsyncIterator[TrafficMatchingList]:
        """Yield every item, requesting further pages only when they are needed."""
        return iterate_offset_async(
            lambda cursor: self.list(
                site_id, filter=filter, limit=200 if limit is None else limit, offset=cursor, timeout=timeout
            ),
            total="totalCount",
        )

    async def create(
        self,
        site_id: str,
        *,
        body: CreateOrUpdateTrafficMatchingList,
        timeout: float | None = None,
    ) -> TrafficMatchingList:
        """POST /v1/sites/{siteId}/traffic-matching-lists"""
        return await self._transport.request(
            "POST",
            f"/v1/sites/{segment(site_id)}/traffic-matching-lists",
            body=body,
            decode=decode_traffic_matching_list,
            timeout=timeout,
        )

    async def delete(
        self,
        site_id: str,
        traffic_matching_list_id: str,
        *,
        timeout: float | None = None,
    ) -> None:
        """DELETE /v1/sites/{siteId}/traffic-matching-lists/{trafficMatchingListId}"""
        return await self._transport.request(
            "DELETE",
            f"/v1/sites/{segment(site_id)}/traffic-matching-lists/{segment(traffic_matching_list_id)}",
            empty=True,
            timeout=timeout,
        )

    async def get(
        self,
        site_id: str,
        traffic_matching_list_id: str,
        *,
        timeout: float | None = None,
    ) -> TrafficMatchingList:
        """GET /v1/sites/{siteId}/traffic-matching-lists/{trafficMatchingListId}"""
        return await self._transport.request(
            "GET",
            f"/v1/sites/{segment(site_id)}/traffic-matching-lists/{segment(traffic_matching_list_id)}",
            decode=decode_traffic_matching_list,
            timeout=timeout,
        )

    async def update(
        self,
        site_id: str,
        traffic_matching_list_id: str,
        *,
        body: CreateOrUpdateTrafficMatchingList,
        timeout: float | None = None,
    ) -> TrafficMatchingList:
        """PUT /v1/sites/{siteId}/traffic-matching-lists/{trafficMatchingListId}"""
        return await self._transport.request(
            "PUT",
            f"/v1/sites/{segment(site_id)}/traffic-matching-lists/{segment(traffic_matching_list_id)}",
            body=body,
            decode=decode_traffic_matching_list,
            timeout=timeout,
        )


class AsyncVpnApi:
    def __init__(self, transport: AsyncTransport) -> None:
        self._transport = transport

    async def list_servers(
        self,
        site_id: str,
        *,
        filter: str | None = None,
        limit: int | None = None,
        offset: int | None = None,
        timeout: float | None = None,
    ) -> VpnServerOverviewPage:
        """GET /v1/sites/{siteId}/vpn/servers"""
        return await self._transport.request(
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
    ) -> AsyncIterator[VpnServerOverview]:
        """Yield every item, requesting further pages only when they are needed."""
        return iterate_offset_async(
            lambda cursor: self.list_servers(
                site_id, filter=filter, limit=200 if limit is None else limit, offset=cursor, timeout=timeout
            ),
            total="totalCount",
        )

    async def list_site_to_site_tunnels(
        self,
        site_id: str,
        *,
        filter: str | None = None,
        limit: int | None = None,
        offset: int | None = None,
        timeout: float | None = None,
    ) -> SiteToSiteVpnTunnelOverviewPage:
        """GET /v1/sites/{siteId}/vpn/site-to-site-tunnels"""
        return await self._transport.request(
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
    ) -> AsyncIterator[SiteToSiteVpnTunnelOverview]:
        """Yield every item, requesting further pages only when they are needed."""
        return iterate_offset_async(
            lambda cursor: self.list_site_to_site_tunnels(
                site_id, filter=filter, limit=200 if limit is None else limit, offset=cursor, timeout=timeout
            ),
            total="totalCount",
        )


class AsyncWansApi:
    def __init__(self, transport: AsyncTransport) -> None:
        self._transport = transport

    async def list(
        self,
        site_id: str,
        *,
        limit: int | None = None,
        offset: int | None = None,
        timeout: float | None = None,
    ) -> WanOverviewPage:
        """GET /v1/sites/{siteId}/wans"""
        return await self._transport.request(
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
    ) -> AsyncIterator[WanOverview]:
        """Yield every item, requesting further pages only when they are needed."""
        return iterate_offset_async(
            lambda cursor: self.list(site_id, limit=200 if limit is None else limit, offset=cursor, timeout=timeout),
            total="totalCount",
        )


class AsyncWifiApi:
    def __init__(self, transport: AsyncTransport) -> None:
        self._transport = transport

    async def list_broadcasts(
        self,
        site_id: str,
        *,
        filter: str | None = None,
        limit: int | None = None,
        offset: int | None = None,
        timeout: float | None = None,
    ) -> WifiBroadcastPage:
        """GET /v1/sites/{siteId}/wifi/broadcasts"""
        return await self._transport.request(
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
    ) -> AsyncIterator[WifiBroadcastOverview]:
        """Yield every item, requesting further pages only when they are needed."""
        return iterate_offset_async(
            lambda cursor: self.list_broadcasts(
                site_id, filter=filter, limit=200 if limit is None else limit, offset=cursor, timeout=timeout
            ),
            total="totalCount",
        )

    async def create_broadcast(
        self,
        site_id: str,
        *,
        body: WifiBroadcastCreateOrUpdate,
        timeout: float | None = None,
    ) -> WifiBroadcastDetails:
        """POST /v1/sites/{siteId}/wifi/broadcasts"""
        return await self._transport.request(
            "POST",
            f"/v1/sites/{segment(site_id)}/wifi/broadcasts",
            body=body,
            decode=decode_wifi_broadcast_details,
            timeout=timeout,
        )

    async def delete_broadcast(
        self,
        site_id: str,
        wifi_broadcast_id: str,
        *,
        force: bool | None = None,
        timeout: float | None = None,
    ) -> None:
        """DELETE /v1/sites/{siteId}/wifi/broadcasts/{wifiBroadcastId}"""
        return await self._transport.request(
            "DELETE",
            f"/v1/sites/{segment(site_id)}/wifi/broadcasts/{segment(wifi_broadcast_id)}",
            query={"force": force},
            empty=True,
            timeout=timeout,
        )

    async def get_broadcast(
        self,
        site_id: str,
        wifi_broadcast_id: str,
        *,
        timeout: float | None = None,
    ) -> WifiBroadcastDetails:
        """GET /v1/sites/{siteId}/wifi/broadcasts/{wifiBroadcastId}"""
        return await self._transport.request(
            "GET",
            f"/v1/sites/{segment(site_id)}/wifi/broadcasts/{segment(wifi_broadcast_id)}",
            decode=decode_wifi_broadcast_details,
            timeout=timeout,
        )

    async def update_broadcast(
        self,
        site_id: str,
        wifi_broadcast_id: str,
        *,
        body: WifiBroadcastCreateOrUpdate,
        timeout: float | None = None,
    ) -> WifiBroadcastDetails:
        """PUT /v1/sites/{siteId}/wifi/broadcasts/{wifiBroadcastId}"""
        return await self._transport.request(
            "PUT",
            f"/v1/sites/{segment(site_id)}/wifi/broadcasts/{segment(wifi_broadcast_id)}",
            body=body,
            decode=decode_wifi_broadcast_details,
            timeout=timeout,
        )


class AsyncNetworkApi:
    """Every documented Network operation, grouped by resource."""

    def __init__(self, transport: AsyncTransport) -> None:
        self._transport = transport
        self.acl_rules = AsyncAclRulesApi(transport)
        self.clients = AsyncClientsApi(transport)
        self.countries = AsyncCountriesApi(transport)
        self.device_tags = AsyncDeviceTagsApi(transport)
        self.devices = AsyncDevicesApi(transport)
        self.dns = AsyncDnsApi(transport)
        self.dpi = AsyncDpiApi(transport)
        self.firewall = AsyncFirewallApi(transport)
        self.hotspot = AsyncHotspotApi(transport)
        self.info = AsyncInfoApi(transport)
        self.networks = AsyncNetworksApi(transport)
        self.pending_devices = AsyncPendingDevicesApi(transport)
        self.radius = AsyncRadiusApi(transport)
        self.sites = AsyncSitesApi(transport)
        self.switching = AsyncSwitchingApi(transport)
        self.traffic_matching_lists = AsyncTrafficMatchingListsApi(transport)
        self.vpn = AsyncVpnApi(transport)
        self.wans = AsyncWansApi(transport)
        self.wifi = AsyncWifiApi(transport)

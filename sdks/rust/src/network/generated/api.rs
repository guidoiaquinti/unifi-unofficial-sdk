// Code generated from the official UniFi Network API v11.1.65. DO NOT EDIT.

use futures_util::stream::BoxStream;
use reqwest::Method;

use super::models::*;
use crate::core::{Request, Result, Transport};

/// Parameters of `acl_rules().list`.
#[derive(Clone, Debug, Default)]
#[non_exhaustive]
pub struct AclRulesListParams {
    pub filter: Option<String>,
    pub limit: Option<i64>,
    pub offset: Option<i64>,
}

impl AclRulesListParams {
    pub fn filter(mut self, value: impl Into<String>) -> Self {
        self.filter = Some(value.into());
        self
    }
    pub fn limit(mut self, value: i64) -> Self {
        self.limit = Some(value);
        self
    }
    pub fn offset(mut self, value: i64) -> Self {
        self.offset = Some(value);
        self
    }
}

/// The acl-rules operations.
#[derive(Clone, Copy, Debug)]
pub struct AclRulesApi<'a> {
    transport: &'a Transport,
}

impl<'a> AclRulesApi<'a> {
    /// GET /v1/sites/{siteId}/acl-rules
    pub async fn list(&self, site_id: &str, params: AclRulesListParams) -> Result<AclRulePage> {
        let mut request = Request::new(Method::GET);
        request.literal("/v1/sites/");
        request.segment(site_id)?;
        request.literal("/acl-rules");
        request.query("filter", &params.filter);
        request.query("limit", &params.limit);
        request.query("offset", &params.offset);
        self.transport.fetch(request).await
    }

    /// Every item, requesting further pages only when they are needed.
    pub fn list_all(
        self,
        site_id: &str,
        params: AclRulesListParams,
    ) -> BoxStream<'a, Result<AclRuleObject>> {
        let site_id = site_id.to_owned();
        crate::core::iterate_offset(move |cursor| {
            let mut params = params.clone();
            let site_id = site_id.clone();
            async move {
                params.limit.get_or_insert(200);
                params.offset = Some(cursor);
                let page = self.list(&site_id, params).await?;
                let rest = (Some(page.offset), Some(page.total_count));
                Ok((page.data, rest))
            }
        })
    }

    /// POST /v1/sites/{siteId}/acl-rules
    pub async fn create(&self, site_id: &str, body: &AclRuleUpdate) -> Result<AclRule> {
        let mut request = Request::new(Method::POST);
        request.literal("/v1/sites/");
        request.segment(site_id)?;
        request.literal("/acl-rules");
        request.json(body)?;
        self.transport.fetch(request).await
    }

    /// GET /v1/sites/{siteId}/acl-rules/ordering
    pub async fn get_ordering(&self, site_id: &str) -> Result<AclRuleOrdering> {
        let mut request = Request::new(Method::GET);
        request.literal("/v1/sites/");
        request.segment(site_id)?;
        request.literal("/acl-rules/ordering");
        self.transport.fetch(request).await
    }

    /// PUT /v1/sites/{siteId}/acl-rules/ordering
    pub async fn update_ordering(
        &self,
        site_id: &str,
        body: &AclRuleOrdering,
    ) -> Result<AclRuleOrdering> {
        let mut request = Request::new(Method::PUT);
        request.literal("/v1/sites/");
        request.segment(site_id)?;
        request.literal("/acl-rules/ordering");
        request.json(body)?;
        self.transport.fetch(request).await
    }

    /// DELETE /v1/sites/{siteId}/acl-rules/{aclRuleId}
    pub async fn delete(&self, acl_rule_id: &str, site_id: &str) -> Result<()> {
        let mut request = Request::new(Method::DELETE);
        request.literal("/v1/sites/");
        request.segment(site_id)?;
        request.literal("/acl-rules/");
        request.segment(acl_rule_id)?;
        self.transport.execute(request).await
    }

    /// GET /v1/sites/{siteId}/acl-rules/{aclRuleId}
    pub async fn get(&self, acl_rule_id: &str, site_id: &str) -> Result<AclRule> {
        let mut request = Request::new(Method::GET);
        request.literal("/v1/sites/");
        request.segment(site_id)?;
        request.literal("/acl-rules/");
        request.segment(acl_rule_id)?;
        self.transport.fetch(request).await
    }

    /// PUT /v1/sites/{siteId}/acl-rules/{aclRuleId}
    pub async fn update(
        &self,
        acl_rule_id: &str,
        site_id: &str,
        body: &AclRuleUpdate,
    ) -> Result<AclRule> {
        let mut request = Request::new(Method::PUT);
        request.literal("/v1/sites/");
        request.segment(site_id)?;
        request.literal("/acl-rules/");
        request.segment(acl_rule_id)?;
        request.json(body)?;
        self.transport.fetch(request).await
    }
}

/// Parameters of `clients().list`.
#[derive(Clone, Debug, Default)]
#[non_exhaustive]
pub struct ClientsListParams {
    pub filter: Option<String>,
    pub limit: Option<i64>,
    pub offset: Option<i64>,
}

impl ClientsListParams {
    pub fn filter(mut self, value: impl Into<String>) -> Self {
        self.filter = Some(value.into());
        self
    }
    pub fn limit(mut self, value: i64) -> Self {
        self.limit = Some(value);
        self
    }
    pub fn offset(mut self, value: i64) -> Self {
        self.offset = Some(value);
        self
    }
}

/// The clients operations.
#[derive(Clone, Copy, Debug)]
pub struct ClientsApi<'a> {
    transport: &'a Transport,
}

impl<'a> ClientsApi<'a> {
    /// GET /v1/sites/{siteId}/clients
    pub async fn list(
        &self,
        site_id: &str,
        params: ClientsListParams,
    ) -> Result<ClientOverviewPage> {
        let mut request = Request::new(Method::GET);
        request.literal("/v1/sites/");
        request.segment(site_id)?;
        request.literal("/clients");
        request.query("filter", &params.filter);
        request.query("limit", &params.limit);
        request.query("offset", &params.offset);
        self.transport.fetch(request).await
    }

    /// Every item, requesting further pages only when they are needed.
    pub fn list_all(
        self,
        site_id: &str,
        params: ClientsListParams,
    ) -> BoxStream<'a, Result<ClientOverview>> {
        let site_id = site_id.to_owned();
        crate::core::iterate_offset(move |cursor| {
            let mut params = params.clone();
            let site_id = site_id.clone();
            async move {
                params.limit.get_or_insert(200);
                params.offset = Some(cursor);
                let page = self.list(&site_id, params).await?;
                let rest = (Some(page.offset), Some(page.total_count));
                Ok((page.data, rest))
            }
        })
    }

    /// GET /v1/sites/{siteId}/clients/{clientId}
    pub async fn get(&self, client_id: &str, site_id: &str) -> Result<ClientDetails> {
        let mut request = Request::new(Method::GET);
        request.literal("/v1/sites/");
        request.segment(site_id)?;
        request.literal("/clients/");
        request.segment(client_id)?;
        self.transport.fetch(request).await
    }

    /// POST /v1/sites/{siteId}/clients/{clientId}/actions
    pub async fn execute_action(
        &self,
        client_id: &str,
        site_id: &str,
        body: &ClientActionRequest,
    ) -> Result<ClientActionResponse> {
        let mut request = Request::new(Method::POST);
        request.literal("/v1/sites/");
        request.segment(site_id)?;
        request.literal("/clients/");
        request.segment(client_id)?;
        request.literal("/actions");
        request.json(body)?;
        self.transport.fetch(request).await
    }
}

/// Parameters of `countries().list`.
#[derive(Clone, Debug, Default)]
#[non_exhaustive]
pub struct CountriesListParams {
    pub filter: Option<String>,
    pub limit: Option<i64>,
    pub offset: Option<i64>,
}

impl CountriesListParams {
    pub fn filter(mut self, value: impl Into<String>) -> Self {
        self.filter = Some(value.into());
        self
    }
    pub fn limit(mut self, value: i64) -> Self {
        self.limit = Some(value);
        self
    }
    pub fn offset(mut self, value: i64) -> Self {
        self.offset = Some(value);
        self
    }
}

/// The countries operations.
#[derive(Clone, Copy, Debug)]
pub struct CountriesApi<'a> {
    transport: &'a Transport,
}

impl<'a> CountriesApi<'a> {
    /// GET /v1/countries
    pub async fn list(&self, params: CountriesListParams) -> Result<CountryDefinitionPage> {
        let mut request = Request::new(Method::GET);
        request.literal("/v1/countries");
        request.query("filter", &params.filter);
        request.query("limit", &params.limit);
        request.query("offset", &params.offset);
        self.transport.fetch(request).await
    }

    /// Every item, requesting further pages only when they are needed.
    pub fn list_all(self, params: CountriesListParams) -> BoxStream<'a, Result<CountryDefinition>> {
        crate::core::iterate_offset(move |cursor| {
            let mut params = params.clone();
            async move {
                params.limit.get_or_insert(200);
                params.offset = Some(cursor);
                let page = self.list(params).await?;
                let rest = (Some(page.offset), Some(page.total_count));
                Ok((page.data, rest))
            }
        })
    }
}

/// Parameters of `device_tags().list`.
#[derive(Clone, Debug, Default)]
#[non_exhaustive]
pub struct DeviceTagsListParams {
    pub filter: Option<String>,
    pub limit: Option<i64>,
    pub offset: Option<i64>,
}

impl DeviceTagsListParams {
    pub fn filter(mut self, value: impl Into<String>) -> Self {
        self.filter = Some(value.into());
        self
    }
    pub fn limit(mut self, value: i64) -> Self {
        self.limit = Some(value);
        self
    }
    pub fn offset(mut self, value: i64) -> Self {
        self.offset = Some(value);
        self
    }
}

/// The device-tags operations.
#[derive(Clone, Copy, Debug)]
pub struct DeviceTagsApi<'a> {
    transport: &'a Transport,
}

impl<'a> DeviceTagsApi<'a> {
    /// GET /v1/sites/{siteId}/device-tags
    pub async fn list(&self, site_id: &str, params: DeviceTagsListParams) -> Result<DeviceTagPage> {
        let mut request = Request::new(Method::GET);
        request.literal("/v1/sites/");
        request.segment(site_id)?;
        request.literal("/device-tags");
        request.query("filter", &params.filter);
        request.query("limit", &params.limit);
        request.query("offset", &params.offset);
        self.transport.fetch(request).await
    }

    /// Every item, requesting further pages only when they are needed.
    pub fn list_all(
        self,
        site_id: &str,
        params: DeviceTagsListParams,
    ) -> BoxStream<'a, Result<DeviceTag>> {
        let site_id = site_id.to_owned();
        crate::core::iterate_offset(move |cursor| {
            let mut params = params.clone();
            let site_id = site_id.clone();
            async move {
                params.limit.get_or_insert(200);
                params.offset = Some(cursor);
                let page = self.list(&site_id, params).await?;
                let rest = (Some(page.offset), Some(page.total_count));
                Ok((page.data, rest))
            }
        })
    }
}

/// Parameters of `devices().list`.
#[derive(Clone, Debug, Default)]
#[non_exhaustive]
pub struct DevicesListParams {
    pub filter: Option<String>,
    pub limit: Option<i64>,
    pub offset: Option<i64>,
}

impl DevicesListParams {
    pub fn filter(mut self, value: impl Into<String>) -> Self {
        self.filter = Some(value.into());
        self
    }
    pub fn limit(mut self, value: i64) -> Self {
        self.limit = Some(value);
        self
    }
    pub fn offset(mut self, value: i64) -> Self {
        self.offset = Some(value);
        self
    }
}

/// The devices operations.
#[derive(Clone, Copy, Debug)]
pub struct DevicesApi<'a> {
    transport: &'a Transport,
}

impl<'a> DevicesApi<'a> {
    /// GET /v1/sites/{siteId}/devices
    pub async fn list(
        &self,
        site_id: &str,
        params: DevicesListParams,
    ) -> Result<AdoptedDeviceOverviewPage> {
        let mut request = Request::new(Method::GET);
        request.literal("/v1/sites/");
        request.segment(site_id)?;
        request.literal("/devices");
        request.query("filter", &params.filter);
        request.query("limit", &params.limit);
        request.query("offset", &params.offset);
        self.transport.fetch(request).await
    }

    /// Every item, requesting further pages only when they are needed.
    pub fn list_all(
        self,
        site_id: &str,
        params: DevicesListParams,
    ) -> BoxStream<'a, Result<AdoptedDeviceOverview>> {
        let site_id = site_id.to_owned();
        crate::core::iterate_offset(move |cursor| {
            let mut params = params.clone();
            let site_id = site_id.clone();
            async move {
                params.limit.get_or_insert(200);
                params.offset = Some(cursor);
                let page = self.list(&site_id, params).await?;
                let rest = (Some(page.offset), Some(page.total_count));
                Ok((page.data, rest))
            }
        })
    }

    /// POST /v1/sites/{siteId}/devices
    pub async fn adopt(
        &self,
        site_id: &str,
        body: &DeviceAdoptionRequest,
    ) -> Result<AdoptedDeviceDetails> {
        let mut request = Request::new(Method::POST);
        request.literal("/v1/sites/");
        request.segment(site_id)?;
        request.literal("/devices");
        request.json(body)?;
        self.transport.fetch(request).await
    }

    /// DELETE /v1/sites/{siteId}/devices/{deviceId}
    pub async fn remove(&self, device_id: &str, site_id: &str) -> Result<()> {
        let mut request = Request::new(Method::DELETE);
        request.literal("/v1/sites/");
        request.segment(site_id)?;
        request.literal("/devices/");
        request.segment(device_id)?;
        self.transport.execute(request).await
    }

    /// GET /v1/sites/{siteId}/devices/{deviceId}
    pub async fn get(&self, device_id: &str, site_id: &str) -> Result<AdoptedDeviceDetails> {
        let mut request = Request::new(Method::GET);
        request.literal("/v1/sites/");
        request.segment(site_id)?;
        request.literal("/devices/");
        request.segment(device_id)?;
        self.transport.fetch(request).await
    }

    /// POST /v1/sites/{siteId}/devices/{deviceId}/actions
    pub async fn execute_action(
        &self,
        device_id: &str,
        site_id: &str,
        body: &DeviceActionRequest,
    ) -> Result<()> {
        let mut request = Request::new(Method::POST);
        request.literal("/v1/sites/");
        request.segment(site_id)?;
        request.literal("/devices/");
        request.segment(device_id)?;
        request.literal("/actions");
        request.json(body)?;
        self.transport.execute(request).await
    }

    /// POST /v1/sites/{siteId}/devices/{deviceId}/interfaces/ports/{portIdx}/actions
    pub async fn execute_port_action(
        &self,
        device_id: &str,
        port_idx: i64,
        site_id: &str,
        body: &PortActionRequest,
    ) -> Result<()> {
        let mut request = Request::new(Method::POST);
        request.literal("/v1/sites/");
        request.segment(site_id)?;
        request.literal("/devices/");
        request.segment(device_id)?;
        request.literal("/interfaces/ports/");
        request.segment(port_idx)?;
        request.literal("/actions");
        request.json(body)?;
        self.transport.execute(request).await
    }

    /// GET /v1/sites/{siteId}/devices/{deviceId}/statistics/latest
    pub async fn get_latest_statistics(
        &self,
        device_id: &str,
        site_id: &str,
    ) -> Result<LatestStatisticsForADevice> {
        let mut request = Request::new(Method::GET);
        request.literal("/v1/sites/");
        request.segment(site_id)?;
        request.literal("/devices/");
        request.segment(device_id)?;
        request.literal("/statistics/latest");
        self.transport.fetch(request).await
    }
}

/// Parameters of `dns().list_policies`.
#[derive(Clone, Debug, Default)]
#[non_exhaustive]
pub struct DnsListPoliciesParams {
    pub filter: Option<String>,
    pub limit: Option<i64>,
    pub offset: Option<i64>,
}

impl DnsListPoliciesParams {
    pub fn filter(mut self, value: impl Into<String>) -> Self {
        self.filter = Some(value.into());
        self
    }
    pub fn limit(mut self, value: i64) -> Self {
        self.limit = Some(value);
        self
    }
    pub fn offset(mut self, value: i64) -> Self {
        self.offset = Some(value);
        self
    }
}

/// The dns operations.
#[derive(Clone, Copy, Debug)]
pub struct DnsApi<'a> {
    transport: &'a Transport,
}

impl<'a> DnsApi<'a> {
    /// GET /v1/sites/{siteId}/dns/policies
    pub async fn list_policies(
        &self,
        site_id: &str,
        params: DnsListPoliciesParams,
    ) -> Result<DnsPolicyPage> {
        let mut request = Request::new(Method::GET);
        request.literal("/v1/sites/");
        request.segment(site_id)?;
        request.literal("/dns/policies");
        request.query("filter", &params.filter);
        request.query("limit", &params.limit);
        request.query("offset", &params.offset);
        self.transport.fetch(request).await
    }

    /// Every item, requesting further pages only when they are needed.
    pub fn list_all_policies(
        self,
        site_id: &str,
        params: DnsListPoliciesParams,
    ) -> BoxStream<'a, Result<DnsPolicy>> {
        let site_id = site_id.to_owned();
        crate::core::iterate_offset(move |cursor| {
            let mut params = params.clone();
            let site_id = site_id.clone();
            async move {
                params.limit.get_or_insert(200);
                params.offset = Some(cursor);
                let page = self.list_policies(&site_id, params).await?;
                let rest = (Some(page.offset), Some(page.total_count));
                Ok((page.data, rest))
            }
        })
    }

    /// POST /v1/sites/{siteId}/dns/policies
    pub async fn create_policy(
        &self,
        site_id: &str,
        body: &CreateOrUpdateDnsPolicy,
    ) -> Result<DnsPolicy> {
        let mut request = Request::new(Method::POST);
        request.literal("/v1/sites/");
        request.segment(site_id)?;
        request.literal("/dns/policies");
        request.json(body)?;
        self.transport.fetch(request).await
    }

    /// DELETE /v1/sites/{siteId}/dns/policies/{dnsPolicyId}
    pub async fn delete_policy(&self, dns_policy_id: &str, site_id: &str) -> Result<()> {
        let mut request = Request::new(Method::DELETE);
        request.literal("/v1/sites/");
        request.segment(site_id)?;
        request.literal("/dns/policies/");
        request.segment(dns_policy_id)?;
        self.transport.execute(request).await
    }

    /// GET /v1/sites/{siteId}/dns/policies/{dnsPolicyId}
    pub async fn get_policy(&self, dns_policy_id: &str, site_id: &str) -> Result<DnsPolicy> {
        let mut request = Request::new(Method::GET);
        request.literal("/v1/sites/");
        request.segment(site_id)?;
        request.literal("/dns/policies/");
        request.segment(dns_policy_id)?;
        self.transport.fetch(request).await
    }

    /// PUT /v1/sites/{siteId}/dns/policies/{dnsPolicyId}
    pub async fn update_policy(
        &self,
        dns_policy_id: &str,
        site_id: &str,
        body: &CreateOrUpdateDnsPolicy,
    ) -> Result<DnsPolicy> {
        let mut request = Request::new(Method::PUT);
        request.literal("/v1/sites/");
        request.segment(site_id)?;
        request.literal("/dns/policies/");
        request.segment(dns_policy_id)?;
        request.json(body)?;
        self.transport.fetch(request).await
    }
}

/// Parameters of `dpi().list_applications`.
#[derive(Clone, Debug, Default)]
#[non_exhaustive]
pub struct DpiListApplicationsParams {
    pub filter: Option<String>,
    pub limit: Option<i64>,
    pub offset: Option<i64>,
}

impl DpiListApplicationsParams {
    pub fn filter(mut self, value: impl Into<String>) -> Self {
        self.filter = Some(value.into());
        self
    }
    pub fn limit(mut self, value: i64) -> Self {
        self.limit = Some(value);
        self
    }
    pub fn offset(mut self, value: i64) -> Self {
        self.offset = Some(value);
        self
    }
}

/// Parameters of `dpi().list_categories`.
#[derive(Clone, Debug, Default)]
#[non_exhaustive]
pub struct DpiListCategoriesParams {
    pub filter: Option<String>,
    pub limit: Option<i64>,
    pub offset: Option<i64>,
}

impl DpiListCategoriesParams {
    pub fn filter(mut self, value: impl Into<String>) -> Self {
        self.filter = Some(value.into());
        self
    }
    pub fn limit(mut self, value: i64) -> Self {
        self.limit = Some(value);
        self
    }
    pub fn offset(mut self, value: i64) -> Self {
        self.offset = Some(value);
        self
    }
}

/// The dpi operations.
#[derive(Clone, Copy, Debug)]
pub struct DpiApi<'a> {
    transport: &'a Transport,
}

impl<'a> DpiApi<'a> {
    /// GET /v1/dpi/applications
    pub async fn list_applications(
        &self,
        params: DpiListApplicationsParams,
    ) -> Result<DpiApplicationPage> {
        let mut request = Request::new(Method::GET);
        request.literal("/v1/dpi/applications");
        request.query("filter", &params.filter);
        request.query("limit", &params.limit);
        request.query("offset", &params.offset);
        self.transport.fetch(request).await
    }

    /// Every item, requesting further pages only when they are needed.
    pub fn list_all_applications(
        self,
        params: DpiListApplicationsParams,
    ) -> BoxStream<'a, Result<DpiApplication>> {
        crate::core::iterate_offset(move |cursor| {
            let mut params = params.clone();
            async move {
                params.limit.get_or_insert(200);
                params.offset = Some(cursor);
                let page = self.list_applications(params).await?;
                let rest = (Some(page.offset), Some(page.total_count));
                Ok((page.data, rest))
            }
        })
    }

    /// GET /v1/dpi/categories
    pub async fn list_categories(
        &self,
        params: DpiListCategoriesParams,
    ) -> Result<DpiCategoryPage> {
        let mut request = Request::new(Method::GET);
        request.literal("/v1/dpi/categories");
        request.query("filter", &params.filter);
        request.query("limit", &params.limit);
        request.query("offset", &params.offset);
        self.transport.fetch(request).await
    }

    /// Every item, requesting further pages only when they are needed.
    pub fn list_all_categories(
        self,
        params: DpiListCategoriesParams,
    ) -> BoxStream<'a, Result<DpiCategory>> {
        crate::core::iterate_offset(move |cursor| {
            let mut params = params.clone();
            async move {
                params.limit.get_or_insert(200);
                params.offset = Some(cursor);
                let page = self.list_categories(params).await?;
                let rest = (Some(page.offset), Some(page.total_count));
                Ok((page.data, rest))
            }
        })
    }
}

/// Parameters of `firewall().list_policies`.
#[derive(Clone, Debug, Default)]
#[non_exhaustive]
pub struct FirewallListPoliciesParams {
    pub filter: Option<String>,
    pub limit: Option<i64>,
    pub offset: Option<i64>,
}

impl FirewallListPoliciesParams {
    pub fn filter(mut self, value: impl Into<String>) -> Self {
        self.filter = Some(value.into());
        self
    }
    pub fn limit(mut self, value: i64) -> Self {
        self.limit = Some(value);
        self
    }
    pub fn offset(mut self, value: i64) -> Self {
        self.offset = Some(value);
        self
    }
}

/// Parameters of `firewall().get_policies_ordering`.
#[derive(Clone, Debug, Default)]
#[non_exhaustive]
pub struct FirewallGetPoliciesOrderingParams {
    pub destination_firewall_zone_id: String,
    pub source_firewall_zone_id: String,
}

impl FirewallGetPoliciesOrderingParams {
    pub fn destination_firewall_zone_id(mut self, value: impl Into<String>) -> Self {
        self.destination_firewall_zone_id = value.into();
        self
    }
    pub fn source_firewall_zone_id(mut self, value: impl Into<String>) -> Self {
        self.source_firewall_zone_id = value.into();
        self
    }
}

/// Parameters of `firewall().update_policies_ordering`.
#[derive(Clone, Debug, Default)]
#[non_exhaustive]
pub struct FirewallUpdatePoliciesOrderingParams {
    pub destination_firewall_zone_id: String,
    pub source_firewall_zone_id: String,
}

impl FirewallUpdatePoliciesOrderingParams {
    pub fn destination_firewall_zone_id(mut self, value: impl Into<String>) -> Self {
        self.destination_firewall_zone_id = value.into();
        self
    }
    pub fn source_firewall_zone_id(mut self, value: impl Into<String>) -> Self {
        self.source_firewall_zone_id = value.into();
        self
    }
}

/// Parameters of `firewall().list_zones`.
#[derive(Clone, Debug, Default)]
#[non_exhaustive]
pub struct FirewallListZonesParams {
    pub filter: Option<String>,
    pub limit: Option<i64>,
    pub offset: Option<i64>,
}

impl FirewallListZonesParams {
    pub fn filter(mut self, value: impl Into<String>) -> Self {
        self.filter = Some(value.into());
        self
    }
    pub fn limit(mut self, value: i64) -> Self {
        self.limit = Some(value);
        self
    }
    pub fn offset(mut self, value: i64) -> Self {
        self.offset = Some(value);
        self
    }
}

/// The firewall operations.
#[derive(Clone, Copy, Debug)]
pub struct FirewallApi<'a> {
    transport: &'a Transport,
}

impl<'a> FirewallApi<'a> {
    /// GET /v1/sites/{siteId}/firewall/policies
    pub async fn list_policies(
        &self,
        site_id: &str,
        params: FirewallListPoliciesParams,
    ) -> Result<FirewallPolicyPage> {
        let mut request = Request::new(Method::GET);
        request.literal("/v1/sites/");
        request.segment(site_id)?;
        request.literal("/firewall/policies");
        request.query("filter", &params.filter);
        request.query("limit", &params.limit);
        request.query("offset", &params.offset);
        self.transport.fetch(request).await
    }

    /// Every item, requesting further pages only when they are needed.
    pub fn list_all_policies(
        self,
        site_id: &str,
        params: FirewallListPoliciesParams,
    ) -> BoxStream<'a, Result<FirewallPolicy>> {
        let site_id = site_id.to_owned();
        crate::core::iterate_offset(move |cursor| {
            let mut params = params.clone();
            let site_id = site_id.clone();
            async move {
                params.limit.get_or_insert(200);
                params.offset = Some(cursor);
                let page = self.list_policies(&site_id, params).await?;
                let rest = (Some(page.offset), Some(page.total_count));
                Ok((page.data, rest))
            }
        })
    }

    /// POST /v1/sites/{siteId}/firewall/policies
    pub async fn create_policy(
        &self,
        site_id: &str,
        body: &CreateOrUpdateFirewallPolicy,
    ) -> Result<FirewallPolicy> {
        let mut request = Request::new(Method::POST);
        request.literal("/v1/sites/");
        request.segment(site_id)?;
        request.literal("/firewall/policies");
        request.json(body)?;
        self.transport.fetch(request).await
    }

    /// GET /v1/sites/{siteId}/firewall/policies/ordering
    pub async fn get_policies_ordering(
        &self,
        site_id: &str,
        params: FirewallGetPoliciesOrderingParams,
    ) -> Result<FirewallPolicyOrdering> {
        let mut request = Request::new(Method::GET);
        request.literal("/v1/sites/");
        request.segment(site_id)?;
        request.literal("/firewall/policies/ordering");
        request.query(
            "destinationFirewallZoneId",
            &params.destination_firewall_zone_id,
        );
        request.query("sourceFirewallZoneId", &params.source_firewall_zone_id);
        self.transport.fetch(request).await
    }

    /// PUT /v1/sites/{siteId}/firewall/policies/ordering
    pub async fn update_policies_ordering(
        &self,
        site_id: &str,
        body: &FirewallPolicyOrdering,
        params: FirewallUpdatePoliciesOrderingParams,
    ) -> Result<FirewallPolicyOrdering> {
        let mut request = Request::new(Method::PUT);
        request.literal("/v1/sites/");
        request.segment(site_id)?;
        request.literal("/firewall/policies/ordering");
        request.query(
            "destinationFirewallZoneId",
            &params.destination_firewall_zone_id,
        );
        request.query("sourceFirewallZoneId", &params.source_firewall_zone_id);
        request.json(body)?;
        self.transport.fetch(request).await
    }

    /// DELETE /v1/sites/{siteId}/firewall/policies/{firewallPolicyId}
    pub async fn delete_policy(&self, firewall_policy_id: &str, site_id: &str) -> Result<()> {
        let mut request = Request::new(Method::DELETE);
        request.literal("/v1/sites/");
        request.segment(site_id)?;
        request.literal("/firewall/policies/");
        request.segment(firewall_policy_id)?;
        self.transport.execute(request).await
    }

    /// GET /v1/sites/{siteId}/firewall/policies/{firewallPolicyId}
    pub async fn get_policy(
        &self,
        firewall_policy_id: &str,
        site_id: &str,
    ) -> Result<FirewallPolicy> {
        let mut request = Request::new(Method::GET);
        request.literal("/v1/sites/");
        request.segment(site_id)?;
        request.literal("/firewall/policies/");
        request.segment(firewall_policy_id)?;
        self.transport.fetch(request).await
    }

    /// PATCH /v1/sites/{siteId}/firewall/policies/{firewallPolicyId}
    pub async fn patch_policy(
        &self,
        firewall_policy_id: &str,
        site_id: &str,
        body: &PatchFirewallPolicy,
    ) -> Result<FirewallPolicy> {
        let mut request = Request::new(Method::PATCH);
        request.literal("/v1/sites/");
        request.segment(site_id)?;
        request.literal("/firewall/policies/");
        request.segment(firewall_policy_id)?;
        request.json(body)?;
        self.transport.fetch(request).await
    }

    /// PUT /v1/sites/{siteId}/firewall/policies/{firewallPolicyId}
    pub async fn update_policy(
        &self,
        firewall_policy_id: &str,
        site_id: &str,
        body: &CreateOrUpdateFirewallPolicy,
    ) -> Result<FirewallPolicy> {
        let mut request = Request::new(Method::PUT);
        request.literal("/v1/sites/");
        request.segment(site_id)?;
        request.literal("/firewall/policies/");
        request.segment(firewall_policy_id)?;
        request.json(body)?;
        self.transport.fetch(request).await
    }

    /// GET /v1/sites/{siteId}/firewall/zones
    pub async fn list_zones(
        &self,
        site_id: &str,
        params: FirewallListZonesParams,
    ) -> Result<FirewallZonesPage> {
        let mut request = Request::new(Method::GET);
        request.literal("/v1/sites/");
        request.segment(site_id)?;
        request.literal("/firewall/zones");
        request.query("filter", &params.filter);
        request.query("limit", &params.limit);
        request.query("offset", &params.offset);
        self.transport.fetch(request).await
    }

    /// Every item, requesting further pages only when they are needed.
    pub fn list_all_zones(
        self,
        site_id: &str,
        params: FirewallListZonesParams,
    ) -> BoxStream<'a, Result<FirewallZone>> {
        let site_id = site_id.to_owned();
        crate::core::iterate_offset(move |cursor| {
            let mut params = params.clone();
            let site_id = site_id.clone();
            async move {
                params.limit.get_or_insert(200);
                params.offset = Some(cursor);
                let page = self.list_zones(&site_id, params).await?;
                let rest = (Some(page.offset), Some(page.total_count));
                Ok((page.data, rest))
            }
        })
    }

    /// POST /v1/sites/{siteId}/firewall/zones
    pub async fn create_zone(
        &self,
        site_id: &str,
        body: &CreateOrUpdateFirewallZone,
    ) -> Result<FirewallZone> {
        let mut request = Request::new(Method::POST);
        request.literal("/v1/sites/");
        request.segment(site_id)?;
        request.literal("/firewall/zones");
        request.json(body)?;
        self.transport.fetch(request).await
    }

    /// DELETE /v1/sites/{siteId}/firewall/zones/{firewallZoneId}
    pub async fn delete_zone(&self, firewall_zone_id: &str, site_id: &str) -> Result<()> {
        let mut request = Request::new(Method::DELETE);
        request.literal("/v1/sites/");
        request.segment(site_id)?;
        request.literal("/firewall/zones/");
        request.segment(firewall_zone_id)?;
        self.transport.execute(request).await
    }

    /// GET /v1/sites/{siteId}/firewall/zones/{firewallZoneId}
    pub async fn get_zone(&self, firewall_zone_id: &str, site_id: &str) -> Result<FirewallZone> {
        let mut request = Request::new(Method::GET);
        request.literal("/v1/sites/");
        request.segment(site_id)?;
        request.literal("/firewall/zones/");
        request.segment(firewall_zone_id)?;
        self.transport.fetch(request).await
    }

    /// PUT /v1/sites/{siteId}/firewall/zones/{firewallZoneId}
    pub async fn update_zone(
        &self,
        firewall_zone_id: &str,
        site_id: &str,
        body: &CreateOrUpdateFirewallZone,
    ) -> Result<FirewallZone> {
        let mut request = Request::new(Method::PUT);
        request.literal("/v1/sites/");
        request.segment(site_id)?;
        request.literal("/firewall/zones/");
        request.segment(firewall_zone_id)?;
        request.json(body)?;
        self.transport.fetch(request).await
    }
}

/// Parameters of `hotspot().unauthorize_guests`.
#[derive(Clone, Debug, Default)]
#[non_exhaustive]
pub struct HotspotUnauthorizeGuestsParams {
    pub filter: String,
}

impl HotspotUnauthorizeGuestsParams {
    pub fn filter(mut self, value: impl Into<String>) -> Self {
        self.filter = value.into();
        self
    }
}

/// Parameters of `hotspot().list_guests`.
#[derive(Clone, Debug, Default)]
#[non_exhaustive]
pub struct HotspotListGuestsParams {
    pub filter: Option<String>,
    pub limit: Option<i64>,
    pub offset: Option<i64>,
}

impl HotspotListGuestsParams {
    pub fn filter(mut self, value: impl Into<String>) -> Self {
        self.filter = Some(value.into());
        self
    }
    pub fn limit(mut self, value: i64) -> Self {
        self.limit = Some(value);
        self
    }
    pub fn offset(mut self, value: i64) -> Self {
        self.offset = Some(value);
        self
    }
}

/// Parameters of `hotspot().delete_vouchers`.
#[derive(Clone, Debug, Default)]
#[non_exhaustive]
pub struct HotspotDeleteVouchersParams {
    pub filter: String,
}

impl HotspotDeleteVouchersParams {
    pub fn filter(mut self, value: impl Into<String>) -> Self {
        self.filter = value.into();
        self
    }
}

/// Parameters of `hotspot().list_vouchers`.
#[derive(Clone, Debug, Default)]
#[non_exhaustive]
pub struct HotspotListVouchersParams {
    pub filter: Option<String>,
    pub limit: Option<i64>,
    pub offset: Option<i64>,
}

impl HotspotListVouchersParams {
    pub fn filter(mut self, value: impl Into<String>) -> Self {
        self.filter = Some(value.into());
        self
    }
    pub fn limit(mut self, value: i64) -> Self {
        self.limit = Some(value);
        self
    }
    pub fn offset(mut self, value: i64) -> Self {
        self.offset = Some(value);
        self
    }
}

/// The hotspot operations.
#[derive(Clone, Copy, Debug)]
pub struct HotspotApi<'a> {
    transport: &'a Transport,
}

impl<'a> HotspotApi<'a> {
    /// DELETE /v1/sites/{siteId}/hotspot/guests
    pub async fn unauthorize_guests(
        &self,
        site_id: &str,
        params: HotspotUnauthorizeGuestsParams,
    ) -> Result<HotspotGuestUnauthorizationResult> {
        let mut request = Request::new(Method::DELETE);
        request.literal("/v1/sites/");
        request.segment(site_id)?;
        request.literal("/hotspot/guests");
        request.query("filter", &params.filter);
        self.transport.fetch(request).await
    }

    /// GET /v1/sites/{siteId}/hotspot/guests
    pub async fn list_guests(
        &self,
        site_id: &str,
        params: HotspotListGuestsParams,
    ) -> Result<HotspotGuestPage> {
        let mut request = Request::new(Method::GET);
        request.literal("/v1/sites/");
        request.segment(site_id)?;
        request.literal("/hotspot/guests");
        request.query("filter", &params.filter);
        request.query("limit", &params.limit);
        request.query("offset", &params.offset);
        self.transport.fetch(request).await
    }

    /// Every item, requesting further pages only when they are needed.
    pub fn list_all_guests(
        self,
        site_id: &str,
        params: HotspotListGuestsParams,
    ) -> BoxStream<'a, Result<HotspotGuest>> {
        let site_id = site_id.to_owned();
        crate::core::iterate_offset(move |cursor| {
            let mut params = params.clone();
            let site_id = site_id.clone();
            async move {
                params.limit.get_or_insert(200);
                params.offset = Some(cursor);
                let page = self.list_guests(&site_id, params).await?;
                let rest = (Some(page.offset), Some(page.total_count));
                Ok((page.data, rest))
            }
        })
    }

    /// DELETE /v1/sites/{siteId}/hotspot/guests/{guestId}
    pub async fn unauthorize_guest(
        &self,
        guest_id: &str,
        site_id: &str,
    ) -> Result<HotspotGuestUnauthorizationResult> {
        let mut request = Request::new(Method::DELETE);
        request.literal("/v1/sites/");
        request.segment(site_id)?;
        request.literal("/hotspot/guests/");
        request.segment(guest_id)?;
        self.transport.fetch(request).await
    }

    /// GET /v1/sites/{siteId}/hotspot/guests/{guestId}
    pub async fn get_guest(&self, guest_id: &str, site_id: &str) -> Result<HotspotGuest> {
        let mut request = Request::new(Method::GET);
        request.literal("/v1/sites/");
        request.segment(site_id)?;
        request.literal("/hotspot/guests/");
        request.segment(guest_id)?;
        self.transport.fetch(request).await
    }

    /// DELETE /v1/sites/{siteId}/hotspot/guests/{guestId}/personal-wifi-password
    pub async fn revoke_personal_wifi_password(&self, guest_id: &str, site_id: &str) -> Result<()> {
        let mut request = Request::new(Method::DELETE);
        request.literal("/v1/sites/");
        request.segment(site_id)?;
        request.literal("/hotspot/guests/");
        request.segment(guest_id)?;
        request.literal("/personal-wifi-password");
        self.transport.execute(request).await
    }

    /// POST /v1/sites/{siteId}/hotspot/guests/{guestId}/personal-wifi-password
    pub async fn issue_personal_wifi_password(
        &self,
        guest_id: &str,
        site_id: &str,
    ) -> Result<HotspotGuestPersonalWifiPassword> {
        let mut request = Request::new(Method::POST);
        request.literal("/v1/sites/");
        request.segment(site_id)?;
        request.literal("/hotspot/guests/");
        request.segment(guest_id)?;
        request.literal("/personal-wifi-password");
        self.transport.fetch(request).await
    }

    /// DELETE /v1/sites/{siteId}/hotspot/vouchers
    pub async fn delete_vouchers(
        &self,
        site_id: &str,
        params: HotspotDeleteVouchersParams,
    ) -> Result<VoucherDeletionResults> {
        let mut request = Request::new(Method::DELETE);
        request.literal("/v1/sites/");
        request.segment(site_id)?;
        request.literal("/hotspot/vouchers");
        request.query("filter", &params.filter);
        self.transport.fetch(request).await
    }

    /// GET /v1/sites/{siteId}/hotspot/vouchers
    pub async fn list_vouchers(
        &self,
        site_id: &str,
        params: HotspotListVouchersParams,
    ) -> Result<HotspotVoucherDetailPage> {
        let mut request = Request::new(Method::GET);
        request.literal("/v1/sites/");
        request.segment(site_id)?;
        request.literal("/hotspot/vouchers");
        request.query("filter", &params.filter);
        request.query("limit", &params.limit);
        request.query("offset", &params.offset);
        self.transport.fetch(request).await
    }

    /// Every item, requesting further pages only when they are needed.
    pub fn list_all_vouchers(
        self,
        site_id: &str,
        params: HotspotListVouchersParams,
    ) -> BoxStream<'a, Result<HotspotVoucherDetails>> {
        let site_id = site_id.to_owned();
        crate::core::iterate_offset(move |cursor| {
            let mut params = params.clone();
            let site_id = site_id.clone();
            async move {
                params.limit.get_or_insert(1000);
                params.offset = Some(cursor);
                let page = self.list_vouchers(&site_id, params).await?;
                let rest = (Some(page.offset), Some(page.total_count));
                Ok((page.data, rest))
            }
        })
    }

    /// POST /v1/sites/{siteId}/hotspot/vouchers
    pub async fn create_vouchers(
        &self,
        site_id: &str,
        body: &HotspotVoucherCreationRequest,
    ) -> Result<VoucherCreationResult> {
        let mut request = Request::new(Method::POST);
        request.literal("/v1/sites/");
        request.segment(site_id)?;
        request.literal("/hotspot/vouchers");
        request.json(body)?;
        self.transport.fetch(request).await
    }

    /// DELETE /v1/sites/{siteId}/hotspot/vouchers/{voucherId}
    pub async fn delete_voucher(
        &self,
        site_id: &str,
        voucher_id: &str,
    ) -> Result<VoucherDeletionResults> {
        let mut request = Request::new(Method::DELETE);
        request.literal("/v1/sites/");
        request.segment(site_id)?;
        request.literal("/hotspot/vouchers/");
        request.segment(voucher_id)?;
        self.transport.fetch(request).await
    }

    /// GET /v1/sites/{siteId}/hotspot/vouchers/{voucherId}
    pub async fn get_voucher(
        &self,
        site_id: &str,
        voucher_id: &str,
    ) -> Result<HotspotVoucherDetails> {
        let mut request = Request::new(Method::GET);
        request.literal("/v1/sites/");
        request.segment(site_id)?;
        request.literal("/hotspot/vouchers/");
        request.segment(voucher_id)?;
        self.transport.fetch(request).await
    }
}

/// The info operations.
#[derive(Clone, Copy, Debug)]
pub struct InfoApi<'a> {
    transport: &'a Transport,
}

impl<'a> InfoApi<'a> {
    /// GET /v1/info
    pub async fn get(&self) -> Result<ApplicationInfo> {
        let mut request = Request::new(Method::GET);
        request.literal("/v1/info");
        self.transport.fetch(request).await
    }
}

/// Parameters of `networks().list`.
#[derive(Clone, Debug, Default)]
#[non_exhaustive]
pub struct NetworksListParams {
    pub filter: Option<String>,
    pub limit: Option<i64>,
    pub offset: Option<i64>,
}

impl NetworksListParams {
    pub fn filter(mut self, value: impl Into<String>) -> Self {
        self.filter = Some(value.into());
        self
    }
    pub fn limit(mut self, value: i64) -> Self {
        self.limit = Some(value);
        self
    }
    pub fn offset(mut self, value: i64) -> Self {
        self.offset = Some(value);
        self
    }
}

/// Parameters of `networks().delete`.
#[derive(Clone, Debug, Default)]
#[non_exhaustive]
pub struct NetworksDeleteParams {
    pub force: Option<bool>,
}

impl NetworksDeleteParams {
    pub fn force(mut self, value: bool) -> Self {
        self.force = Some(value);
        self
    }
}

/// The networks operations.
#[derive(Clone, Copy, Debug)]
pub struct NetworksApi<'a> {
    transport: &'a Transport,
}

impl<'a> NetworksApi<'a> {
    /// GET /v1/sites/{siteId}/networks
    pub async fn list(
        &self,
        site_id: &str,
        params: NetworksListParams,
    ) -> Result<NetworkOverviewPage> {
        let mut request = Request::new(Method::GET);
        request.literal("/v1/sites/");
        request.segment(site_id)?;
        request.literal("/networks");
        request.query("filter", &params.filter);
        request.query("limit", &params.limit);
        request.query("offset", &params.offset);
        self.transport.fetch(request).await
    }

    /// Every item, requesting further pages only when they are needed.
    pub fn list_all(
        self,
        site_id: &str,
        params: NetworksListParams,
    ) -> BoxStream<'a, Result<NetworkOverview>> {
        let site_id = site_id.to_owned();
        crate::core::iterate_offset(move |cursor| {
            let mut params = params.clone();
            let site_id = site_id.clone();
            async move {
                params.limit.get_or_insert(200);
                params.offset = Some(cursor);
                let page = self.list(&site_id, params).await?;
                let rest = (Some(page.offset), Some(page.total_count));
                Ok((page.data, rest))
            }
        })
    }

    /// POST /v1/sites/{siteId}/networks
    pub async fn create(
        &self,
        site_id: &str,
        body: &CreateOrUpdateNetwork,
    ) -> Result<NetworkDetails> {
        let mut request = Request::new(Method::POST);
        request.literal("/v1/sites/");
        request.segment(site_id)?;
        request.literal("/networks");
        request.json(body)?;
        self.transport.fetch(request).await
    }

    /// DELETE /v1/sites/{siteId}/networks/{networkId}
    pub async fn delete(
        &self,
        network_id: &str,
        site_id: &str,
        params: NetworksDeleteParams,
    ) -> Result<()> {
        let mut request = Request::new(Method::DELETE);
        request.literal("/v1/sites/");
        request.segment(site_id)?;
        request.literal("/networks/");
        request.segment(network_id)?;
        request.query("force", &params.force);
        self.transport.execute(request).await
    }

    /// GET /v1/sites/{siteId}/networks/{networkId}
    pub async fn get(&self, network_id: &str, site_id: &str) -> Result<NetworkDetails> {
        let mut request = Request::new(Method::GET);
        request.literal("/v1/sites/");
        request.segment(site_id)?;
        request.literal("/networks/");
        request.segment(network_id)?;
        self.transport.fetch(request).await
    }

    /// PUT /v1/sites/{siteId}/networks/{networkId}
    pub async fn update(
        &self,
        network_id: &str,
        site_id: &str,
        body: &CreateOrUpdateNetwork,
    ) -> Result<NetworkDetails> {
        let mut request = Request::new(Method::PUT);
        request.literal("/v1/sites/");
        request.segment(site_id)?;
        request.literal("/networks/");
        request.segment(network_id)?;
        request.json(body)?;
        self.transport.fetch(request).await
    }

    /// GET /v1/sites/{siteId}/networks/{networkId}/references
    pub async fn get_references(
        &self,
        network_id: &str,
        site_id: &str,
    ) -> Result<NetworkReferences> {
        let mut request = Request::new(Method::GET);
        request.literal("/v1/sites/");
        request.segment(site_id)?;
        request.literal("/networks/");
        request.segment(network_id)?;
        request.literal("/references");
        self.transport.fetch(request).await
    }
}

/// Parameters of `pending_devices().list`.
#[derive(Clone, Debug, Default)]
#[non_exhaustive]
pub struct PendingDevicesListParams {
    pub filter: Option<String>,
    pub limit: Option<i64>,
    pub offset: Option<i64>,
}

impl PendingDevicesListParams {
    pub fn filter(mut self, value: impl Into<String>) -> Self {
        self.filter = Some(value.into());
        self
    }
    pub fn limit(mut self, value: i64) -> Self {
        self.limit = Some(value);
        self
    }
    pub fn offset(mut self, value: i64) -> Self {
        self.offset = Some(value);
        self
    }
}

/// The pending-devices operations.
#[derive(Clone, Copy, Debug)]
pub struct PendingDevicesApi<'a> {
    transport: &'a Transport,
}

impl<'a> PendingDevicesApi<'a> {
    /// GET /v1/pending-devices
    pub async fn list(
        &self,
        params: PendingDevicesListParams,
    ) -> Result<DevicePendingAdoptionPage> {
        let mut request = Request::new(Method::GET);
        request.literal("/v1/pending-devices");
        request.query("filter", &params.filter);
        request.query("limit", &params.limit);
        request.query("offset", &params.offset);
        self.transport.fetch(request).await
    }

    /// Every item, requesting further pages only when they are needed.
    pub fn list_all(
        self,
        params: PendingDevicesListParams,
    ) -> BoxStream<'a, Result<DevicePendingAdoption>> {
        crate::core::iterate_offset(move |cursor| {
            let mut params = params.clone();
            async move {
                params.limit.get_or_insert(200);
                params.offset = Some(cursor);
                let page = self.list(params).await?;
                let rest = (Some(page.offset), Some(page.total_count));
                Ok((page.data, rest))
            }
        })
    }
}

/// Parameters of `radius().list_profiles`.
#[derive(Clone, Debug, Default)]
#[non_exhaustive]
pub struct RadiusListProfilesParams {
    pub filter: Option<String>,
    pub limit: Option<i64>,
    pub offset: Option<i64>,
}

impl RadiusListProfilesParams {
    pub fn filter(mut self, value: impl Into<String>) -> Self {
        self.filter = Some(value.into());
        self
    }
    pub fn limit(mut self, value: i64) -> Self {
        self.limit = Some(value);
        self
    }
    pub fn offset(mut self, value: i64) -> Self {
        self.offset = Some(value);
        self
    }
}

/// The radius operations.
#[derive(Clone, Copy, Debug)]
pub struct RadiusApi<'a> {
    transport: &'a Transport,
}

impl<'a> RadiusApi<'a> {
    /// GET /v1/sites/{siteId}/radius/profiles
    pub async fn list_profiles(
        &self,
        site_id: &str,
        params: RadiusListProfilesParams,
    ) -> Result<RadiusProfileOverviewPage> {
        let mut request = Request::new(Method::GET);
        request.literal("/v1/sites/");
        request.segment(site_id)?;
        request.literal("/radius/profiles");
        request.query("filter", &params.filter);
        request.query("limit", &params.limit);
        request.query("offset", &params.offset);
        self.transport.fetch(request).await
    }

    /// Every item, requesting further pages only when they are needed.
    pub fn list_all_profiles(
        self,
        site_id: &str,
        params: RadiusListProfilesParams,
    ) -> BoxStream<'a, Result<RadiusProfileOverview>> {
        let site_id = site_id.to_owned();
        crate::core::iterate_offset(move |cursor| {
            let mut params = params.clone();
            let site_id = site_id.clone();
            async move {
                params.limit.get_or_insert(200);
                params.offset = Some(cursor);
                let page = self.list_profiles(&site_id, params).await?;
                let rest = (Some(page.offset), Some(page.total_count));
                Ok((page.data, rest))
            }
        })
    }
}

/// Parameters of `sites().list`.
#[derive(Clone, Debug, Default)]
#[non_exhaustive]
pub struct SitesListParams {
    pub filter: Option<String>,
    pub limit: Option<i64>,
    pub offset: Option<i64>,
}

impl SitesListParams {
    pub fn filter(mut self, value: impl Into<String>) -> Self {
        self.filter = Some(value.into());
        self
    }
    pub fn limit(mut self, value: i64) -> Self {
        self.limit = Some(value);
        self
    }
    pub fn offset(mut self, value: i64) -> Self {
        self.offset = Some(value);
        self
    }
}

/// The sites operations.
#[derive(Clone, Copy, Debug)]
pub struct SitesApi<'a> {
    transport: &'a Transport,
}

impl<'a> SitesApi<'a> {
    /// GET /v1/sites
    pub async fn list(&self, params: SitesListParams) -> Result<SiteOverviewPage> {
        let mut request = Request::new(Method::GET);
        request.literal("/v1/sites");
        request.query("filter", &params.filter);
        request.query("limit", &params.limit);
        request.query("offset", &params.offset);
        self.transport.fetch(request).await
    }

    /// Every item, requesting further pages only when they are needed.
    pub fn list_all(self, params: SitesListParams) -> BoxStream<'a, Result<SiteOverview>> {
        crate::core::iterate_offset(move |cursor| {
            let mut params = params.clone();
            async move {
                params.limit.get_or_insert(200);
                params.offset = Some(cursor);
                let page = self.list(params).await?;
                let rest = (Some(page.offset), Some(page.total_count));
                Ok((page.data, rest))
            }
        })
    }
}

/// Parameters of `switching().list_lags`.
#[derive(Clone, Debug, Default)]
#[non_exhaustive]
pub struct SwitchingListLagsParams {
    pub filter: Option<String>,
    pub limit: Option<i64>,
    pub offset: Option<i64>,
}

impl SwitchingListLagsParams {
    pub fn filter(mut self, value: impl Into<String>) -> Self {
        self.filter = Some(value.into());
        self
    }
    pub fn limit(mut self, value: i64) -> Self {
        self.limit = Some(value);
        self
    }
    pub fn offset(mut self, value: i64) -> Self {
        self.offset = Some(value);
        self
    }
}

/// Parameters of `switching().list_mc_lag_domains`.
#[derive(Clone, Debug, Default)]
#[non_exhaustive]
pub struct SwitchingListMcLagDomainsParams {
    pub filter: Option<String>,
    pub limit: Option<i64>,
    pub offset: Option<i64>,
}

impl SwitchingListMcLagDomainsParams {
    pub fn filter(mut self, value: impl Into<String>) -> Self {
        self.filter = Some(value.into());
        self
    }
    pub fn limit(mut self, value: i64) -> Self {
        self.limit = Some(value);
        self
    }
    pub fn offset(mut self, value: i64) -> Self {
        self.offset = Some(value);
        self
    }
}

/// Parameters of `switching().list_switch_stacks`.
#[derive(Clone, Debug, Default)]
#[non_exhaustive]
pub struct SwitchingListSwitchStacksParams {
    pub filter: Option<String>,
    pub limit: Option<i64>,
    pub offset: Option<i64>,
}

impl SwitchingListSwitchStacksParams {
    pub fn filter(mut self, value: impl Into<String>) -> Self {
        self.filter = Some(value.into());
        self
    }
    pub fn limit(mut self, value: i64) -> Self {
        self.limit = Some(value);
        self
    }
    pub fn offset(mut self, value: i64) -> Self {
        self.offset = Some(value);
        self
    }
}

/// The switching operations.
#[derive(Clone, Copy, Debug)]
pub struct SwitchingApi<'a> {
    transport: &'a Transport,
}

impl<'a> SwitchingApi<'a> {
    /// GET /v1/sites/{siteId}/switching/lags
    pub async fn list_lags(
        &self,
        site_id: &str,
        params: SwitchingListLagsParams,
    ) -> Result<LagPage> {
        let mut request = Request::new(Method::GET);
        request.literal("/v1/sites/");
        request.segment(site_id)?;
        request.literal("/switching/lags");
        request.query("filter", &params.filter);
        request.query("limit", &params.limit);
        request.query("offset", &params.offset);
        self.transport.fetch(request).await
    }

    /// Every item, requesting further pages only when they are needed.
    pub fn list_all_lags(
        self,
        site_id: &str,
        params: SwitchingListLagsParams,
    ) -> BoxStream<'a, Result<LagDetails>> {
        let site_id = site_id.to_owned();
        crate::core::iterate_offset(move |cursor| {
            let mut params = params.clone();
            let site_id = site_id.clone();
            async move {
                params.limit.get_or_insert(200);
                params.offset = Some(cursor);
                let page = self.list_lags(&site_id, params).await?;
                let rest = (Some(page.offset), Some(page.total_count));
                Ok((page.data, rest))
            }
        })
    }

    /// GET /v1/sites/{siteId}/switching/lags/{lagId}
    pub async fn get_lag(&self, lag_id: &str, site_id: &str) -> Result<LagDetails> {
        let mut request = Request::new(Method::GET);
        request.literal("/v1/sites/");
        request.segment(site_id)?;
        request.literal("/switching/lags/");
        request.segment(lag_id)?;
        self.transport.fetch(request).await
    }

    /// GET /v1/sites/{siteId}/switching/mc-lag-domains
    pub async fn list_mc_lag_domains(
        &self,
        site_id: &str,
        params: SwitchingListMcLagDomainsParams,
    ) -> Result<McLagDomainDtoPage> {
        let mut request = Request::new(Method::GET);
        request.literal("/v1/sites/");
        request.segment(site_id)?;
        request.literal("/switching/mc-lag-domains");
        request.query("filter", &params.filter);
        request.query("limit", &params.limit);
        request.query("offset", &params.offset);
        self.transport.fetch(request).await
    }

    /// Every item, requesting further pages only when they are needed.
    pub fn list_all_mc_lag_domains(
        self,
        site_id: &str,
        params: SwitchingListMcLagDomainsParams,
    ) -> BoxStream<'a, Result<McLagDomain>> {
        let site_id = site_id.to_owned();
        crate::core::iterate_offset(move |cursor| {
            let mut params = params.clone();
            let site_id = site_id.clone();
            async move {
                params.limit.get_or_insert(200);
                params.offset = Some(cursor);
                let page = self.list_mc_lag_domains(&site_id, params).await?;
                let rest = (Some(page.offset), Some(page.total_count));
                Ok((page.data, rest))
            }
        })
    }

    /// GET /v1/sites/{siteId}/switching/mc-lag-domains/{mcLagDomainId}
    pub async fn get_mc_lag_domain(
        &self,
        mc_lag_domain_id: &str,
        site_id: &str,
    ) -> Result<McLagDomain> {
        let mut request = Request::new(Method::GET);
        request.literal("/v1/sites/");
        request.segment(site_id)?;
        request.literal("/switching/mc-lag-domains/");
        request.segment(mc_lag_domain_id)?;
        self.transport.fetch(request).await
    }

    /// GET /v1/sites/{siteId}/switching/switch-stacks
    pub async fn list_switch_stacks(
        &self,
        site_id: &str,
        params: SwitchingListSwitchStacksParams,
    ) -> Result<SwitchStackDtoPage> {
        let mut request = Request::new(Method::GET);
        request.literal("/v1/sites/");
        request.segment(site_id)?;
        request.literal("/switching/switch-stacks");
        request.query("filter", &params.filter);
        request.query("limit", &params.limit);
        request.query("offset", &params.offset);
        self.transport.fetch(request).await
    }

    /// Every item, requesting further pages only when they are needed.
    pub fn list_all_switch_stacks(
        self,
        site_id: &str,
        params: SwitchingListSwitchStacksParams,
    ) -> BoxStream<'a, Result<SwitchStack>> {
        let site_id = site_id.to_owned();
        crate::core::iterate_offset(move |cursor| {
            let mut params = params.clone();
            let site_id = site_id.clone();
            async move {
                params.limit.get_or_insert(200);
                params.offset = Some(cursor);
                let page = self.list_switch_stacks(&site_id, params).await?;
                let rest = (Some(page.offset), Some(page.total_count));
                Ok((page.data, rest))
            }
        })
    }

    /// GET /v1/sites/{siteId}/switching/switch-stacks/{switchStackId}
    pub async fn get_switch_stack(
        &self,
        site_id: &str,
        switch_stack_id: &str,
    ) -> Result<SwitchStack> {
        let mut request = Request::new(Method::GET);
        request.literal("/v1/sites/");
        request.segment(site_id)?;
        request.literal("/switching/switch-stacks/");
        request.segment(switch_stack_id)?;
        self.transport.fetch(request).await
    }
}

/// Parameters of `traffic_matching_lists().list`.
#[derive(Clone, Debug, Default)]
#[non_exhaustive]
pub struct TrafficMatchingListsListParams {
    pub filter: Option<String>,
    pub limit: Option<i64>,
    pub offset: Option<i64>,
}

impl TrafficMatchingListsListParams {
    pub fn filter(mut self, value: impl Into<String>) -> Self {
        self.filter = Some(value.into());
        self
    }
    pub fn limit(mut self, value: i64) -> Self {
        self.limit = Some(value);
        self
    }
    pub fn offset(mut self, value: i64) -> Self {
        self.offset = Some(value);
        self
    }
}

/// The traffic-matching-lists operations.
#[derive(Clone, Copy, Debug)]
pub struct TrafficMatchingListsApi<'a> {
    transport: &'a Transport,
}

impl<'a> TrafficMatchingListsApi<'a> {
    /// GET /v1/sites/{siteId}/traffic-matching-lists
    pub async fn list(
        &self,
        site_id: &str,
        params: TrafficMatchingListsListParams,
    ) -> Result<TrafficMatchingListsPage> {
        let mut request = Request::new(Method::GET);
        request.literal("/v1/sites/");
        request.segment(site_id)?;
        request.literal("/traffic-matching-lists");
        request.query("filter", &params.filter);
        request.query("limit", &params.limit);
        request.query("offset", &params.offset);
        self.transport.fetch(request).await
    }

    /// Every item, requesting further pages only when they are needed.
    pub fn list_all(
        self,
        site_id: &str,
        params: TrafficMatchingListsListParams,
    ) -> BoxStream<'a, Result<TrafficMatchingList>> {
        let site_id = site_id.to_owned();
        crate::core::iterate_offset(move |cursor| {
            let mut params = params.clone();
            let site_id = site_id.clone();
            async move {
                params.limit.get_or_insert(200);
                params.offset = Some(cursor);
                let page = self.list(&site_id, params).await?;
                let rest = (Some(page.offset), Some(page.total_count));
                Ok((page.data, rest))
            }
        })
    }

    /// POST /v1/sites/{siteId}/traffic-matching-lists
    pub async fn create(
        &self,
        site_id: &str,
        body: &CreateOrUpdateTrafficMatchingList,
    ) -> Result<TrafficMatchingList> {
        let mut request = Request::new(Method::POST);
        request.literal("/v1/sites/");
        request.segment(site_id)?;
        request.literal("/traffic-matching-lists");
        request.json(body)?;
        self.transport.fetch(request).await
    }

    /// DELETE /v1/sites/{siteId}/traffic-matching-lists/{trafficMatchingListId}
    pub async fn delete(&self, site_id: &str, traffic_matching_list_id: &str) -> Result<()> {
        let mut request = Request::new(Method::DELETE);
        request.literal("/v1/sites/");
        request.segment(site_id)?;
        request.literal("/traffic-matching-lists/");
        request.segment(traffic_matching_list_id)?;
        self.transport.execute(request).await
    }

    /// GET /v1/sites/{siteId}/traffic-matching-lists/{trafficMatchingListId}
    pub async fn get(
        &self,
        site_id: &str,
        traffic_matching_list_id: &str,
    ) -> Result<TrafficMatchingList> {
        let mut request = Request::new(Method::GET);
        request.literal("/v1/sites/");
        request.segment(site_id)?;
        request.literal("/traffic-matching-lists/");
        request.segment(traffic_matching_list_id)?;
        self.transport.fetch(request).await
    }

    /// PUT /v1/sites/{siteId}/traffic-matching-lists/{trafficMatchingListId}
    pub async fn update(
        &self,
        site_id: &str,
        traffic_matching_list_id: &str,
        body: &CreateOrUpdateTrafficMatchingList,
    ) -> Result<TrafficMatchingList> {
        let mut request = Request::new(Method::PUT);
        request.literal("/v1/sites/");
        request.segment(site_id)?;
        request.literal("/traffic-matching-lists/");
        request.segment(traffic_matching_list_id)?;
        request.json(body)?;
        self.transport.fetch(request).await
    }
}

/// Parameters of `vpn().list_servers`.
#[derive(Clone, Debug, Default)]
#[non_exhaustive]
pub struct VpnListServersParams {
    pub filter: Option<String>,
    pub limit: Option<i64>,
    pub offset: Option<i64>,
}

impl VpnListServersParams {
    pub fn filter(mut self, value: impl Into<String>) -> Self {
        self.filter = Some(value.into());
        self
    }
    pub fn limit(mut self, value: i64) -> Self {
        self.limit = Some(value);
        self
    }
    pub fn offset(mut self, value: i64) -> Self {
        self.offset = Some(value);
        self
    }
}

/// Parameters of `vpn().list_site_to_site_tunnels`.
#[derive(Clone, Debug, Default)]
#[non_exhaustive]
pub struct VpnListSiteToSiteTunnelsParams {
    pub filter: Option<String>,
    pub limit: Option<i64>,
    pub offset: Option<i64>,
}

impl VpnListSiteToSiteTunnelsParams {
    pub fn filter(mut self, value: impl Into<String>) -> Self {
        self.filter = Some(value.into());
        self
    }
    pub fn limit(mut self, value: i64) -> Self {
        self.limit = Some(value);
        self
    }
    pub fn offset(mut self, value: i64) -> Self {
        self.offset = Some(value);
        self
    }
}

/// The vpn operations.
#[derive(Clone, Copy, Debug)]
pub struct VpnApi<'a> {
    transport: &'a Transport,
}

impl<'a> VpnApi<'a> {
    /// GET /v1/sites/{siteId}/vpn/servers
    pub async fn list_servers(
        &self,
        site_id: &str,
        params: VpnListServersParams,
    ) -> Result<VpnServerOverviewPage> {
        let mut request = Request::new(Method::GET);
        request.literal("/v1/sites/");
        request.segment(site_id)?;
        request.literal("/vpn/servers");
        request.query("filter", &params.filter);
        request.query("limit", &params.limit);
        request.query("offset", &params.offset);
        self.transport.fetch(request).await
    }

    /// Every item, requesting further pages only when they are needed.
    pub fn list_all_servers(
        self,
        site_id: &str,
        params: VpnListServersParams,
    ) -> BoxStream<'a, Result<VpnServerOverview>> {
        let site_id = site_id.to_owned();
        crate::core::iterate_offset(move |cursor| {
            let mut params = params.clone();
            let site_id = site_id.clone();
            async move {
                params.limit.get_or_insert(200);
                params.offset = Some(cursor);
                let page = self.list_servers(&site_id, params).await?;
                let rest = (Some(page.offset), Some(page.total_count));
                Ok((page.data, rest))
            }
        })
    }

    /// GET /v1/sites/{siteId}/vpn/site-to-site-tunnels
    pub async fn list_site_to_site_tunnels(
        &self,
        site_id: &str,
        params: VpnListSiteToSiteTunnelsParams,
    ) -> Result<SiteToSiteVpnTunnelOverviewPage> {
        let mut request = Request::new(Method::GET);
        request.literal("/v1/sites/");
        request.segment(site_id)?;
        request.literal("/vpn/site-to-site-tunnels");
        request.query("filter", &params.filter);
        request.query("limit", &params.limit);
        request.query("offset", &params.offset);
        self.transport.fetch(request).await
    }

    /// Every item, requesting further pages only when they are needed.
    pub fn list_all_site_to_site_tunnels(
        self,
        site_id: &str,
        params: VpnListSiteToSiteTunnelsParams,
    ) -> BoxStream<'a, Result<SiteToSiteVpnTunnelOverview>> {
        let site_id = site_id.to_owned();
        crate::core::iterate_offset(move |cursor| {
            let mut params = params.clone();
            let site_id = site_id.clone();
            async move {
                params.limit.get_or_insert(200);
                params.offset = Some(cursor);
                let page = self.list_site_to_site_tunnels(&site_id, params).await?;
                let rest = (Some(page.offset), Some(page.total_count));
                Ok((page.data, rest))
            }
        })
    }
}

/// Parameters of `wans().list`.
#[derive(Clone, Debug, Default)]
#[non_exhaustive]
pub struct WansListParams {
    pub limit: Option<i64>,
    pub offset: Option<i64>,
}

impl WansListParams {
    pub fn limit(mut self, value: i64) -> Self {
        self.limit = Some(value);
        self
    }
    pub fn offset(mut self, value: i64) -> Self {
        self.offset = Some(value);
        self
    }
}

/// The wans operations.
#[derive(Clone, Copy, Debug)]
pub struct WansApi<'a> {
    transport: &'a Transport,
}

impl<'a> WansApi<'a> {
    /// GET /v1/sites/{siteId}/wans
    pub async fn list(&self, site_id: &str, params: WansListParams) -> Result<WanOverviewPage> {
        let mut request = Request::new(Method::GET);
        request.literal("/v1/sites/");
        request.segment(site_id)?;
        request.literal("/wans");
        request.query("limit", &params.limit);
        request.query("offset", &params.offset);
        self.transport.fetch(request).await
    }

    /// Every item, requesting further pages only when they are needed.
    pub fn list_all(
        self,
        site_id: &str,
        params: WansListParams,
    ) -> BoxStream<'a, Result<WanOverview>> {
        let site_id = site_id.to_owned();
        crate::core::iterate_offset(move |cursor| {
            let mut params = params.clone();
            let site_id = site_id.clone();
            async move {
                params.limit.get_or_insert(200);
                params.offset = Some(cursor);
                let page = self.list(&site_id, params).await?;
                let rest = (Some(page.offset), Some(page.total_count));
                Ok((page.data, rest))
            }
        })
    }
}

/// Parameters of `wifi().list_broadcasts`.
#[derive(Clone, Debug, Default)]
#[non_exhaustive]
pub struct WifiListBroadcastsParams {
    pub filter: Option<String>,
    pub limit: Option<i64>,
    pub offset: Option<i64>,
}

impl WifiListBroadcastsParams {
    pub fn filter(mut self, value: impl Into<String>) -> Self {
        self.filter = Some(value.into());
        self
    }
    pub fn limit(mut self, value: i64) -> Self {
        self.limit = Some(value);
        self
    }
    pub fn offset(mut self, value: i64) -> Self {
        self.offset = Some(value);
        self
    }
}

/// Parameters of `wifi().delete_broadcast`.
#[derive(Clone, Debug, Default)]
#[non_exhaustive]
pub struct WifiDeleteBroadcastParams {
    pub force: Option<bool>,
}

impl WifiDeleteBroadcastParams {
    pub fn force(mut self, value: bool) -> Self {
        self.force = Some(value);
        self
    }
}

/// The wifi operations.
#[derive(Clone, Copy, Debug)]
pub struct WifiApi<'a> {
    transport: &'a Transport,
}

impl<'a> WifiApi<'a> {
    /// GET /v1/sites/{siteId}/wifi/broadcasts
    pub async fn list_broadcasts(
        &self,
        site_id: &str,
        params: WifiListBroadcastsParams,
    ) -> Result<WifiBroadcastPage> {
        let mut request = Request::new(Method::GET);
        request.literal("/v1/sites/");
        request.segment(site_id)?;
        request.literal("/wifi/broadcasts");
        request.query("filter", &params.filter);
        request.query("limit", &params.limit);
        request.query("offset", &params.offset);
        self.transport.fetch(request).await
    }

    /// Every item, requesting further pages only when they are needed.
    pub fn list_all_broadcasts(
        self,
        site_id: &str,
        params: WifiListBroadcastsParams,
    ) -> BoxStream<'a, Result<WifiBroadcastOverview>> {
        let site_id = site_id.to_owned();
        crate::core::iterate_offset(move |cursor| {
            let mut params = params.clone();
            let site_id = site_id.clone();
            async move {
                params.limit.get_or_insert(200);
                params.offset = Some(cursor);
                let page = self.list_broadcasts(&site_id, params).await?;
                let rest = (Some(page.offset), Some(page.total_count));
                Ok((page.data, rest))
            }
        })
    }

    /// POST /v1/sites/{siteId}/wifi/broadcasts
    pub async fn create_broadcast(
        &self,
        site_id: &str,
        body: &WifiBroadcastCreateOrUpdate,
    ) -> Result<WifiBroadcastDetails> {
        let mut request = Request::new(Method::POST);
        request.literal("/v1/sites/");
        request.segment(site_id)?;
        request.literal("/wifi/broadcasts");
        request.json(body)?;
        self.transport.fetch(request).await
    }

    /// DELETE /v1/sites/{siteId}/wifi/broadcasts/{wifiBroadcastId}
    pub async fn delete_broadcast(
        &self,
        site_id: &str,
        wifi_broadcast_id: &str,
        params: WifiDeleteBroadcastParams,
    ) -> Result<()> {
        let mut request = Request::new(Method::DELETE);
        request.literal("/v1/sites/");
        request.segment(site_id)?;
        request.literal("/wifi/broadcasts/");
        request.segment(wifi_broadcast_id)?;
        request.query("force", &params.force);
        self.transport.execute(request).await
    }

    /// GET /v1/sites/{siteId}/wifi/broadcasts/{wifiBroadcastId}
    pub async fn get_broadcast(
        &self,
        site_id: &str,
        wifi_broadcast_id: &str,
    ) -> Result<WifiBroadcastDetails> {
        let mut request = Request::new(Method::GET);
        request.literal("/v1/sites/");
        request.segment(site_id)?;
        request.literal("/wifi/broadcasts/");
        request.segment(wifi_broadcast_id)?;
        self.transport.fetch(request).await
    }

    /// PUT /v1/sites/{siteId}/wifi/broadcasts/{wifiBroadcastId}
    pub async fn update_broadcast(
        &self,
        site_id: &str,
        wifi_broadcast_id: &str,
        body: &WifiBroadcastCreateOrUpdate,
    ) -> Result<WifiBroadcastDetails> {
        let mut request = Request::new(Method::PUT);
        request.literal("/v1/sites/");
        request.segment(site_id)?;
        request.literal("/wifi/broadcasts/");
        request.segment(wifi_broadcast_id)?;
        request.json(body)?;
        self.transport.fetch(request).await
    }
}

/// Every documented Network operation, grouped by resource.
#[derive(Clone, Debug)]
pub struct Network {
    pub(crate) transport: Transport,
}

impl Network {
    pub fn acl_rules(&self) -> AclRulesApi<'_> {
        AclRulesApi {
            transport: &self.transport,
        }
    }
    pub fn clients(&self) -> ClientsApi<'_> {
        ClientsApi {
            transport: &self.transport,
        }
    }
    pub fn countries(&self) -> CountriesApi<'_> {
        CountriesApi {
            transport: &self.transport,
        }
    }
    pub fn device_tags(&self) -> DeviceTagsApi<'_> {
        DeviceTagsApi {
            transport: &self.transport,
        }
    }
    pub fn devices(&self) -> DevicesApi<'_> {
        DevicesApi {
            transport: &self.transport,
        }
    }
    pub fn dns(&self) -> DnsApi<'_> {
        DnsApi {
            transport: &self.transport,
        }
    }
    pub fn dpi(&self) -> DpiApi<'_> {
        DpiApi {
            transport: &self.transport,
        }
    }
    pub fn firewall(&self) -> FirewallApi<'_> {
        FirewallApi {
            transport: &self.transport,
        }
    }
    pub fn hotspot(&self) -> HotspotApi<'_> {
        HotspotApi {
            transport: &self.transport,
        }
    }
    pub fn info(&self) -> InfoApi<'_> {
        InfoApi {
            transport: &self.transport,
        }
    }
    pub fn networks(&self) -> NetworksApi<'_> {
        NetworksApi {
            transport: &self.transport,
        }
    }
    pub fn pending_devices(&self) -> PendingDevicesApi<'_> {
        PendingDevicesApi {
            transport: &self.transport,
        }
    }
    pub fn radius(&self) -> RadiusApi<'_> {
        RadiusApi {
            transport: &self.transport,
        }
    }
    pub fn sites(&self) -> SitesApi<'_> {
        SitesApi {
            transport: &self.transport,
        }
    }
    pub fn switching(&self) -> SwitchingApi<'_> {
        SwitchingApi {
            transport: &self.transport,
        }
    }
    pub fn traffic_matching_lists(&self) -> TrafficMatchingListsApi<'_> {
        TrafficMatchingListsApi {
            transport: &self.transport,
        }
    }
    pub fn vpn(&self) -> VpnApi<'_> {
        VpnApi {
            transport: &self.transport,
        }
    }
    pub fn wans(&self) -> WansApi<'_> {
        WansApi {
            transport: &self.transport,
        }
    }
    pub fn wifi(&self) -> WifiApi<'_> {
        WifiApi {
            transport: &self.transport,
        }
    }
}

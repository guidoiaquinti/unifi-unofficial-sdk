// Code generated from the official UniFi Site Manager API v1.0.0. DO NOT EDIT.

use futures_util::stream::BoxStream;
use reqwest::Method;

use super::models::*;
use crate::core::{Request, Result, Transport};

/// Parameters of `devices().list`.
#[derive(Clone, Debug, Default)]
#[non_exhaustive]
pub struct DevicesListParams {
    pub host_ids: Option<Vec<String>>,
    pub next_token: Option<String>,
    pub page_size: Option<String>,
    pub time: Option<String>,
}

impl DevicesListParams {
    pub fn host_ids(mut self, value: Vec<String>) -> Self {
        self.host_ids = Some(value);
        self
    }
    pub fn next_token(mut self, value: impl Into<String>) -> Self {
        self.next_token = Some(value.into());
        self
    }
    pub fn page_size(mut self, value: impl Into<String>) -> Self {
        self.page_size = Some(value.into());
        self
    }
    pub fn time(mut self, value: impl Into<String>) -> Self {
        self.time = Some(value.into());
        self
    }
}

/// The devices operations.
#[derive(Clone, Copy, Debug)]
pub struct DevicesApi<'a> {
    transport: &'a Transport,
}

impl<'a> DevicesApi<'a> {
    /// GET /v1/devices
    pub async fn list(&self, params: DevicesListParams) -> Result<HostDevicesPage> {
        let mut request = Request::new(Method::GET);
        request.literal("/v1/devices");
        request.query("hostIds[]", &params.host_ids);
        request.query("nextToken", &params.next_token);
        request.query("pageSize", &params.page_size);
        request.query("time", &params.time);
        self.transport.fetch(request).await
    }

    /// Every item, requesting further pages only when they are needed.
    pub fn list_all(self, params: DevicesListParams) -> BoxStream<'a, Result<HostDevices>> {
        crate::core::iterate_token(move |cursor| {
            let mut params = params.clone();
            async move {
                params.next_token = cursor;
                let page = self.list(params).await?;
                let rest = page.next_token;
                Ok((
                    page.data
                        .unwrap_or_default()
                        .into_iter()
                        .flatten()
                        .collect(),
                    rest,
                ))
            }
        })
    }
}

/// Parameters of `hosts().list`.
#[derive(Clone, Debug, Default)]
#[non_exhaustive]
pub struct HostsListParams {
    pub next_token: Option<String>,
    pub page_size: Option<String>,
}

impl HostsListParams {
    pub fn next_token(mut self, value: impl Into<String>) -> Self {
        self.next_token = Some(value.into());
        self
    }
    pub fn page_size(mut self, value: impl Into<String>) -> Self {
        self.page_size = Some(value.into());
        self
    }
}

/// The hosts operations.
#[derive(Clone, Copy, Debug)]
pub struct HostsApi<'a> {
    transport: &'a Transport,
}

impl<'a> HostsApi<'a> {
    /// GET /v1/hosts
    pub async fn list(&self, params: HostsListParams) -> Result<HostPage> {
        let mut request = Request::new(Method::GET);
        request.literal("/v1/hosts");
        request.query("nextToken", &params.next_token);
        request.query("pageSize", &params.page_size);
        self.transport.fetch(request).await
    }

    /// Every item, requesting further pages only when they are needed.
    pub fn list_all(self, params: HostsListParams) -> BoxStream<'a, Result<Host>> {
        crate::core::iterate_token(move |cursor| {
            let mut params = params.clone();
            async move {
                params.next_token = cursor;
                let page = self.list(params).await?;
                let rest = page.next_token;
                Ok((page.data.unwrap_or_default(), rest))
            }
        })
    }

    /// GET /v1/hosts/{id}
    pub async fn get(&self, id: &str) -> Result<HostResponse> {
        let mut request = Request::new(Method::GET);
        request.literal("/v1/hosts/");
        request.segment(id)?;
        self.transport.fetch(request).await
    }
}

/// Parameters of `isp_metrics().get`.
#[derive(Clone, Debug, Default)]
#[non_exhaustive]
pub struct IspMetricsGetParams {
    pub begin_timestamp: Option<String>,
    pub duration: Option<String>,
    pub end_timestamp: Option<String>,
}

impl IspMetricsGetParams {
    pub fn begin_timestamp(mut self, value: impl Into<String>) -> Self {
        self.begin_timestamp = Some(value.into());
        self
    }
    pub fn duration(mut self, value: impl Into<String>) -> Self {
        self.duration = Some(value.into());
        self
    }
    pub fn end_timestamp(mut self, value: impl Into<String>) -> Self {
        self.end_timestamp = Some(value.into());
        self
    }
}

/// The isp-metrics operations.
#[derive(Clone, Copy, Debug)]
pub struct IspMetricsApi<'a> {
    transport: &'a Transport,
}

impl<'a> IspMetricsApi<'a> {
    /// GET /v1/isp-metrics/{type}
    pub async fn get(
        &self,
        r#type: &str,
        params: IspMetricsGetParams,
    ) -> Result<IspMetricsResponse> {
        let mut request = Request::new(Method::GET);
        request.literal("/v1/isp-metrics/");
        request.segment(r#type)?;
        request.query("beginTimestamp", &params.begin_timestamp);
        request.query("duration", &params.duration);
        request.query("endTimestamp", &params.end_timestamp);
        self.transport.fetch(request).await
    }

    /// POST /v1/isp-metrics/{type}/query
    pub async fn query(
        &self,
        r#type: &str,
        body: Option<&IspMetricsQuery>,
    ) -> Result<IspMetricsQueryResponse> {
        let mut request = Request::new(Method::POST);
        request.literal("/v1/isp-metrics/");
        request.segment(r#type)?;
        request.literal("/query");
        if let Some(body) = body {
            request.json(body)?;
        }
        self.transport.fetch(request).await
    }
}

/// The sd-wan-configs operations.
#[derive(Clone, Copy, Debug)]
pub struct SdWanConfigsApi<'a> {
    transport: &'a Transport,
}

impl<'a> SdWanConfigsApi<'a> {
    /// GET /v1/sd-wan-configs
    pub async fn list(&self) -> Result<SdWanConfigListResponse> {
        let mut request = Request::new(Method::GET);
        request.literal("/v1/sd-wan-configs");
        self.transport.fetch(request).await
    }

    /// GET /v1/sd-wan-configs/{id}
    pub async fn get(&self, id: &str) -> Result<SdWanConfigResponse> {
        let mut request = Request::new(Method::GET);
        request.literal("/v1/sd-wan-configs/");
        request.segment(id)?;
        self.transport.fetch(request).await
    }

    /// GET /v1/sd-wan-configs/{id}/status
    pub async fn get_status(&self, id: &str) -> Result<SdWanConfigStatusResponse> {
        let mut request = Request::new(Method::GET);
        request.literal("/v1/sd-wan-configs/");
        request.segment(id)?;
        request.literal("/status");
        self.transport.fetch(request).await
    }
}

/// Parameters of `sites().list`.
#[derive(Clone, Debug, Default)]
#[non_exhaustive]
pub struct SitesListParams {
    pub next_token: Option<String>,
    pub page_size: Option<String>,
}

impl SitesListParams {
    pub fn next_token(mut self, value: impl Into<String>) -> Self {
        self.next_token = Some(value.into());
        self
    }
    pub fn page_size(mut self, value: impl Into<String>) -> Self {
        self.page_size = Some(value.into());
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
    pub async fn list(&self, params: SitesListParams) -> Result<SitePage> {
        let mut request = Request::new(Method::GET);
        request.literal("/v1/sites");
        request.query("nextToken", &params.next_token);
        request.query("pageSize", &params.page_size);
        self.transport.fetch(request).await
    }

    /// Every item, requesting further pages only when they are needed.
    pub fn list_all(self, params: SitesListParams) -> BoxStream<'a, Result<Site>> {
        crate::core::iterate_token(move |cursor| {
            let mut params = params.clone();
            async move {
                params.next_token = cursor;
                let page = self.list(params).await?;
                let rest = page.next_token;
                Ok((
                    page.data
                        .unwrap_or_default()
                        .into_iter()
                        .flatten()
                        .collect(),
                    rest,
                ))
            }
        })
    }
}

/// The whoami operations.
#[derive(Clone, Copy, Debug)]
pub struct WhoamiApi<'a> {
    transport: &'a Transport,
}

impl<'a> WhoamiApi<'a> {
    /// GET /v1/whoami
    pub async fn get(&self) -> Result<WhoamiResponse> {
        let mut request = Request::new(Method::GET);
        request.literal("/v1/whoami");
        self.transport.fetch(request).await
    }
}

/// Every documented Site Manager operation, grouped by resource.
#[derive(Clone, Debug)]
pub struct SiteManager {
    pub(crate) transport: Transport,
}

impl SiteManager {
    pub fn devices(&self) -> DevicesApi<'_> {
        DevicesApi {
            transport: &self.transport,
        }
    }
    pub fn hosts(&self) -> HostsApi<'_> {
        HostsApi {
            transport: &self.transport,
        }
    }
    pub fn isp_metrics(&self) -> IspMetricsApi<'_> {
        IspMetricsApi {
            transport: &self.transport,
        }
    }
    pub fn sd_wan_configs(&self) -> SdWanConfigsApi<'_> {
        SdWanConfigsApi {
            transport: &self.transport,
        }
    }
    pub fn sites(&self) -> SitesApi<'_> {
        SitesApi {
            transport: &self.transport,
        }
    }
    pub fn whoami(&self) -> WhoamiApi<'_> {
        WhoamiApi {
            transport: &self.transport,
        }
    }
}

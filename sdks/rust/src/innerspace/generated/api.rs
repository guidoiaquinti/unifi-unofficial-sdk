// Code generated from the official UniFi InnerSpace API v1.3.23. DO NOT EDIT.

use reqwest::Method;

use super::models::*;
use crate::core::{Download, Request, Result, Transport};

/// Parameters of `access_points().list`.
#[derive(Clone, Debug, Default)]
#[non_exhaustive]
pub struct AccessPointsListParams {
    pub site_id: Option<String>,
}

impl AccessPointsListParams {
    pub fn site_id(mut self, value: impl Into<String>) -> Self {
        self.site_id = Some(value.into());
        self
    }
}

/// The access-points operations.
#[derive(Clone, Copy, Debug)]
pub struct AccessPointsApi<'a> {
    transport: &'a Transport,
}

impl<'a> AccessPointsApi<'a> {
    /// GET /v1/access_points
    pub async fn list(&self, params: AccessPointsListParams) -> Result<AccessPointList> {
        let mut request = Request::new(Method::GET);
        request.literal("/v1/access_points");
        request.query("siteId", &params.site_id);
        self.transport.fetch(request).await
    }
}

/// The assets operations.
#[derive(Clone, Copy, Debug)]
pub struct AssetsApi<'a> {
    transport: &'a Transport,
}

impl<'a> AssetsApi<'a> {
    /// GET /v1/assets/{planId}/{filename}
    pub async fn get(&self, filename: &str, plan_id: &str) -> Result<Download> {
        let mut request = Request::new(Method::GET);
        request.literal("/v1/assets/");
        request.segment(plan_id)?;
        request.literal("/");
        request.segment(filename)?;
        self.transport.download(request).await
    }
}

/// Parameters of `floor_plans().list`.
#[derive(Clone, Debug, Default)]
#[non_exhaustive]
pub struct FloorPlansListParams {
    pub site_id: Option<String>,
}

impl FloorPlansListParams {
    pub fn site_id(mut self, value: impl Into<String>) -> Self {
        self.site_id = Some(value.into());
        self
    }
}

/// The floor-plans operations.
#[derive(Clone, Copy, Debug)]
pub struct FloorPlansApi<'a> {
    transport: &'a Transport,
}

impl<'a> FloorPlansApi<'a> {
    /// GET /v1/floor_plans
    pub async fn list(&self, params: FloorPlansListParams) -> Result<FloorPlanList> {
        let mut request = Request::new(Method::GET);
        request.literal("/v1/floor_plans");
        request.query("siteId", &params.site_id);
        self.transport.fetch(request).await
    }
}

/// Parameters of `inventory().get`.
#[derive(Clone, Debug, Default)]
#[non_exhaustive]
pub struct InventoryGetParams {
    pub site_id: Option<String>,
}

impl InventoryGetParams {
    pub fn site_id(mut self, value: impl Into<String>) -> Self {
        self.site_id = Some(value.into());
        self
    }
}

/// The inventory operations.
#[derive(Clone, Copy, Debug)]
pub struct InventoryApi<'a> {
    transport: &'a Transport,
}

impl<'a> InventoryApi<'a> {
    /// GET /v1/inventory
    pub async fn get(&self, params: InventoryGetParams) -> Result<Inventory> {
        let mut request = Request::new(Method::GET);
        request.literal("/v1/inventory");
        request.query("siteId", &params.site_id);
        self.transport.fetch(request).await
    }
}

/// Parameters of `project().get`.
#[derive(Clone, Debug, Default)]
#[non_exhaustive]
pub struct ProjectGetParams {
    pub mode: Option<GetProjectMode>,
}

impl ProjectGetParams {
    pub fn mode(mut self, value: GetProjectMode) -> Self {
        self.mode = Some(value);
        self
    }
}

/// The project operations.
#[derive(Clone, Copy, Debug)]
pub struct ProjectApi<'a> {
    transport: &'a Transport,
}

impl<'a> ProjectApi<'a> {
    /// GET /v1/project
    pub async fn get(&self, params: ProjectGetParams) -> Result<ProjectResponse> {
        let mut request = Request::new(Method::GET);
        request.literal("/v1/project");
        request.query("mode", &params.mode);
        self.transport.fetch(request).await
    }
}

/// Parameters of `switches().list`.
#[derive(Clone, Debug, Default)]
#[non_exhaustive]
pub struct SwitchesListParams {
    pub site_id: Option<String>,
}

impl SwitchesListParams {
    pub fn site_id(mut self, value: impl Into<String>) -> Self {
        self.site_id = Some(value.into());
        self
    }
}

/// The switches operations.
#[derive(Clone, Copy, Debug)]
pub struct SwitchesApi<'a> {
    transport: &'a Transport,
}

impl<'a> SwitchesApi<'a> {
    /// GET /v1/switches
    pub async fn list(&self, params: SwitchesListParams) -> Result<SwitchList> {
        let mut request = Request::new(Method::GET);
        request.literal("/v1/switches");
        request.query("siteId", &params.site_id);
        self.transport.fetch(request).await
    }
}

/// Every documented InnerSpace operation, grouped by resource.
#[derive(Clone, Debug)]
pub struct Innerspace {
    pub(crate) transport: Transport,
}

impl Innerspace {
    pub fn access_points(&self) -> AccessPointsApi<'_> {
        AccessPointsApi {
            transport: &self.transport,
        }
    }
    pub fn assets(&self) -> AssetsApi<'_> {
        AssetsApi {
            transport: &self.transport,
        }
    }
    pub fn floor_plans(&self) -> FloorPlansApi<'_> {
        FloorPlansApi {
            transport: &self.transport,
        }
    }
    pub fn inventory(&self) -> InventoryApi<'_> {
        InventoryApi {
            transport: &self.transport,
        }
    }
    pub fn project(&self) -> ProjectApi<'_> {
        ProjectApi {
            transport: &self.transport,
        }
    }
    pub fn switches(&self) -> SwitchesApi<'_> {
        SwitchesApi {
            transport: &self.transport,
        }
    }
}

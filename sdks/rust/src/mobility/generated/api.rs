// Code generated from the official UniFi Mobility API v1.0.0. DO NOT EDIT.

use futures_util::stream::BoxStream;
use reqwest::Method;

use super::models::*;
use crate::core::{Request, Result, Transport};

/// The admins operations.
#[derive(Clone, Copy, Debug)]
pub struct AdminsApi<'a> {
    transport: &'a Transport,
}

impl<'a> AdminsApi<'a> {
    /// GET /v1/mobility/workspaces/{workspaceID}/admins
    pub async fn list(&self, workspace_id: &str) -> Result<AdminListResponse> {
        let mut request = Request::new(Method::GET);
        request.literal("/v1/mobility/workspaces/");
        request.segment(workspace_id)?;
        request.literal("/admins");
        self.transport.fetch(request).await
    }
}

/// Parameters of `devices().list`.
#[derive(Clone, Debug, Default)]
#[non_exhaustive]
pub struct DevicesListParams {
    pub limit: Option<i64>,
    pub offset: Option<i64>,
}

impl DevicesListParams {
    pub fn limit(mut self, value: i64) -> Self {
        self.limit = Some(value);
        self
    }
    pub fn offset(mut self, value: i64) -> Self {
        self.offset = Some(value);
        self
    }
}

/// Parameters of `devices().list_clients`.
#[derive(Clone, Debug, Default)]
#[non_exhaustive]
pub struct DevicesListClientsParams {
    pub limit: Option<i64>,
    pub offset: Option<i64>,
}

impl DevicesListClientsParams {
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
    /// GET /v1/mobility/workspaces/{workspaceID}/devices
    pub async fn list(
        &self,
        workspace_id: &str,
        params: DevicesListParams,
    ) -> Result<DeviceListResponse> {
        let mut request = Request::new(Method::GET);
        request.literal("/v1/mobility/workspaces/");
        request.segment(workspace_id)?;
        request.literal("/devices");
        request.query("limit", &params.limit);
        request.query("offset", &params.offset);
        self.transport.fetch(request).await
    }

    /// Every item, requesting further pages only when they are needed.
    pub fn list_all(
        self,
        workspace_id: &str,
        params: DevicesListParams,
    ) -> BoxStream<'a, Result<DeviceSummary>> {
        let workspace_id = workspace_id.to_owned();
        crate::core::iterate_offset(move |cursor| {
            let mut params = params.clone();
            let workspace_id = workspace_id.clone();
            async move {
                params.limit.get_or_insert(200);
                params.offset = Some(cursor);
                let page = self.list(&workspace_id, params).await?;
                let rest = (page.offset, page.total);
                Ok((page.data, rest))
            }
        })
    }

    /// GET /v1/mobility/workspaces/{workspaceID}/devices/{deviceID}
    pub async fn get(&self, device_id: &str, workspace_id: &str) -> Result<DeviceDetailResponse> {
        let mut request = Request::new(Method::GET);
        request.literal("/v1/mobility/workspaces/");
        request.segment(workspace_id)?;
        request.literal("/devices/");
        request.segment(device_id)?;
        self.transport.fetch(request).await
    }

    /// PUT /v1/mobility/workspaces/{workspaceID}/devices/{deviceID}
    pub async fn update_name(
        &self,
        device_id: &str,
        workspace_id: &str,
        body: &UpdateDeviceNameReq,
    ) -> Result<()> {
        let mut request = Request::new(Method::PUT);
        request.literal("/v1/mobility/workspaces/");
        request.segment(workspace_id)?;
        request.literal("/devices/");
        request.segment(device_id)?;
        request.json(body)?;
        self.transport.execute(request).await
    }

    /// GET /v1/mobility/workspaces/{workspaceID}/devices/{deviceID}/clients
    pub async fn list_clients(
        &self,
        device_id: &str,
        workspace_id: &str,
        params: DevicesListClientsParams,
    ) -> Result<DeviceClientListResponse> {
        let mut request = Request::new(Method::GET);
        request.literal("/v1/mobility/workspaces/");
        request.segment(workspace_id)?;
        request.literal("/devices/");
        request.segment(device_id)?;
        request.literal("/clients");
        request.query("limit", &params.limit);
        request.query("offset", &params.offset);
        self.transport.fetch(request).await
    }

    /// Every item, requesting further pages only when they are needed.
    pub fn list_all_clients(
        self,
        device_id: &str,
        workspace_id: &str,
        params: DevicesListClientsParams,
    ) -> BoxStream<'a, Result<DeviceClient>> {
        let device_id = device_id.to_owned();
        let workspace_id = workspace_id.to_owned();
        crate::core::iterate_offset(move |cursor| {
            let mut params = params.clone();
            let device_id = device_id.clone();
            let workspace_id = workspace_id.clone();
            async move {
                params.limit.get_or_insert(200);
                params.offset = Some(cursor);
                let page = self.list_clients(&device_id, &workspace_id, params).await?;
                let rest = (page.offset, page.total);
                Ok((page.data, rest))
            }
        })
    }

    /// PUT /v1/mobility/workspaces/{workspaceID}/devices/{deviceID}/network
    pub async fn update_network(
        &self,
        device_id: &str,
        workspace_id: &str,
        body: &UpdateNetworkReq,
    ) -> Result<()> {
        let mut request = Request::new(Method::PUT);
        request.literal("/v1/mobility/workspaces/");
        request.segment(workspace_id)?;
        request.literal("/devices/");
        request.segment(device_id)?;
        request.literal("/network");
        request.json(body)?;
        self.transport.execute(request).await
    }

    /// PUT /v1/mobility/workspaces/{workspaceID}/devices/{deviceID}/wireless
    pub async fn update_wireless(
        &self,
        device_id: &str,
        workspace_id: &str,
        body: &UpdateWirelessReq,
    ) -> Result<()> {
        let mut request = Request::new(Method::PUT);
        request.literal("/v1/mobility/workspaces/");
        request.segment(workspace_id)?;
        request.literal("/devices/");
        request.segment(device_id)?;
        request.literal("/wireless");
        request.json(body)?;
        self.transport.execute(request).await
    }
}

/// The workspaces operations.
#[derive(Clone, Copy, Debug)]
pub struct WorkspacesApi<'a> {
    transport: &'a Transport,
}

impl<'a> WorkspacesApi<'a> {
    /// GET /v1/mobility/workspaces
    pub async fn list(&self) -> Result<WorkspaceListResponse> {
        let mut request = Request::new(Method::GET);
        request.literal("/v1/mobility/workspaces");
        self.transport.fetch(request).await
    }
}

/// Every documented Mobility operation, grouped by resource.
#[derive(Clone, Debug)]
pub struct Mobility {
    pub(crate) transport: Transport,
}

impl Mobility {
    pub fn admins(&self) -> AdminsApi<'_> {
        AdminsApi {
            transport: &self.transport,
        }
    }
    pub fn devices(&self) -> DevicesApi<'_> {
        DevicesApi {
            transport: &self.transport,
        }
    }
    pub fn workspaces(&self) -> WorkspacesApi<'_> {
        WorkspacesApi {
            transport: &self.transport,
        }
    }
}

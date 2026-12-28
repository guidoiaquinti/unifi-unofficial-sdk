"""UniFi Site Manager API client."""

from ..core.client import AsyncCloudClient, CloudClient
from .generated import models
from .generated.api import SiteManagerApi
from .generated.async_api import AsyncSiteManagerApi
from .generated.models import API_VERSION

__all__ = ["API_VERSION", "AsyncSiteManager", "SiteManager", "models"]


class SiteManager(CloudClient, SiteManagerApi):
    """Site Manager runs in the UniFi cloud. Create a client with `SiteManager.cloud`."""


class AsyncSiteManager(AsyncCloudClient, AsyncSiteManagerApi):
    """The same operations as `SiteManager`, for programs that use asyncio."""

"""UniFi Site Manager API client."""

from ..core.client import CloudClient
from .generated import models
from .generated.api import SiteManagerApi
from .generated.models import API_VERSION

__all__ = ["API_VERSION", "SiteManager", "models"]


class SiteManager(CloudClient, SiteManagerApi):
    """Site Manager runs in the UniFi cloud. Create a client with `SiteManager.cloud`."""

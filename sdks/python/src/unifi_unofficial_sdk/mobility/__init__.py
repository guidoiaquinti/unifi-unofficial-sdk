"""UniFi Mobility API client."""

from ..core.client import AsyncCloudClient, CloudClient
from .generated import models
from .generated.api import MobilityApi
from .generated.async_api import AsyncMobilityApi
from .generated.models import API_VERSION

__all__ = ["API_VERSION", "AsyncMobility", "Mobility", "models"]


class Mobility(CloudClient, MobilityApi):
    """Mobility runs in the UniFi cloud. Create a client with `Mobility.cloud`."""


class AsyncMobility(AsyncCloudClient, AsyncMobilityApi):
    """The same operations as `Mobility`, for programs that use asyncio."""

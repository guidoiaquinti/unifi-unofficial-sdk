"""UniFi Mobility API client."""

from ..core.client import CloudClient
from .generated import models
from .generated.api import MobilityApi
from .generated.models import API_VERSION

__all__ = ["API_VERSION", "Mobility", "models"]


class Mobility(CloudClient, MobilityApi):
    """Mobility runs in the UniFi cloud. Create a client with `Mobility.cloud`."""

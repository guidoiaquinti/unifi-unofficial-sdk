"""UniFi Network API client."""

from ..core.client import ConsoleClient
from .generated import models
from .generated.api import NetworkApi
from .generated.models import API_VERSION

__all__ = ["API_VERSION", "Network", "models"]


class Network(ConsoleClient, NetworkApi):
    """Network runs on a console. Create a client with `Network.local` or `Network.cloud`."""

    _PREFIX = "/proxy/network/integration"

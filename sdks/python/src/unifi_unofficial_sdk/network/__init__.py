"""UniFi Network API client."""

from ..core.client import AsyncConsoleClient, ConsoleClient
from .generated import models
from .generated.api import NetworkApi
from .generated.async_api import AsyncNetworkApi
from .generated.models import API_VERSION

__all__ = ["API_VERSION", "AsyncNetwork", "Network", "models"]


class Network(ConsoleClient, NetworkApi):
    """Network runs on a console. Create a client with `Network.local` or `Network.cloud`."""

    _PREFIX = "/proxy/network/integration"


class AsyncNetwork(AsyncConsoleClient, AsyncNetworkApi):
    """The same operations as `Network`, for programs that use asyncio."""

    _PREFIX = Network._PREFIX

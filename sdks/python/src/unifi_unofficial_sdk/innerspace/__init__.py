"""UniFi InnerSpace API client."""

from ..core.client import AsyncConsoleClient, ConsoleClient
from .generated import models
from .generated.api import InnerspaceApi
from .generated.async_api import AsyncInnerspaceApi
from .generated.models import API_VERSION

__all__ = ["API_VERSION", "AsyncInnerspace", "Innerspace", "models"]


class Innerspace(ConsoleClient, InnerspaceApi):
    """InnerSpace runs on a console. Create a client with `Innerspace.local` or `Innerspace.cloud`."""

    _PREFIX = "/proxy/innerspace/integration"


class AsyncInnerspace(AsyncConsoleClient, AsyncInnerspaceApi):
    """The same operations as `Innerspace`, for programs that use asyncio."""

    _PREFIX = Innerspace._PREFIX

"""UniFi Protect API client."""

from ..core.client import AsyncConsoleClient, ConsoleClient
from .generated import models
from .generated.api import ProtectApi
from .generated.async_api import AsyncProtectApi
from .generated.models import API_VERSION

__all__ = ["API_VERSION", "AsyncProtect", "Protect", "models"]


class Protect(ConsoleClient, ProtectApi):
    """Protect runs on a console. Create a client with `Protect.local` or `Protect.cloud`."""

    _PREFIX = "/proxy/protect/integration"


class AsyncProtect(AsyncConsoleClient, AsyncProtectApi):
    """The same operations as `Protect`, for programs that use asyncio."""

    _PREFIX = Protect._PREFIX

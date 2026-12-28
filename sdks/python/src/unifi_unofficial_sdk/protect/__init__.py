"""UniFi Protect API client."""

from ..core.client import ConsoleClient
from .generated import models
from .generated.api import ProtectApi
from .generated.models import API_VERSION

__all__ = ["API_VERSION", "Protect", "models"]


class Protect(ConsoleClient, ProtectApi):
    """Protect runs on a console. Create a client with `Protect.local` or `Protect.cloud`."""

    _PREFIX = "/proxy/protect/integration"

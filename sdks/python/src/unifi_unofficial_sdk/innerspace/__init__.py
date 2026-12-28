"""UniFi InnerSpace API client."""

from ..core.client import ConsoleClient
from .generated import models
from .generated.api import InnerspaceApi
from .generated.models import API_VERSION

__all__ = ["API_VERSION", "Innerspace", "models"]


class Innerspace(ConsoleClient, InnerspaceApi):
    """InnerSpace runs on a console. Create a client with `Innerspace.local` or `Innerspace.cloud`."""

    _PREFIX = "/proxy/innerspace/integration"

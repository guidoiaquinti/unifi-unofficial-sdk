"""Configuration, errors and helpers shared by every service."""

from .errors import (
    ApiError,
    AuthenticationError,
    ConfigurationError,
    DecodeError,
    NotFoundError,
    PaginationError,
    PermissionDeniedError,
    RateLimitError,
    RequestTimeoutError,
    ServerError,
    TransportError,
    UnifiError,
)
from .http import Download, RetryPolicy, Transport, Upload
from .model import UNSET, Model, UnknownVariant
from .stream import Stream

__all__ = [
    "UNSET",
    "ApiError",
    "AuthenticationError",
    "ConfigurationError",
    "DecodeError",
    "Download",
    "Model",
    "NotFoundError",
    "PaginationError",
    "PermissionDeniedError",
    "RateLimitError",
    "RequestTimeoutError",
    "RetryPolicy",
    "ServerError",
    "Stream",
    "Transport",
    "TransportError",
    "UnifiError",
    "UnknownVariant",
    "Upload",
]

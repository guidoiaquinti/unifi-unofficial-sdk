from __future__ import annotations

import datetime
import email.utils
import json
import os
import re
import socket
import ssl


class UnifiError(Exception):
    """Base class for every error raised by this SDK."""


class ConfigurationError(UnifiError):
    """The client was created or called with an invalid value. Nothing was sent."""


class PaginationError(UnifiError):
    """The server repeated a page, so iteration stopped instead of looping forever."""


class DecodeError(UnifiError):
    """A successful response did not contain the documented JSON."""


class TransportError(UnifiError):
    """No response was received."""


class RequestTimeoutError(TransportError):
    """The request took longer than its timeout."""


class ApiError(UnifiError):
    """The API returned an error response."""

    def __init__(
        self,
        status: int,
        message: str,
        *,
        code: str | None = None,
        trace_id: str | None = None,
        retry_after: float | None = None,
        body: str = "",
    ) -> None:
        super().__init__(f"HTTP {status}: {message}" + (f" (code {code})" if code else ""))
        self.status = status
        self.message = message
        self.code = code
        self.trace_id = trace_id
        self.retry_after = retry_after
        self.body = body


class AuthenticationError(ApiError):
    """HTTP 401. The API key is missing, invalid or for the wrong connection mode."""


class PermissionDeniedError(ApiError):
    """HTTP 403."""


class NotFoundError(ApiError):
    """HTTP 404. An older console also returns this for operations it does not support yet."""


class RateLimitError(ApiError):
    """HTTP 429. `retry_after` holds the server's requested delay in seconds, when it sent one."""


class ServerError(ApiError):
    """HTTP 5xx."""


def error_class(status: int) -> type[ApiError]:
    known = {401: AuthenticationError, 403: PermissionDeniedError, 404: NotFoundError, 429: RateLimitError}
    return known.get(status, ServerError if status >= 500 else ApiError)


def parse_retry_after(value: str | None) -> float | None:
    if not value:
        return None
    if value.strip().isdigit():
        return float(value)
    try:
        when = email.utils.parsedate_to_datetime(value)
    except ValueError:
        return None
    if when.tzinfo is None:
        when = when.replace(tzinfo=datetime.UTC)
    return max(0.0, (when - datetime.datetime.now(datetime.UTC)).total_seconds())


def hide_key(text: str, key: str) -> str:
    """Remove the API key from what the server said, because programs log errors.

    JSON can write each character in several ways.
    """
    codes = [f"{ord(char):02x}" for char in key]
    return re.sub("".join(rf"(?:\\u00(?i:{code})|\\?\x{code})" for code in codes), "***", text)


def api_error(status: int, reason: str, retry_after: str | None, body: str, key: str) -> ApiError:
    """Build the error for a response. Services name these fields differently, so each has a fallback."""
    reason, body = hide_key(reason, key), hide_key(body, key)
    try:
        data = json.loads(body)
    except ValueError:
        data = None
    data = data if isinstance(data, dict) else {}

    def text(*names: str) -> str | None:
        found = (data.get(name) for name in names)
        return next((str(value) for value in found if isinstance(value, (str, int)) and value != ""), None)

    return error_class(status)(
        status,
        text("message", "error") or reason or "request failed",
        code=text("code", "name"),
        trace_id=text("traceId", "requestId"),
        retry_after=parse_retry_after(retry_after),
        body=body[:4096],
    )


def reason(error: BaseException) -> str:
    """Why a connection failed. With asyncio, only the first cause says it.

    The implicit context is not followed, because it can be an error that the program was handling already.
    """
    cause: BaseException | None = error
    while cause:
        if isinstance(cause, OSError) and cause.errno and not isinstance(cause, (ssl.SSLError, socket.gaierror)):
            return f"[Errno {cause.errno}] {os.strerror(cause.errno)}"
        if isinstance(cause, BaseExceptionGroup):
            cause = cause.exceptions[0]
        else:  # httpcore keeps the original error only as an argument.
            cause = cause.__cause__ or next((item for item in cause.args if isinstance(item, BaseException)), None)
    return str(error) or type(error).__name__

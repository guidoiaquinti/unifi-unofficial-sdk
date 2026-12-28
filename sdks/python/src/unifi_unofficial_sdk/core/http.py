"""Connection handling shared by every service."""

from __future__ import annotations

import random
import re
import ssl
import time
from collections.abc import Callable, Mapping
from dataclasses import dataclass
from typing import Any
from urllib.parse import quote, urlencode, urlsplit

import httpx

from .._version import __version__
from .errors import ApiError, ConfigurationError, DecodeError, RequestTimeoutError, TransportError, api_error
from .model import to_raw
from .stream import Stream

CLOUD_URL = "https://api.ui.com"
AGENT = f"unifi-unofficial-sdk-python/{__version__}"
_RETRY_STATUSES = frozenset({408, 429, 502, 503, 504})
_LOOPBACK = frozenset({"localhost", "127.0.0.1", "::1"})
_CONSOLE_ID = re.compile(r"[A-Za-z0-9:_-]+")
_MAX_RETRY_AFTER = 60.0


@dataclass(frozen=True)
class Download:
    """A binary response."""

    content: bytes
    content_type: str | None


@dataclass(frozen=True)
class Upload:
    """A file to send."""

    content: bytes
    filename: str
    content_type: str


@dataclass(frozen=True)
class RetryPolicy:
    """How often reads are retried after transient failures. Writes are never retried."""

    max_retries: int = 2
    base_delay: float = 0.5
    max_delay: float = 8.0


def segment(value: str) -> str:
    """Encode one path segment. Values that would change the path are refused."""
    text = str(getattr(value, "value", value))
    if text in ("", ".", ".."):
        raise ConfigurationError(f"invalid path parameter: {text!r}")
    return quote(text, safe=":")


def check_origin(url: str) -> str:
    parts = urlsplit(url)
    if parts.username or parts.password or parts.query or parts.fragment or parts.path not in ("", "/"):
        raise ConfigurationError("base_url must contain only a scheme, host and optional port")
    if not parts.hostname or not (parts.scheme == "https" or (parts.scheme == "http" and parts.hostname in _LOOPBACK)):
        raise ConfigurationError("base_url must use https (http is allowed only for localhost)")
    return f"{parts.scheme}://{parts.netloc}"


def console_prefix(console_id: str, prefix: str) -> str:
    if not _CONSOLE_ID.fullmatch(console_id):
        raise ConfigurationError("console_id contains unexpected characters")
    return f"/v1/connector/consoles/{console_id}{prefix}"


class Transport:
    """Sends requests for one service on one connection. Create it through a service client."""

    def __init__(
        self,
        *,
        origin: str,
        prefix: str,
        api_key: str,
        timeout: float = 30.0,
        retry: RetryPolicy | None = None,
        ssl_context: ssl.SSLContext | None = None,
        http_client: httpx.Client | None = None,
        streams: bool = True,
    ) -> None:
        if not api_key or not api_key.isascii() or not api_key.isprintable() or " " in api_key:
            raise ConfigurationError("api_key is empty or contains invalid characters")
        self._base = check_origin(origin) + prefix
        self._key = api_key
        self._timeout = timeout
        self._retry = retry or RetryPolicy()
        self._owned = http_client is None
        self._ssl = ssl_context
        self._streams = streams
        self._client = http_client or httpx.Client(verify=ssl_context or True)

    def __repr__(self) -> str:
        return f"Transport(base={self._base!r}, api_key='***')"

    def close(self) -> None:
        if self._owned:
            self._client.close()

    def request(
        self,
        method: str,
        path: str,
        *,
        query: Mapping[str, Any] | None = None,
        header: Mapping[str, Any] | None = None,
        body: Any = None,
        decode: Callable[[Any], Any] | None = None,
        binary: bool = False,
        empty: bool = False,
        timeout: float | None = None,
    ) -> Any:
        headers = {
            "Accept": "*/*" if binary else "application/json",
            "User-Agent": AGENT,
        }
        headers |= {name: str(to_raw(value)) for name, value in (header or {}).items() if value is not None}
        headers["X-API-Key"] = self._key
        options: dict[str, Any] = {"headers": headers, "params": _query(query or {})}
        if isinstance(body, bytes):
            options["content"] = body
        elif isinstance(body, Upload):
            options["files"] = {"file": (body.filename, body.content, body.content_type)}
        elif body is not None:
            options["json"] = to_raw(body)
        response = self._send(method, path, options, self._timeout if timeout is None else timeout)
        if binary:
            return Download(response.content, response.headers.get("Content-Type"))
        if empty:
            return None
        try:
            data = response.json()
        except ValueError:
            reason = "the response is not valid JSON"
            if response.headers.get("Content-Type", "").startswith("text/html"):
                reason = "the response is a web page, which a console sends if the application is not installed"
            raise DecodeError(f"{method} {path}: {reason}") from None
        return decode(data) if decode else data

    def stream(self, path: str, *, query: Mapping[str, Any] | None = None, decode: Callable[[Any], Any]) -> Stream[Any]:
        if not self._streams:
            raise ConfigurationError(
                "event streams need a local connection; the cloud connector is not documented for them"
            )
        pairs = _query(query or {})
        url = "ws" + self._base.removeprefix("http") + path + ("?" + urlencode(pairs) if pairs else "")
        headers = {"X-API-Key": self._key, "User-Agent": AGENT}
        return Stream(url, headers, self._ssl, self._timeout, self._retry, decode)

    def _send(self, method: str, path: str, options: dict[str, Any], timeout: float) -> httpx.Response:
        retries = self._retry.max_retries if method in ("GET", "HEAD") else 0
        attempt = 0
        while True:
            error: ApiError | TransportError
            delay = random.uniform(0, min(self._retry.max_delay, self._retry.base_delay * 2**attempt))  # noqa: S311
            try:
                response = self._client.request(
                    method, self._base + path, timeout=timeout, follow_redirects=False, **options
                )
            except httpx.TimeoutException:
                error = RequestTimeoutError(f"{method} {path}: no response within {timeout} seconds")
            except httpx.TransportError as cause:
                error = TransportError(f"{method} {path}: {cause or type(cause).__name__}")
            else:
                if response.is_success:
                    return response
                error = api_error(
                    response.status_code, response.reason_phrase, response.headers.get("Retry-After"), response.text
                )
                if response.status_code not in _RETRY_STATUSES or (error.retry_after or 0) > _MAX_RETRY_AFTER:
                    raise error
                delay = max(delay, error.retry_after or 0)
            if attempt >= retries:
                raise error
            attempt += 1
            time.sleep(delay)


def _query(values: Mapping[str, Any]) -> list[tuple[str, str]]:
    pairs = []
    for name, value in values.items():
        for item in value if isinstance(value, (list, tuple)) else [value]:
            if item is not None:
                raw = to_raw(item)
                pairs.append((name, str(raw).lower() if isinstance(raw, bool) else str(raw)))
    return pairs

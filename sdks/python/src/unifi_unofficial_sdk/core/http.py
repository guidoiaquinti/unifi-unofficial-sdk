"""Connection handling shared by every service."""

from __future__ import annotations

import asyncio
import re
import ssl
import time
from collections.abc import Callable, Mapping
from dataclasses import dataclass
from typing import Any
from urllib.parse import quote, urlencode, urlsplit

import httpx

from .._version import __version__
from .errors import ApiError, ConfigurationError, DecodeError, RequestTimeoutError, TransportError, api_error, reason
from .model import to_raw
from .retry import RETRY_STATUSES, backoff
from .stream import AsyncStream, Stream

CLOUD_URL = "https://api.ui.com"
AGENT = f"unifi-unofficial-sdk-python/{__version__}"
_LOOPBACK = frozenset({"localhost", "127.0.0.1", "::1"})
_CONSOLE_ID = re.compile(r"[A-Za-z0-9:_-]+")
_MAX_RETRY_AFTER = 60.0

StreamTarget = tuple[str, dict[str, str], ssl.SSLContext | None, float, "RetryPolicy"]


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
        self._connection = _Connection(origin, prefix, api_key, timeout, retry, ssl_context, streams)
        self._owned = http_client is None
        self._client = http_client or httpx.Client(verify=ssl_context or True)

    def __repr__(self) -> str:
        return f"Transport({self._connection})"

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
        exchange = _Exchange(self._connection, method, path, query, header, body, binary, timeout)
        while True:
            outcome: httpx.Response | httpx.TransportError
            try:
                outcome = self._client.request(**exchange.request)
            except httpx.TransportError as cause:
                outcome = cause
            if isinstance(outcome, httpx.Response) and outcome.is_success:
                return exchange.result(outcome, decode, binary, empty)
            time.sleep(exchange.delay(outcome))

    def stream(self, path: str, *, query: Mapping[str, Any] | None = None, decode: Callable[[Any], Any]) -> Stream[Any]:
        return Stream(*self._connection.stream(path, query), decode)


class AsyncTransport:
    """Like `Transport`, for programs that use asyncio."""

    def __init__(
        self,
        *,
        origin: str,
        prefix: str,
        api_key: str,
        timeout: float = 30.0,
        retry: RetryPolicy | None = None,
        ssl_context: ssl.SSLContext | None = None,
        http_client: httpx.AsyncClient | None = None,
        streams: bool = True,
    ) -> None:
        self._connection = _Connection(origin, prefix, api_key, timeout, retry, ssl_context, streams)
        self._owned = http_client is None
        self._client = http_client or httpx.AsyncClient(verify=ssl_context or True)

    def __repr__(self) -> str:
        return f"AsyncTransport({self._connection})"

    async def close(self) -> None:
        if self._owned:
            await self._client.aclose()

    async def request(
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
        exchange = _Exchange(self._connection, method, path, query, header, body, binary, timeout)
        while True:
            outcome: httpx.Response | httpx.TransportError
            try:
                outcome = await self._client.request(**exchange.request)
            except httpx.TransportError as cause:
                outcome = cause
            if isinstance(outcome, httpx.Response) and outcome.is_success:
                return exchange.result(outcome, decode, binary, empty)
            await asyncio.sleep(exchange.delay(outcome))

    def stream(
        self, path: str, *, query: Mapping[str, Any] | None = None, decode: Callable[[Any], Any]
    ) -> AsyncStream[Any]:
        return AsyncStream(*self._connection.stream(path, query), decode)


class _Connection:
    """Where requests go, and how."""

    def __init__(
        self,
        origin: str,
        prefix: str,
        api_key: str,
        timeout: float,
        retry: RetryPolicy | None,
        ssl_context: ssl.SSLContext | None,
        streams: bool,
    ) -> None:
        if not api_key or not api_key.isascii() or not api_key.isprintable() or " " in api_key:
            raise ConfigurationError("api_key is empty or contains invalid characters")
        self.base = check_origin(origin) + prefix
        self.key = api_key
        self.timeout = timeout
        self.retry = retry or RetryPolicy()
        self.ssl = ssl_context
        self.streams = streams

    def __repr__(self) -> str:
        return f"base={self.base!r}, api_key='***'"

    def stream(self, path: str, query: Mapping[str, Any] | None) -> StreamTarget:
        """What a stream needs to connect."""
        if not self.streams:
            raise ConfigurationError(
                "event streams need a local connection; the cloud connector is not documented for them"
            )
        pairs = _query(query or {})
        url = "ws" + self.base.removeprefix("http") + path + ("?" + urlencode(pairs) if pairs else "")
        return url, {"X-API-Key": self.key, "User-Agent": AGENT}, self.ssl, self.timeout, self.retry


class _Exchange:
    """One operation: what to send, whether to send it again, and what it returns."""

    def __init__(
        self,
        connection: _Connection,
        method: str,
        path: str,
        query: Mapping[str, Any] | None,
        header: Mapping[str, Any] | None,
        body: Any,
        binary: bool,
        timeout: float | None,
    ) -> None:
        headers = {
            "Accept": "*/*" if binary else "application/json",
            "User-Agent": AGENT,
        }
        headers |= {name: str(to_raw(value)) for name, value in (header or {}).items() if value is not None}
        headers["X-API-Key"] = connection.key
        self.request: dict[str, Any] = {
            "method": method,
            "url": connection.base + path,
            "headers": headers,
            "params": _query(query or {}),
            "timeout": connection.timeout if timeout is None else timeout,
            "follow_redirects": False,
        }
        if isinstance(body, bytes):
            self.request["content"] = body
        elif isinstance(body, Upload):
            self.request["files"] = {"file": (body.filename, body.content, body.content_type)}
        elif body is not None:
            self.request["json"] = to_raw(body)
        self._name = f"{method} {path}"
        self._key = connection.key
        self._retry = connection.retry
        self._retries = connection.retry.max_retries if method in ("GET", "HEAD") else 0
        self._attempt = 0

    def delay(self, outcome: httpx.Response | httpx.TransportError) -> float:
        """How long to wait before the next attempt. Raises the error if there is none."""
        error: ApiError | TransportError
        least = 0.0
        if isinstance(outcome, httpx.Response):
            after = outcome.headers.get("Retry-After")
            error = api_error(outcome.status_code, outcome.reason_phrase, after, outcome.text, self._key)
            least = error.retry_after or 0
            if outcome.status_code not in RETRY_STATUSES or least > _MAX_RETRY_AFTER:
                raise error
        elif isinstance(outcome, httpx.TimeoutException):
            error = RequestTimeoutError(f"{self._name}: no response within {self.request['timeout']} seconds")
        else:
            error = TransportError(f"{self._name}: {reason(outcome)}")
        if self._attempt >= self._retries:
            raise error
        self._attempt += 1
        return max(backoff(self._retry, self._attempt - 1), least)

    def result(self, response: httpx.Response, decode: Callable[[Any], Any] | None, binary: bool, empty: bool) -> Any:
        if binary:
            return Download(response.content, response.headers.get("Content-Type"))
        if empty:
            return None
        try:
            data = response.json()
        except ValueError:
            text = "the response is not valid JSON"
            if response.headers.get("Content-Type", "").startswith("text/html"):
                text = "the response is a web page, which a console sends if the application is not installed"
            raise DecodeError(f"{self._name}: {text}") from None
        return decode(data) if decode else data


def _query(values: Mapping[str, Any]) -> list[tuple[str, str]]:
    pairs = []
    for name, value in values.items():
        for item in value if isinstance(value, (list, tuple)) else [value]:
            if item is not None:
                raw = to_raw(item)
                pairs.append((name, str(raw).lower() if isinstance(raw, bool) else str(raw)))
    return pairs

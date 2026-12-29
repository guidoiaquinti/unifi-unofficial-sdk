"""Event streams over WebSocket. The WebSocket library is loaded only when a stream is opened."""

from __future__ import annotations

import asyncio
import contextlib
import json
import ssl
import threading
from collections.abc import AsyncIterator, Callable, Iterator, Mapping
from typing import TYPE_CHECKING, Any, Generic, Self, TypeVar

from .errors import DecodeError, RequestTimeoutError, TransportError, UnifiError, api_error, hide_key, reason
from .retry import RETRY_STATUSES, backoff

if TYPE_CHECKING:
    from websockets.asyncio.client import ClientConnection as AsyncClientConnection
    from websockets.http11 import Response
    from websockets.sync.client import ClientConnection

    from .http import RetryPolicy

T = TypeVar("T")
_MAX_MESSAGE = 16 * 1024 * 1024


class Stream(Generic[T]):
    """Iterate over it to receive events. Use it in a `with` block, or call `close`, to stop.

    A lost connection is opened again, up to the retry limit in a row. Events sent while it was down are lost.
    """

    def __init__(
        self,
        url: str,
        headers: Mapping[str, str],
        context: ssl.SSLContext | None,
        timeout: float,
        retry: RetryPolicy,
        decode: Callable[[Any], T],
    ) -> None:
        self._url = url
        self._options = _options(url, headers, context, timeout)
        self._key = headers["X-API-Key"]
        self._retry = retry
        self._decode = decode
        self._socket: ClientConnection | None = None
        self._closed = threading.Event()

    def __iter__(self) -> Iterator[T]:
        failures = 0
        while not self._closed.is_set():
            error: Exception
            try:
                self._socket = self._connect()
                if self._closed.is_set():  # while it was connecting
                    return
                for message in self._socket:
                    failures = 0
                    yield self._decode(_parse(message))
                error = TransportError("the server closed the event stream")
            except _failures() as cause:
                error = cause
            finally:
                self._disconnect()
            if self._closed.is_set():
                return
            self._closed.wait(_delay(error, self._retry, failures, self._key))
            failures += 1

    def _connect(self) -> ClientConnection:
        from websockets.exceptions import InvalidStatus
        from websockets.sync.client import ClientConnection, connect

        key = self._key

        class Connection(ClientConnection):
            def handshake(self, *args: Any, **kwargs: Any) -> None:
                try:
                    super().handshake(*args, **kwargs)
                except InvalidStatus as cause:
                    raise _Refused(cause.response, key) from None

        return connect(self._url, create_connection=Connection, **self._options)

    def _disconnect(self) -> None:
        socket, self._socket = self._socket, None
        if socket is not None:
            socket.close()

    def close(self) -> None:
        """Stop the stream. This may be called from another thread."""
        self._closed.set()
        self._disconnect()

    def __enter__(self) -> Self:
        return self

    def __exit__(self, *_: object) -> None:
        self.close()


class AsyncStream(Generic[T]):
    """Iterate over it to receive events. Use it in an `async with` block, or call `close`, to stop.

    A lost connection is opened again, up to the retry limit in a row. Events sent while it was down are lost.
    """

    def __init__(
        self,
        url: str,
        headers: Mapping[str, str],
        context: ssl.SSLContext | None,
        timeout: float,
        retry: RetryPolicy,
        decode: Callable[[Any], T],
    ) -> None:
        self._url = url
        self._options = _options(url, headers, context, timeout)
        self._key = headers["X-API-Key"]
        self._retry = retry
        self._decode = decode
        self._socket: AsyncClientConnection | None = None
        self._closed = asyncio.Event()

    async def __aiter__(self) -> AsyncIterator[T]:
        failures = 0
        while not self._closed.is_set():
            error: Exception
            try:
                self._socket = await self._connect()
                if self._closed.is_set():  # while it was connecting
                    return
                async for message in self._socket:
                    failures = 0
                    yield self._decode(_parse(message))
                error = TransportError("the server closed the event stream")
            except _failures() as cause:
                error = cause
            finally:
                await self._disconnect()
            if self._closed.is_set():
                return
            delay = _delay(error, self._retry, failures, self._key)
            with contextlib.suppress(TimeoutError):
                await asyncio.wait_for(self._closed.wait(), delay)
            failures += 1

    async def _connect(self) -> AsyncClientConnection:
        from websockets.asyncio.client import ClientConnection, connect
        from websockets.exceptions import InvalidStatus

        key = self._key

        class Connection(ClientConnection):
            async def handshake(self, *args: Any, **kwargs: Any) -> None:
                try:
                    await super().handshake(*args, **kwargs)
                except InvalidStatus as cause:
                    raise _Refused(cause.response, key) from None

        return await connect(self._url, create_connection=Connection, **self._options)

    async def _disconnect(self) -> None:
        socket, self._socket = self._socket, None
        if socket is not None:
            await socket.close()

    async def close(self) -> None:
        """Stop the stream. This may be called from another task."""
        self._closed.set()
        await self._disconnect()

    async def __aenter__(self) -> Self:
        return self

    async def __aexit__(self, *_: object) -> None:
        await self.close()


class _Refused(Exception):
    """The server answered, but not with an event stream. Raised inside the handshake, because the library would
    follow a redirect and send the API key to the other address."""

    def __init__(self, response: Response, key: str) -> None:
        body = (response.body or b"").decode(errors="replace")
        after = response.headers.get("Retry-After")
        self.error = api_error(response.status_code, response.reason_phrase, after, body, key)


def _options(url: str, headers: Mapping[str, str], context: ssl.SSLContext | None, timeout: float) -> dict[str, Any]:
    options = {
        "additional_headers": headers,
        "user_agent_header": None,
        "open_timeout": timeout,
        "close_timeout": 2,  # Do not wait long for a console that ignores the closing message.
        "max_size": _MAX_MESSAGE,
    }
    return options | ({"ssl": context} if context and url.startswith("wss") else {})


def _failures() -> tuple[type[Exception], ...]:
    """What can go wrong with a connection."""
    from websockets.exceptions import ConnectionClosed, InvalidHandshake

    return (_Refused, ConnectionClosed, InvalidHandshake, OSError)  # TimeoutError is an OSError.


def _delay(cause: Exception, retry: RetryPolicy, failures: int, key: str) -> float:
    """How long to wait before connecting again. Raises the error if the stream has to end."""
    from websockets.exceptions import ConnectionClosed

    error: UnifiError
    match cause:
        case _Refused():
            error = cause.error
            if cause.error.status not in RETRY_STATUSES:
                raise error
        case TransportError():
            error = cause
        case ConnectionClosed():
            error = TransportError(f"the event stream was interrupted: {hide_key(str(cause), key)}")
        case TimeoutError():
            error = RequestTimeoutError("the event stream did not open in time")
        case _:
            error = TransportError(f"the event stream did not open: {reason(cause)}")
    if failures >= retry.max_retries:
        raise error
    return backoff(retry, failures)


def _parse(message: str | bytes) -> Any:
    try:
        return json.loads(message)
    except ValueError:
        raise DecodeError("an event is not valid JSON") from None

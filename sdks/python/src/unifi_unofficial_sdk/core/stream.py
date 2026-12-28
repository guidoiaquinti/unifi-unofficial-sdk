"""Event streams over WebSocket. The WebSocket library is loaded only when a stream is opened."""

from __future__ import annotations

import json
import random
import ssl
import time
from collections.abc import Callable, Iterator, Mapping
from typing import TYPE_CHECKING, Any, Generic, Self, TypeVar

from .errors import DecodeError, RequestTimeoutError, TransportError, UnifiError, api_error

if TYPE_CHECKING:
    from websockets.sync.client import ClientConnection

    from .http import RetryPolicy

T = TypeVar("T")
_MAX_MESSAGE = 16 * 1024 * 1024
_RETRY_STATUSES = frozenset({408, 429, 502, 503, 504})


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
        self._headers = headers
        self._ssl = context
        self._timeout = timeout
        self._retry = retry
        self._decode = decode
        self._socket: ClientConnection | None = None
        self._closed = False

    def __iter__(self) -> Iterator[T]:
        from websockets.exceptions import ConnectionClosed

        failures = 0
        while not self._closed:
            error: UnifiError
            try:
                self._socket = self._connect()
                for message in self._socket:
                    failures = 0
                    yield self._decode(self._parse(message))
                error = TransportError("the server closed the event stream")
            except ConnectionClosed:
                error = TransportError("the event stream was interrupted")
            except _Refused as refused:
                error = refused.error
                if not refused.retry:
                    raise error from None
            finally:
                self._disconnect()
            if self._closed:
                return
            if failures >= self._retry.max_retries:
                raise error
            time.sleep(random.uniform(0, min(self._retry.max_delay, self._retry.base_delay * 2**failures)))  # noqa: S311
            failures += 1

    def _connect(self) -> ClientConnection:
        from websockets.exceptions import InvalidHandshake, InvalidStatus
        from websockets.sync.client import connect

        options: dict[str, Any] = {"ssl": self._ssl} if self._ssl and self._url.startswith("wss") else {}
        try:
            return connect(
                self._url,
                additional_headers=self._headers,
                user_agent_header=None,
                open_timeout=self._timeout,
                close_timeout=2,  # Do not wait long for a console that ignores the closing message.
                max_size=_MAX_MESSAGE,
                **options,
            )
        except InvalidStatus as cause:
            response = cause.response
            body = (response.body or b"").decode(errors="replace")
            error = api_error(response.status_code, response.reason_phrase, response.headers.get("Retry-After"), body)
            raise _Refused(error, response.status_code in _RETRY_STATUSES) from None
        except TimeoutError:
            raise _Refused(RequestTimeoutError("the event stream did not open in time"), True) from None
        except (OSError, InvalidHandshake) as cause:
            raise _Refused(TransportError(f"the event stream did not open: {type(cause).__name__}"), True) from None

    @staticmethod
    def _parse(message: str | bytes) -> Any:
        try:
            return json.loads(message)
        except ValueError:
            raise DecodeError("an event is not valid JSON") from None

    def _disconnect(self) -> None:
        socket, self._socket = self._socket, None
        if socket is not None:
            socket.close()

    def close(self) -> None:
        """Stop the stream. This may be called from another thread."""
        self._closed = True
        self._disconnect()

    def __enter__(self) -> Self:
        return self

    def __exit__(self, *_: object) -> None:
        self.close()


class _Refused(Exception):
    def __init__(self, error: UnifiError, retry: bool) -> None:
        self.error = error
        self.retry = retry

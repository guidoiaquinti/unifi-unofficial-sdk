"""The ways to connect. Each service client uses the ones its API is documented for."""

from __future__ import annotations

import ssl
from typing import ClassVar, Self

import httpx

from .http import CLOUD_URL, AsyncTransport, RetryPolicy, Transport, console_prefix


class Client:
    _transport: Transport

    def __init__(self, transport: Transport) -> None:
        super().__init__(transport)  # type: ignore[call-arg]

    def close(self) -> None:
        self._transport.close()

    def __enter__(self) -> Self:
        return self

    def __exit__(self, *_: object) -> None:
        self.close()


class CloudClient(Client):
    """A service that runs in the UniFi cloud."""

    @classmethod
    def cloud(
        cls,
        *,
        api_key: str,
        base_url: str = CLOUD_URL,
        timeout: float = 30.0,
        retry: RetryPolicy | None = None,
        ssl_context: ssl.SSLContext | None = None,
        http_client: httpx.Client | None = None,
    ) -> Self:
        """Connect with a UniFi cloud API key."""
        return cls(
            Transport(
                origin=base_url,
                prefix="",
                api_key=api_key,
                timeout=timeout,
                retry=retry,
                ssl_context=ssl_context,
                http_client=http_client,
            )
        )


class ConsoleClient(Client):
    """A service that runs on a console, reached directly or through the UniFi cloud."""

    _PREFIX: ClassVar[str]

    @classmethod
    def local(
        cls,
        *,
        base_url: str,
        api_key: str,
        timeout: float = 30.0,
        retry: RetryPolicy | None = None,
        ssl_context: ssl.SSLContext | None = None,
        http_client: httpx.Client | None = None,
    ) -> Self:
        """Connect to a console on your network, with an API key created on that console."""
        return cls(
            Transport(
                origin=base_url,
                prefix=cls._PREFIX,
                api_key=api_key,
                timeout=timeout,
                retry=retry,
                ssl_context=ssl_context,
                http_client=http_client,
            )
        )

    @classmethod
    def cloud(
        cls,
        *,
        console_id: str,
        api_key: str,
        base_url: str = CLOUD_URL,
        timeout: float = 30.0,
        retry: RetryPolicy | None = None,
        ssl_context: ssl.SSLContext | None = None,
        http_client: httpx.Client | None = None,
    ) -> Self:
        """Connect to a console through the UniFi cloud, with a cloud API key."""
        return cls(
            Transport(
                origin=base_url,
                prefix=console_prefix(console_id, cls._PREFIX),
                api_key=api_key,
                timeout=timeout,
                retry=retry,
                ssl_context=ssl_context,
                http_client=http_client,
                streams=False,
            )
        )


class AsyncClient:
    _transport: AsyncTransport

    def __init__(self, transport: AsyncTransport) -> None:
        super().__init__(transport)  # type: ignore[call-arg]

    async def close(self) -> None:
        await self._transport.close()

    async def __aenter__(self) -> Self:
        return self

    async def __aexit__(self, *_: object) -> None:
        await self.close()


class AsyncCloudClient(AsyncClient):
    """A service that runs in the UniFi cloud, for programs that use asyncio."""

    @classmethod
    def cloud(
        cls,
        *,
        api_key: str,
        base_url: str = CLOUD_URL,
        timeout: float = 30.0,
        retry: RetryPolicy | None = None,
        ssl_context: ssl.SSLContext | None = None,
        http_client: httpx.AsyncClient | None = None,
    ) -> Self:
        """Connect with a UniFi cloud API key."""
        return cls(
            AsyncTransport(
                origin=base_url,
                prefix="",
                api_key=api_key,
                timeout=timeout,
                retry=retry,
                ssl_context=ssl_context,
                http_client=http_client,
            )
        )


class AsyncConsoleClient(AsyncClient):
    """A service that runs on a console, reached directly or through the UniFi cloud, for programs that use
    asyncio."""

    _PREFIX: ClassVar[str]

    @classmethod
    def local(
        cls,
        *,
        base_url: str,
        api_key: str,
        timeout: float = 30.0,
        retry: RetryPolicy | None = None,
        ssl_context: ssl.SSLContext | None = None,
        http_client: httpx.AsyncClient | None = None,
    ) -> Self:
        """Connect to a console on your network, with an API key created on that console."""
        return cls(
            AsyncTransport(
                origin=base_url,
                prefix=cls._PREFIX,
                api_key=api_key,
                timeout=timeout,
                retry=retry,
                ssl_context=ssl_context,
                http_client=http_client,
            )
        )

    @classmethod
    def cloud(
        cls,
        *,
        console_id: str,
        api_key: str,
        base_url: str = CLOUD_URL,
        timeout: float = 30.0,
        retry: RetryPolicy | None = None,
        ssl_context: ssl.SSLContext | None = None,
        http_client: httpx.AsyncClient | None = None,
    ) -> Self:
        """Connect to a console through the UniFi cloud, with a cloud API key."""
        return cls(
            AsyncTransport(
                origin=base_url,
                prefix=console_prefix(console_id, cls._PREFIX),
                api_key=api_key,
                timeout=timeout,
                retry=retry,
                ssl_context=ssl_context,
                http_client=http_client,
                streams=False,
            )
        )

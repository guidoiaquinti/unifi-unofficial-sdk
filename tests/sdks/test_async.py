"""What only the asynchronous Python client can do. test_clients.py and test_contracts.py test all that it shares."""

import asyncio
import socket
import time

import httpx
import pytest
from mock_server import KEY, console_certificate, serve
from unifi_unofficial_sdk.core import RetryPolicy, TransportError
from unifi_unofficial_sdk.protect import AsyncProtect, Protect
from unifi_unofficial_sdk.site_manager import AsyncSiteManager, SiteManager


@pytest.fixture
def server():
    with serve() as server:
        yield server


def options(server, scenario):
    return {"api_key": KEY + scenario, "base_url": f"http://127.0.0.1:{server.server_address[1]}"}


def test_requests_run_at_the_same_time(server):
    async def main():
        async with AsyncSiteManager.cloud(**options(server, "timeout")) as client:
            return await asyncio.gather(*(client.hosts.list() for _ in range(6)))

    start = time.monotonic()
    pages = asyncio.run(main())  # Each response takes 1.5 seconds.
    assert [page.data[0].id for page in pages] == ["late"] * 6
    assert time.monotonic() - start < 6


def test_waiting_to_retry_does_not_block_the_program(server):
    async def main():
        async with AsyncSiteManager.cloud(**options(server, "rate-limited")) as client:
            request = asyncio.create_task(client.hosts.list())
            turns = 0
            while not request.done():
                await asyncio.sleep(0.01)
                turns += 1
            return turns, await request

    turns, page = asyncio.run(main())
    assert page.data[0].id == "a"
    assert turns > 20  # The server asked for a wait of one second.


def test_a_cancelled_request_is_not_repeated(server):
    async def main():
        async with AsyncSiteManager.cloud(**options(server, "timeout")) as client:
            async with asyncio.timeout(0.3):
                await client.hosts.list()

    with pytest.raises(TimeoutError):
        asyncio.run(main())
    assert len(server.requests["timeout"]) == 1


def test_a_cancelled_stream_says_goodbye(server):
    received = []

    async def main():
        async with AsyncProtect.local(**options(server, "stream-quiet")) as client:
            async with asyncio.timeout(0.5):
                async for event in client.subscribe.events():
                    received.append(event.type)

    with pytest.raises(TimeoutError):
        asyncio.run(main())
    assert received == ["add"]
    assert [request["closed"] for request in server.requests["stream-quiet"]] == [True]


def test_leaving_the_block_closes_the_stream(server):
    async def main():
        async with AsyncProtect.local(**options(server, "stream-quiet")) as client:
            async with client.subscribe.events() as events:
                async for event in events:
                    return event.type

    assert asyncio.run(main()) == "add"
    assert [request["closed"] for request in server.requests["stream-quiet"]] == [True]


def test_another_task_can_stop_a_stream(server):
    received = []

    async def read(events):
        async for event in events:
            received.append(event.type)

    async def main():
        async with AsyncProtect.local(**options(server, "stream-quiet")) as client:
            events = client.subscribe.events()
            reading = asyncio.create_task(read(events))
            while not received:
                await asyncio.sleep(0.01)
            await events.close()
            await asyncio.wait_for(reading, 3)

    asyncio.run(main())
    assert received == ["add"]
    assert len(server.requests["stream-quiet"]) == 1


def test_your_own_http_client_stays_open(server):
    async def main():
        async with httpx.AsyncClient() as http_client:
            for _ in range(2):
                async with AsyncSiteManager.cloud(**options(server, "get"), http_client=http_client) as client:
                    await client.hosts.get("h1")

    asyncio.run(main())
    assert len(server.requests["get"]) == 2


def test_connection_errors_say_why_for_a_name_with_two_addresses():
    """The library reports only that all attempts failed."""
    with socket.create_server(("127.0.0.1", 0)) as listener:
        port = listener.getsockname()[1]

    async def main():
        retry = RetryPolicy(max_retries=0)
        async with AsyncSiteManager.cloud(api_key="k", base_url=f"http://localhost:{port}", retry=retry) as client:
            await client.hosts.list()

    with pytest.raises(TransportError, match="refused") as caught:
        asyncio.run(main())
    assert caught.value.__context__ is None  # It would hold the request, with the API key.


def test_connection_errors_do_not_blame_an_earlier_error(server):
    async def main():
        retry = RetryPolicy(max_retries=0)
        async with AsyncSiteManager.cloud(**options(server, "disconnect"), retry=retry) as client:
            try:
                open("/no/such/file")
            except FileNotFoundError:
                await client.hosts.list()

    with pytest.raises(TransportError, match="disconnected"):
        asyncio.run(main())


def test_a_failed_stream_leaves_nothing_behind(server, recwarn):
    async def main():
        async with AsyncProtect.local(**options(server, "stream"), retry=RetryPolicy(base_delay=0.01)) as client:
            return [event async for event in client.subscribe.events()]

    with pytest.raises(TransportError):
        asyncio.run(main())
    assert [str(warning.message) for warning in recwarn] == []


def test_an_unknown_certificate_is_refused_by_default(tmp_path):
    """The other tests pass an `ssl_context`. This one covers both clients without it."""

    async def request(settings):
        async with AsyncSiteManager.cloud(**settings) as client:
            await client.hosts.list()

    async def stream(settings):
        async with AsyncProtect.local(**settings) as client:
            await anext(aiter(client.subscribe.events()))

    calls = [
        lambda settings: SiteManager.cloud(**settings).hosts.list(),
        lambda settings: next(iter(Protect.local(**settings).subscribe.events())),
        lambda settings: asyncio.run(request(settings)),
        lambda settings: asyncio.run(stream(settings)),
    ]
    with serve(console_certificate(tmp_path)) as server:
        url = f"https://localhost:{server.server_address[1]}"
        for call in calls:
            with pytest.raises(TransportError, match="CERTIFICATE_VERIFY_FAILED"):
                call({"api_key": KEY, "base_url": url, "retry": RetryPolicy(max_retries=0)})
        assert not server.requests

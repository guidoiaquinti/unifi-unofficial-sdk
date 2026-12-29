"""Run the scenarios. With the argument `async`, through the asynchronous client."""

import asyncio
import json
import ssl
import sys
import threading
import time
import traceback

from unifi_unofficial_sdk.core import RetryPolicy
from unifi_unofficial_sdk.core import errors as e
from unifi_unofficial_sdk.protect import AsyncProtect, Protect
from unifi_unofficial_sdk.site_manager import AsyncSiteManager, SiteManager, models

KINDS = [
    (e.AuthenticationError, "authentication"),
    (e.PermissionDeniedError, "permission"),
    (e.NotFoundError, "not_found"),
    (e.RateLimitError, "rate_limit"),
    (e.ServerError, "server"),
    (e.ApiError, "api"),
    (e.RequestTimeoutError, "timeout"),
    (e.TransportError, "transport"),
    (e.DecodeError, "decode"),
    (e.PaginationError, "pagination"),
    (e.ConfigurationError, "configuration"),
]


def describe(error):
    result = {
        "kind": next(name for kind, name in KINDS if isinstance(error, kind)),
        "text": "".join(traceback.format_exception(error)),
    }
    if isinstance(error, e.ApiError):
        result |= {"status": error.status, "code": error.code, "traceId": error.trace_id, "body": error.body}
        result["retryAfter"] = error.retry_after
    return result


def open_client(scenario, protect, site_manager):
    options = {"api_key": scenario["apiKey"], "base_url": scenario["baseUrl"], "timeout": scenario["timeoutMs"] / 1000}
    retries = scenario.get("retries")
    options |= {"retry": RetryPolicy(max_retries=retries) if retries else RetryPolicy(base_delay=0.01)}
    options |= {"ssl_context": CONTEXT}
    if scenario["action"] in ("stream", "stream-closed", "stream-flood"):
        return protect.local(**options)
    if scenario["action"] == "stream-cloud":
        return protect.cloud(console_id="AB12:34", **options)
    return site_manager.cloud(**options)


def execute(client, action, item, result):
    if action == "list":
        result["ids"] = []
        for host in client.hosts.iter_all(page_size="2"):
            result["ids"].append(host.id)
    elif action.startswith("stream"):
        result["ids"] = []
        events = client.subscribe.events()
        if action == "stream-closed":
            threading.Timer(0.2, events.close).start()
        for event in events:
            result["ids"].append(event.type)
            if action == "stream-flood":
                time.sleep(1)
                events.close()
                break
    elif action == "devices":
        client.devices.list(host_ids=["a", "b&c"])
    elif action == "get":
        result["json"] = client.hosts.get(item).raw
    elif action == "query":
        site = models.IspMetricsQuerySite(host_id="h", site_id="s")
        client.isp_metrics.query("5m", body=models.IspMetricsQuery(sites=[site]))


async def execute_async(client, action, item, result):
    if action == "list":
        result["ids"] = []
        async for host in client.hosts.iter_all(page_size="2"):
            result["ids"].append(host.id)
    elif action.startswith("stream"):
        result["ids"] = []
        events = client.subscribe.events()
        if action == "stream-closed":
            asyncio.get_running_loop().call_later(0.2, lambda: TASKS.append(asyncio.create_task(events.close())))
        async for event in events:
            result["ids"].append(event.type)
            if action == "stream-flood":
                await asyncio.sleep(1)
                await events.close()
                break
    elif action == "devices":
        await client.devices.list(host_ids=["a", "b&c"])
    elif action == "get":
        result["json"] = (await client.hosts.get(item)).raw
    elif action == "query":
        site = models.IspMetricsQuerySite(host_id="h", site_id="s")
        await client.isp_metrics.query("5m", body=models.IspMetricsQuery(sites=[site]))


def run(scenario, result):
    with open_client(scenario, Protect, SiteManager) as client:
        result["debug"] = f"{client!r} {client._transport!r}"
        execute(client, scenario["action"], scenario.get("id"), result)


async def run_async(scenario, result):
    async with open_client(scenario, AsyncProtect, AsyncSiteManager) as client:
        result["debug"] = f"{client!r} {client._transport!r}"
        await execute_async(client, scenario["action"], scenario.get("id"), result)


TASKS = []  # The event loop keeps only weak references to tasks.
task = json.load(sys.stdin)
CONTEXT = ssl.create_default_context(cafile=task["ca"])
CONTEXT.verify_flags &= ~ssl.VERIFY_X509_STRICT
results = {}
for scenario in task["scenarios"]:
    result = results[scenario["name"]] = {}
    try:
        if sys.argv[1:] == ["async"]:
            asyncio.run(run_async(scenario, result))
        else:
            run(scenario, result)
    except e.UnifiError as error:
        result["error"] = describe(error)
print(json.dumps(results))

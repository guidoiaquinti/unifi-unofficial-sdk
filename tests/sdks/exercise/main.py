import asyncio
import json
import sys

import httpx
from tables import SERVICES
from unifi_unofficial_sdk.core import Download
from unifi_unofficial_sdk.core.model import to_raw

HTTP = httpx.Client()  # Shared, because loading the certificates takes most of the time.


def connect(kind, url, case, http_client):
    if case["mode"] == "local":
        return kind.local(base_url=url, api_key=case["key"], http_client=http_client)
    if case["mode"] == "cloud":
        return kind.cloud(console_id="AB12:34", base_url=url, api_key=case["key"], http_client=http_client)
    return kind.cloud(base_url=url, api_key=case["key"], http_client=http_client)


def run(url, case):
    kind, _, table = SERVICES[case["service"]]
    with connect(kind, url, case, HTTP) as client:
        return describe(table[case["operation"]](client, case["args"]))


async def run_async(url, case, http_client):
    _, kind, table = SERVICES[case["service"]]
    async with connect(kind, url, case, http_client) as client:
        return describe(await table[case["operation"]](client, case["args"]))


def describe(value):
    if isinstance(value, Download):
        return {"length": len(value.content), "contentType": value.content_type}
    touch(value)
    return to_raw(value)


def touch(value):
    """Read every property, so each decoder runs."""
    if hasattr(value, "raw"):
        for name in dir(type(value)):
            if isinstance(getattr(type(value), name), property) and name != "raw":
                touch(getattr(value, name))
    elif isinstance(value, (list, dict)):
        for item in value.values() if isinstance(value, dict) else value:
            touch(item)


async def main(task):
    results = []
    async with httpx.AsyncClient() as http_client:
        for case in task["cases"]:
            try:
                if case["client"] == "async":
                    results.append({"value": await run_async(task["url"], case, http_client)})
                else:
                    results.append({"value": run(task["url"], case)})
            except Exception as error:
                results.append({"error": f"{case['client']}: {type(error).__name__}: {error}"})
    print(json.dumps(results))


asyncio.run(main(json.load(sys.stdin)))

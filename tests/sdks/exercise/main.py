import json
import sys

import httpx
from tables import SERVICES
from unifi_unofficial_sdk.core import Download
from unifi_unofficial_sdk.core.model import to_raw

HTTP = httpx.Client()  # Shared, because loading the certificates takes most of the time.


def run(url, case):
    kind, table = SERVICES[case["service"]]
    if case["mode"] == "local":
        client = kind.local(base_url=url, api_key=case["key"], http_client=HTTP)
    elif case["mode"] == "cloud":
        client = kind.cloud(console_id="AB12:34", base_url=url, api_key=case["key"], http_client=HTTP)
    else:
        client = kind.cloud(base_url=url, api_key=case["key"], http_client=HTTP)
    with client:
        value = table[case["operation"]](client, case["args"])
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


results = []
task = json.load(sys.stdin)
for case in task["cases"]:
    try:
        results.append({"value": run(task["url"], case)})
    except Exception as error:
        results.append({"error": f"{type(error).__name__}: {error}"})
print(json.dumps(results))

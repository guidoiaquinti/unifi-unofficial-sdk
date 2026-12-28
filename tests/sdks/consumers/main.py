import json
import ssl
import sys
import threading

from unifi_unofficial_sdk.core import RetryPolicy
from unifi_unofficial_sdk.core import errors as e
from unifi_unofficial_sdk.protect import Protect
from unifi_unofficial_sdk.site_manager import SiteManager, models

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
    result = {"kind": next(name for kind, name in KINDS if isinstance(error, kind)), "text": str(error)}
    if isinstance(error, e.ApiError):
        result |= {"status": error.status, "code": error.code, "traceId": error.trace_id, "body": error.body}
        result["retryAfter"] = error.retry_after
    return result


def open_client(scenario):
    options = {"api_key": scenario["apiKey"], "base_url": scenario["baseUrl"], "timeout": scenario["timeoutMs"] / 1000}
    retries = scenario.get("retries")
    options |= {"retry": RetryPolicy(max_retries=retries) if retries else RetryPolicy(base_delay=0.01)}
    options |= {"ssl_context": CONTEXT}
    if scenario["action"] in ("stream", "stream-closed"):
        return Protect.local(**options)
    if scenario["action"] == "stream-cloud":
        return Protect.cloud(console_id="AB12:34", **options)
    return SiteManager.cloud(**options)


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
    elif action == "devices":
        client.devices.list(host_ids=["a", "b&c"])
    elif action == "get":
        result["json"] = client.hosts.get(item).raw
    elif action == "query":
        site = models.IspMetricsQuerySite(host_id="h", site_id="s")
        client.isp_metrics.query("5m", body=models.IspMetricsQuery(sites=[site]))


task = json.load(sys.stdin)
CONTEXT = ssl.create_default_context(cafile=task["ca"])
CONTEXT.verify_flags &= ~ssl.VERIFY_X509_STRICT
results = {}
for scenario in task["scenarios"]:
    result = results[scenario["name"]] = {}
    try:
        with open_client(scenario) as client:
            result["debug"] = f"{client!r} {client._transport!r}"
            execute(client, scenario["action"], scenario.get("id"), result)
    except e.UnifiError as error:
        result["error"] = describe(error)
print(json.dumps(results))

import json
import sys

from unifi_unofficial_sdk.core.model import UnknownVariant, to_raw
from unifi_unofficial_sdk.torture.generated.models import Ipv4Rule, RulePage

result = {}
for name, raw in json.load(sys.stdin).items():
    page = RulePage.from_raw(raw)
    rule = page.data[0]
    kind = "Unknown" if isinstance(rule, UnknownVariant) else type(rule).__name__
    result[name] = {"kind": kind, "json": to_raw(RulePage(data=page.data))}
result["built"] = {"kind": "Ipv4Rule", "json": to_raw(Ipv4Rule(id="1", protocol_filter=["TCP"], note=None))}
print(json.dumps(result))

"""Small, general repairs applied to a copy of a contract. The raw contract is never changed.

Each rule says why it exists and when it can be deleted. `normalize` reports how often each rule
applied, so a rule that no longer matches anything is visible.
"""

import copy
import re
import tomllib
from collections.abc import Callable
from dataclasses import dataclass, field
from pathlib import Path

from .contract import METHODS, iter_operations
from .errors import NormalizeError
from .naming import camel, pascal

SCHEMAS = "#/components/schemas/"
DTO = re.compile(r"^Integration(.+)Dto$")  # Network's internal class names, such as IntegrationWifiDto


@dataclass(frozen=True)
class Patch:
    """Reviewed names for one service, from patches/<service>.toml."""

    schemas: dict[str, str] = field(default_factory=dict)
    types: dict[str, str] = field(default_factory=dict)
    operations: dict[str, str] = field(default_factory=dict)

    @classmethod
    def load(cls, root: Path, service: str) -> "Patch":
        path = root / "patches" / f"{service}.toml"
        return cls(**tomllib.loads(path.read_text())) if path.exists() else cls()


@dataclass(frozen=True)
class Rule:
    id: str
    reason: str
    remove_when: str
    apply: Callable[[dict, Patch], int]


@dataclass
class Normalized:
    doc: dict
    applied: dict[str, int]
    excluded: dict[tuple[str, str], str]


def _empty_license(doc: dict, _: Patch) -> int:
    if doc["info"].get("license") != {}:
        return 0
    del doc["info"]["license"]
    return 1


def _response_descriptions(doc: dict, _: Patch) -> int:
    count = 0
    for _method, _path, operation in iter_operations(doc):
        for response in operation.get("responses", {}).values():
            if "$ref" not in response and "description" not in response:
                response["description"] = "Response"
                count += 1
    return count


def _operation_ids(doc: dict, _: Patch) -> int:
    count, seen = 0, {}
    for method, path, operation in iter_operations(doc):
        if not operation.get("operationId"):
            operation["operationId"] = derive_operation_id(method, path)
            count += 1
        key = camel(operation["operationId"]).lower()
        if key in seen:
            raise NormalizeError(f"{method} {path}: operation name {operation['operationId']!r} repeats {seen[key]}")
        seen[key] = f"{method} {path}"
    return count


def derive_operation_id(method: str, path: str) -> str:
    parts = [part for part in path.split("/") if part and part != "v1"]
    text = " ".join(f"by {part[1:-1]}" if part.startswith("{") else part for part in parts)
    return camel(f"{method.lower()} {text}")


def _schema_names(doc: dict, patch: Patch) -> int:
    schemas = doc.get("components", {}).get("schemas", {})
    names = {name: patch.schemas.get(name) or pascal(DTO.sub(r"\1", name)) for name in schemas}
    owners: dict[str, str] = {}
    for name, new in sorted(names.items()):
        other = owners.setdefault(new.lower(), name)
        if other != name:
            raise NormalizeError(f"schemas {other!r} and {name!r} would both be named {new!r}; add a name to [schemas]")
    doc.get("components", {})["schemas"] = {names[name]: schema for name, schema in schemas.items()}

    def rewrite(node):
        if isinstance(node, dict):
            for key, value in node.items():
                if isinstance(value, str) and value.startswith(SCHEMAS):
                    node[key] = SCHEMAS + names[value.removeprefix(SCHEMAS)]
                elif key == "mapping" and isinstance(value, dict):
                    for tag, target in value.items():
                        value[tag] = SCHEMAS + names[target.removeprefix(SCHEMAS)]
                else:
                    rewrite(value)
        elif isinstance(node, list):
            for item in node:
                rewrite(item)

    rewrite(doc)
    return sum(name != new for name, new in names.items())


RULES = (
    Rule("empty-license", "Network publishes an empty license object.", "upstream names a license", _empty_license),
    Rule(
        "response-description",
        "OpenAPI requires a description on every response, and Protect omits one.",
        "every response has one",
        _response_descriptions,
    ),
    Rule(
        "operation-ids",
        "Protect and InnerSpace publish no operation IDs.",
        "every operation has an ID",
        _operation_ids,
    ),
    Rule(
        "schema-names",
        "Component names must be legal and must work as type names in every language.",
        "never; it also fixes the casing",
        _schema_names,
    ),
)


def normalize(service: str, raw: dict, patch: Patch) -> Normalized:
    doc = copy.deepcopy(raw)
    excluded = {}
    for method, path, _ in list(iter_operations(doc)):
        if "*" in path:
            excluded[method, path] = "wildcard proxy route; typed services reach the console through the connector"
    for method, path in excluded:
        del doc["paths"][path][method.lower()]
    doc["paths"] = {path: item for path, item in doc["paths"].items() if any(method in item for method in METHODS)}
    doc.setdefault("components", {}).setdefault("schemas", {})
    try:
        applied = {rule.id: rule.apply(doc, patch) for rule in RULES}
    except NormalizeError as error:
        raise NormalizeError(f"{service}: {error}") from None
    return Normalized(doc, applied, excluded)

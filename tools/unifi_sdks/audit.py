"""Measure the locked contracts, so documentation about them can be regenerated instead of remembered."""

import json
import warnings
from pathlib import Path

from .config import load_services
from .contract import Contract
from .index import Service
from .ir import build
from .lock import Lock
from .normalize import Patch, normalize


def count_key(node, key: str) -> int:
    if isinstance(node, dict):
        return (key in node) + sum(count_key(value, key) for value in node.values())
    return sum(count_key(value, key) for value in node) if isinstance(node, list) else 0


def validation_errors(doc: dict) -> list[str]:
    from openapi_spec_validator import OpenAPIV30SpecValidator, OpenAPIV31SpecValidator

    validator = OpenAPIV31SpecValidator if doc["openapi"].startswith("3.1") else OpenAPIV30SpecValidator
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        errors = validator(doc).iter_errors()
        return sorted({f"{'/'.join(map(str, error.absolute_path))}: {error.message[:120]}" for error in errors})


def audit(contract: Contract, title: str, patch: Patch, documented: Service | None) -> dict:
    operations = contract.operations()
    result = normalize(contract.service, contract.doc, patch)
    model = build(contract.service, title, result, patch)
    found = {(method, path) for method, path, _ in operations}
    return {
        "service": contract.service,
        "openapi": contract.doc["openapi"],
        "declared_version": contract.doc["info"].get("version"),
        "operations": len(operations),
        "missing_operation_ids": sum(not op.get("operationId") for *_, op in operations),
        "schemas": len(contract.doc.get("components", {}).get("schemas", {})),
        "discriminators": count_key(contract.doc, "discriminator"),
        "auth_declared": bool(contract.doc.get("components", {}).get("securitySchemes")),
        "servers": [server.get("url") for server in contract.doc.get("servers", [])],
        "rules_applied": result.applied,
        "excluded": [f"{method} {path}: {reason}" for method, path, reason in model.excluded],
        "types": len(model.types),
        "limitations": list(model.limitations),
        "only_in_contract": sorted(" ".join(item) for item in found - documented.operations) if documented else None,
        "only_in_index": sorted(" ".join(item) for item in documented.operations - found) if documented else None,
        "raw_validation_errors": validation_errors(contract.doc),
        "normalized_validation_errors": validation_errors(result.doc),
    }


def audit_all(root: Path, index: dict[str, Service] | None) -> list[dict]:
    lock, services = Lock(root), load_services(root)
    return [
        audit(
            lock.load(slug, "go")[1], services[slug].title, Patch.load(root, slug), index.get(slug) if index else None
        )
        for slug in sorted(lock.targets)
    ]


def to_json(report: list[dict]) -> str:
    return json.dumps(report, indent=2, ensure_ascii=False) + "\n"

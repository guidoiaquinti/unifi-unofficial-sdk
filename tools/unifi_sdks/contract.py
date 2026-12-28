"""Load and structurally validate an OpenAPI contract before anything else touches it."""

import hashlib
import json
import re
from collections.abc import Iterator
from dataclasses import dataclass
from graphlib import CycleError, TopologicalSorter
from typing import Any

from .errors import ContractError

METHODS = ("get", "put", "post", "delete", "options", "head", "patch", "trace")
MAX_DEPTH = 100
# Plain segments, {parameters} and *wildcards. Nothing that has a meaning in source code or in a URL, and no
# "." or ".." segment, which would leave the path prefix of a service.
SEGMENT = r"(?!\.{1,2}(?:/|$))(?:[A-Za-z0-9._~-]|\{[A-Za-z0-9_-]+\})+|\*[A-Za-z0-9_-]*"
PATH = re.compile(rf"(?:/(?:{SEGMENT}))+/?")


def sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def canonical(doc: Any) -> bytes:
    """Stable bytes for a document, so key order and whitespace never look like a change."""
    return json.dumps(doc, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode()


def resolve(doc: dict, ref: str) -> Any:
    if not ref.startswith("#/"):
        raise ContractError(f"external reference is not allowed: {ref}")
    node: Any = doc
    for part in ref[2:].split("/"):
        key = part.replace("~1", "/").replace("~0", "~")
        if not isinstance(node, dict) or key not in node:
            raise ContractError(f"reference does not resolve: {ref}")
        node = node[key]
    return node


@dataclass(frozen=True)
class Contract:
    service: str
    raw: bytes
    doc: dict

    @property
    def raw_sha256(self) -> str:
        return sha256(self.raw)

    @property
    def semantic_sha256(self) -> str:
        """The content without its formatting and version number. Most new versions change nothing else."""
        info = {name: value for name, value in self.doc["info"].items() if name != "version"}
        return sha256(canonical(self.doc | {"info": info}))

    def operations(self) -> list[tuple[str, str, dict]]:
        return list(iter_operations(self.doc))


def iter_operations(doc: dict) -> Iterator[tuple[str, str, dict]]:
    for path, item in doc["paths"].items():
        for method in METHODS:
            if method in item:
                yield method.upper(), path, item[method]


def _unique_keys(pairs):
    result = dict(pairs)
    if len(result) != len(pairs):
        raise ValueError("duplicate object key")
    return result


def parse_contract(service: str, raw: bytes) -> Contract:
    try:
        doc = json.loads(raw, object_pairs_hook=_unique_keys)
    except (ValueError, RecursionError) as error:
        raise ContractError(f"{service}: contract is not valid JSON: {error}") from error
    if not isinstance(doc, dict):
        raise ContractError(f"{service}: contract is not a JSON object")
    try:
        canonical(doc)
    except UnicodeEncodeError:
        raise ContractError(f"{service}: contract contains invalid Unicode") from None
    version = doc.get("openapi")
    if not isinstance(version, str) or not version.startswith(("3.0.", "3.1.")):
        raise ContractError(f"{service}: unsupported OpenAPI version {version!r}")
    if not isinstance(doc.get("info"), dict):
        raise ContractError(f"{service}: contract has no info object")
    paths = doc.get("paths")
    if not isinstance(paths, dict) or not paths:
        raise ContractError(f"{service}: contract has no paths")
    for path, item in paths.items():
        if not PATH.fullmatch(path) or not isinstance(item, dict):
            raise ContractError(f"{service}: invalid path entry {path!r}")
        for method in METHODS:
            if method in item and not isinstance(item[method], dict):
                raise ContractError(f"{service}: {method.upper()} {path} is not an object")
    _check_references(service, doc)
    contract = Contract(service, raw, doc)
    if not contract.operations():
        raise ContractError(f"{service}: contract has no operations")
    return contract


def _check_references(service: str, doc: dict) -> None:
    """Every reference must lead somewhere, and no schema may consist of itself, because reading it never ends.
    A schema may contain itself in a property. That is how a contract describes a tree."""
    stack: list[tuple[Any, int]] = [(doc, 0)]
    parts: dict[int, list[int]] = {}  # what each object consists of, by identity
    names: dict[int, str] = {}
    while stack:
        node, depth = stack.pop()
        if depth > MAX_DEPTH:
            raise ContractError(f"{service}: contract is nested more than {MAX_DEPTH} levels deep")
        if isinstance(node, dict):
            ref, whole = node.get("$ref"), node.get("allOf")
            parts[id(node)] = [id(part) for part in whole] if isinstance(whole, list) else []
            if isinstance(ref, str):
                try:
                    target = id(resolve(doc, ref))
                except ContractError as error:
                    raise ContractError(f"{service}: {error}") from None
                parts[id(node)].append(target)
                names[target] = ref
            stack.extend((value, depth + 1) for value in node.values())
        elif isinstance(node, list):
            stack.extend((value, depth + 1) for value in node)
    try:
        TopologicalSorter(parts).prepare()
    except CycleError as error:
        cycle = sorted({names[item] for item in error.args[1] if item in names})
        raise ContractError(f"{service}: a schema consists of itself: {', '.join(cycle)}") from None

"""Test cases derived from a contract: what each operation should send, and responses that use every field.

New endpoints and new union variants are therefore tested without anyone writing a test.
"""

from collections import defaultdict
from dataclasses import dataclass, field, replace
from typing import Any
from urllib.parse import quote

from .ir import Enum, ListOf, MapOf, Object, Operation, Param, Prim, Ref, Service, Type, Union

NUMBER = 90.42225290942383  # a fast but inexact JSON parser changes the last digit
SCALARS = {
    "string": "text é/?",
    "integer": 7,
    "number": NUMBER,
    "boolean": True,
    "any": {"nested": [1, None, "x", NUMBER]},
}
UNKNOWN = {"futureField": {"kept": [1, None]}}
MAX_CASES = 300
MAX_ITEMS = 25


@dataclass
class Case:
    service: str
    operation: str  # "group.name", with "#all" for the iterator
    method: str
    path: str
    query: list[tuple[str, str]]
    headers: dict[str, str]
    args: dict[str, Any]
    body: Any
    response: Any  # None for an empty response, "bytes" for a download
    expected: Any
    kind: str  # json, bytes, empty, stream
    upload: bool = False
    variants: set[tuple[str, str]] = field(default_factory=set)


class Sampler:
    """Build values that use every field. Unions prefer variants that were not used before."""

    def __init__(self, service: Service):
        self.types = {kind.name: kind for kind in service.types}
        self.turn: dict[str, int] = defaultdict(int)
        self.seen: set[tuple[str, str]] = set()
        self.known: dict[Type | None, set[tuple[str, str]]] = {}

    def value(self, kind: Type, depth: int = 0, name: str = "") -> Any:
        match kind:
            case Prim(prim):
                return SCALARS[prim]
            case ListOf(item, nullable):
                items = [self.value(item, depth + 1)] if depth < 12 else []
                while depth < 4 and len(items) < MAX_ITEMS and self.unions(item) - self.seen:
                    items.append(self.value(item, depth + 1))
                return [*items, None] if nullable and items and item != Prim("any") else items
            case MapOf(item):
                return {"some key": self.value(item, depth + 1)} if depth < 12 else {}
        target = self.types[kind.name]
        if isinstance(target, Enum):
            values = [*target.values, "A_FUTURE_VALUE"]
            self.turn[target.name] += 1
            return values[(self.turn[target.name] - 1) % len(values)]
        if isinstance(target, Union):
            tag, variant = self.choose(target)
            self.seen.add((target.name, tag))
            return self.object(self.types[variant], depth) | {target.tag: tag}
        return self.object(target, depth)

    def choose(self, union: Union) -> tuple[str, str]:
        """A variant not used yet, or one that leads to such a variant, or simply the next one."""
        for tag, variant in union.variants:
            if (union.name, tag) not in self.seen:
                return tag, variant
        for tag, variant in union.variants:
            if self.unions(Ref(variant)) - self.seen:
                return tag, variant
        self.turn[union.name] += 1
        return union.variants[self.turn[union.name] % len(union.variants)]

    def object(self, target: Object, depth: int) -> dict:
        result: dict[str, Any] = dict(UNKNOWN)
        for item in target.fields:
            if depth >= 12 and not item.required:
                continue
            result[item.wire] = item.const if item.const is not None else self.value(item.type, depth + 1)
        return result

    def unions(self, kind: Type | None) -> set[tuple[str, str]]:
        """Every union variant that a type can contain."""
        if kind in self.known:
            return self.known[kind]
        found: set[str] = set()
        pairs: set[tuple[str, str]] = set()

        def visit(kind: Type | None) -> None:
            match kind:
                case ListOf(item) | MapOf(item):
                    visit(item)
                case Ref(name) if name not in found:
                    found.add(name)
                    target = self.types[name]
                    if isinstance(target, Object):
                        for item in target.fields:
                            visit(item.type)
                    elif isinstance(target, Union):
                        pairs.update((name, tag) for tag, _ in target.variants)
                        for _, variant in target.variants:
                            visit(Ref(variant))

        visit(kind)
        self.known[kind] = pairs
        return pairs


def text(value: Any) -> str:
    return str(value).lower() if isinstance(value, bool) else str(value)


def argument(sampler: Sampler, param: Param) -> Any:
    value = sampler.value(param.type)
    if isinstance(value, dict):
        return "raw"
    if param.location == "header" and value == SCALARS["string"]:
        return "plain"
    return [*value, "second & last"] if isinstance(value, list) and isinstance(value[0], str) else value


def build_case(service: Service, op: Operation, sampler: Sampler) -> Case:
    before = set(sampler.seen)
    args = {param.wire: argument(sampler, param) for param in op.params}
    path = op.path
    query, headers = [], {}
    for param in op.params:
        value = args[param.wire]
        if param.location == "path":
            path = path.replace(f"{{{param.wire}}}", quote(text(value), safe=":"))
        elif param.location == "query":
            query += [(param.wire, text(item)) for item in (value if isinstance(value, list) else [value])]
        else:
            headers[param.wire] = text(value)
    upload = op.body == Prim("upload")
    body = sampler.value(op.body) if op.body and not upload else None
    kind = "json"
    if op.response is None:
        kind, response = "empty", None
    elif op.response == Prim("bytes"):
        kind, response = "bytes", None
    else:
        response = sampler.value(op.response)
        kind = "stream" if op.stream else "json"
    case = Case(
        service.slug,
        f"{op.group}.{op.name}",
        op.method,
        path,
        sorted(query),
        headers,
        args | ({"body": body} if body is not None else {}),
        body,
        response,
        response,
        kind,
        upload,
        sampler.seen - before,
    )
    return case


def iterator_case(op: Operation, case: Case) -> Case:
    """The same call through the iterator, with a response that is the only page."""
    page = dict(case.response)
    query = case.query
    if op.pagination and op.pagination.style == "token":
        page["nextToken"] = ""
        query = [pair for pair in query if pair[0] != "nextToken"]
    else:
        page["offset"] = 0
        if op.pagination and op.pagination.total:
            page[op.pagination.total] = len(page["data"])
        query = [(name, "0" if name == "offset" else value) for name, value in query]
    items = [item for item in page["data"] if item is not None]
    return replace(case, operation=case.operation + "#all", query=query, response=page, expected=items)


def largest_page_case(case: Case, largest: int) -> Case:
    """The same iteration when the caller does not choose a page size."""
    query = [(name, str(largest) if name == "limit" else value) for name, value in case.query]
    return replace(case, args=case.args | {"limit": None}, query=query)


def build_cases(service: Service) -> list[Case]:
    cases = []
    for op in service.operations:
        sampler = Sampler(service)
        wanted = sampler.unions(op.body) | sampler.unions(op.response)
        while True:
            case = build_case(service, op, sampler)
            cases.append(case)
            if op.pagination:
                cases.append(iterator_case(op, case))
                if op.pagination.largest:
                    cases.append(largest_page_case(cases[-1], op.pagination.largest))
            calls = sum(other.operation == case.operation for other in cases)
            if wanted <= sampler.seen or calls >= MAX_CASES:
                break
        if missing := wanted - sampler.seen:
            raise AssertionError(f"{service.slug} {op.method} {op.path}: variants without a test: {sorted(missing)}")
    return cases


__all__ = ["Case", "build_cases"]

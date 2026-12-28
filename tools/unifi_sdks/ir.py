"""The intermediate representation every emitter reads. All contract interpretation happens here."""

import re
from dataclasses import dataclass, field, is_dataclass, replace

from .contract import iter_operations, resolve
from .errors import NormalizeError
from .naming import pascal, singular, words
from .normalize import Normalized, Patch

ANNOTATIONS = {"description", "title", "example", "examples", "default", "deprecated", "readOnly", "writeOnly"}

# Path prefixes that every operation shares, so they add nothing to a name.
SCOPES = (("sites", "{siteId}"), ("mobility",), ("workspaces", "{workspaceID}"))
# Final path segments that are already verbs, such as POST /sirens/{id}/play.
VERBS = frozenset(
    "activate arm block disable disarm enable execute goto locate pause play query reset restart resume "
    "start stop test trigger unblock".split()
)


@dataclass(frozen=True)
class Prim:
    kind: str  # string, integer, number, boolean, any, bytes, upload


@dataclass(frozen=True)
class ListOf:
    item: "Type"
    nullable: bool = False


@dataclass(frozen=True)
class MapOf:
    value: "Type"
    nullable: bool = False


@dataclass(frozen=True)
class Ref:
    name: str


Type = Prim | ListOf | MapOf | Ref
ANY = Prim("any")


@dataclass(frozen=True)
class Field:
    wire: str
    type: Type
    required: bool
    nullable: bool
    doc: str = field(default="", compare=False)
    const: str | None = None


@dataclass(frozen=True)
class Object:
    name: str
    fields: tuple[Field, ...]
    doc: str = field(default="", compare=False)


@dataclass(frozen=True)
class Enum:
    name: str
    values: tuple[str, ...]
    doc: str = field(default="", compare=False)


@dataclass(frozen=True)
class Union:
    name: str
    tag: str
    variants: tuple[tuple[str, str], ...]  # (tag value, object name)
    doc: str = field(default="", compare=False)


@dataclass(frozen=True)
class Param:
    wire: str
    location: str  # path, query, header
    type: Type
    required: bool
    doc: str = field(default="", compare=False)


@dataclass(frozen=True)
class Pagination:
    style: str  # token, offset
    item: Type
    total: str | None = None  # the field that holds the number of matches
    # The most items per page, which iterators ask for. Comparisons leave it out, because callers do not see it.
    largest: int | None = field(default=None, compare=False)


@dataclass(frozen=True)
class Operation:
    id: str
    group: str
    name: str
    method: str
    path: str
    params: tuple[Param, ...]
    body: Type | None
    body_required: bool
    response: Type | None
    pagination: Pagination | None
    stream: bool = False  # a WebSocket whose messages have the response type
    doc: str = field(default="", compare=False)


@dataclass(frozen=True)
class Service:
    slug: str
    title: str
    version: str
    types: tuple[Object | Enum | Union, ...]
    operations: tuple[Operation, ...]
    limitations: tuple[str, ...]
    excluded: tuple[tuple[str, str, str], ...]
    stale: tuple[str, ...] = ()  # reviewed names that no longer match anything


def clean_text(text: object) -> str:
    """One line of printable text. Control and bidirectional characters are removed. Emitters still escape it."""
    line = " ".join(str(text or "").split())
    return "".join(char for char in line if char.isprintable() and not 0x202A <= ord(char) <= 0x2069)


def check_text(node: object, path: str = "") -> None:
    """Refuse upstream text that could end a string, a comment or a line in generated code.

    Every emitter escapes what it writes. This is a second, independent barrier, because packages are published
    without a review. It covers everything in the model except `doc`, which `clean_text` already cleaned."""
    if is_dataclass(node):
        for name, value in vars(node).items():
            if name not in ("doc", "limitations", "excluded", "stale"):
                check_text(value, name)
    elif isinstance(node, tuple):
        for item in node:
            check_text(item, path)
    elif isinstance(node, str) and (not node.isprintable() or set(node) & set('"`\\')):
        raise NormalizeError(f"unsafe characters in {path}: {node!r}")


def is_null(schema: dict) -> bool:
    return schema.get("type") == "null"


def matches(pattern: str, key: str) -> bool:
    """Whether a reviewed key matches. "*" stands for any part of one path segment."""
    return re.fullmatch(re.escape(pattern).replace(r"\*", r"[^.\[{]*"), key) is not None


class Builder:
    def __init__(self, normalized: Normalized, patch: Patch, *, descriptions: bool, streams: str):
        self.streams = streams
        self.doc = normalized.doc
        self.patch = patch
        self.descriptions = descriptions
        self.types: dict[str, Object | Enum | Union] = {}
        self.tags: dict[str, dict[str, set[str]]] = {}
        self.limitations: list[str] = []
        self.used_names: set[str] = set()
        self.active: list[str] = []
        self.known: dict[str, tuple[Type, bool]] = {}  # finished schemas, so that each is read once
        self.widened: set[str] = set()
        self.bases: dict[str, str] = {}

    def concerns(self, limitation: str, used: set[str]) -> bool:
        """Whether a limitation is about something that operations use."""
        root = limitation.split(":")[0].split(".")[0].removesuffix("[]")
        return root not in self.widened and (self.bases.get(root) not in self.types or self.bases[root] in used)

    def text(self, schema: dict, key: str = "description") -> str:
        return clean_text(schema.get(key)) if self.descriptions else ""

    # Types

    def type_of(self, schema: dict, key: str) -> tuple[Type, bool]:
        """Return a type and whether null is allowed. `key` locates the schema and names inline types."""
        if ref := schema.get("$ref"):
            name = ref.rsplit("/", 1)[1]
            if name in self.active:
                return Ref(name), False
            if name not in self.known:
                self.known[name] = self.type_of(resolve(self.doc, ref), name)
            return self.known[name]
        nullable = bool(schema.get("nullable")) or None in schema.get("enum", [])
        kind = schema.get("type")
        if isinstance(kind, list):
            nullable |= "null" in kind
            kinds = [item for item in kind if item != "null"]
            kind = kinds[0] if len(kinds) == 1 else None

        choices = schema.get("oneOf") or schema.get("anyOf")
        if choices:
            nullable |= any(is_null(choice) for choice in choices)
            choices = [choice for choice in choices if not is_null(choice)]
            if len(choices) == 1 and not schema.get("properties"):
                inner, inner_nullable = self.type_of(choices[0], key)
                return inner, nullable or inner_nullable
            return self.union(schema, choices, key), nullable
        if schema.get("discriminator", {}).get("mapping"):
            return self.union(schema, [], key), nullable
        if "allOf" in schema:
            parts = [part for part in schema["allOf"] if set(part) - ANNOTATIONS]
            if len(parts) == 1 and not schema.get("properties") and not self.is_variant(schema, parts[0]):
                inner, inner_nullable = self.type_of(parts[0], key)
                return inner, nullable or inner_nullable
            if all(self.is_object(part) for part in parts):
                return self.object(schema, key), nullable
            inner, inner_nullable = self.type_of(parts[0], key)
            return inner, nullable or inner_nullable

        values = [value for value in schema.get("enum", []) if value is not None]
        if values and all(isinstance(value, str) for value in values):
            return self.add(Enum(self.name(key), tuple(dict.fromkeys(values)), self.text(schema)), key), nullable
        if isinstance(schema.get("const"), str):
            return Prim("string"), nullable
        if schema.get("properties"):
            return self.object(schema, key), nullable
        if kind == "object":
            extra = schema.get("additionalProperties")
            if isinstance(extra, dict) and extra:
                return MapOf(*self.type_of(extra, key + "{}")), nullable
            return MapOf(ANY), nullable
        if kind == "array":
            return ListOf(*self.type_of(schema.get("items") or {}, key + "[]")), nullable
        if kind == "string":
            return Prim("bytes" if schema.get("format") == "binary" else "string"), nullable
        if kind in ("integer", "number", "boolean"):
            return Prim(kind), nullable
        return ANY, True

    def is_variant(self, schema: dict, parent: dict) -> bool:
        """Whether a schema is one of its parent's variants. Then it is a type of its own, even if it adds no fields."""
        mapping = self.resolved(parent).get("discriminator", {}).get("mapping") or {}
        return any(self.resolved({"$ref": ref}) is schema for ref in mapping.values())

    def is_object(self, schema: dict) -> bool:
        schema = self.resolved(schema)
        return bool(schema.get("properties") or schema.get("allOf") or schema.get("type") == "object")

    def fields_of(self, schema: dict) -> tuple[dict[str, tuple[dict, str]], set[str]]:
        """Merge allOf. Returns property schemas with the key each was defined under, and required names."""
        merged: dict[str, tuple[dict, str]] = {}
        required = set(schema.get("required", []))
        for part in schema.get("allOf", []):
            owner = ""
            if "$ref" in part:
                owner = part["$ref"].rsplit("/", 1)[1]
                part = resolve(self.doc, part["$ref"])
            inner, inner_required = self.fields_of(part)
            merged |= {wire: (item, origin or owner) for wire, (item, origin) in inner.items()}
            required |= inner_required
        merged |= {wire: (item, "") for wire, item in schema.get("properties", {}).items()}
        return merged, required

    def object(self, schema: dict, key: str) -> Ref:
        name = self.name(key)
        if name in self.active:
            return Ref(name)
        self.active.append(name)
        merged, required = self.fields_of(schema)
        fields = []
        for wire, (item, origin) in sorted(merged.items()):
            kind, nullable = self.type_of(item, f"{origin or key}.{wire}")
            constant = self.resolved(item).get("const")
            constant = constant if isinstance(constant, str) else None
            fields.append(Field(wire, kind, wire in required, nullable, self.text(item), constant))
        self.active.pop()
        return self.add(Object(name, tuple(fields), self.text(schema)), key)

    def union(self, schema: dict, choices: list[dict], key: str) -> Type:
        """A discriminated union when one property selects the type, otherwise the closest type that loses nothing."""
        name = self.name(key)
        if name in self.active:
            return Ref(name)
        choices = self.flatten(choices)
        tag = schema.get("discriminator", {}).get("propertyName")
        mapping = schema.get("discriminator", {}).get("mapping") or {}
        targets = {value: {"$ref": ref} for value, ref in mapping.items()}
        if not mapping:
            tag, targets = self.infer_tag(choices)
        if not tag:
            if all(self.is_object(choice) for choice in choices):
                self.limitations.append(f"{key}: variants cannot be told apart, so they share one type")
                return self.object(self.merge(choices) | {"description": schema.get("description")}, key)
            kinds = {self.simple(choice) for choice in choices}
            if len(kinds) == 1 and None not in kinds:
                return Prim(kinds.pop())
            self.limitations.append(f"{key}: mixed types are exposed as raw JSON")
            return ANY
        self.active.append(name)
        variants = []
        for value, target in sorted(targets.items()):
            kind, _ = self.type_of(target, f"{key}.{value}")
            if not isinstance(kind, Ref) or not isinstance(self.types.get(kind.name), Object):
                raise NormalizeError(f"{key}: variant {value!r} is not an object")
            self.tags.setdefault(kind.name, {}).setdefault(tag, set()).add(value)
            variants.append((value, kind.name))
        self.active.pop()
        return self.add(Union(name, tag, tuple(variants), self.text(schema)), key)

    def resolved(self, schema: dict) -> dict:
        while "$ref" in schema:
            schema = resolve(self.doc, schema["$ref"])
        return schema

    def flatten(self, choices: list[dict]) -> list[dict]:
        """Replace unions inside a union by their choices."""
        result = []
        for choice in choices:
            target = self.resolved(choice)
            inner = target.get("oneOf") or target.get("anyOf")
            result += self.flatten(inner) if inner else [choice]
        return result

    def simple(self, schema: dict) -> str | None:
        kind = self.resolved(schema).get("type")
        return kind if kind in ("string", "integer", "number", "boolean") else None

    def merge(self, choices: list[dict]) -> dict:
        """One object schema that accepts every choice. A property whose type varies becomes a wider type."""
        parts = [self.fields_of(self.resolved(choice)) for choice in choices]
        properties = {}
        for wire in sorted({wire for fields, _ in parts for wire in fields}):
            schemas = [fields[wire][0] for fields, _ in parts if wire in fields]
            kinds = {self.simple(schema) for schema in schemas}
            if all(schema == schemas[0] for schema in schemas):
                properties[wire] = schemas[0]
            elif None not in kinds and (len(kinds) == 1 or kinds == {"integer", "number"}):
                properties[wire] = {"type": "number" if "number" in kinds else kinds.pop()}
            else:
                properties[wire] = {}
        return {
            "type": "object",
            "properties": properties,
            "required": sorted(set.intersection(*(r for _, r in parts))),
        }

    def infer_tag(self, choices: list[dict]) -> tuple[str | None, dict[str, dict]]:
        """Find a property that is a different constant string in every choice."""
        options = []
        for choice in choices:
            if not self.is_object(choice):
                return None, {}
            constants = {}
            for wire, (item, _) in self.fields_of(self.resolved(choice))[0].items():
                item = self.resolved(item)
                values = [item["const"]] if "const" in item else item.get("enum", [])
                if len(values) == 1 and isinstance(values[0], str):
                    constants[wire] = values[0]
            options.append(constants)
        for wire in sorted(set.intersection(*(set(option) for option in options))) if options else []:
            values = [option[wire] for option in options]
            if len(set(values)) == len(values):
                return wire, dict(zip(values, choices, strict=True))
        return None, {}

    def name(self, key: str) -> str:
        """Reviewed name, or the nearest named parent plus the rest of the key: Host + ".tags[]" is HostTag."""
        if key in self.bases:
            return self.bases[key]
        pattern = next((pattern for pattern in self.patch.types if matches(pattern, key)), None)
        if pattern:
            self.used_names.add(pattern)
            name = self.patch.types[pattern]
        else:
            parents = [k for k in self.bases if key.startswith(k) and key[len(k) :][:1] in (".", "[", "{")]
            parent = max(parents, key=len, default="")
            rest = [part for part in re.split(r"\.", key[len(parent) :]) if part]
            text = ""
            for part in rest:
                plain = part.replace("[]", "").replace("{}", "")
                parts = words(plain) if plain else ("item",)
                if part.endswith("[]"):
                    parts = (*parts[:-1], singular(parts[-1]))
                text += pascal(" ".join(parts)) + ("Value" if part.endswith("{}") else "")
            name = self.bases.get(parent, "") + text
        self.bases[key] = name
        return name

    def add(self, new: Object | Enum | Union, key: str) -> Ref:
        old = self.types.setdefault(new.name, new)
        if old != new:
            raise NormalizeError(f"{key}: type name {new.name!r} is already used by a different schema")
        return Ref(new.name)

    # Operations

    def operation(self, method: str, path: str, item: dict, operation: dict) -> Operation:
        op_id = operation["operationId"]
        params, largest = [], None
        for param in [*item.get("parameters", []), *operation.get("parameters", [])]:
            param = resolve(self.doc, param["$ref"]) if "$ref" in param else param
            kind, _ = self.type_of(self.one_or_many(param.get("schema", {})), f"{op_id}.{param['name']}")
            if isinstance(kind, MapOf) or (isinstance(kind, Ref) and not isinstance(self.types.get(kind.name), Enum)):
                self.limitations.append(
                    f"{method} {path}: parameter {param['name']!r} is typed as an object but sent as text"
                )
                kind = Prim("string")
            required = bool(param.get("required")) or param["in"] == "path"
            if param["name"] == "limit" and kind == Prim("integer") and not required:
                largest = self.resolved(param["schema"]).get("maximum")
            params.append(Param(param["name"], param["in"], kind, required, self.text(param)))
        if {p.wire for p in params if p.location == "path"} != set(re.findall(r"\{([^}]+)\}", path)):
            raise NormalizeError(f"{method} {path}: path parameters do not match the path")

        response = self.response(op_id, operation)
        group, name = self.operation_name(method, path, response)
        body = None
        request = operation.get("requestBody") or {}
        if content := request.get("content"):
            media = content.get("application/json")
            if "multipart/form-data" in content:
                body = Prim("upload")
                self.limitations.append(
                    f"{method} {path}: the contract does not name the form field, so 'file' is used"
                )
            elif media is None:
                body = Prim("bytes")
            else:
                key = f"{op_id}.request"
                if not any(matches(pattern, key) for pattern in self.patch.types):
                    self.bases[key] = f"{pascal(group)}{pascal(name)}Request"
                body = self.type_of(media.get("schema", {}), key)[0]
        return Operation(
            op_id,
            group,
            name,
            method,
            path,
            tuple(sorted(params, key=lambda p: (p.location != "path", not p.required, p.wire))),
            body,
            bool(request.get("required")),
            response,
            self.pagination(params, response, largest),
            path.startswith(self.streams) if self.streams else False,
            self.text(operation, "summary"),
        )

    def one_or_many(self, schema: dict) -> dict:
        """A parameter that takes one value or a list of them is a list, since a list covers both."""
        choices = [self.resolved(choice) for choice in self.resolved(schema).get("anyOf", [])]
        lists = [choice for choice in choices if choice.get("type") == "array"]
        if len(choices) != 2 or len(lists) != 1:
            return schema
        self.widened.add(schema.get("$ref", "").rsplit("/", 1)[-1])
        return lists[0]

    def response(self, op_id: str, operation: dict) -> Type | None:
        for status, response in sorted(operation.get("responses", {}).items()):
            if status.startswith("2"):
                response = resolve(self.doc, response["$ref"]) if "$ref" in response else response
                content = response.get("content") or {}
                if "application/json" in content:
                    return self.type_of(content["application/json"].get("schema", {}), f"{op_id}.response")[0]
                return Prim("bytes") if content else None
        return None

    def pagination(self, params: list[Param], response: Type | None, largest: object) -> Pagination | None:
        page = self.types.get(response.name) if isinstance(response, Ref) else None
        if not isinstance(page, Object):
            return None
        fields = {item.wire: item.type for item in page.fields}
        query = {param.wire for param in params if param.location == "query"}
        if not isinstance(fields.get("data"), ListOf):
            return None
        if "nextToken" in query and "nextToken" in fields:
            return Pagination("token", fields["data"].item)
        if "offset" in query and "offset" in fields:
            total = next((name for name in ("totalCount", "total") if name in fields), None)
            # The number becomes source code, so nothing else may pass.
            usable = type(largest) is int and largest > 0
            return Pagination("offset", fields["data"].item, total, largest if usable else None)
        return None

    def operation_name(self, method: str, path: str, response: Type | None) -> tuple[str, str]:
        """Derive "group" and "name" from the path, so new endpoints get predictable names without review."""
        if override := self.patch.operations.get(f"{method} {path}"):
            self.used_names.add(f"{method} {path}")
            group, name = override.split(".")
            return group, name
        parts = [part for part in path.split("/") if part and part != "v1"]
        for scope in SCOPES:
            if tuple(parts[: len(scope)]) == scope and len(parts) > len(scope):
                parts = parts[len(scope) :]
        single = parts[-1].startswith("{")
        # "vouchers/{id}" is one voucher, while plain "vouchers" is all of them.
        followed = zip(parts, [*parts[1:], ""], strict=True)
        group, *rest = [
            singular_name(part) if after.startswith("{") and index else part
            for index, (part, after) in enumerate(followed)
            if not part.startswith("{")
        ]
        if method == "POST" and rest and words(rest[-1])[0] in VERBS:
            return group, " ".join(rest)
        page = self.types.get(response.name) if isinstance(response, Ref) else None
        many = isinstance(response, ListOf) or (
            isinstance(page, Object) and any(f.wire == "data" and isinstance(f.type, ListOf) for f in page.fields)
        )
        if method == "POST" and rest:
            rest[-1] = singular_name(rest[-1])
        verb = {"GET": "list" if many and not single else "get", "POST": "create", "PUT": "update"}
        return group, " ".join([verb.get(method, method.lower()), *rest])


def singular_name(text: str) -> str:
    *first, last = words(text)
    return " ".join([*first, singular(last)])


def reachable(types: dict[str, Object | Enum | Union], operations: list[Operation]) -> set[str]:
    """Names of the types that operations use, directly or through other types."""
    found: set[str] = set()

    def visit(kind: Type | None) -> None:
        match kind:
            case ListOf(item) | MapOf(item):
                visit(item)
            case Ref(name) if name not in found:
                found.add(name)
                target = types[name]
                if isinstance(target, Object):
                    for f in target.fields:
                        visit(f.type)
                elif isinstance(target, Union):
                    for _, variant in target.variants:
                        visit(Ref(variant))

    for op in operations:
        for kind in (op.body, op.response, *(p.type for p in op.params)):
            visit(kind)
    return found


def build(
    slug: str,
    title: str,
    normalized: Normalized,
    patch: Patch,
    *,
    version: str = "",
    descriptions: bool = False,
    streams: str = "",
) -> Service:
    """Build the model of one service. Operations whose path starts with `streams` are WebSockets."""
    builder = Builder(normalized, patch, descriptions=descriptions, streams=streams)
    operations = []
    try:
        for name in sorted(normalized.doc["components"]["schemas"]):
            builder.type_of({"$ref": f"#/components/schemas/{name}"}, name)
        for method, path, operation in sorted(iter_operations(normalized.doc), key=lambda item: (item[1], item[0])):
            operations.append(builder.operation(method, path, normalized.doc["paths"][path], operation))
        seen: dict[tuple, str] = {}
        for op in operations:
            key = (words(op.group), words(op.name))
            if key in seen:
                raise NormalizeError(f"{op.method} {op.path}: method name {op.group}.{op.name} repeats {seen[key]}")
            seen[key] = f"{op.method} {op.path}"
    except NormalizeError as error:
        raise NormalizeError(f"{slug}: {error}") from None

    types = []
    used = reachable(builder.types, operations)
    for name, kind in sorted((name, kind) for name, kind in builder.types.items() if name in used):
        if isinstance(kind, Object):
            tags = {wire: next(iter(values)) for wire, values in builder.tags.get(name, {}).items() if len(values) == 1}
            kind = replace(kind, fields=tuple(replace(f, const=tags.get(f.wire, f.const)) for f in kind.fields))
        types.append(kind)
    service = Service(
        slug,
        title,
        version or str(normalized.doc["info"].get("version", "")),
        tuple(types),
        tuple(operations),
        tuple(sorted({text for text in builder.limitations if builder.concerns(text, used)})),
        tuple(sorted((method, path, reason) for (method, path), reason in normalized.excluded.items())),
        tuple(sorted((set(patch.types) | set(patch.operations)) - builder.used_names)),
    )
    try:
        check_text(service)
    except NormalizeError as error:
        raise NormalizeError(f"{slug}: {error}") from None
    return service

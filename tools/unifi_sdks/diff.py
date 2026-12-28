"""Classify the difference between two contracts of one service.

The comparison uses the models that the generator reads, because they hold everything that reaches a
client. When an operation changed and its models show no difference, the change counts as breaking, unless the
operation only receives more than before.
"""

from dataclasses import replace

from .contract import iter_operations, resolve
from .ir import ANNOTATIONS, Enum, Object, Operation, Service, Union, reachable
from .policy import Change, code

# Limits that a server enforces. They do not appear in a client's public API.
LIMITS = frozenset(
    "exclusiveMaximum exclusiveMinimum format maxItems maxLength maximum maxProperties minItems minLength minimum "
    "minProperties multipleOf pattern uniqueItems".split()
)
TEXT = ANNOTATIONS | {"summary", "externalDocs", "tags", "operationId"}


def compare(old: Service, new: Service, old_doc: dict, new_doc: dict) -> list[Change]:
    """`old_doc` and `new_doc` are the normalized documents that the models were built from."""
    changes: list[Change] = []
    touched: set[str] = set()  # the names of types and operations that a listed change explains

    def note(severity: str, where: str, text: str) -> None:
        touched.add(where)
        changes.append(Change(severity, text))

    before, after = ({key(op): op for op in service.operations} for service in (old, new))
    for name in sorted(set(before) | set(after)):
        if name not in after:
            note("breaking", name, f"Removed `{before[name].group}.{before[name].name}` ({code(name)})")
        elif name not in before:
            note("added", name, f"Added `{after[name].group}.{after[name].name}` ({code(name)})")
        else:
            for severity, text in operation_changes(before[name], after[name]):
                note(severity, name, f"`{after[name].group}.{after[name].name}`: {text}")

    types = [{kind.name: kind for kind in service.types} for service in (old, new)]
    sent = [
        reachable(found, [replace(op, response=None) for op in service.operations])
        for found, service in zip(types, (old, new), strict=True)
    ]
    for name in sorted(set(types[0]) | set(types[1])):
        if name not in types[1]:
            note("breaking", name, f"Removed type `{name}`")
        elif name not in types[0]:
            note("added", name, f"Added type `{name}`")
        else:
            for severity, text in type_changes(types[0][name], types[1][name], request=name in sent[1]):
                note(severity, name, f"`{name}`{text}")

    changes += unexplained(new, types[1], touched, old_doc, new_doc)
    return changes


def key(op: Operation) -> str:
    return f"{op.method} {op.path}"


def operation_changes(old: Operation, new: Operation):
    if (old.group, old.name) != (new.group, new.name):
        yield "breaking", f"renamed from `{old.group}.{old.name}`"
    before, after = ({(p.location, p.wire): p for p in op.params} for op in (old, new))
    for where in sorted(set(before) | set(after)):
        label = f"{where[0]} parameter {code(where[1])}"
        if where not in after:
            yield "breaking", f"removed {label}"
        elif where not in before:
            yield ("breaking", f"new required {label}") if after[where].required else ("added", f"new {label}")
        elif before[where].type != after[where].type:
            yield "breaking", f"changed the type of {label}"
        elif before[where].required != after[where].required:
            required = after[where].required
            yield ("breaking" if required else "added"), f"{label} is {'now' if required else 'no longer'} required"
    if old.body != new.body:
        yield "breaking", "changed the request body"
    elif old.body_required != new.body_required:
        required = new.body_required
        yield (
            ("breaking" if required else "added"),
            f"the request body is {'now' if required else 'no longer'} required",
        )
    if old.response != new.response:
        yield "breaking", "changed the response type"
    if old.stream != new.stream:
        yield "breaking", "changed between a request and a subscription"
    if old.pagination != new.pagination:
        yield ("breaking" if old.pagination else "added"), "changed how pages are requested"


def type_changes(old, new, *, request: bool):
    if type(old) is not type(new):
        yield "breaking", " is a different kind of type"
    elif isinstance(new, Object):
        before, after = ({f.wire: f for f in kind.fields} for kind in (old, new))
        for wire in sorted(set(before) | set(after)):
            if wire not in after:
                yield "breaking", f": removed field {code(wire)}"
            elif wire not in before:
                required = request and after[wire].required
                yield (
                    ("breaking", f": new required field {code(wire)}")
                    if required
                    else ("added", f": new field {code(wire)}")
                )
            elif before[wire] != after[wire]:
                yield "breaking", f": changed field {code(wire)}"
    elif isinstance(new, Enum):
        for value in sorted(set(old.values) ^ set(new.values)):
            removed = value in old.values
            yield ("breaking" if removed else "added"), f": {'removed' if removed else 'new'} value {code(value)}"
    elif isinstance(new, Union):
        if old.tag != new.tag:
            yield "breaking", ": variants are told apart by a different field"
        for tag, name in sorted(set(old.variants) ^ set(new.variants)):
            removed = (tag, name) in old.variants
            yield (
                ("breaking" if removed else "added"),
                f": {'removed' if removed else 'new'} variant {code(tag)} (`{name}`)",
            )


# Changes the models do not show


def shape(node, ignored: frozenset[str] | set[str], *, names: bool = False):
    """A copy without the ignored keywords. `names` marks a map from property names, whose keys are data."""
    if isinstance(node, dict):
        return {
            name: shape(value, ignored, names=not names and name in ("properties", "patternProperties"))
            for name, value in node.items()
            if names or name not in ignored
        }
    if isinstance(node, list):
        return [shape(item, ignored) for item in node]
    return node


def closure(doc: dict, node) -> dict:
    """Every schema that a node refers to, directly or through other schemas."""
    found: dict = {}
    stack = [node]
    while stack:
        item = stack.pop()
        if isinstance(item, dict):
            ref = item.get("$ref")
            if isinstance(ref, str) and ref not in found:
                found[ref] = resolve(doc, ref)
                stack.append(found[ref])
            for target in (item.get("discriminator") or {}).get("mapping", {}).values():
                if target not in found:
                    found[target] = resolve(doc, target)
                    stack.append(found[target])
            stack.extend(item.values())
        elif isinstance(item, list):
            stack.extend(item)
    return found


def without_errors(operation: dict) -> dict:
    responses = {status: body for status, body in operation.get("responses", {}).items() if status.startswith("2")}
    return operation | {"responses": responses}


def grows(old: dict, new: dict) -> bool:
    return all(name in new and only_adds(old[name], new[name]) for name in old)


def only_adds(old, new) -> bool:
    """Whether received data that follows the schema `new` still has everything that `old` promised."""
    if not isinstance(old, dict) or not isinstance(new, dict):
        return old == new
    names = old.keys() | new.keys()
    return all(old.get(name) == new.get(name) or keyword_adds(name, old.get(name), new.get(name)) for name in names)


def keyword_adds(keyword: str, old, new) -> bool:
    """The same for one keyword that changed. None means that it is missing. Every other keyword must not change."""
    match keyword:
        case "properties":
            return grows(old or {}, new or {})
        case "required":
            return set(old or ()) <= set(new or ())
        case "enum":
            return bool(old and new) and all(value in new for value in old)
        case "additionalProperties":  # without this keyword, more fields are allowed too
            return (old in (None, True) and new in (None, True)) or only_adds(old, new)
        case "items" | "schema":
            return only_adds(old, new)
        case "oneOf" | "anyOf" | "allOf":
            return bool(old and new) and len(old) == len(new) and all(map(only_adds, old, new))
        case "content":
            return bool(old and new) and old.keys() == new.keys() and grows(old, new)
    return False


def receives_more(old: tuple[dict, dict], new: tuple[dict, dict]) -> bool:
    """Whether an operation sends exactly what it sent before, and only adds to what it receives. Both arguments
    hold an operation and its document."""
    pairs = (old, new)
    sent = [({name: value for name, value in op.items() if name != "responses"}, doc) for op, doc in pairs]
    if differs([(node, closure(doc, node)) for node, doc in sent], TEXT | LIMITS):
        return False
    received = [(op["responses"], closure(doc, op["responses"])) for op, doc in pairs]
    (before, before_types), (after, after_types) = shape([list(pair) for pair in received], TEXT | LIMITS)
    return before.keys() == after.keys() and grows(before, after) and grows(before_types, after_types)


def unexplained(service: Service, types: dict, touched: set[str], old_doc: dict, new_doc: dict) -> list[Change]:
    docs = [{f"{method} {path}": op for method, path, op in iter_operations(doc)} for doc in (old_doc, new_doc)]
    changes = []
    for op in service.operations:
        name = key(op)
        if name not in docs[0] or name in touched or reachable(types, [op]) & touched:
            continue
        pairs = [(without_errors(found[name]), doc) for found, doc in zip(docs, (old_doc, new_doc), strict=True)]
        full = [(node, closure(doc, node)) for node, doc in pairs]
        if differs(full, TEXT | LIMITS):
            severity, text = "breaking", "changed in a way the tools cannot classify"
            if receives_more(*pairs):
                severity, text = "added", "the received data has new fields or values"
            changes.append(Change(severity, f"`{op.group}.{op.name}`: {text}"))
        elif differs(full, TEXT):
            changes.append(Change("fix", f"`{op.group}.{op.name}`: changed validation limits"))
    for name in ("servers", "security"):
        if old_doc.get(name) != new_doc.get(name):
            changes.append(Change("breaking", f"The contract changed its `{name}` section"))
    schemes = [doc.get("components", {}).get("securitySchemes") for doc in (old_doc, new_doc)]
    if schemes[0] != schemes[1]:
        changes.append(Change("breaking", "The contract changed its authentication section"))
    if not changes and not touched and old_doc != new_doc:
        changes.append(Change("fix", "Updated upstream documentation"))
    return changes


def differs(pair, ignored) -> bool:
    return shape(list(pair[0]), ignored) != shape(list(pair[1]), ignored)

import json
import keyword

from ..ir import Enum, ListOf, MapOf, Object, Operation, Param, Prim, Ref, Service, Type, Union
from ..naming import unique
from .common import groups, header, pascal, snake, summary, template

PRIMS = {
    "string": "str",
    "integer": "int",
    "number": "float",
    "boolean": "bool",
    "any": "Any",
    "bytes": "Download",
    "upload": "Upload",
}
RESERVED = {"self", "raw", "from_raw"}


def literal(text: str) -> str:
    return json.dumps(text)


def in_fstring(text: str) -> str:
    return literal(text)[1:-1].replace("{", "{{").replace("}", "}}")


def ident(text: str) -> str:
    name = snake(text)
    return name + "_" if keyword.iskeyword(name) or name in RESERVED else name


def doc(text: str, indent: str) -> str:
    safe = text.replace("\\", "\\\\").replace('"', '\\"')
    return f'{indent}"""{safe}"""\n'


class Emitter:
    def __init__(self, service: Service):
        self.service = service
        self.kinds = {kind.name: kind for kind in service.types}

    def hint(self, kind: Type, *, sequence: str = "list") -> str:
        match kind:
            case Prim(name):
                return PRIMS[name]
            case ListOf(item, nullable):
                return f"{sequence}[{self.hint(item, sequence=sequence)}{' | None' if nullable else ''}]"
            case MapOf(value, nullable):
                return f"dict[str, {self.hint(value, sequence=sequence)}{' | None' if nullable else ''}]"
            case Ref(name):
                return f"{name} | str" if isinstance(self.kinds[name], Enum) else name
        raise AssertionError(kind)

    def decoder(self, kind: Type) -> str | None:
        """Expression for a function that wraps raw JSON, or None when the raw value is already right."""
        match kind:
            case ListOf(item) | MapOf(item):
                inner = self.decoder(item)
                return inner and f"{'list_of' if isinstance(kind, ListOf) else 'map_of'}({inner})"
            case Ref(name):
                target = self.kinds[name]
                if isinstance(target, Enum):
                    return f"open_enum({name})"
                return f"decode_{snake(name)}" if isinstance(target, Union) else f"{name}.from_raw"
        return None

    def object(self, kind: Object) -> str:
        names = unique([f.wire for f in kind.fields], ident)
        out = (
            f"class {kind.name}(Model):\n"
            + doc(kind.doc or f"{kind.name} object.", "    ")
            + "\n    __slots__ = ()\n\n"
        )
        if kind.fields:
            ordered = sorted(kind.fields, key=lambda f: not (f.required and f.const is None))
            out += "    def __init__(\n        self,\n        *,\n"
            for f in ordered:
                hint = self.hint(f.type) + (" | None" if f.nullable and f.type != Prim("any") else "")
                if f.const is not None:
                    out += f"        {names[f.wire]}: {hint} = {literal(f.const)},\n"
                elif f.required:
                    out += f"        {names[f.wire]}: {hint},\n"
                else:
                    out += f"        {names[f.wire]}: {hint} | Unset = UNSET,\n"
            out += "    ) -> None:\n        super().__init__(\n            {\n"
            for f in kind.fields:
                out += f"                {literal(f.wire)}: {names[f.wire]},\n"
            out += "            }\n        )\n"
        for f in kind.fields:
            hint = self.hint(f.type)
            if (f.nullable or not f.required) and f.type != Prim("any"):
                hint += " | None"
            decoder = self.decoder(f.type)
            getter = "_required" if f.required else "_optional"
            out += f"\n    @property\n    def {names[f.wire]}(self) -> {hint}:\n"
            if f.doc:
                out += doc(f.doc, "        ")
            out += f"        return self.{getter}({literal(f.wire)}{f', {decoder}' if decoder else ''})\n"
        return out

    def models(self) -> str:
        out = f"# {header(self.service)}\n"
        out += "from __future__ import annotations\n\nfrom enum import Enum\nfrom typing import Any, Union\n\n"
        out += "from ...core import Download, Model, UnknownVariant\n"
        out += "from ...core.model import UNSET, Unset, decode_variant, list_of, map_of, open_enum\n\n"
        out += f"API_VERSION = {literal(self.service.version)}\n"
        aliases = ""
        for kind in self.service.types:
            out += "\n\n"
            if isinstance(kind, Object):
                out += self.object(kind)
            elif isinstance(kind, Enum):
                out += f"class {kind.name}(str, Enum):\n"
                out += doc(kind.doc or "Known values. Newer values are returned as plain strings.", "    ") + "\n"
                for value, name in unique(list(kind.values), lambda v: snake(v).upper()).items():
                    out += f"    {name} = {literal(value)}\n"
            else:
                members = sorted({name for _, name in kind.variants})
                aliases += f"{kind.name} = Union[{', '.join([*members, 'UnknownVariant'])}]\n"
                table = ", ".join(f"{literal(tag)}: {name}" for tag, name in kind.variants)
                out += f"def decode_{snake(kind.name)}(raw: Any) -> {kind.name}:\n"
                out += f"    return decode_variant(raw, {literal(kind.tag)}, {{{table}}})\n"
        return out + ("\n\n" + aliases if aliases else "")

    def signature(self, params: list[Param], names: dict[str, str]) -> str:
        path = [p for p in params if p.location == "path"]
        rest = [p for p in params if p.location != "path"]
        out = "".join(f"        {names[p.wire]}: {self.hint(p.type, sequence='List')},\n" for p in path)
        out += "        *,\n"
        for p in rest:
            hint = self.hint(p.type, sequence="List")
            out += (
                f"        {names[p.wire]}: {hint},\n"
                if p.required
                else f"        {names[p.wire]}: {hint} | None = None,\n"
            )
        return out

    def names(self, op: Operation) -> dict[str, str]:
        reserved = ("body", "timeout")
        return unique([p.wire for p in op.params], lambda w: ident(w) + ("_" if snake(w) in reserved else ""))

    def operation(self, op: Operation, asynchronous: bool) -> str:
        names = self.names(op)
        method = ident(op.name)
        path = template(op, lambda p: f"{{segment({names[p.wire]})}}", in_fstring)
        body = (
            f"        body: {self.hint(op.body, sequence='List')}{'' if op.body_required else ' | None = None'},\n"
            if op.body
            else ""
        )
        returns = self.hint(op.response, sequence="List") if op.response else "None"
        prefix, wait = ("async ", "await ") if asynchronous and not op.stream else ("", "")
        out = f"\n    {prefix}def {method}(\n        self,\n{self.signature(list(op.params), names)}{body}"
        out += f"        timeout: float | None = None,\n    ) -> {returns}:\n" + doc(summary(op), "        ")
        out += f'        return {wait}self._transport.request(\n            "{op.method}",\n            f"{path}",\n'
        for location in ("query", "header"):
            chosen = [p for p in op.params if p.location == location]
            if chosen:
                items = ", ".join(f"{literal(p.wire)}: {names[p.wire]}" for p in chosen)
                out += f"            {location}={{{items}}},\n"
        if op.body:
            out += "            body=body,\n"
        if op.stream:
            if all(p.location == "path" for p in op.params):
                out = out.replace("        *,\n", "")
            out = out.replace("        timeout: float | None = None,\n", "").replace(
                f"-> {returns}:", f"-> {'Async' if asynchronous else ''}Stream[{returns}]:"
            )
            out = out.replace(f'transport.request(\n            "{op.method}",', "transport.stream(")
            return out + f"            decode={self.decoder(op.response)},\n        )\n"
        if op.response == Prim("bytes"):
            out += "            binary=True,\n"
        elif op.response is None:
            out += "            empty=True,\n"
        elif decoder := self.decoder(op.response):
            out += f"            decode={decoder},\n"
        out += "            timeout=timeout,\n        )\n"
        return out + (self.iterator(op, names, method, asynchronous) if op.pagination else "")

    def iterator(self, op: Operation, names: dict[str, str], method: str, asynchronous: bool) -> str:
        cursor = "nextToken" if op.pagination.style == "token" else "offset"
        params = [p for p in op.params if p.wire != cursor]
        name = "iter_all" if method == "list" else f"iter_{method.removeprefix('list_')}"
        out = (
            f"\n    def {name}(\n        self,\n{self.signature(params, names)}        timeout: float | None = None,\n"
        )
        out += (
            f"    ) -> {'Async' if asynchronous else ''}Iterator[{self.hint(op.pagination.item, sequence='List')}]:\n"
        )
        out += doc("Yield every item, requesting further pages only when they are needed.", "        ")
        largest = {"limit": f"{op.pagination.largest} if limit is None else "} if op.pagination.largest else {}
        passed = "".join(
            f"{names[p.wire]}, "
            if p.location == "path"
            else f"{names[p.wire]}={largest.get(p.wire, '')}{names[p.wire]}, "
            for p in params
        )
        suffix = "_async" if asynchronous else ""
        out += f"        return iterate_{op.pagination.style}{suffix}(\n            lambda cursor: self.{method}("
        total = f",\n            total={literal(op.pagination.total)}" if op.pagination.total else ""
        return out + f"{passed}{names[cursor]}=cursor, timeout=timeout){total}\n        )\n"

    def exercise(self) -> str:
        """Dictionary entries that call each operation with arguments from a test case."""
        out = ""
        for op in self.service.operations:
            names = self.names(op)
            args = [
                (f"{names[p.wire]}=" if p.location != "path" else "") + f"{self.wrapped(p.type)}(a[{literal(p.wire)}])"
                for p in op.params
            ]
            if op.body:
                args.append(
                    "body=" + ("UPLOAD" if op.body == Prim("upload") else f'{self.wrapped(op.body)}(a["body"])')
                )
            name, call = f"{op.group}.{op.name}", f"c.{ident(op.group)}.{ident(op.name)}({', '.join(args)})"
            out += f"    {literal(name)}: lambda c, a: {f'first({call})' if op.stream else call},\n"
            if op.pagination:
                every = "iter_all" if op.name == "list" else f"iter_{ident(op.name).removeprefix('list_')}"
                call = f"c.{ident(op.group)}.{every}({', '.join(args)})"
                cursor = names["nextToken" if op.pagination.style == "token" else "offset"]
                call = ", ".join(part for part in args if not part.startswith(f"{cursor}="))
                out += f"    {literal(name + '#all')}: lambda c, a: collect(c.{ident(op.group)}.{every}({call})),\n"
        return out

    def wrapped(self, kind: Type) -> str:
        return (self.decoder(kind) or "same").replace("decode_", "m.decode_").replace("open_enum(", "open_enum(m.")

    def api(self, *, asynchronous: bool = False) -> str:
        used = sorted(
            {
                name
                for op in self.service.operations
                for kind in (op.body, op.response, *(p.type for p in op.params))
                for name in refs(kind)
            }
            | {name for op in self.service.operations if op.pagination for name in refs(op.pagination.item)}
        )
        used += [f"decode_{snake(name)}" for name in used if isinstance(self.kinds[name], Union)]
        prefix, suffix = ("Async", "_async") if asynchronous else ("", "")
        out = f"# {header(self.service)}\nfrom __future__ import annotations\n\n"
        out += f"from collections.abc import {prefix}Iterator\nfrom typing import Any, List\n\n"
        out += f"from ...core import Download, {prefix}Transport, Upload\nfrom ...core.http import segment\n"
        out += "from ...core.model import list_of, map_of, open_enum\n"
        out += f"from ...core.pagination import iterate_offset{suffix}, iterate_token{suffix}\n"
        out += f"from ...core.stream import {prefix}Stream\n"
        out += f"from .models import {', '.join(used)}\n" if used else ""
        found = groups(self.service)
        for group, operations in found.items():
            out += f"\n\nclass {prefix}{pascal(group)}Api:\n    def __init__(self, transport: {prefix}Transport) -> None:\n"
            out += "        self._transport = transport\n"
            out += "".join(self.operation(op, asynchronous) for op in operations)
        out += f"\n\nclass {prefix}{pascal(self.service.slug)}Api:\n"
        out += doc(f"Every documented {self.service.title} operation, grouped by resource.", "    ")
        out += f"\n    def __init__(self, transport: {prefix}Transport) -> None:\n        self._transport = transport\n"
        return out + "".join(
            f"        self.{ident(group)} = {prefix}{pascal(group)}Api(transport)\n" for group in found
        )


def refs(kind: Type | None) -> set[str]:
    match kind:
        case Ref(name):
            return {name}
        case ListOf(item) | MapOf(item):
            return refs(item)
    return set()


def emit(service: Service) -> dict[str, str]:
    emitter = Emitter(service)
    return {
        "generated/__init__.py": f"# {header(service)}\n",
        "generated/models.py": emitter.models(),
        "generated/api.py": emitter.api(),
        "generated/async_api.py": emitter.api(asynchronous=True),
    }

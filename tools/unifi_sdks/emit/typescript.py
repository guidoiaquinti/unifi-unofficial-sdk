import json

from ..ir import Enum, ListOf, MapOf, Object, Operation, Param, Prim, Ref, Service, Type
from ..naming import unique
from .common import camel, groups, header, pascal, summary, template

PRIMS = {
    "string": "string",
    "integer": "number",
    "number": "number",
    "boolean": "boolean",
    "any": "unknown",
    "bytes": "Download",
    "upload": "Upload",
}
RESERVED = set(
    "arguments await break case catch class const continue debugger default delete do else enum eval export extends "
    "false finally for function if implements import in instanceof interface let new null package private protected "
    "public return static super switch this throw true try typeof var void while with yield body params options".split()
)


def literal(text: str) -> str:
    return json.dumps(text).replace("\u2028", "\\u2028").replace("\u2029", "\\u2029")


def in_template(text: str) -> str:
    return literal(text)[1:-1].replace("`", "\\`").replace("${", "\\${")


def key(text: str) -> str:
    return text if text.isidentifier() and text.isascii() else literal(text)


def ident(text: str) -> str:
    name = camel(text)
    return name + "_" if name in RESERVED else name


def doc(text: str, indent: str = "") -> str:
    safe = text.replace("*/", "*\u200b/").replace("@", "\\@")
    return f"{indent}/** {safe} */\n" if safe else ""


class Emitter:
    def __init__(self, service: Service):
        self.service = service
        self.kinds = {kind.name: kind for kind in service.types}

    def hint(self, kind: Type, scope: str = "") -> str:
        match kind:
            case Prim(name):
                return PRIMS[name]
            case ListOf(item, nullable):
                return f"Array<{self.hint(item, scope)}{' | null' if nullable and item != Prim('any') else ''}>"
            case MapOf(value, nullable):
                null = " | null" if nullable and value != Prim("any") else ""
                return f"Record<string, {self.hint(value, scope)}{null}>"
            case Ref(name):
                return scope + name
        raise AssertionError(kind)

    def types(self) -> str:
        out = f"// {header(self.service)}\n\n"
        out += 'import type { Download, OpenString, UnknownVariant } from "../../core/index.js";\n\n'
        out += f"export const API_VERSION: string = {literal(self.service.version)};\n"
        for kind in self.service.types:
            out += "\n" + doc(kind.doc)
            if isinstance(kind, Object):
                out += f"export interface {kind.name} {{\n"
                for f in kind.fields:
                    hint = literal(f.const) if f.const is not None else self.hint(f.type)
                    null = " | null" if f.nullable and f.type != Prim("any") else ""
                    out += doc(f.doc, "  ") + f"  {key(f.wire)}{'' if f.required else '?'}: {hint}{null};\n"
                out += "}\n"
            elif isinstance(kind, Enum):
                out += (
                    f"export type {kind.name} = {' | '.join(literal(value) for value in kind.values)} | OpenString;\n"
                )
            else:
                members = sorted({name for _, name in kind.variants})
                out += f"export type {kind.name} = {' | '.join([*members, 'UnknownVariant'])};\n"
                for name in members:
                    tags = " || ".join(
                        f"(value as {{ [key: string]: unknown }})[{literal(kind.tag)}] === {literal(tag)}"
                        for tag, target in kind.variants
                        if target == name
                    )
                    out += f"export function is{kind.name}{name}(value: {kind.name}): value is {name} {{\n"
                    out += f"  return {tags};\n}}\n"
        return out

    def params_name(self, op: Operation) -> str:
        return f"{pascal(op.group)}{pascal(op.name)}Params"

    def operation(self, op: Operation) -> tuple[str, str]:
        path = [p for p in op.params if p.location == "path"]
        rest = [p for p in op.params if p.location != "path"]
        names = unique([p.wire for p in path], ident)
        fields = unique([p.wire for p in rest], camel)
        name = ident(op.name)
        interface = ""
        args = [f"{names[p.wire]}: {self.hint(p.type, 'types.')}" for p in path]
        if op.body:
            args.append(f"body{'' if op.body_required else '?'}: {self.hint(op.body, 'types.')}")
        if op.stream:
            return self.stream(op, name, rest, fields)
        if rest:
            interface = f"\nexport interface {self.params_name(op)} {{\n"
            for p in rest:
                interface += doc(p.doc, "  ")
                interface += f"  {fields[p.wire]}{'' if p.required else '?'}: {self.hint(p.type, 'types.')};\n"
            interface += "}\n"
            args.append(f"params: {self.params_name(op)}{'' if any(p.required for p in rest) else ' = {}'}")
        returns = self.hint(op.response, "types.").replace("types.Download", "Download") if op.response else "void"
        text = template(op, lambda p: f"${{segment({names[p.wire]})}}", in_template)
        out = f"\n{doc(summary(op), '  ')}  {name}({', '.join([*args, 'options?: RequestOptions'])}): Promise<{returns}> {{\n"
        out += f'    return this.#transport.request({{\n      method: "{op.method}",\n      path: `{text}`,\n'
        for location in ("query", "header"):
            chosen = [p for p in rest if p.location == location]
            if chosen:
                items = ", ".join(f"{literal(p.wire)}: params.{fields[p.wire]}" for p in chosen)
                out += f"      {location}: {{ {items} }},\n"
        if op.body:
            out += "      body,\n"
        result = "bytes" if op.response == Prim("bytes") else "json" if op.response else "empty"
        out += f'      result: "{result}",\n    }}, options);\n  }}\n'
        if op.pagination:
            out += self.iterator(op, name, path, names, fields)
        return interface, out

    def stream(self, op: Operation, name: str, rest: list[Param], fields: dict) -> tuple[str, str]:
        interface, args, query = "", ["options?: StreamOptions"], "{}"
        if rest:
            interface = f"\nexport interface {self.params_name(op)} {{\n"
            for p in rest:
                optional = "" if p.required else "?"
                interface += doc(p.doc, "  ") + f"  {fields[p.wire]}{optional}: {self.hint(p.type, 'types.')};\n"
            interface += "}\n"
            args.insert(0, f"params: {self.params_name(op)}{'' if any(p.required for p in rest) else ' = {}'}")
            query = "{ " + ", ".join(f"{literal(p.wire)}: params.{fields[p.wire]}" for p in rest) + " }"
        out = f"\n{doc(summary(op), '  ')}  {name}({', '.join(args)}): "
        out += f"AsyncGenerator<{self.hint(op.response, 'types.')}, void, undefined> {{\n"
        return interface, out + f"    return openStream(this.#transport, {literal(op.path)}, {query}, options);\n  }}\n"

    def iterator(self, op: Operation, name: str, path: list[Param], names: dict, fields: dict) -> str:
        cursor = "nextToken" if op.pagination.style == "token" else "offset"
        method = "listAll" + pascal(name.removeprefix("list")) if name != "list" else "listAll"
        args = [f"{names[p.wire]}: {self.hint(p.type, 'types.')}" for p in path]
        params = f"Omit<{self.params_name(op)}, {literal(fields[cursor])}>"
        out = "\n" + doc("Yield every item, requesting further pages only when they are needed.", "  ")
        out += f"  {method}({', '.join([*args, f'params: {params} = {{}}', 'options?: RequestOptions'])}): "
        out += f"AsyncGenerator<{self.hint(op.pagination.item, 'types.')}, void, undefined> {{\n"
        out += f"    return iterate{pascal(op.pagination.style)}((cursor) => this.{name}("
        limit = (
            f"{fields['limit']}: params.{fields['limit']} ?? {op.pagination.largest}, " if op.pagination.largest else ""
        )
        call = [*(names[p.wire] for p in path), f"{{ ...params, {limit}{fields[cursor]}: cursor }}", "options"]
        total = f", {literal(op.pagination.total)}" if op.pagination.total else ""
        return out + f"{', '.join(call)}){total});\n  }}\n"

    def exercise(self) -> str:
        """Object entries that call each operation with arguments from a test case."""
        out = ""
        for op in self.service.operations:
            path = [p for p in op.params if p.location == "path"]
            rest = [p for p in op.params if p.location != "path"]
            fields = unique([p.wire for p in rest], camel)
            args = [f"a[{literal(p.wire)}] as {self.hint(p.type, 'types.')}" for p in path]
            if op.body:
                args.append("UPLOAD" if op.body == Prim("upload") else f'a["body"] as {self.hint(op.body, "types.")}')
            if rest:
                values = (f"{fields[p.wire]}: a[{literal(p.wire)}] as {self.hint(p.type, 'types.')}" for p in rest)
                args.append(f"{{ {', '.join(values)} }}")
            name, call = f"{op.group}.{op.name}", f"c.{ident(op.group)}.{ident(op.name)}({', '.join(args)})"
            out += f"  {literal(name)}: (c, a) => {f'first({call})' if op.stream else call},\n"
            if op.pagination:
                every = "listAll" + (pascal(op.name.removeprefix("list")) if op.name != "list" else "")
                cursor = fields["nextToken" if op.pagination.style == "token" else "offset"]
                others = [value for value in args[-1][2:-2].split(", ") if not value.startswith(f"{cursor}:")]
                args[-1] = f"{{ {', '.join(others)} }}"
                call = f"c.{ident(op.group)}.{every}({', '.join(args)})"
                out += f"  {literal(name + '#all')}: (c, a) => collect({call}),\n"
        return out

    def api(self) -> str:
        out = f"// {header(self.service)}\n\n"
        out += 'import { iterateOffset, iterateToken, segment } from "../../core/index.js";\n'
        out += 'import type { Download, RequestOptions, Transport, Upload } from "../../core/index.js";\n'
        if any(op.stream for op in self.service.operations):
            out += 'import { openStream, type StreamOptions } from "../../core/stream.js";\n'
        out += 'import type * as types from "./types.js";\n'
        found = groups(self.service)
        for group, operations in found.items():
            parts = [self.operation(op) for op in operations]
            out += "".join(interface for interface, _ in parts)
            out += f"\nexport class {pascal(group)}Api {{\n  readonly #transport: Transport;\n\n"
            out += "  constructor(transport: Transport) {\n    this.#transport = transport;\n  }\n"
            out += "".join(code for _, code in parts) + "}\n"
        out += "\n" + doc(f"Every documented {self.service.title} operation, grouped by resource.")
        out += f"export class {pascal(self.service.slug)}Api {{\n"
        out += "".join(f"  readonly {ident(group)}: {pascal(group)}Api;\n" for group in found)
        out += "\n  constructor(transport: Transport) {\n"
        out += "".join(f"    this.{ident(group)} = new {pascal(group)}Api(transport);\n" for group in found)
        return out + "  }\n}\n"


def emit(service: Service) -> dict[str, str]:
    emitter = Emitter(service)
    api = emitter.api()
    # Unused imports fail strict builds, so keep only what the service needs.
    for name in ("iterateOffset", "iterateToken", "segment"):
        if api.count(f"{name}(") == 0:
            api = api.replace(f"{name}, ", "", 1).replace(f", {name} }}", " }", 1).replace(f"{{ {name} }}", "{}", 1)
    if "body?: Upload" not in api and "body: Upload" not in api:
        api = api.replace(", Upload }", " }", 1)
    if "<Download>" not in api:
        api = api.replace("{ Download, ", "{ ", 1)
    types = emitter.types()
    used = [n for n in ("Download", "OpenString", "UnknownVariant") if types.count(n) > 1]
    old = "import type { Download, OpenString, UnknownVariant }"
    line = f'{old} from "../../core/index.js";\n\n'
    types = types.replace(old, f"import type {{ {', '.join(used)} }}") if used else types.replace(line, "")
    api = api.replace('import {} from "../../core/index.js";\n', "")
    return {"generated/types.ts": types, "generated/api.ts": api}

import json
import re

from ..config import ROOT
from ..ir import Enum, ListOf, MapOf, Object, Operation, Param, Prim, Ref, Service, Type
from ..naming import unique, words
from .common import groups, header, one_line, path_parts, summary

PRIMS = {
    "string": "string",
    "integer": "int64",
    "number": "float64",
    "boolean": "bool",
    "any": "json.RawMessage",
    "bytes": "*core.Download",
    "upload": "*core.Upload",
}
INITIALISMS = {"id": "ID", "ids": "IDs", "api": "API", "url": "URL", "ip": "IP", "http": "HTTP"}
RESERVED = set(
    "break case chan const continue default defer else fallthrough for func go goto if import interface map package "
    "range return select struct switch type var any string error nil true false len ctx body params a core".split()
)


def literal(text: str) -> str:
    return json.dumps(text)


def exported(text: str) -> str:
    return "".join(INITIALISMS.get(word, word.capitalize()) for word in words(text))


def local(text: str) -> str:
    first, *rest = words(text)
    name = first + "".join(INITIALISMS.get(word, word.capitalize()) for word in rest)
    return name + "_" if name in RESERVED else name


def field_name(text: str) -> str:
    name = exported(text)
    return name + "_" if name in ("Extra", "MarshalJSON", "UnmarshalJSON", "SetNull") else name


def comment(text: str, indent: str = "") -> str:
    return f"{indent}// {one_line(text)}\n" if text else ""


class Emitter:
    def __init__(self, service: Service, module: str):
        self.service = service
        self.module = module
        self.package = service.slug.replace("-", "")
        self.kinds = {kind.name: kind for kind in service.types}

    def hint(self, kind: Type) -> str:
        match kind:
            case Prim(name):
                return PRIMS[name]
            case ListOf(item, nullable) | MapOf(item, nullable):
                text = self.hint(item)
                pointer = "*" if nullable and not text.startswith(("[]", "map[", "json.", "*")) else ""
                return ("[]" if isinstance(kind, ListOf) else "map[string]") + pointer + text
            case Ref(name):
                return exported(name)
        raise AssertionError(kind)

    def optional(self, kind: Type) -> str:
        text = self.hint(kind)
        return text if text.startswith(("[]", "map[", "json.", "*")) else "*" + text

    def object(self, kind: Object) -> str:
        name = exported(kind.name)
        names = unique([f.wire for f in kind.fields], field_name)
        out = comment(f"{name} {kind.doc or 'is an API object.'}") + f"type {name} struct {{\n"
        for f in kind.fields:
            required = f.required and not f.nullable
            hint = self.hint(f.type) if required else self.optional(f.type)
            tag = f"json:{literal(f.wire if required else f'{f.wire},omitzero')}"
            tag = literal(tag) if "`" in tag else f"`{tag}`"
            out += comment(f.doc, "\t") + f"\t{names[f.wire]} {hint} {tag}\n"
        out += "\n\t// Extra holds fields this SDK does not know, and explicit nulls. They are sent back unchanged.\n"
        out += '\tExtra core.Extra `json:"-"`\n}\n\n'
        out += f"func (m *{name}) UnmarshalJSON(data []byte) error {{\n\ttype plain {name}\n"
        out += "\treturn core.DecodeObject(data, (*plain)(m), &m.Extra)\n}\n\n"
        out += f"func (m {name}) MarshalJSON() ([]byte, error) {{\n\ttype plain {name}\n"
        for f in kind.fields:
            if f.const is not None:
                if f.required and not f.nullable:
                    out += f'\tif m.{names[f.wire]} == "" {{\n\t\tm.{names[f.wire]} = {literal(f.const)}\n\t}}\n'
                else:
                    out += f"\tif m.{names[f.wire]} == nil {{\n"
                    out += f"\t\tm.{names[f.wire]} = core.Ptr({self.hint(f.type)}({literal(f.const)}))\n\t}}\n"
        return out + "\treturn core.EncodeObject(plain(m), m.Extra)\n}\n"

    def types(self) -> str:
        out = f"// {header(self.service)}\n\npackage {self.package}\n\n"
        body = f"// APIVersion is the contract version this package was generated from.\nconst APIVersion = {literal(self.service.version)}\n"
        for kind in self.service.types:
            body += "\n"
            name = exported(kind.name)
            if isinstance(kind, Object):
                body += self.object(kind)
            elif isinstance(kind, Enum):
                body += comment(f"{name} {kind.doc or 'lists the known values. Newer values are kept as they are.'}")
                body += f"type {name} string\n\nconst (\n"
                for value, member in unique(list(kind.values), exported).items():
                    body += f"\t{name}{member} {name} = {literal(value)}\n"
                body += ")\n"
            else:
                body += self.union(kind)
        imports = ['"encoding/json"'] if "json." in body else []
        if "core." in body:
            imports.append(f'"{self.module}/core"')
        return out + ("import (\n" + "".join(f"\t{item}\n" for item in imports) + ")\n\n" if imports else "") + body

    def union(self, kind) -> str:
        name = exported(kind.name)
        members = sorted({exported(target) for _, target in kind.variants})
        out = comment(f"{name} holds one of its variants. Only Raw is set when the type is newer than this SDK.")
        out += f"type {name} struct {{\n" + "".join(f"\t{member} *{member}\n" for member in members)
        out += "\tRaw json.RawMessage\n}\n\n"
        out += f"func (m *{name}) UnmarshalJSON(data []byte) error {{\n\t*m = {name}{{Raw: append(json.RawMessage(nil), data...)}}\n"
        out += f"\tswitch core.Tag(data, {literal(kind.tag)}) {{\n"
        for member in members:
            tags = ", ".join(literal(tag) for tag, target in kind.variants if exported(target) == member)
            out += f"\tcase {tags}:\n\t\treturn json.Unmarshal(data, &m.{member})\n"
        out += f"\t}}\n\treturn nil\n}}\n\nfunc (m {name}) MarshalJSON() ([]byte, error) {{\n\tswitch {{\n"
        for member in members:
            out += f"\tcase m.{member} != nil:\n\t\treturn json.Marshal(m.{member})\n"
        return out + '\tcase m.Raw != nil:\n\t\treturn m.Raw, nil\n\t}\n\treturn []byte("null"), nil\n}\n'

    def operation(self, op: Operation) -> tuple[str, str]:
        group, method = exported(op.group), exported(op.name)
        path = [p for p in op.params if p.location == "path"]
        rest = [p for p in op.params if p.location != "path"]
        names = unique([p.wire for p in path], local)
        fields = unique([p.wire for p in rest], exported)
        params_type = f"{group}{method}Params"
        struct = ""
        args = ["ctx context.Context", *(f"{names[p.wire]} {self.hint(p.type)}" for p in path)]
        if op.body:
            args.append(f"body {self.hint(op.body) if op.body_required else self.optional(op.body)}")
        if rest:
            struct = f"\n// {params_type} holds the optional and query parameters of {group}.{method}.\ntype {params_type} struct {{\n"
            for p in rest:
                struct += comment(p.doc, "\t")
                struct += f"\t{fields[p.wire]} {self.hint(p.type) if p.required else self.optional(p.type)}\n"
            struct += "}\n"
            args.append(f"params *{params_type}")
        if op.stream:
            item = self.hint(op.response)
            out = "\n" + comment(
                f"{method} connects to {summary(op)} and yields events until ctx ends or the caller stops."
            )
            out += f"func (a *{group}API) {method}({', '.join(args)}) iter.Seq2[{item}, error] {{\n"
            out += f"\tvar req core.Request\n\treq.Literal({literal(op.path)})\n"
            if rest:
                out += "\tif params != nil {\n"
                out += "".join(f"\t\treq.Query({literal(p.wire)}, params.{fields[p.wire]})\n" for p in rest) + "\t}\n"
            return struct, out + f"\treturn core.Stream[{item}](ctx, a.transport, &req)\n}}\n"
        returns = self.hint(op.response) if op.response else ""
        pointer = isinstance(op.response, Ref) and isinstance(self.kinds[op.response.name], Object)
        signature = f"({'*' if pointer else ''}{returns}, error)" if returns else "error"
        out = (
            "\n"
            + comment(f"{method} calls {summary(op)}.")
            + f"func (a *{group}API) {method}({', '.join(args)}) {signature} {{\n"
        )
        fail = "nil, err" if pointer or returns.startswith(("[]", "map", "json.", "*")) else "result, err"
        fail = fail if returns else "err"
        if returns:
            out += f"\tvar result {returns}\n"
        out += f'\treq := core.Request{{Method: "{op.method}"}}\n'
        if op.response == Prim("bytes"):
            out += "\treq.Binary = true\n"
        if op.body:
            out += "\treq.Body = body\n"
        for part in path_parts(op):
            if isinstance(part, Param):
                out += f"\treq.Segment({names[part.wire]})\n"
            else:
                out += f"\treq.Literal({literal(part)})\n"
        if rest:
            out += "\tif params != nil {\n"
            for p in rest:
                kind = "Query" if p.location == "query" else "Header"
                out += f"\t\treq.{kind}({literal(p.wire)}, params.{fields[p.wire]})\n"
            out += "\t}\n"
        target = ("result" if returns == "*core.Download" else "&result") if returns else "nil"
        if returns == "*core.Download":
            out = out.replace(f"\tvar result {returns}\n", "\tresult := new(core.Download)\n")
        out += f"\tif err := a.transport.Do(ctx, &req, {target}); err != nil {{\n\t\treturn {fail}\n\t}}\n"
        out += (f"\treturn {'&' if pointer else ''}result, nil\n" if returns else "\treturn nil\n") + "}\n"
        if op.pagination:
            out += self.iterator(op, method, group, path, names, fields, params_type)
        return struct, out

    def iterator(self, op, method, group, path, names, fields, params_type) -> str:
        item = self.hint(op.pagination.item)
        page = {f.wire: f for f in self.kinds[op.response.name].fields}
        page_names = unique([f.wire for f in self.kinds[op.response.name].fields], field_name)
        name = "All" if method == "List" else f"All{method.removeprefix('List')}"
        args = [
            "ctx context.Context",
            *(f"{names[p.wire]} {self.hint(p.type)}" for p in path),
            f"params *{params_type}",
        ]
        call = ", ".join(["ctx", *(names[p.wire] for p in path), "&p"])
        data = f"page.{page_names['data']}"
        values = f"core.Values({data})" if page["data"].type.nullable else data
        out = f"\n// {name} yields every item, requesting further pages only when they are needed.\n"
        out += f"func (a *{group}API) {name}({', '.join(args)}) iter.Seq2[{item}, error] {{\n"

        def reference(wire: str) -> str:
            if wire not in page:
                return "nil"
            f = page[wire]
            return f"{'&' if f.required and not f.nullable else ''}page.{page_names[wire]}"

        token = op.pagination.style == "token"
        kind, extra = ("string", "*string") if token else ("int64", "core.Position")
        out += f"\treturn core.Iterate{'Token' if token else 'Offset'}(func(cursor *{kind}) ([]{item}, {extra}, error) {{\n"
        out += f"\t\tvar p {params_type}\n\t\tif params != nil {{\n\t\t\tp = *params\n\t\t}}\n"
        if op.pagination.largest:
            limit = f"p.{fields['limit']}"
            out += f"\t\tif {limit} == nil {{\n\t\t\t{limit} = core.Ptr[int64]({op.pagination.largest})\n\t\t}}\n"
        out += f"\t\tp.{fields['nextToken' if token else 'offset']} = cursor\n"
        out += f"\t\tpage, err := a.{method}({call})\n\t\tif err != nil {{\n"
        out += f"\t\t\treturn nil, {'nil' if token else 'core.Position{}'}, err\n\t\t}}\n"
        position = (
            reference("nextToken")
            if token
            else f"core.Position{{Offset: {reference('offset')}, Total: {reference(op.pagination.total or '')}}}"
        )
        return out + f"\t\treturn {values}, {position}, nil\n\t}})\n}}\n"

    def exercise(self) -> str:
        """Map entries that call each operation with arguments from a test case."""
        out = ""
        for op in self.service.operations:
            path = [p for p in op.params if p.location == "path"]
            rest = [p for p in op.params if p.location != "path"]
            fields = unique([p.wire for p in rest], exported)

            def qualified(text: str) -> str:
                return re.sub(r"^((?:\[\]|\*|map\[string\])*)([A-Z])", rf"\1{self.package}.\2", text)

            args = ["ctx", *(f"arg[{qualified(self.hint(p.type))}](c, {literal(p.wire)})" for p in path)]
            if op.body:
                kind = self.hint(op.body) if op.body_required else self.optional(op.body)
                args.append("upload()" if op.body == Prim("upload") else f'arg[{qualified(kind)}](c, "body")')
            if rest:
                values = (
                    f"{fields[p.wire]}: arg[{qualified(self.hint(p.type) if p.required else self.optional(p.type))}]"
                    f"(c, {literal(p.wire)})"
                    for p in rest
                )
                args.append(f"&{self.package}.{exported(op.group)}{exported(op.name)}Params{{{', '.join(values)}}}")
            call = f"client.{exported(op.group)}.{exported(op.name)}({', '.join(args)})"
            name = f"{op.group}.{op.name}"
            result = f"return {call}" if op.response else f"return nil, {call}"
            result = f"return first({call})" if op.stream else result
            head = f"func(ctx context.Context, client *{self.package}.Client, c testCase) (any, error) {{ "
            out += f"\t{literal(name)}: {head}{result} }},\n"
            if op.pagination:
                every = "All" + exported(op.name).removeprefix("List")
                call = f"client.{exported(op.group)}.{every}({', '.join(args)})"
                out += f"\t{literal(name + '#all')}: {head}return collect({call}) }},\n"
        return out

    def api(self) -> str:
        body = ""
        found = groups(self.service)
        for group, operations in found.items():
            parts = [self.operation(op) for op in operations]
            body += "".join(struct for struct, _ in parts)
            body += "\n" + comment(f"{exported(group)}API groups the {group} operations.")
            body += f"type {exported(group)}API struct{{ transport *core.Transport }}\n"
            body += "".join(code for _, code in parts)
        body += (
            f"\n// API is every documented {self.service.title} operation, grouped by resource.\ntype API struct {{\n"
        )
        body += "".join(f"\t{exported(group)} *{exported(group)}API\n" for group in found)
        body += "}\n\nfunc newAPI(transport *core.Transport) API {\n\treturn API{\n"
        body += "".join(f"\t\t{exported(group)}: &{exported(group)}API{{transport}},\n" for group in found)
        body += "\t}\n}\n"
        imports = [
            '"context"',
            *(['"encoding/json"'] if "json." in body else []),
            *(['"iter"'] if "iter." in body else []),
        ]
        out = f"// {header(self.service)}\n\npackage {self.package}\n\nimport (\n"
        out += "".join(f"\t{item}\n" for item in imports)
        return out + f'\n\t"{self.module}/core"\n)\n' + body


def module_path() -> str:
    first = (ROOT / "sdks" / "go" / "go.mod").read_text().splitlines()[0]
    return first.removeprefix("module ").strip()


def emit(service: Service) -> dict[str, str]:
    emitter = Emitter(service, module_path())
    return {"zz_generated_types.go": emitter.types(), "zz_generated_api.go": emitter.api()}

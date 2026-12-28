import re

from ..ir import Enum, Field, ListOf, MapOf, Object, Operation, Param, Prim, Ref, Service, Type
from ..naming import unique
from .common import groups, header, one_line, pascal, path_parts, snake, summary

PRIMS = {
    "string": "String",
    "integer": "i64",
    "number": "f64",
    "boolean": "bool",
    "any": "Value",
    "bytes": "Download",
    "upload": "Upload",
}
RAW = set(
    "as async await break const continue dyn else enum extern false fn for if impl in let loop match mod move mut pub "
    "ref return static struct trait true type unsafe use where while abstract become box do final macro override priv "
    "try typeof unsized virtual yield gen".split()
)
RESERVED = {"self", "super", "crate", "extra", "body", "params"}


def literal(text: str) -> str:
    """JSON escapes are valid in Rust except for \\uXXXX, \\b and \\f, so write those characters as \\u{...}."""
    return (
        '"'
        + "".join(
            char if char.isascii() and char.isprintable() and char not in '"\\' else f"\\u{{{ord(char):x}}}"
            for char in text
        )
        + '"'
    )


def ident(text: str) -> str:
    name = snake(text)
    return name + "_" if name in RESERVED else f"r#{name}" if name in RAW else name


def variant(text: str) -> str:
    name = pascal(text)
    return name + "Value" if name in ("Unknown", "Self") else name


def doc(text: str, indent: str = "") -> str:
    return f"{indent}/// {one_line(text)}\n" if text else ""


class Emitter:
    def __init__(self, service: Service):
        self.service = service
        self.kinds = {kind.name: kind for kind in service.types}
        self.recursive = {name for name in self.kinds if self.reaches(name, name, set())}

    def reaches(self, start: str, goal: str, seen: set[str]) -> bool:
        """Whether a struct contains itself without a list or map in between, which needs a Box."""
        kind = self.kinds[start]
        if not isinstance(kind, Object) or start in seen:
            return False
        seen.add(start)
        targets = [f.type.name for f in kind.fields if isinstance(f.type, Ref)]
        return any(name == goal or self.reaches(name, goal, seen) for name in targets)

    def hint(self, kind: Type) -> str:
        match kind:
            case Prim(name):
                return PRIMS[name]
            case ListOf(item, nullable) | MapOf(item, nullable):
                inner = self.hint(item)
                inner = f"Option<{inner}>" if nullable and item != Prim("any") else inner
                return f"Vec<{inner}>" if isinstance(kind, ListOf) else f"BTreeMap<String, {inner}>"
            case Ref(name):
                return pascal(name)
        raise AssertionError(kind)

    def field(self, f: Field, name: str) -> str:
        hint = self.hint(f.type)
        if isinstance(f.type, Ref) and f.type.name in self.recursive:
            hint = f"Box<{hint}>"
        nullable = f.nullable and f.type != Prim("any")
        rules = [f"rename = {literal(f.wire)}", "default"]
        if f.required:
            hint = f"Option<{hint}>" if nullable else hint
            if not nullable and f.type != Prim("any"):
                rules.append('deserialize_with = "crate::core::or_default"')
        else:
            hint = f"Option<Option<{hint}>>" if nullable else f"Option<{hint}>"
            rules.append('skip_serializing_if = "Option::is_none"')
            if f.nullable:
                rules.append('deserialize_with = "crate::core::present"')
        return doc(f.doc, "    ") + f"    #[serde({', '.join(rules)})]\n    pub {name}: {hint},\n"

    def object(self, kind: Object) -> str:
        name = pascal(kind.name)
        names = unique([f.wire for f in kind.fields], ident)
        constants = [f for f in kind.fields if f.const is not None]
        derive = "Clone, Debug, PartialEq, Serialize, Deserialize" + ("" if constants else ", Default")
        out = doc(kind.doc or f"{name} object.") + f"#[derive({derive})]\n#[non_exhaustive]\npub struct {name} {{\n"
        out += "".join(self.field(f, names[f.wire]) for f in kind.fields)
        out += "    /// Fields this SDK does not know. They are sent back unchanged.\n"
        out += "    #[serde(flatten)]\n    pub extra: Map<String, Value>,\n}\n"
        if constants:
            out += f"\nimpl Default for {name} {{\n    fn default() -> Self {{\n        Self {{\n"
            for f in kind.fields:
                value = "Default::default()"
                if f.const is not None:
                    value = f"{literal(f.const)}.into()"
                    value = value if f.required and not f.nullable else f"Some({value})"
                    value = f"Some({value})" if not f.required and f.nullable else value
                out += f"            {names[f.wire]}: {value},\n"
            out += "            extra: Map::new(),\n        }\n    }\n}\n"
        return out

    def models(self) -> str:
        body = f"/// The contract version this module was generated from.\npub const API_VERSION: &str = {literal(self.service.version)};\n"
        for kind in self.service.types:
            body += "\n"
            name = pascal(kind.name)
            if isinstance(kind, Object):
                body += self.object(kind)
            elif isinstance(kind, Enum):
                body += "crate::core::open_enum! {\n" + doc(
                    kind.doc or "Known values. Newer ones are kept in `Unknown`.", "    "
                )
                body += f"    pub enum {name} {{\n"
                for value, member in unique(list(kind.values), variant).items():
                    body += f"        {member} = {literal(value)},\n"
                body += "    }\n}\n"
            else:
                body += "crate::core::tagged_union! {\n"
                body += doc(kind.doc or "One of several types. Newer ones are kept in `Unknown`.", "    ")
                body += f"    pub enum {name} by {literal(kind.tag)} {{\n"
                for member in sorted({target for _, target in kind.variants}):
                    tags = " | ".join(literal(tag) for tag, target in kind.variants if target == member)
                    body += f"        {pascal(member)} = {tags},\n"
                body += "    }\n}\n"
        out = f"// {header(self.service)}\n\n"
        if "BTreeMap<" in body:
            out += "use std::collections::BTreeMap;\n\n"
        if "Deserialize)" in body or "Deserialize," in body:
            out += "use serde::{Deserialize, Serialize};\nuse serde_json::{Map, Value};\n\n"
        if re.search(r"\bDownload\b", body):
            out += "use crate::core::Download;\n\n"
        return out + body

    def argument(self, kind: Type) -> str:
        return "&str" if kind == Prim("string") else "&" + self.hint(kind) if isinstance(kind, Ref) else self.hint(kind)

    def params(self, op: Operation, rest: list[Param], fields: dict[str, str]) -> str:
        name = f"{pascal(op.group)}{pascal(op.name)}Params"
        out = f"\n/// Parameters of `{ident(op.group)}().{ident(op.name)}`.\n#[derive(Clone, Debug, Default)]\n#[non_exhaustive]\n"
        out += f"pub struct {name} {{\n"
        for p in rest:
            hint = self.hint(p.type)
            out += doc(p.doc, "    ") + f"    pub {fields[p.wire]}: {hint if p.required else f'Option<{hint}>'},\n"
        out += f"}}\n\nimpl {name} {{\n"
        for p in rest:
            hint = "impl Into<String>" if p.type == Prim("string") else self.hint(p.type)
            value = "value.into()" if p.type == Prim("string") else "value"
            out += f"    pub fn {fields[p.wire]}(mut self, value: {hint}) -> Self {{\n"
            out += (
                f"        self.{fields[p.wire]} = {value if p.required else f'Some({value})'};\n        self\n    }}\n"
            )
        return out + "}\n"

    def operation(self, op: Operation) -> tuple[str, str]:
        path = [p for p in op.params if p.location == "path"]
        rest = [p for p in op.params if p.location != "path"]
        names = unique([p.wire for p in path], ident)
        fields = unique([p.wire for p in rest], ident)
        params = f"{pascal(op.group)}{pascal(op.name)}Params"
        args = ["&self", *(f"{names[p.wire]}: {self.argument(p.type)}" for p in path)]
        if op.body:
            owned = {"bytes": "Vec<u8>", "upload": "Upload"}
            hint = owned.get(getattr(op.body, "kind", ""), f"&{self.hint(op.body)}")
            args.append(f"body: {hint if op.body_required else f'Option<{hint}>'}")
        if rest:
            args.append(f"params: {params}")
        if op.stream:
            item = self.hint(op.response)
            args[0] = "self"
            out = f"\n{doc(summary(op), '    ')}    pub fn {ident(op.name)}({', '.join(args)}) -> BoxStream<'a, Result<{item}>> {{\n"
            out += (
                f"        let mut request = Request::new(Method::GET);\n        request.literal({literal(op.path)});\n"
            )
            out += "".join(f"        request.query({literal(p.wire)}, &params.{fields[p.wire]});\n" for p in rest)
            out += "        crate::core::open_stream(self.transport, request)\n    }\n"
            return (self.params(op, rest, fields) if rest else ""), out
        returns = self.hint(op.response) if op.response else "()"
        out = f"\n{doc(summary(op), '    ')}    pub async fn {ident(op.name)}({', '.join(args)}) -> Result<{returns}> {{\n"
        out += f"        let mut request = Request::new(Method::{op.method});\n"
        for part in path_parts(op):
            if isinstance(part, Param):
                out += f"        request.segment({names[part.wire]})?;\n"
            else:
                out += f"        request.literal({literal(part)});\n"
        for p in rest:
            method = "query" if p.location == "query" else "header"
            out += f"        request.{method}({literal(p.wire)}, &params.{fields[p.wire]});\n"
        if op.body:
            method = {"bytes": "bytes", "upload": "upload"}.get(getattr(op.body, "kind", ""), "json")
            question = "?" if method == "json" else ""
            if op.body_required:
                out += f"        request.{method}(body){question};\n"
            else:
                out += (
                    f"        if let Some(body) = body {{\n            request.{method}(body){question};\n        }}\n"
                )
        send = "download" if op.response == Prim("bytes") else "fetch" if op.response else "execute"
        out += f"        self.transport.{send}(request).await\n    }}\n"
        if op.pagination:
            out += self.iterator(op, path, names, fields, params)
        return (self.params(op, rest, fields) if rest else ""), out

    def iterator(self, op: Operation, path: list[Param], names: dict, fields: dict, params: str) -> str:
        token = op.pagination.style == "token"
        page = self.kinds[op.response.name]
        page_names = unique([f.wire for f in page.fields], ident)
        by_wire = {f.wire: f for f in page.fields}

        def optional(wire: str) -> str:
            if wire not in by_wire:
                return "None"
            f, text = by_wire[wire], f"page.{page_names[wire]}"
            return (
                text
                if f.required and f.nullable or not f.required and not f.nullable
                else (f"Some({text})" if f.required else f"{text}.flatten()")
            )

        data = by_wire["data"]
        items = (
            f"page.{page_names['data']}"
            if data.required and not data.nullable
            else f"{optional('data')}.unwrap_or_default()"
        )
        if data.type.nullable:
            items += ".into_iter().flatten().collect()"
        name = "list_all" + snake(op.name).removeprefix("list")
        args = ["self", *(f"{names[p.wire]}: {self.argument(p.type)}" for p in path), f"params: {params}"]
        out = "\n    /// Every item, requesting further pages only when they are needed.\n"
        out += f"    pub fn {name}({', '.join(args)}) -> BoxStream<'a, Result<{self.hint(op.pagination.item)}>> {{\n"
        for p in path:
            out += f"        let {names[p.wire]} = {names[p.wire]}.to_owned();\n"
        out += f"        crate::core::iterate_{'token' if token else 'offset'}(move |cursor| {{\n"
        out += "            let mut params = params.clone();\n"
        for p in path:
            out += f"            let {names[p.wire]} = {names[p.wire]}.clone();\n"
        out += "            async move {\n"
        if op.pagination.largest:
            out += f"                params.{fields['limit']}.get_or_insert({op.pagination.largest});\n"
        cursor = "cursor" if token else "Some(cursor)"
        out += f"                params.{fields['nextToken' if token else 'offset']} = {cursor};\n"
        call = ", ".join([*(f"&{names[p.wire]}" for p in path), "params"])
        out += f"                let page = self.{ident(op.name)}({call}).await?;\n"
        rest = optional("nextToken") if token else f"({optional('offset')}, {optional(op.pagination.total or '')})"
        return (
            out
            + f"                let rest = {rest};\n                Ok(({items}, rest))\n            }}\n        }})\n    }}\n"
        )

    def exercise(self) -> str:
        """Match arms that call each operation with arguments from a test case."""
        out = ""
        for op in self.service.operations:
            path = [p for p in op.params if p.location == "path"]
            rest = [p for p in op.params if p.location != "path"]
            fields = unique([p.wire for p in rest], ident)
            args = []
            for p in path:
                reference = "&" if p.type == Prim("string") or isinstance(p.type, Ref) else ""
                args.append(f"{reference}arg::<{self.hint(p.type)}>(case, {literal(p.wire)})")
            if op.body:
                kind = getattr(op.body, "kind", "")
                body = {"upload": "upload()", "bytes": 'b"data".to_vec()'}.get(
                    kind, f'&arg::<{self.hint(op.body)}>(case, "body")'
                )
                args.append(body if op.body_required else f"Some({body})")
            params = ""
            if rest:
                params = f"{{ let mut p = {pascal(op.group)}{pascal(op.name)}Params::default(); "
                params += "".join(f"p.{fields[p.wire]} = arg(case, {literal(p.wire)}); " for p in rest) + "p }"
            call = f"client.{ident(op.group)}()"
            name = f"{op.group}.{op.name}"
            wrap = "json"
            if op.stream:
                call = f"first({call}.{ident(op.name)}({params})).await?"
            else:
                call = f"{call}.{ident(op.name)}({', '.join([*args, params] if params else args)}).await?"
                wrap = "download" if op.response == Prim("bytes") else "json" if op.response else "empty"
            out += f"        {literal(name)} => {wrap}({call}),\n"
            if op.pagination:
                every = "list_all" + snake(op.name).removeprefix("list")
                call = f"client.{ident(op.group)}().{every}({', '.join([*args, params])})"
                out += f"        {literal(name + '#all')} => json(collect({call}).await?),\n"
        return out

    def api(self) -> str:
        body = ""
        found = groups(self.service)
        client = pascal(self.service.slug)
        for group, operations in found.items():
            parts = [self.operation(op) for op in operations]
            body += "".join(params for params, _ in parts)
            body += f"\n{doc(f'The {group} operations.')}#[derive(Clone, Copy, Debug)]\npub struct {pascal(group)}Api<'a> {{\n"
            body += "    transport: &'a Transport,\n}\n\n"
            body += f"impl<'a> {pascal(group)}Api<'a> {{\n{''.join(code for _, code in parts).lstrip(chr(10))}}}\n"
        body += f"\n/// Every documented {self.service.title} operation, grouped by resource.\n"
        body += f"#[derive(Clone, Debug)]\npub struct {client} {{\n    pub(crate) transport: Transport,\n}}\n\nimpl {client} {{\n"
        for group in found:
            body += f"    pub fn {ident(group)}(&self) -> {pascal(group)}Api<'_> {{\n"
            body += f"        {pascal(group)}Api {{ transport: &self.transport }}\n    }}\n"
        body += "}\n"
        out = f"// {header(self.service)}\n\n"
        if "BoxStream" in body:
            out += "use futures_util::stream::BoxStream;\n"
        out += "use reqwest::Method;\n\nuse super::models::*;\n"
        out += f"use crate::core::{{{'Download, ' if 'Download' in body else ''}Request, Result, Transport"
        out += "".join(f", {name}" for name in ("Upload",) if name in body) + "};\n"
        return out + body


def emit(service: Service) -> dict[str, str]:
    emitter = Emitter(service)
    top = f"// {header(service)}\n\npub mod api;\npub mod models;\n"
    return {"generated/mod.rs": top, "generated/models.rs": emitter.models(), "generated/api.rs": emitter.api()}

"""Generate the lookup tables that let one small program per language call every operation."""

import importlib
import json
from pathlib import Path

from .config import ServiceConfig
from .ir import Service
from .naming import pascal, snake


def arms(service: Service, language: str) -> str:
    module = importlib.import_module(f".emit.{language}", __package__)
    if language == "go":
        return module.Emitter(service, module.module_path()).exercise()
    return module.Emitter(service).exercise()


def python(services: list[tuple[ServiceConfig, Service]]) -> str:
    out = "from support_calls import UPLOAD, collect, first, same\n"
    out += "from unifi_unofficial_sdk.core.model import list_of, map_of, open_enum\n"
    clients = ""
    for config, service in services:
        module, name = snake(config.slug), pascal(config.slug)
        table = (
            arms(service, "python")
            .replace("(m.", f"({module}.models.")
            .replace("m.decode_", f"{module}.models.decode_")
        )
        for kind in service.types:
            table = table.replace(f"({kind.name}.from_raw", f"({module}.models.{kind.name}.from_raw")
            table = table.replace(f"={kind.name}.from_raw", f"={module}.models.{kind.name}.from_raw")
        out += f"from unifi_unofficial_sdk import {module}\n"
        clients += f"\n{module.upper()} = {{\n{table}}}\n"
        clients += f"SERVICES[{json.dumps(config.slug)}] = ({module}.{name}, {module}.Async{name}, {module.upper()})\n"
    return out + "\nSERVICES = {}\n" + clients


def typescript(services: list[tuple[ServiceConfig, Service]]) -> str:
    out = 'import { UPLOAD, collect, first, type Args, type Case, open } from "./calls.js";\n'
    body = "export async function run(url: string, test: Case): Promise<unknown> {\n  switch (test.service) {\n"
    for config, service in services:
        name, alias = pascal(config.slug), snake(config.slug)
        out += f'import * as {alias} from "unifi-unofficial-sdk/{config.slug}";\n'
        table = arms(service, "typescript").replace("types.", f"{alias}.")
        out += (
            f"\nconst {alias}Table: Record<string, (c: {alias}.{name}, a: Args) => Promise<unknown>> = {{\n{table}}};\n"
        )
        body += f"    case {json.dumps(config.slug)}:\n"
        body += f"      return {alias}Table[test.operation]!(open({alias}.{name}, url, test), test.args);\n"
    return out + "\n" + body + '  }\n  throw new Error("unknown service");\n}\n'


def go(services: list[tuple[ServiceConfig, Service]], module: str) -> str:
    imports, tables = "", ""
    body = "func run(ctx context.Context, url string, c testCase) (any, error) {\n\tswitch c.Service {\n"
    for config, service in services:
        package = config.slug.replace("-", "")
        imports += f'\t"{module}/{package}"\n'
        tables += (
            f"\nvar {package}Table = map[string]func(context.Context, *{package}.Client, testCase) (any, error){{\n"
        )
        tables += arms(service, "go") + "}\n"
        body += f"\tcase {json.dumps(config.slug)}:\n"
        if "cloud" in config.modes:
            body += f"\t\tclient, err := {package}.NewCloud(c.Key, core.WithCloudURL(url))\n"
        else:
            body += f'\t\tclient, err := {package}.NewLocal(url, c.Key)\n\t\tif c.Mode == "cloud" {{\n'
            body += f"\t\t\tclient, err = {package}.NewCloud(consoleID, c.Key, core.WithCloudURL(url))\n\t\t}}\n"
        body += f"\t\tif err != nil {{\n\t\t\treturn nil, err\n\t\t}}\n\t\treturn {package}Table[c.Operation](ctx, client, c)\n"
    body += '\t}\n\treturn nil, errors.New("unknown service")\n}\n'
    head = f'package main\n\nimport (\n\t"context"\n\t"errors"\n\n\t"{module}/core"\n{imports})\n'
    return head + tables + "\n" + body


def rust(services: list[tuple[ServiceConfig, Service]]) -> str:
    out = "use serde_json::Value;\nuse unifi_unofficial_sdk::core::{Options, Result};\n\nuse crate::calls::*;\n\n"
    body = "pub async fn run(url: &str, case: &Value) -> Result<Value> {\n"
    body += '    let options = Options::new(case["key"].as_str().unwrap_or_default());\n'
    body += '    match case["service"].as_str().unwrap_or_default() {\n'
    for config, service in services:
        module, name = snake(config.slug), pascal(config.slug)
        out += f"mod {module} {{\n    use serde_json::Value;\n    #[allow(unused_imports)]\n"
        out += f"    use unifi_unofficial_sdk::{{core::Result, {module}::{{models::*, *}}}};\n\n"
        out += "    #[allow(unused_imports)]\n    use crate::calls::*;\n\n"
        out += f"    pub async fn call(client: &{name}, case: &Value) -> Result<Value> {{\n"
        out += '        match case["operation"].as_str().unwrap_or_default() {\n' + arms(service, "rust")
        out += '            other => panic!("unknown operation {other}"),\n        }\n    }\n}\n\n'
        body += f"        {json.dumps(config.slug)} => {{\n"
        if "cloud" in config.modes:
            body += f"            let client = unifi_unofficial_sdk::{module}::{name}::cloud(options.base_url(url))?;\n"
        else:
            body += '            let client = if case["mode"] == "cloud" {\n'
            body += (
                f"                unifi_unofficial_sdk::{module}::{name}::cloud(CONSOLE_ID, options.base_url(url))?\n"
            )
            body += f"            }} else {{\n                unifi_unofficial_sdk::{module}::{name}::local(url, options)?\n            }};\n"
        body += f"            Box::pin({module}::call(&client, case)).await\n        }}\n"
    return out + body + '        other => panic!("unknown service {other}"),\n    }\n}\n'


def tables(language: str, services: list[tuple[ServiceConfig, Service]], target: Path) -> Path:
    """Write the table for `language` into `target`, next to the handwritten program that uses it."""
    if language == "go":
        module = importlib.import_module(".emit.go", __package__).module_path()
        text = go(services, module)
    else:
        text = {"python": python, "rust": rust, "typescript": typescript}[language](services)
    names = {"go": "tables.go", "python": "tables.py", "rust": "tables.rs", "typescript": "tables.ts"}
    path = target / names[language]
    path.write_text(text)
    return path

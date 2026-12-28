"""Install a published package from its registry into an empty project, then import every service."""

import json
import os
import subprocess
import sys
import tempfile
from pathlib import Path

from .errors import ToolError
from .generate import service_dir
from .registries import Registries
from .stamp import module_path


def run(command: list[object], cwd: Path, env: dict[str, str] | None = None) -> str:
    command = [str(part) for part in command]
    result = subprocess.run(command, cwd=cwd, env=os.environ | (env or {}), capture_output=True, text=True)  # noqa: S603
    if result.returncode:
        raise ToolError(f"{' '.join(command[:3])} failed:\n{(result.stdout + result.stderr)[-3000:]}")
    return result.stdout


def python(work: Path, at: Registries, name: str, version: str, services: list[str], env: dict) -> str:
    modules = {slug: f"unifi_unofficial_sdk.{service_dir('python', slug)}" for slug in services}
    program = "import importlib, json, unifi_unofficial_sdk\n"
    program += f"found = {{s: importlib.import_module(m).API_VERSION for s, m in {modules!r}.items()}}\n"
    program += "print(json.dumps(found | {'sdk': unifi_unofficial_sdk.__version__}))\n"
    (work / "main.py").write_text(program)
    run(["uv", "venv", "--quiet", "--python", sys.executable, "venv"], work)
    index = [] if at.public else ["--index", at.pypi, "--index-strategy", "first-index"]
    options = ["--quiet", "--python", "venv", "--refresh-package", name, *index]
    run(["uv", "pip", "install", *options, f"{name}=={version}"], work, env)
    return run([work / "venv" / "bin" / "python", "-I", "main.py"], work)


def typescript(work: Path, at: Registries, name: str, version: str, services: list[str], env: dict) -> str:
    imports = "".join(f'import * as s{n} from "{name}/{slug}";\n' for n, slug in enumerate(services))
    found = ", ".join(f'"{slug}": s{n}.API_VERSION' for n, slug in enumerate(services))
    program = f'import {{ VERSION }} from "{name}/core";\n{imports}'
    (work / "main.mjs").write_text(f"{program}console.log(JSON.stringify({{ {found}, sdk: VERSION }}));\n")
    (work / "package.json").write_text('{"name": "smoke", "private": true}')
    if not at.public:
        (work / ".npmrc").write_text(f"registry={at.npm}/\n")
    options = ["--silent", "--no-audit", "--no-fund", "--ignore-scripts", "--prefer-online"]
    run(["npm", "install", *options, f"{name}@{version}"], work, env)
    return run(["node", "main.mjs"], work)


def go(work: Path, at: Registries, name: str, version: str, services: list[str], env: dict) -> str:
    module = module_path(name, version)
    names = {slug: service_dir("go", slug) for slug in services}
    imports = "".join(f'\t"{module}/{package}"\n' for package in ["core", *names.values()])
    found = "".join(f'\t\t"{slug}": {package}.APIVersion,\n' for slug, package in names.items())
    program = f'package main\n\nimport (\n\t"encoding/json"\n\t"os"\n\n{imports})\n\nfunc main() {{\n'
    program += f'\tfound := map[string]string{{\n{found}\t\t"sdk": core.Version,\n\t}}\n'
    (work / "main.go").write_text(program + "\t_ = json.NewEncoder(os.Stdout).Encode(found)\n}\n")
    (work / "go.mod").write_text("module smoke\n\ngo 1.26\n")
    env = {"GOFLAGS": "-mod=mod -modcacherw", "GOWORK": "off"} | env
    run(["go", "get", f"{module}@v{version}"], work, env)
    return run(["go", "run", "."], work, env)


def rust(work: Path, at: Registries, name: str, version: str, services: list[str], env: dict) -> str:
    modules = {slug: service_dir("rust", slug) for slug in services}
    lines = "".join(
        f'    println!("{slug} {{}}", unifi_unofficial_sdk::{m}::API_VERSION);\n' for slug, m in modules.items()
    )
    (work / "src").mkdir()
    (work / "src" / "main.rs").write_text(f"fn main() {{\n{lines}}}\n")
    registry = "" if at.public else ', registry = "local"'
    # Checks that run at the same time may share a build cache, where two programs with one name would collide.
    (work / "Cargo.toml").write_text(
        f'[package]\nname = "smoke-{work.name.lower()}"\nversion = "0.0.0"\nedition = "2021"\n\n[dependencies]\n'
        f'unifi_unofficial_sdk = {{ package = "{name}", version = "={version}"{registry} }}\n'
    )
    if not at.public:
        env = env | {"CARGO_REGISTRIES_LOCAL_INDEX": f"sparse+{at.crates_index}/"}
    output = run(["cargo", "run", "--quiet"], work, env)
    return json.dumps(dict(line.split() for line in output.splitlines()) | {"sdk": version})


CHECKS = {"go": go, "python": python, "rust": rust, "typescript": typescript}


def check(at: Registries, language: str, name: str, version: str, services: list[str], env: dict) -> dict[str, str]:
    """Return the API version of every service in the installed package. Raise ToolError if anything fails."""
    with tempfile.TemporaryDirectory() as directory:
        work = Path(directory).resolve()
        found = json.loads(CHECKS[language](work, at, name, version, services, env))
    if found.pop("sdk") != version:
        raise ToolError(f"{language}: the installed package reports another version than {version}")
    return found


__all__ = ["check"]

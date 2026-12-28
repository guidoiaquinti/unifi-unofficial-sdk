"""List the public API of a built package and compare two lists.

Every language is reduced to {symbol: (signature, breaks when added)}. A symbol that disappears or whose
signature changes in any way is breaking, so a change that this file does not understand is never released
as compatible. Only additions are compatible. Packages are parsed, never run.
"""

import ast
import json
import re
import subprocess
import tarfile
import tempfile
import zipfile
from pathlib import Path

from .config import CARGO_SETTINGS, without_token
from .errors import ToolError
from .policy import Change

Surface = dict[str, tuple[str, bool]]
PROGRAMS = Path(__file__).resolve().parents[1] / "surface"


def compare(old: Surface, new: Surface) -> list[Change]:
    changes = []
    for name in sorted(set(old) - set(new)):
        if not any(parent in old and parent not in new for parent in parents(name)):
            changes.append(Change("breaking", f"Removed `{name}`"))
    for name in sorted(set(old) & set(new)):
        if old[name][0] != new[name][0]:
            changes.append(Change("breaking", f"Changed `{name}`"))
    for name in sorted(set(new) - set(old)):
        if not any(parent in new and parent not in old for parent in parents(name)):
            severity = "breaking" if new[name][1] else "added"
            changes.append(Change(severity, f"Added {'required ' if new[name][1] else ''}`{name}`"))
    return changes


def parents(name: str) -> list[str]:
    return [name[:index] for index, char in enumerate(name) if index and char in ".:( "]


def run(command: list[object], cwd: Path, env: dict[str, str] | None = None) -> str:
    result = subprocess.run(  # noqa: S603
        [str(part) for part in command], cwd=cwd, env=without_token() | (env or {}), capture_output=True, text=True
    )
    if result.returncode:
        raise ToolError(f"{command[0]} could not read the public API:\n{result.stderr[-3000:]}")
    return result.stdout


# Python


def python(package: Path, root: Path) -> Surface:
    source = package / "unifi_unofficial_sdk"
    found: Surface = {}
    exported = set()
    for node in ast.parse((source / "core" / "__init__.py").read_text()).body:
        if isinstance(node, ast.Assign) and ast.unparse(node.targets[0]) == "__all__":
            exported = set(ast.literal_eval(node.value))
    for path in sorted(source.rglob("*.py")):
        parts = path.relative_to(source).with_suffix("").parts
        module = ".".join(part for part in parts if part != "__init__")
        if module.startswith("_"):
            continue
        internal = parts[0] == "core" and parts[-1] != "client"
        for node in ast.parse(path.read_text()).body:
            name = getattr(node, "name", None)
            if isinstance(node, ast.Assign | ast.AnnAssign):
                target = node.targets[0] if isinstance(node, ast.Assign) else node.target
                name = ast.unparse(target)
            if name and not name.startswith("_") and (not internal or name in exported):
                python_symbol(f"{module}.{name}".lstrip("."), node, found, model=parts[-1] == "models")
            elif name == "__all__" and not internal and isinstance(node, ast.Assign):
                for item in ast.literal_eval(node.value):
                    found.setdefault(f"{module}.{item}".lstrip("."), ("export", False))
    return found


def python_symbol(name: str, node: ast.stmt, found: Surface, *, model: bool) -> None:
    match node:
        case ast.ClassDef():
            found[name] = (f"class({', '.join(map(ast.unparse, node.bases))})", False)
            for item in node.body:
                target = getattr(item, "name", None)
                if isinstance(item, ast.Assign | ast.AnnAssign):
                    target = ast.unparse(item.targets[0] if isinstance(item, ast.Assign) else item.target)
                if target and (target == "__init__" or not target.startswith("_")):
                    python_symbol(f"{name}.{target}", item, found, model=model)
        case ast.FunctionDef() | ast.AsyncFunctionDef():
            decorators = " ".join(f"@{ast.unparse(item)}" for item in node.decorator_list)
            found[name] = (f"{decorators} {type(node).__name__} -> {node.returns and ast.unparse(node.returns)}", False)
            positional = node.args.posonlyargs + node.args.args
            defaults = [None] * (len(positional) - len(node.args.defaults)) + node.args.defaults
            for index, (arg, default) in enumerate(zip(positional, defaults, strict=True)):
                parameter(name, str(index), arg, default, found, model)
            for arg, default in zip(node.args.kwonlyargs, node.args.kw_defaults, strict=True):
                parameter(name, "keyword", arg, default, found, model)
            for arg in filter(None, (node.args.vararg, node.args.kwarg)):
                parameter(name, "variadic", arg, node, found, model)
        case ast.AnnAssign():
            found[name] = (ast.unparse(node.annotation), False)
        case _:
            found[name] = ("value", False)


def parameter(function: str, position: str, arg: ast.arg, default, found: Surface, model: bool) -> None:
    """A new required argument breaks callers. Models are the exception: most are only received, never built,
    so the contract comparison decides, because it knows which ones are sent."""
    if arg.arg not in ("self", "cls"):
        required = default is None
        annotation = ast.unparse(arg.annotation) if arg.annotation else ""
        text = f"{position} {annotation}{'' if required else ' = ...'}"
        found[f"{function}({arg.arg}"] = (text, required and not model)


# Rust


def rust(package: Path, root: Path) -> Surface:
    target = root / "sdks" / "rust" / "target" / "surface"
    env = {"CARGO_TARGET_DIR": str(target), "RUSTC_BOOTSTRAP": "1"} | CARGO_SETTINGS
    for path in package.rglob("*"):
        path.touch()  # Packaged files carry old times, which would make Cargo reuse an earlier build.
    options = ["--quiet", "--lib", "--all-features", "--", "-Zunstable-options", "--output-format=json"]
    run(["cargo", "rustdoc", *options, "--cap-lints=allow"], package, env)
    doc = json.loads((target / "doc" / "unifi_unofficial_sdk.json").read_text())
    found: Surface = {}
    RustReader(doc["index"], found).children(doc["root"], "", set())
    return found


COMPILER_TRAITS = {"Freeze", "StructuralPartialEq", "UnsafeUnpin"}  # nobody outside the compiler can use them


def bare(node):
    """Drop what is not part of a signature: numeric IDs, which change between builds, and parameter names."""
    if isinstance(node, dict):
        return {key: bare(value) for key, value in node.items() if key not in ("id", "has_body")}
    if isinstance(node, list):
        named = [isinstance(item, list) and len(item) == 2 and isinstance(item[0], str) for item in node]
        return [bare(item[1] if pair else item) for item, pair in zip(node, named, strict=True)]
    return node


class RustReader:
    def __init__(self, index: dict, found: Surface):
        self.index, self.found = index, found

    def add(self, name: str, node, required: bool = False) -> None:
        self.found[name] = (json.dumps(bare(node), sort_keys=True), required)

    def children(self, item_id, path: str, seen: set) -> None:
        for child in self.index[str(item_id)]["inner"]["module"]["items"]:
            self.visit(child, path, seen)

    def visit(self, item_id, path: str, seen: set, rename: str | None = None) -> None:
        item = self.index.get(str(item_id))
        if item is None or (item_id, path) in seen:
            return
        seen = seen | {(item_id, path)}
        ((kind, inner),) = item["inner"].items()
        name = f"{path}::{rename or item['name']}".removeprefix("::")
        if kind == "use":
            target = self.index.get(str(inner["id"]))
            if target is None:
                self.add(name, {"use": inner["source"]})
            elif inner["is_glob"]:
                self.children(inner["id"], path, seen)
            else:
                self.visit(inner["id"], path, seen, inner["name"])
        elif kind == "module":
            self.add(name, "module")
            self.children(item_id, name, seen)
        elif kind == "struct":
            self.struct(name, item, inner)
        elif kind == "enum":
            closed = "non_exhaustive" not in json.dumps(item["attrs"])
            self.add(name, {"enum": inner["generics"], "non_exhaustive": not closed})
            for variant in inner["variants"]:
                node = self.index[str(variant)]
                fields = node["inner"]["variant"]["kind"]
                self.add(f"{name}::{node['name']}", self.resolve(fields), closed)
            self.impls(name, inner["impls"])
        elif kind == "constant":
            self.add(name, {"constant": inner["type"]})
        else:
            self.add(name, {kind: inner})

    def struct(self, name: str, item: dict, inner: dict) -> None:
        exhaustive = "non_exhaustive" not in json.dumps(item["attrs"])
        plain = inner["kind"].get("plain") if isinstance(inner["kind"], dict) else None
        self.add(name, {"struct": inner["generics"], "non_exhaustive": not exhaustive})
        if plain is None:
            self.add(f"{name}::fields", self.resolve(inner["kind"]))
        else:
            for field in plain["fields"]:
                node = self.index[str(field)]
                can_build = exhaustive and not plain["has_stripped_fields"]
                self.add(f"{name}::{node['name']}", node["inner"], can_build)
        self.impls(name, inner["impls"])

    def resolve(self, node):
        """Replace the IDs of tuple and variant fields with their types."""
        if isinstance(node, int):
            return self.index[str(node)]["inner"]
        if isinstance(node, dict):
            return {key: self.resolve(value) for key, value in node.items() if key != "has_stripped_fields"}
        return [self.resolve(item) for item in node] if isinstance(node, list) else node

    def impls(self, name: str, impls: list) -> None:
        for item_id in impls:
            node = self.index[str(item_id)]["inner"]["impl"]
            if node["blanket_impl"] or (node["trait"] and node["trait"]["path"] in COMPILER_TRAITS):
                continue
            if node["trait"]:
                trait = f"{node['trait']['path']} {json.dumps(bare(node['trait']['args']), sort_keys=True)}"
                self.add(f"{name}: {trait}", {"negative": node["is_negative"]})
                continue
            for method in node["items"]:
                item = self.index.get(str(method))
                if item:
                    self.add(f"{name}::{item['name']}", item["inner"])


# Shared


def go(package: Path, root: Path) -> Surface:
    env = {"GOWORK": "off", "GOFLAGS": "-mod=mod"}
    return json.loads(run(["go", "run", PROGRAMS / "go" / "main.go", package], PROGRAMS, env))


def typescript(package: Path, root: Path) -> Surface:
    compiler = root / "sdks" / "typescript" / "node_modules" / "typescript" / "lib" / "typescript.js"
    return json.loads(run(["node", PROGRAMS / "typescript.mjs", compiler, package], package))


READERS = {"go": go, "python": python, "rust": rust, "typescript": typescript}


def unpack(language: str, files: list[Path], target: Path) -> Path:
    """Unpack a built package and return the directory that holds its sources."""
    suffix = {"go": ".zip", "python": ".whl", "rust": ".crate", "typescript": ".tgz"}[language]
    archive = next(path for path in files if path.suffix == suffix)
    if language in ("go", "python"):
        with zipfile.ZipFile(archive) as bundle:
            bundle.extractall(target)  # noqa: S202 - zipfile drops absolute paths and ".." itself
        return next(target.rglob("go.mod")).parent if language == "go" else target
    with tarfile.open(archive) as bundle:
        bundle.extractall(target, filter="data")
    return next(path for path in target.iterdir() if path.is_dir())


# Where a package states the oldest language version it supports. Raising it breaks users.
MINIMUM = {
    "go": ("go.mod", r"^go (\S+)$"),
    "python": ("*.dist-info/METADATA", r"^Requires-Python: (.+)$"),
    "rust": ("Cargo.toml", r'^rust-version = "(.+)"$'),
    "typescript": ("package.json", r'"node": "(.+?)"'),
}


def minimum(language: str, package: Path) -> str:
    pattern, expression = MINIMUM[language]
    found = re.search(expression, next(package.glob(pattern)).read_text(), re.MULTILINE)
    if not found:
        raise ToolError(f"{language}: the package does not state the oldest version it supports")
    return found[1]


def surface(root: Path, language: str, files: list[Path]) -> Surface:
    with tempfile.TemporaryDirectory() as directory:
        package = unpack(language, files, Path(directory).resolve())
        found = {name: (text, required) for name, (text, required) in READERS[language](package, root).items()}
        oldest = minimum(language, package)
    if not found:
        raise ToolError(f"{language}: the package has no public API")
    return found | {f"oldest {language} version": (oldest, False)}


__all__ = ["Surface", "compare", "surface", "unpack"]

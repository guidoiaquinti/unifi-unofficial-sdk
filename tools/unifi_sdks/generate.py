"""Generate code into a temporary directory, then replace only the generated files."""

import importlib
import shutil
import subprocess
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from .config import LANGUAGES, ROOT, load_services
from .errors import EmitError
from .ir import Service, build
from .lock import Lock
from .naming import snake
from .normalize import Patch, normalize

SERVICE_ROOT = {
    "go": "sdks/go",
    "python": "sdks/python/src/unifi_unofficial_sdk",
    "rust": "sdks/rust/src",
    "typescript": "sdks/typescript/src",
}


def service_dir(language: str, slug: str) -> str:
    return {"go": slug.replace("-", ""), "typescript": slug}.get(language, snake(slug))


def load_parts(root: Path, slug: str, language: str, digest: str | None = None) -> tuple[Service, dict]:
    """The model of a locked contract and the normalized document it was built from. `digest` selects another
    stored contract."""
    lock = Lock(root)
    entry, contract = lock.load(slug, language) if digest is None else lock.stored(slug, digest)
    patch = Patch.load(root, slug)
    config = load_services(root)[slug]
    normalized = normalize(slug, contract.doc, patch)
    version = entry.url_version if entry else ""
    return build(slug, config.title, normalized, patch, version=version, streams=config.streams), normalized.doc


def load_model(root: Path, slug: str, language: str) -> Service:
    return load_parts(root, slug, language)[0]


def format_command(language: str, files: list[str]) -> list[str] | None:
    return {
        "go": ["gofmt", "-w", *files],
        "python": ["ruff", "format", "--isolated", "--line-length", "120", *files],
        "rust": ["rustfmt", "--edition", "2021", *files],
    }.get(language)


def write(service: Service, language: str, target: Path) -> None:
    """Write generated files for one service. `target` is untouched if emitting or formatting fails."""
    emitter = importlib.import_module(f".emit.{language}", __package__)
    with tempfile.TemporaryDirectory() as directory:
        stage = Path(directory)
        paths = []
        for name, text in emitter.emit(service).items():
            path = stage / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(text, encoding="utf-8")
            paths.append(path)
        if command := format_command(language, [str(path) for path in paths]):
            result = subprocess.run(command, capture_output=True, text=True, cwd=stage)  # noqa: S603
            if result.returncode:
                raise EmitError(f"{service.slug}/{language}: generated code is not valid:\n{result.stderr[:2000]}")
        shutil.rmtree(target / "generated", ignore_errors=True)
        for old in target.glob("zz_generated_*"):
            old.unlink()
        for path in paths:
            final = target / path.relative_to(stage)
            final.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(path, final)


def generate(root: Path, slug: str, language: str) -> Path:
    target = root / SERVICE_ROOT[language] / service_dir(language, slug)
    write(load_model(root, slug, language), language, target)
    return target


def generate_all(root: Path, service: str | None = None, language: str | None = None) -> list[str]:
    services = load_services(root)
    if service and service not in services:
        raise EmitError(f"unknown service {service!r}; known: {', '.join(services)}")
    pairs = [(s, x) for s in services for x in LANGUAGES if service in (None, s) and language in (None, x)]
    with ThreadPoolExecutor(4) as pool:
        paths = pool.map(lambda pair: generate(root, *pair), pairs)
        return [f"{slug}/{lang}: {path.relative_to(root)}" for (slug, lang), path in zip(pairs, paths, strict=True)]


__all__ = ["ROOT", "generate", "generate_all", "load_model", "write"]

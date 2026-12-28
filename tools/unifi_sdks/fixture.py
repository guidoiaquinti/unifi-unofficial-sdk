"""A disposable repository built from small, original fixture contracts, and an upstream that can change.

The copy has redistribution set to granted, so it behaves like the repository after launch. It is a git
repository of its own in a temporary directory and has no remote.
"""

import copy
import json
import shutil
import subprocess
from pathlib import Path

from .config import LANGUAGES, load_services
from .generate import generate_all
from .lock import Lock
from .sync import Fixture
from .workspace import copy_repository


class Upstream(Fixture):
    """Contracts that a test can change."""

    def __init__(self, root: Path, contracts: Path):
        super().__init__(root)
        self.documents = {path.stem: json.loads(path.read_text()) for path in sorted(contracts.glob("*.json"))}
        self.versions = dict.fromkeys(self.documents, "v1.0.0")
        self.write()

    def document(self, service: str) -> dict:
        return copy.deepcopy(self.documents[service])

    def publish(self, service: str, document: dict | str, version: str | None = None) -> None:
        self.documents[service] = document
        self.versions[service] = version or self.versions[service]
        self.write()

    def withdraw(self, service: str) -> None:
        del self.documents[service]
        self.write()

    def write(self) -> None:
        shutil.rmtree(self.root, ignore_errors=True)
        text = "# Fixture index\n\n## OpenAPI Specifications\n\n"
        for service, document in self.documents.items():
            path = f"{service}/{self.versions[service]}/openapi.json"
            text += f"- [{service.title()} OpenAPI Spec](https://developer.ui.com/{path})\n"
            (self.root / path).parent.mkdir(parents=True)
            (self.root / path).write_text(document if isinstance(document, str) else json.dumps(document))
        (self.root / "llms.txt").write_text(text)


def git(root: Path, *args: str) -> str:
    identity = ["-c", "user.name=fixture", "-c", "user.email=fixture@example.invalid", "-c", "commit.gpgsign=false"]
    result = subprocess.run(["git", *identity, *args], cwd=root, check=True, capture_output=True, text=True)  # noqa: S603, S607
    return result.stdout.strip()


def commit_all(root: Path, message: str) -> None:
    git(root, "add", "--all")
    git(root, "commit", "--quiet", "--message", message)


def create(source: Path, target: Path, upstream: Upstream) -> Path:
    """Copy the project into `target`, lock the fixture contracts, generate, and commit everything."""
    copy_repository(source, target)
    for name in ("specs", "patches"):
        shutil.rmtree(target / name, ignore_errors=True)
    config = target / "config" / "release.toml"
    config.write_text(config.read_text().replace('redistribution = "undecided"', 'redistribution = "granted"'))
    ignore = target / ".gitignore"
    kept = ignore.read_text().split("# Official contracts")[0]
    ignore.write_text(kept + "sdks/rust/target\nsdks/typescript/node_modules\n")
    lock, index = Lock(target), upstream.index()
    for slug in load_services(target):
        lock.add(
            upstream.contract(index[slug]),
            url_version=index[slug].version,
            source_url=index[slug].url,
            languages=list(LANGUAGES),
        )
    lock.save()
    generate_all(target)
    git(target, "init", "--quiet", "--initial-branch", "main")
    git(target, "config", "commit.gpgsign", "false")
    git(target, "config", "user.name", "fixture")
    git(target, "config", "user.email", "fixture@example.invalid")
    commit_all(target, "Start from the fixture contracts")
    return target

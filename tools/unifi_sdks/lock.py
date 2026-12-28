"""The version-controlled lock, and the local store of raw contracts it points to.

Contracts are stored by content hash. Each service/language pair points to one, so a
language can stay on its last good contract while the others move on.
"""

import json
import os
import tempfile
from dataclasses import asdict, dataclass
from pathlib import Path

from .contract import Contract, parse_contract, sha256
from .errors import LockError

SCHEMA = 1


@dataclass(frozen=True)
class Entry:
    service: str
    url_version: str
    declared_version: str
    openapi: str
    source_url: str
    operations: int
    raw_sha256: str
    semantic_sha256: str


def write_atomic(path: Path, data: bytes) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    handle, name = tempfile.mkstemp(dir=path.parent, prefix=f".{path.name}.")
    try:
        with os.fdopen(handle, "wb") as file:
            file.write(data)
        os.chmod(name, 0o644)
        os.replace(name, path)
    except BaseException:
        os.unlink(name)
        raise


class Lock:
    def __init__(self, root: Path):
        self.directory = root / "specs" / "lock"
        self.store = root / "specs" / "raw"
        self.contracts: dict[str, Entry] = {}
        self.targets: dict[str, dict[str, str]] = {}
        for path in sorted(self.directory.glob("*.json")):
            data = json.loads(path.read_text())
            if data.get("schema") != SCHEMA:
                raise LockError(f"{path}: unsupported lock schema {data.get('schema')!r}")
            self.contracts |= {digest: Entry(**entry) for digest, entry in data["contracts"].items()}
            self.targets[path.stem] = data["targets"]

    def save(self) -> None:
        """Write one file per service, so updates of different services never touch the same file."""
        for service, languages in self.targets.items():
            data = {
                "schema": SCHEMA,
                "contracts": {digest: asdict(self.contracts[digest]) for digest in sorted(set(languages.values()))},
                "targets": dict(sorted(languages.items())),
            }
            write_atomic(self.directory / f"{service}.json", (json.dumps(data, indent=2) + "\n").encode())

    def raw_path(self, service: str, digest: str) -> Path:
        return self.store / service / f"{digest}.json"

    def add(self, contract: Contract, *, url_version: str, source_url: str, languages: list[str]) -> Entry:
        """Store a contract and point `languages` at it. Nothing is written to the lock until save()."""
        entry = Entry(
            service=contract.service,
            url_version=url_version,
            declared_version=str(contract.doc["info"].get("version", "")),
            openapi=contract.doc["openapi"],
            source_url=source_url,
            operations=len(contract.operations()),
            raw_sha256=contract.raw_sha256,
            semantic_sha256=contract.semantic_sha256,
        )
        write_atomic(self.raw_path(contract.service, entry.raw_sha256), contract.raw)
        self.contracts[entry.raw_sha256] = entry
        self.targets.setdefault(contract.service, {}).update(dict.fromkeys(languages, entry.raw_sha256))
        return entry

    def load(self, service: str, language: str) -> tuple[Entry, Contract]:
        """Return the locked contract, failing if the stored bytes are missing or changed."""
        try:
            entry = self.contracts[self.targets[service][language]]
        except KeyError:
            raise LockError(f"{service}/{language} is not locked; run: make sync SERVICE={service}") from None
        return entry, self.stored(service, entry.raw_sha256)[1]

    def stored(self, service: str, digest: str) -> tuple[Entry | None, Contract]:
        """Return any stored contract, checked against its hash."""
        path = self.raw_path(service, digest)
        if not path.exists():
            raise LockError(f"{service}: contract {digest} is not in {self.store}; run: make bootstrap")
        raw = path.read_bytes()
        if sha256(raw) != digest:
            raise LockError(f"{service}: {path} does not match the locked hash {digest}")
        return self.contracts.get(digest), parse_contract(service, raw)

    def missing_services(self, current: set[str]) -> list[str]:
        return sorted(set(self.targets) - current)

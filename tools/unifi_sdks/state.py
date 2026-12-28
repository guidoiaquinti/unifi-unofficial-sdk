"""What the automation remembers between runs: changes that wait for confirmation, and release manifests.

In production this directory is a checkout of the `automation-state` branch. Files are written only when
their content changes, so a run that finds nothing leaves nothing to commit.
"""

import json
import re
from dataclasses import asdict, dataclass, field
from datetime import UTC, datetime
from pathlib import Path

from .lock import write_atomic


def now() -> datetime:
    return datetime.now(UTC).replace(microsecond=0)


def parse_time(text: str) -> datetime:
    return datetime.fromisoformat(text)


@dataclass
class Release:
    """One version of one package. The version and checksums are fixed here before anything is uploaded."""

    language: str
    name: str
    version: str
    previous: str | None
    severity: str
    created: str
    commit: str
    fingerprint: str
    contracts: dict[str, dict[str, str]]
    files: dict[str, str]
    notes: str
    published: bool = False
    verified: bool = False

    @property
    def tag(self) -> str:
        """Go requires this form. The other languages follow it."""
        return f"sdks/{self.language}/v{self.version}"


@dataclass
class State:
    root: Path
    candidates: dict[str, dict] = field(default_factory=dict)

    @classmethod
    def load(cls, root: Path) -> "State":
        path = root / "candidates.json"
        return cls(root, json.loads(path.read_text()) if path.exists() else {})

    def save_candidates(self) -> None:
        self._write("candidates.json", dict(sorted(self.candidates.items())))

    def seen(self, service: str, digest: str, version: str, at: datetime) -> datetime:
        """Remember a contract that differs from the lock, and return when it was first seen."""
        known = self.candidates.get(service, {})
        if known.get("sha256") != digest:
            since = known.get("waiting_since", at.isoformat())
            known = {"sha256": digest, "version": version, "first_seen": at.isoformat(), "waiting_since": since}
            known["passed"] = []  # languages whose tests passed with this contract
            self.candidates[service] = known
        return parse_time(known["first_seen"])

    def releases(self, language: str) -> list[Release]:
        """Every release of a package, oldest first."""
        found = [Release(**json.loads(p.read_text())) for p in (self.root / "releases" / language).glob("*.json")]
        return sorted(found, key=lambda item: [int(part) for part in re.findall(r"\d+", item.version)])

    def latest(self, language: str) -> Release | None:
        return next(reversed(self.releases(language)), None)

    def last_breaking(self, language: str) -> datetime | None:
        times = [parse_time(item.created) for item in self.releases(language) if item.severity == "breaking"]
        return max(times, default=None)

    def save(self, release: Release) -> None:
        self._write(f"releases/{release.language}/{release.version}.json", asdict(release))

    def heartbeat(self, at: datetime) -> None:
        self._write("heartbeat.json", {"at": at.isoformat()})

    def _write(self, name: str, data: dict) -> None:
        content = (json.dumps(data, indent=2) + "\n").encode()
        path = self.root / name
        if (path.read_bytes() if path.exists() else b"{}\n") != content:
            write_atomic(path, content)

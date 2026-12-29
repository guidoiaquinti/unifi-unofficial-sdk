"""Typed access to config/."""

import os
import tomllib
from dataclasses import dataclass
from pathlib import Path

from .errors import ToolError

ROOT = Path(__file__).resolve().parents[2]
# Debug information and incremental state are never used by checks, and they take gigabytes.
CARGO_SETTINGS = {"CARGO_BUILD_JOBS": "4", "CARGO_INCREMENTAL": "0", "CARGO_PROFILE_DEV_DEBUG": "0"}

TITLES = {"go": "Go", "python": "Python", "rust": "Rust", "typescript": "TypeScript"}
LANGUAGES = tuple(TITLES)


def without_token() -> dict[str, str]:
    """The environment for programs that run code of the SDKs or of their dependencies."""
    return {name: value for name, value in os.environ.items() if name not in ("GH_TOKEN", "GITHUB_TOKEN")}


def read(root: Path, name: str) -> dict:
    return tomllib.loads((root / "config" / name).read_text())


@dataclass(frozen=True)
class ServiceConfig:
    slug: str
    title: str
    modes: tuple[str, ...]  # cloud, local, connector
    prefix: str
    streams: str = ""


def load_services(root: Path = ROOT) -> dict[str, ServiceConfig]:
    return {
        slug: ServiceConfig(slug, item["title"], tuple(item["modes"]), item["prefix"], item.get("streams", ""))
        for slug, item in read(root, "services.toml").items()
    }


@dataclass(frozen=True)
class Packages:
    repository: str
    license: str
    names: dict[str, str]


def load_packages(root: Path = ROOT) -> Packages:
    data = read(root, "packages.toml")
    if set(data["names"]) != set(LANGUAGES):
        raise ToolError(f"config/packages.toml must name exactly these packages: {', '.join(LANGUAGES)}")
    return Packages(data["repository"], data["license"], data["names"])


def load_notes(language: str, root: Path = ROOT) -> list[str]:
    """What the owner wrote about changes in the handwritten code of a package."""
    found = []
    for note in read(root, "notes.toml").get("note", []):
        text, names = note.get("text"), set(note.get("packages", ()))
        if not isinstance(text, str) or not text.strip() or "\n" in text or not names or names - set(LANGUAGES):
            raise ToolError(f"config/notes.toml: each note needs one line of text and known packages: {note}")
        if language in names:
            found.append(text)
    return found


@dataclass(frozen=True)
class Policy:
    initial: str
    stable: tuple[str, ...]
    confirm_hours: float
    release_days: float
    breaking_days: float
    max_removed_share: float
    max_pending_days: float
    actions: dict[str, str]
    accept: tuple[str, ...]
    ignored: tuple[str, ...]


def load_policy(root: Path = ROOT) -> Policy:
    data = read(root, "release.toml")
    limits = data["limits"]
    policy = Policy(
        data["versions"]["initial"],
        tuple(data["versions"]["stable"]),
        limits["confirm_breaking_after_hours"],
        limits["days_between_releases"],
        limits["days_between_breaking_releases"],
        limits["max_removed_share"],
        limits["max_pending_days"],
        data["actions"],
        tuple(data["overrides"]["accept"]),
        tuple(data["overrides"]["ignore_services"]),
    )
    if set(policy.actions) != {"fix", "added", "breaking"} or set(policy.actions.values()) - {"publish", "hold"}:
        raise ToolError('config/release.toml: set fix, added and breaking to "publish" or "hold"')
    if unknown := set(policy.stable) - set(LANGUAGES):
        raise ToolError(f"config/release.toml: unknown languages in stable: {sorted(unknown)}")
    return policy

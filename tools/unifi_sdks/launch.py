"""Report which of the owner's setup steps remain. It only reads."""

import json
import re
import subprocess
from dataclasses import dataclass
from pathlib import Path

from . import placeholder
from .config import LANGUAGES, Packages, load_packages, load_policy
from .errors import ToolError
from .forge import GitHubForge
from .registries import Registries, get, index_path
from .state import State

SECRETS = {"AUTOMATION_APP_PRIVATE_KEY"}
VARIABLES = {"AUTOMATION_APP_CLIENT_ID"}
ENVIRONMENTS = {"automation", "release"}


@dataclass(frozen=True)
class Step:
    number: int
    title: str
    done: bool | None  # None: cannot be checked from here
    detail: str = ""


def permission(root: Path) -> list[Step]:
    granted = load_policy(root).permission == "granted"
    steps = [Step(1, "Settle redistribution of the contracts and generated code", granted, "config/release.toml")]
    ignored = "specs/raw/" in (root / ".gitignore").read_text()
    detail = "remove the block about official contracts from .gitignore, then commit specs/ and sdks/"
    return [*steps, Step(1, "Commit contracts and generated code", granted and not ignored, detail)]


def examples(packages: Packages) -> list[str]:
    return [x for x, name in packages.names.items() if "example" in name] + (
        ["repository"] if "example" in packages.repository else []
    )


def exists(packages: Packages, language: str) -> bool:
    """Whether the public registry has a package with this name."""
    at, name = Registries(), packages.names[language]
    url = {
        "python": f"{at.pypi}/{name}/",
        "rust": f"{at.crates_index}/{index_path(name)}",
        "typescript": f"{at.npm}/{name.replace('/', '%2F')}",
    }[language]
    return get(url, "*/*") is not None


def names(root: Path, online: bool) -> list[Step]:
    packages = load_packages(root)
    example = examples(packages)
    detail = f"config/packages.toml still has example values: {', '.join(example)}" if example else ""
    steps = [Step(2, "Choose the public names", not example, detail)]
    if not online or example:
        return [*steps, Step(2, "Check that the names are free", None, "needs the final names and a connection")]
    for language, registry in {"python": "PyPI", "rust": "crates.io", "typescript": "npm"}.items():
        free, detail = True, ""
        try:
            if exists(packages, language):
                free, detail = None, "it exists; continue only if it is yours"
        except ToolError as error:
            free, detail = None, str(error)
        steps.append(Step(2, f"{packages.names[language]} is free on {registry}", free, detail))
    return steps


def origin(root: Path) -> str:
    result = subprocess.run(  # noqa: S603
        ["git", "-C", str(root), "remote", "get-url", "origin"],  # noqa: S607
        capture_output=True,
        text=True,
    )
    return result.stdout.strip()


def listed(root: Path, *command: str) -> set[str] | None:
    """Names from a JSON list that `gh` prints, or None if it cannot be read."""
    try:
        return {item["name"] for item in json.loads(GitHubForge(root).gh(*command))}
    except (ToolError, OSError, ValueError):
        return None


def accounts(root: Path, online: bool) -> list[Step]:
    if not re.search(r"github\.com", origin(root)):
        return [Step(3, "Create the GitHub repository and push", False, "this checkout has no GitHub remote")]
    if not online:
        return [Step(3, "Check the GitHub settings", None, "run without --offline")]
    found = {
        "secrets": (SECRETS, listed(root, "secret", "list", "--env", "automation", "--json", "name")),
        "variables": (VARIABLES, listed(root, "variable", "list", "--json", "name")),
        "environments": (
            ENVIRONMENTS,
            listed(root, "api", "repos/{owner}/{repo}/environments", "--jq", "[.environments[] | {name}]"),
        ),
        "rules for the default branch": (
            {"required_status_checks", "pull_request"},
            listed(root, "api", "repos/{owner}/{repo}/rules/branches/main", "--jq", "[.[] | {name: .type}]"),
        ),
    }
    steps = []
    for title, (wanted, present) in found.items():
        done = None if present is None else wanted <= present
        detail = "gh could not read them" if present is None else f"missing: {', '.join(sorted(wanted - present))}"
        steps.append(Step(3, f"GitHub {title}", done, "" if done else detail))
    return steps


def releases(root: Path, state: State, online: bool) -> list[Step]:
    packages = load_packages(root)
    done, detail = None, "needs the final names and a connection"
    if online and not examples(packages):
        try:
            done = all(exists(packages, language) for language in placeholder.LANGUAGES)
            detail = "" if done else "make placeholders"
        except ToolError as error:
            detail = str(error)
    missing = [x for x in LANGUAGES if not any(item.verified for item in state.releases(x))]
    unverified = f"no verified release yet: {', '.join(missing)}" if missing else ""
    return [
        Step(4, "Upload the placeholders for npm and crates.io", done, detail),
        Step(4, "Publish the first release of each package", not missing, unverified),
    ]


def switches(root: Path, online: bool) -> list[Step]:
    steps = []
    for number, (name, title) in enumerate({"AUTO_MERGE": "automatic merging", "PUBLISH": "publishing"}.items()):
        value = None
        if online and "github.com" in origin(root):
            try:
                value = GitHubForge(root).gh("variable", "get", name).strip() == "on"
            except (ToolError, OSError):
                value = False
        detail = "" if value else f"gh variable set {name} --body on" + (", after one full cycle" if number else "")
        steps.append(Step(5, f"Turn on {title}", value if value is not None else False, detail))
    return steps


def check(root: Path, state: State, *, online: bool) -> list[str]:
    steps = [
        *permission(root),
        *names(root, online),
        *accounts(root, online),
        *releases(root, state, online),
        *switches(root, online),
    ]
    marks = {True: "[x]", False: "[ ]", None: "[?]"}
    lines = [
        f"{marks[step.done]} {step.number}. {' - '.join(filter(None, (step.title, step.detail)))}" for step in steps
    ]
    remaining, unknown = (sum(step.done is value for step in steps) for value in (False, None))
    return [*lines, "", f"{remaining} steps remain, {unknown} cannot be checked from here. See docs/owner-setup.md."]

"""Release decisions as pure functions. Nothing here reads files, the clock or the network."""

import re
from collections.abc import Iterable
from dataclasses import dataclass
from datetime import datetime

from .errors import ToolError

SEVERITIES = ("none", "fix", "added", "breaking")


@dataclass(frozen=True, order=True)
class Change:
    severity: str
    text: str


def code(text: object) -> str:
    """Upstream text as inline Markdown code. It cannot end the code early, so it cannot mention a person,
    add a link or start a new line."""
    return f"`{' '.join(str(text).split()).replace('`', chr(39))}`"


def fenced(text: object) -> str:
    """Any text as a Markdown block, which it cannot leave. Error messages can quote upstream text."""
    return f"```text\n{str(text).strip().replace('```', chr(39) * 3)}\n```"


def worst(severities: Iterable[str]) -> str:
    return max(severities, key=SEVERITIES.index, default="none")


def severity_of(changes: Iterable[Change]) -> str:
    return worst(change.severity for change in changes)


def next_version(current: str, severity: str, *, stable: bool = False) -> str:
    match = re.fullmatch(r"(\d+)\.(\d+)\.(\d+)", current)
    if not match or severity not in SEVERITIES[1:]:
        raise ToolError(f"cannot choose a version after {current!r} for a {severity!r} change")
    major, minor, patch = map(int, match.groups())
    if major == 0:
        if stable:
            return "1.0.0"
        return f"0.{minor + 1}.0" if severity == "breaking" else f"0.{minor}.{patch + 1}"
    if severity == "breaking":
        return f"{major + 1}.0.0"
    return f"{major}.{minor + 1}.0" if severity == "added" else f"{major}.{minor}.{patch + 1}"


def is_open(last: datetime | None, days: int, now: datetime) -> bool:
    """Whether enough days passed since `last`. Calendar days, because scheduled runs drift by minutes."""
    return last is None or (now.date() - last.date()).days >= days


def too_much_removed(old: set, new: set, share: float) -> bool:
    return len(old - new) > share * len(old)

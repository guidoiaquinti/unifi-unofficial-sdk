"""What a run without credentials hands to the step that has them: files and text, never code to run."""

import hashlib
import json
import re
from dataclasses import asdict, dataclass, field
from datetime import datetime, timedelta
from pathlib import Path

from .config import load_services
from .errors import ToolError, explain
from .forge import Forge
from .generate import SERVICE_ROOT, service_dir
from .policy import fenced
from .state import parse_time

BRANCH = "update/"
FRESH = timedelta(hours=6)  # less than the time between two scheduled runs


@dataclass
class Proposal:
    """One pull request. `lock` is the hash of the lock file that it was compared with."""

    service: str
    lock: str
    title: str
    body: str
    auto: bool
    clear: list[str]
    files: list[str]


@dataclass
class Outbox:
    root: Path
    proposals: list[Proposal] = field(default_factory=list)
    problems: dict[str, tuple[str, str]] = field(default_factory=dict)  # issue key: (title, text)
    lines: list[str] = field(default_factory=list)  # the report
    settled: list[str] = field(default_factory=list)  # services that this run evaluated completely
    index_read: bool = False
    created: str = ""

    def save(self) -> None:
        self.root.mkdir(parents=True, exist_ok=True)
        data = {"proposals": [asdict(item) for item in self.proposals], "problems": self.problems, "lines": self.lines}
        data |= {"settled": self.settled, "index_read": self.index_read, "created": self.created}
        (self.root / "report.json").write_text(json.dumps(data, indent=2) + "\n")

    @classmethod
    def load(cls, root: Path) -> "Outbox":
        data = json.loads((root / "report.json").read_text())
        problems = {key: (title, text) for key, (title, text) in data["problems"].items()}
        proposals = [Proposal(**item) for item in data["proposals"]]
        return cls(root, proposals, problems, data["lines"], data["settled"], data["index_read"], data["created"])

    def check_age(self, at: datetime) -> None:
        """Refuse the results of an old run that somebody repeats. Upstream may have withdrawn its contract since."""
        if abs(at - parse_time(self.created)) > FRESH:
            raise ToolError(f"these results are from {self.created}. Start a new run instead of repeating an old one")

    def files(self, service: str) -> Path:
        return self.root / "files" / service

    def knows(self, key: str, services: set[str]) -> bool:
        """Whether this run learned enough to close the issue with this key. An outage teaches nothing."""
        name = key.removeprefix("update/")
        return name in self.settled if name in services else self.index_read


def lock_hash(root: Path, service: str) -> str:
    path = root / "specs" / "lock" / f"{service}.json"
    return hashlib.sha256(path.read_bytes()).hexdigest() if path.exists() else ""


def owned(service: str) -> list[str]:
    """Patterns for the only paths that an update of one service may change."""
    slug = re.escape(service)
    generated = [
        rf"{SERVICE_ROOT[language]}/{re.escape(service_dir(language, service))}/generated/[A-Za-z0-9_.]+"
        for language in ("python", "rust", "typescript")
    ]
    go = rf"{SERVICE_ROOT['go']}/{re.escape(service_dir('go', service))}/zz_generated_[a-z_]+\.go"
    return [rf"specs/lock/{slug}\.json", rf"specs/raw/{slug}/[0-9a-f]{{64}}\.json", go, *generated]


def generated_paths(service: str, language: str) -> str:
    """The git path pattern of one service's generated code in one language."""
    directory = f"{SERVICE_ROOT[language]}/{service_dir(language, service)}"
    return f"{directory}/zz_generated_*" if language == "go" else f"{directory}/generated"


# The dependency bot changes these without changing what a package asks its users to install. Go has no
# separate lock file, and its modules stay compatible within a major version.
LOCK_FILES = r"uv\.lock|sdks/go/go\.(mod|sum)|sdks/rust/Cargo\.lock|sdks/typescript/package-lock\.json"


def merge_dependencies(forge: Forge, *, auto_merge: bool) -> list[str]:
    """Let the dependency bot's pull requests merge after the same checks, if they only touch lock files."""
    done = []
    for request in forge.dependency_requests():
        # GitHub lists at most 100 files, so a longer list may hide others.
        listed = 0 < len(request.files) < 100
        wanted = auto_merge and listed and all(re.fullmatch(LOCK_FILES, name) for name in request.files)
        if wanted != request.auto_merge:
            forge.set_auto_merge(request, request.commit, wanted)
            done.append(f"auto-merge {'on' if wanted else 'off'}: {request.title}")
    return done


def send(outbox: Outbox, forge: Forge, *, auto_merge: bool) -> list[str]:
    """Open, refresh or close pull requests, and keep one issue per problem."""
    done, problems, services = [], dict(outbox.problems), set(load_services(forge.root))
    for item in outbox.proposals:
        try:
            result = propose(outbox, item, forge, services, auto_merge=auto_merge)
        except Exception as error:  # noqa: BLE001 - one proposal must not stop the others
            text = f"The pull request could not be opened:\n\n{fenced(explain(error))}"
            problems[f"update/{item.service}"] = (f"The update of {item.service} cannot be proposed", text)
            result = "failed"
        done.append(f"pull request {result}: {item.title}")
    finished = set(outbox.settled) - {item.service for item in outbox.proposals}
    for request in forge.pull_requests():
        if request.branch.removeprefix(BRANCH) in finished and request.branch.startswith(BRANCH):
            forge.close_pull_request(request, "The official contract no longer differs in a way that can be released.")
            done.append(f"pull request closed: {request.title}")
    return done + forge.sync_issues("update/", problems, known=lambda key: outbox.knows(key, services))


def propose(outbox: Outbox, item: Proposal, forge: Forge, services: set[str], *, auto_merge: bool) -> str:
    """Check one proposal, which comes from a job that ran generated code, and hand it to the forge."""
    if item.service not in services:
        raise ToolError(f"refusing to change the unknown service {item.service!r}")
    if set(item.clear) - {generated_paths(item.service, language) for language in SERVICE_ROOT}:
        raise ToolError(f"refusing to clear {item.clear}")
    if item.lock != lock_hash(forge.root, item.service):
        return "skipped, because the default branch changed since it was prepared"
    source, files = outbox.files(item.service), {}
    for name in item.files:
        path = source / name
        if not any(re.fullmatch(pattern, name) for pattern in owned(item.service)) or path.is_symlink():
            raise ToolError(f"refusing to change {name}")
        files[name] = path.read_bytes()
    auto = auto_merge and item.auto
    return forge.propose(BRANCH + item.service, files, item.title, item.body, clear=tuple(item.clear), auto=auto)

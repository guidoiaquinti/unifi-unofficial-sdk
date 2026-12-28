"""Run the whole loop on fixture contracts, a local git repository and local registries.

Everything is real except the upstream, the clock, the forge and the registry servers: code is generated,
compiled and tested, and packages are published and installed with each language's own client. Nothing
outside a temporary directory changes.
"""

import json
import subprocess
import tempfile
import time
from datetime import UTC, datetime, timedelta
from pathlib import Path

from . import fixture, local_registry, release
from .config import CARGO_SETTINGS
from .errors import ToolError
from .forge import LocalForge
from .lock import Lock
from .outbox import send
from .registries import Registries
from .state import State
from .update import update

START = datetime(2027, 1, 4, 6, 17, tzinfo=UTC)
RULE = "/v1/sites/{siteId}/acl-rules/{ruleId}"
ALL = {"go", "python", "rust", "typescript"}
PARTS = ("changes", "failures")


def expect(condition: object, message: str) -> None:
    if not condition:
        raise ToolError(f"simulation: {message}")


class Simulation:
    def __init__(self, source: Path, work: Path, registry: local_registry.Registry):
        self.source, self.work, self.registry = source, work, registry
        self.at = Registries.at(registry.url)
        self.upstream = fixture.Upstream(work / "upstream", source / "tests" / "fixtures" / "simulation")
        self.root = fixture.create(source, work / "repository", self.upstream)
        self.forge = LocalForge(self.root, work / "forge")
        self.now, self.runs = START, 0
        self.report: list[str] = []
        modules = subprocess.run(["go", "env", "GOMODCACHE"], check=True, capture_output=True, text=True)  # noqa: S607
        self.modules = modules.stdout.strip()

    def say(self, text: str) -> None:
        print(text, flush=True)
        self.report.append(text)

    def environment(self, language: str) -> dict[str, str]:
        if language == "rust":
            return {"CARGO_TARGET_DIR": str(self.source / "sdks/rust/target/smoke")} | CARGO_SETTINGS
        return release.local_environment(self.root, language, self.root, self.modules)

    def cycle(self, days: int = 1, *, first: bool = False) -> dict[str, str]:
        """One day of automation. Returns the version that each language published today."""
        self.now += timedelta(days=days)
        self.runs += 1
        work = self.work / f"run-{self.runs}"
        self.say(f"\n**{self.now:%Y-%m-%d}**\n")
        state = self.state(work / "state-1")
        outbox = update(self.root, state, self.upstream, work / "update", self.now)
        lines = [line for line in outbox.lines if not line.endswith(": unchanged")]
        lines += send(outbox, self.forge, auto_merge=True)
        self.forge.save_state(state.root, "Update state", "candidates")
        lines += [f"merged: {title}" for title in self.forge.merge()]

        state = self.state(work / "state-2")
        before = {language: self.published(state, language) for language in ALL}
        plans = release.prepare(self.root, state, self.forge, work / "release", self.now, first=first)
        lines += [plan.line() for plan in plans if plan.action != "unchanged"]
        lines += release.publish(self.root, state, self.forge, work / "release", self.at)
        lines += release.report(state, self.forge, release.verify(state, self.at, environment=self.environment))
        after = {language: self.published(state, language) for language in ALL}
        for line in lines or ["nothing to do"]:
            self.say(f"- {line}")
        return {language: version for language, version in after.items() if version != before[language]}

    def state(self, target: Path) -> State:
        self.forge.open_state(target)
        return State.load(target)

    @staticmethod
    def published(state: State, language: str) -> str | None:
        done = [item.version for item in state.releases(language) if item.published and item.verified]
        return done[-1] if done else None

    def change(self, service: str, edit, version: str | None = None) -> None:
        document = self.upstream.document(service)
        edit(document)
        self.upstream.publish(service, document, version)

    def issues(self) -> list[str]:
        return [issue.title for issue in self.forge.issues()]

    # The demonstrations of section 9 in prompt.md

    def run(self, part: str) -> None:
        """Each part starts from its own first release, so the parts can run at the same time."""
        if part == PARTS[0]:
            self.unchanged()
            self.additive()
            self.breaking()
        else:
            self.say("## Baseline for the failure demonstrations")
            self.cycle(first=True)
            self.failure()
            self.partial()
            self.one_language()
        self.say("\n## Last run\n")
        expect(self.cycle() == {}, "an unchanged run must not release")
        expect(self.issues() == [], "no issue may stay open")

    def unchanged(self) -> None:
        self.say("## 1. First release, then an unchanged run")
        expect(self.cycle(first=True) == dict.fromkeys(ALL, "0.1.0"), "the first release must publish 0.1.0")
        refs, uploads = fixture.git(self.root, "for-each-ref"), list(self.registry.uploads)
        expect(self.cycle() == {}, "an unchanged run must not release")
        expect(fixture.git(self.root, "for-each-ref") == refs, "an unchanged run must not commit")
        expect(self.registry.uploads == uploads, "an unchanged run must not upload")

    def additive(self) -> None:
        self.say("\n## 2. A new endpoint reaches every package without a person")

        def edit(document):
            document["paths"]["/v1/zones"] = {"get": json.loads(json.dumps(document["paths"]["/v1/sites"]["get"]))}
            document["paths"]["/v1/zones"]["get"]["operationId"] = "listZones"

        self.change("network", edit, "v1.1.0")
        expect(self.cycle() == dict.fromkeys(ALL, "0.1.1"), "an addition must release a patch before 1.0")

    def breaking(self) -> None:
        self.say("\n## 3. A removed endpoint is held, confirmed, then released")
        self.change("network", lambda document: document["paths"][RULE].pop("delete"), "v1.2.0")
        expect(self.cycle() == {}, "an unconfirmed breaking change must not release")
        expect(self.cycle() == dict.fromkeys(ALL, "0.2.0"), "a confirmed breaking change must release a minor version")
        self.change("network", lambda document: document["paths"][RULE].pop("get"), "v1.3.0")
        self.cycle()
        expect(self.cycle() == {}, "a second breaking release must wait for its window")
        self.say("\nThe second breaking change waits for the 30 day window while other services keep releasing.")

    def failure(self) -> None:
        self.say("\n## 4. A broken contract holds one service, and the others release")
        self.upstream.publish("protect", "{", "v1.1.0")

        def edit(document):
            document["components"]["schemas"]["Workspace"]["properties"]["region"] = {"type": "string"}

        self.change("mobility", edit, "v1.1.0")
        expect(self.cycle() == dict.fromkeys(ALL, "0.1.1"), "a healthy service must release")
        expect(self.issues() == ["The official protect contract cannot be used"], "one issue must name the service")
        locked = Lock(self.root)
        versions = {locked.contracts[digest].url_version for digest in locked.targets["protect"].values()}
        expect(versions == {"v1.0.0"}, "the broken service must keep its last good contract")
        original = json.loads((self.source / "tests/fixtures/simulation/protect.json").read_text())
        self.upstream.publish("protect", original, "v1.0.0")
        expect(self.cycle() == {}, "the repaired contract is the one already in use")
        expect(self.issues() == [], "the issue must close by itself")

    def partial(self) -> None:
        self.say("\n## 5. One registry fails, and a later run finishes the same version")

        def edit(document):
            document["components"]["schemas"]["Plan"]["properties"]["floor"] = {"type": "integer"}

        self.change("innerspace", edit, "v1.1.0")
        self.registry.reject = [".crate"]
        released = self.cycle()
        expect(released == dict.fromkeys(ALL - {"rust"}, "0.1.2"), "the other registries must finish")
        expect(len(self.issues()) == 1, "one issue must report the incomplete release")
        uploads = len(self.registry.uploads)
        expect(self.cycle(days=2) == {"rust": "0.1.2"}, "the later run must publish the missing version only")
        expect(len(self.registry.uploads) == uploads + 1, "nothing may be uploaded twice")
        expect(self.issues() == [], "the issue must close by itself")

    def one_language(self) -> None:
        self.say("\n## 6. A fix in one language releases only that package")
        path = self.root / "sdks/python/src/unifi_unofficial_sdk/core/pagination.py"
        path.write_text(path.read_text() + "\n# A fix that changes no public name.\n")
        fixture.commit_all(self.root, "Fix pagination in Python")
        expect(self.cycle() == {"python": "0.1.3"}, "only Python must release")


def simulate(source: Path, out: Path, part: str) -> None:
    """Run one part and write its report and the release notes to `out`."""
    started = time.monotonic()
    out.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory() as directory, local_registry.serve() as registry:
        simulation = Simulation(source, Path(directory).resolve(), registry)
        try:
            simulation.run(part)
            simulation.say(f"\nEvery check passed in {time.monotonic() - started:.0f} seconds.")
        finally:
            text = f"# Simulation report: {part}\n\n" + "\n".join(simulation.report) + "\n"
            (out / f"simulation-{part}.md").write_text(text)
            state = simulation.state(Path(directory) / "final")
            for language in sorted(ALL):
                notes = "\n".join(item.notes for item in reversed(state.releases(language)))
                (out / f"changelog-{part}-{language}.md").write_text(notes)

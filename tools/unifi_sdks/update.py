"""Turn a changed official contract into pull requests. Nothing here needs credentials.

Every service/language pair is evaluated on its own. A pair that fails, or that has to wait, keeps its last
good contract and does not stop any other pair.
"""

import signal
import tempfile
from collections import defaultdict
from collections.abc import Callable, Iterator
from concurrent.futures import ThreadPoolExecutor
from contextlib import contextmanager
from dataclasses import dataclass, field, replace
from datetime import datetime, timedelta
from pathlib import Path
from threading import Lock as Mutex

from . import gate as sdk_tests
from .config import LANGUAGES, load_policy, load_services
from .contract import Contract
from .diff import compare as compare_contracts
from .errors import ToolError, explain
from .generate import generate, load_parts
from .index import Service
from .lock import Lock
from .outbox import Outbox, Proposal, generated_paths, lock_hash
from .package import package
from .policy import Change, code, fenced, is_open, next_version, severity_of, too_much_removed
from .state import State, parse_time
from .surface import Surface, surface
from .surface import compare as compare_surfaces
from .workspace import workspace

Gate = Callable[[Path, str, str], None]
READ_SECONDS = 60  # real contracts need less than one second
TEST_MINUTES = 10


class TooSlow(ToolError):
    pass


@contextmanager
def time_limit(seconds: int) -> Iterator[None]:
    """Stop pure Python code that takes too long. Works only in the main thread."""

    def stop(*_) -> None:
        raise TooSlow(f"reading the contract takes longer than {seconds} seconds")

    before = signal.signal(signal.SIGALRM, stop)
    signal.alarm(seconds)
    try:
        yield
    finally:
        signal.alarm(0)
        signal.signal(signal.SIGALRM, before)


@dataclass
class Result:
    """The decision for one language."""

    language: str
    severity: str = "none"
    contract: list[Change] = field(default_factory=list)
    api: list[Change] = field(default_factory=list)
    waits: str = ""
    error: str = ""

    @property
    def accepted(self) -> bool:
        return not self.waits and not self.error


def run_tests(root: Path, service: str, language: str) -> None:
    """Compile one language and call every operation of one service."""
    options = ["tests/sdks/test_contracts.py", "-k", language, "--service", service]
    if output := sdk_tests.run_tests(root, *options, minutes=TEST_MINUTES):
        lines = [line for line in output.splitlines() if line.startswith("E ")]
        raise ToolError("the generated client fails its tests:\n" + "\n".join(lines or [output])[-3000:])


class Surfaces:
    """The public API of the packages in the checkout, built once per language and run."""

    def __init__(self, root: Path):
        self.root = root
        self.found: dict[str, Surface] = {}
        self.locks = {language: Mutex() for language in LANGUAGES}

    def current(self, language: str) -> Surface:
        with self.locks[language]:
            if language not in self.found:
                self.found[language] = self.of(self.root, language)
            return self.found[language]

    def of(self, root: Path, language: str) -> Surface:
        with tempfile.TemporaryDirectory() as directory:
            return surface(self.root, language, package(root, language, Path(directory) / "package"))


class Update:
    def __init__(self, root: Path, state: State, source, outbox: Outbox, at: datetime, gate: Gate, surfaces: Surfaces):
        self.root, self.state, self.outbox, self.at, self.gate = root, state, outbox, at, gate
        self.source = source
        self.policy = load_policy(root)
        self.surfaces = surfaces

    def run(self) -> None:
        configured, lock = load_services(self.root), Lock(self.root)
        try:
            index = self.source.index()
        except Exception as error:  # noqa: BLE001 - whatever went wrong, somebody has to know
            text = f"{fenced(explain(error))}\n\nNothing was changed."
            self.problem("index", "The official API index cannot be read", text)
            return
        self.outbox.index_read = True
        for slug in sorted(set(index) - set(configured) - set(self.policy.ignored)):
            text = f"The official index lists `{slug}` at {index[slug].version}, which this project does not cover.\n\n"
            text += "Add it (see docs/contributing.md), or list it under `ignore_services` in config/release.toml."
            self.problem(f"new-{slug}", f"New official service: {slug}", text)
            self.log(slug, "new in the index; onboarding is a manual decision")
        for slug in configured:
            if slug in index:
                try:
                    self.service(replace(index[slug], name=configured[slug].title))
                except Exception as error:  # noqa: BLE001 - a defect in our tools must hold one service, not all
                    self.problem(slug, f"{slug} cannot be evaluated", f"{fenced(explain(error))}\n\n{KEPT}")
                    self.log(slug, "failed; keeping the last good contract")
            elif slug in lock.targets:
                text = f"The official index no longer lists `{slug}`. Its last good contract stays in use.\n\n"
                text += 'If the service was withdrawn, see the runbook, under "Clear a hold".'
                self.problem(slug, f"{slug} is missing from the official index", text)
                self.log(slug, "missing from the index; keeping the last good contract")
        self.state.save_candidates()

    def problem(self, key: str, title: str, text: str) -> None:
        self.outbox.problems[f"update/{key}"] = (title, text)

    def log(self, slug: str, text: str) -> None:
        self.outbox.lines.append(f"{slug}: {text}")

    def service(self, found: Service) -> None:
        slug = found.slug
        try:
            contract = self.source.contract(found)
        except ToolError as error:
            self.problem(slug, f"The official {slug} contract cannot be used", f"{fenced(error)}\n\n{KEPT}")
            self.log(slug, "failed; keeping the last good contract")
            return
        self.evaluated(found, contract)
        self.outbox.settled.append(slug)

    def evaluated(self, found: Service, contract: Contract) -> None:
        slug, lock = found.slug, Lock(self.root)
        locked = {language: lock.contracts.get(lock.targets.get(slug, {}).get(language, "")) for language in LANGUAGES}
        languages = [
            language for language, entry in locked.items() if not entry or entry.raw_sha256 != contract.raw_sha256
        ]
        meaningful = [x for x in languages if not locked[x] or locked[x].semantic_sha256 != contract.semantic_sha256]
        if not meaningful:
            self.state.candidates.pop(slug, None)
            self.log(slug, "only the formatting or the version number changed" if languages else "unchanged")
            return
        first_seen = self.state.seen(slug, contract.raw_sha256, found.version, self.at)
        if text := self.breaker(contract, lock, meaningful):
            self.problem(slug, f"The official {slug} contract lost many operations", text)
            self.log(slug, "circuit breaker; keeping the last good contract")
            return
        with workspace(self.root) as copy:
            candidate = Lock(copy)
            candidate.add(contract, url_version=found.version, source_url=found.url, languages=meaningful)
            candidate.save()
            self.readable(copy, slug, meaningful[0])
            with ThreadPoolExecutor(len(LANGUAGES)) as pool:
                results = list(pool.map(lambda x: self.evaluate(copy, slug, x, first_seen), meaningful))
            self.finish(copy, found, contract, results)

    def readable(self, copy: Path, slug: str, language: str) -> None:
        """Stop if the contract is built so that reading it takes forever. The threads below cannot be stopped."""
        try:
            with time_limit(READ_SECONDS):
                load_parts(copy, slug, language)
        except TooSlow:
            raise
        except Exception:  # noqa: S110, BLE001 - `evaluate` finds and reports the same error for each language
            pass

    def breaker(self, contract: Contract, lock: Lock, languages: list[str]) -> str:
        new = {(method, path) for method, path, _ in contract.operations()}
        for language in languages:
            if language not in lock.targets.get(contract.service, {}):
                continue
            old = {(method, path) for method, path, _ in lock.load(contract.service, language)[1].operations()}
            accepted = contract.raw_sha256 in self.policy.accept
            if too_much_removed(old, new, self.policy.max_removed_share) and not accepted:
                removed = "\n".join(f"- {code(f'{method} {path}')}" for method, path in sorted(old - new))
                text = f"{len(old - new)} of {len(old)} operations are gone:\n\n{removed}\n\n{KEPT}\n\n"
                text += "If this is intended, add this hash to `accept` in config/release.toml:\n\n"
                return f"{text}    {contract.raw_sha256}"
        return ""

    def evaluate(self, copy: Path, slug: str, language: str, first_seen: datetime) -> Result:
        result = Result(language)
        try:
            new = load_parts(copy, slug, language)
            if language in Lock(self.root).targets.get(slug, {}):
                old = load_parts(self.root, slug, language)
                result.contract = compare_contracts(old[0], new[0], old[1], new[1])
            else:
                result.contract = [Change("added", f"Added {new[0].title}")]
            if language in self.state.candidates[slug]["passed"] and severity_of(result.contract) == "breaking":
                result.severity, result.waits = "breaking", self.wait(language, first_seen)
                if result.waits:
                    return result  # This exact contract passed before, so there is nothing new to learn today.
            generate(copy, slug, language)
            self.gate(copy, slug, language)
            result.api = compare_surfaces(self.surfaces.current(language), self.surfaces.of(copy, language))
        except Exception as error:  # noqa: BLE001 - an unforeseen contract must hold this pair, not all of them
            result.error = explain(error)
            return result
        result.severity = severity_of([*result.contract, *result.api, Change("fix", "")])
        if result.severity == "breaking":
            result.waits = self.wait(language, first_seen)
        return result

    def wait(self, language: str, first_seen: datetime) -> str:
        """Why a breaking change cannot be merged yet, or nothing."""
        confirmed = first_seen + timedelta(hours=self.policy.confirm_hours)
        if self.at < confirmed:
            return f"confirmation, from {confirmed:%Y-%m-%d %H:%M} UTC"
        last = self.state.last_breaking(language)
        if not is_open(last, self.policy.breaking_days, self.at):
            return f"the breaking release window, from {last + timedelta(days=self.policy.breaking_days):%Y-%m-%d}"
        return ""

    def finish(self, copy: Path, found: Service, contract: Contract, results: list[Result]) -> None:
        slug = found.slug
        for result in results:
            state = f"failed; keeping the last good contract: {result.error.splitlines()[0]}" if result.error else ""
            state = state or (f"{result.severity}, waiting for {result.waits}" if result.waits else result.severity)
            self.log(f"{slug}/{result.language}", state)
        if failed := [result for result in results if result.error]:
            self.problem(slug, f"{slug} cannot be updated to {found.version}", failures(failed, found, contract))
        elif any("confirmation" in r.waits for r in results) and self.overdue(slug):
            text = f"The {slug} contract keeps changing, so no version of it was confirmed. {KEPT}"
            self.problem(slug, f"{slug} changes too often to confirm", text)
        self.state.candidates[slug]["passed"] = sorted(result.language for result in results if not result.error)
        accepted = [result for result in results if result.accepted]
        if len(accepted) == len(results) and all(result.severity != "breaking" for result in results):
            self.state.candidates.pop(slug, None)
        if not accepted:
            return
        final = Lock(self.root)
        final.directory, final.store = copy / "specs" / "lock", copy / "specs" / "raw"
        languages = [result.language for result in accepted]
        final.add(contract, url_version=found.version, source_url=found.url, languages=languages)
        final.save()
        names = [f"specs/lock/{slug}.json", f"specs/raw/{slug}/{contract.raw_sha256}.json"]
        clear = [generated_paths(slug, language) for language in languages]
        for pattern in clear:
            paths = copy.glob(pattern) if "*" in pattern else (copy / pattern).rglob("*")
            files = [path for path in paths if path.is_file() and "__pycache__" not in path.parts]
            names += sorted(path.relative_to(copy).as_posix() for path in files)
        for name in names:
            target = self.outbox.files(slug) / name
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes((copy / name).read_bytes())
        auto = all(self.policy.actions[result.severity] == "publish" for result in accepted)
        title = f"Update {found.name} to {found.version}"
        body = self.describe(found, contract, results)
        self.outbox.proposals.append(Proposal(slug, lock_hash(self.root, slug), title, body, auto, clear, names))

    def overdue(self, slug: str) -> bool:
        since = parse_time(self.state.candidates[slug]["waiting_since"])
        return self.at >= since + timedelta(days=self.policy.max_pending_days)

    def describe(self, found: Service, contract: Contract, results: list[Result]) -> str:
        lock = Lock(self.root)
        old = {lock.contracts[digest] for digest in lock.targets.get(found.slug, {}).values()}
        text = f"The official {found.name} contract changed.\n\n| | Version | SHA-256 |\n|---|---|---|\n"
        for entry in sorted(old, key=lambda item: item.url_version):
            text += f"| Before | {entry.url_version} | `{entry.raw_sha256}` |\n"
        text += f"| After | {found.version} | `{contract.raw_sha256}` |\n\n"
        text += "| Language | Change | Tests | Next version | Included |\n|---|---|---|---|---|\n"
        for result in results:
            last = self.state.latest(result.language)
            version = "first release" if last is None else "-"
            if last and not result.error:
                stable = result.language in self.policy.stable
                version = next_version(last.version, result.severity, stable=stable)
            tests = "failed" if result.error else "passed"
            included = "yes" if result.accepted else f"no, waiting for {result.waits}" if result.waits else "no"
            severity = "-" if result.error else result.severity
            text += f"| {result.language} | {severity} | {tests} | {version} | {included} |\n"
        text += "\nThe version is final only when the release starts.\n\n## Contract changes\n\n"
        text += bullets(next((result.contract for result in results if not result.error), []))
        for result in results:
            if result.api:
                text += f"\n<details><summary>Public API of the {result.language} package</summary>\n\n"
                text += bullets(result.api) + "\n</details>\n"
        return text


KEPT = "The last good contract stays in use, and every other service keeps releasing."


def bullets(changes: list[Change], limit: int = 200) -> str:
    order = {"breaking": 0, "added": 1, "fix": 2}
    listed = sorted(set(changes), key=lambda change: (order[change.severity], change.text))
    text = "".join(f"- **{change.severity}**: {change.text}\n" for change in listed[:limit])
    return text + (f"- and {len(listed) - limit} more\n" if len(listed) > limit else "") or "- none\n"


def failures(results: list[Result], found: Service, contract: Contract) -> str:
    grouped = defaultdict(list)
    for result in results:
        grouped[result.error].append(result.language)
    text = f"Contract: {found.url}\nSHA-256: `{contract.raw_sha256}`\n"
    for error, languages in grouped.items():
        text += f"\n**{', '.join(languages)}**\n\n{fenced(error)}\n"
    return f"{text}\nOnly these languages are held. {KEPT}"


def update(
    root: Path, state: State, source, out: Path, at: datetime, *, gate: Gate = run_tests, surfaces=None
) -> Outbox:
    outbox = Outbox(out, created=at.isoformat())
    Update(root, state, source, outbox, at, gate, surfaces or Surfaces(root)).run()
    outbox.save()
    return outbox

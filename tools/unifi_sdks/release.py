"""Plan, build, publish and verify releases.

`prepare` runs project code and has no credentials. `publish` has credentials and only moves finished files.
`verify` installs from the registries, again without credentials. Each step can run again at any time: the
version and checksums are recorded before the first upload, and only missing files are uploaded.
"""

import json
import tempfile
import time
import zipfile
from collections.abc import Callable
from concurrent.futures import ThreadPoolExecutor
from dataclasses import asdict, dataclass
from datetime import datetime, timedelta
from pathlib import Path

from . import gate as sdk_tests
from .config import LANGUAGES, TITLES, load_notes, load_packages, load_policy, load_services
from .diff import compare as compare_contracts
from .errors import ToolError, explain
from .forge import Forge
from .generate import load_parts, service_dir
from .lock import Lock
from .outbox import BRANCH
from .package import checksums, fingerprint, package
from .policy import Change, fenced, is_open, next_version, severity_of
from .registries import PROOF, Registries
from .registries import publish as upload
from .smoke import check
from .state import Release, State, parse_time
from .surface import compare as compare_surfaces
from .surface import surface

SUMS = "SHA256SUMS"
PROBLEMS = "problems.json"
TEST_MINUTES = 30  # half of what the job may take, so that a hanging test is reported
MERGING = timedelta(days=1)  # how long a breaking release waits for other updates that are about to merge


@dataclass
class Plan:
    """What should happen to one package now."""

    language: str
    action: str  # release, resume, unchanged, waiting, blocked, failed
    reason: str = ""
    release: Release | None = None
    frozen: bool = False  # waiting for a breaking release window, which also holds back every fix

    def line(self) -> str:
        version = f" {self.release.version}" if self.release else ""
        severity = f" ({self.release.severity})" if self.release and self.action == "release" else ""
        return f"{self.language}: {self.action}{version}{severity}{': ' + self.reason if self.reason else ''}"


def locked_contracts(root: Path, language: str) -> dict[str, dict[str, str]]:
    lock, found = Lock(root), {}
    for slug in sorted(load_services(root)):
        entry = lock.contracts[lock.targets[slug][language]]
        found[slug] = {"sha256": entry.raw_sha256, "version": entry.url_version}
    return found


def contract_changes(root: Path, language: str, before: dict, after: dict) -> dict[str, list[Change]]:
    """The changes of every service since the last release, from the exact contracts it was built from."""
    found = {}
    for slug in sorted(set(before) | set(after)):
        if slug not in after:
            found[slug] = [Change("breaking", "Removed this service")]
        elif slug not in before:
            found[slug] = [Change("added", "Added this service")]
        elif before[slug]["sha256"] != after[slug]["sha256"]:
            new = load_parts(root, slug, language)
            try:
                old = load_parts(root, slug, language, before[slug]["sha256"])
            except ToolError as error:
                found[slug] = [Change("breaking", f"The previous contract cannot be compared: {error}")]
                continue
            found[slug] = compare_contracts(old[0], new[0], old[1], new[1]) or [Change("fix", "Updated the version")]
    return found


def selection(state: State, *, first: bool = False, again: tuple[str, ...] = ()) -> tuple[str, ...]:
    """The packages that a run may release. A scheduled run covers all of them. A run that the owner starts by
    hand covers only what was asked for, because publishing may be switched off for everything else."""
    if not first and not again:
        return LANGUAGES

    def new(last: Release | None) -> bool:
        return last is None or (last.previous is None and not last.published)

    return tuple(x for x in LANGUAGES if x in again or (first and new(state.latest(x))))


def no_gate(root: Path, language: str) -> None:
    pass


def run_tests(root: Path, language: str) -> None:
    """Test the exact code that is about to be released. Two changes can each pass their checks and still fail
    together, and the default branch is not tested again before a release."""
    if output := sdk_tests.run_tests(root, "tests/sdks", "-k", language, minutes=TEST_MINUTES):
        raise ToolError(f"the {language} package fails its tests:\n{output[-3000:]}")


class Planner:
    """`first` allows the first release of a package. `again` names packages that the owner wants to release
    now, even if nothing changed or a limit says to wait. `gate` tests a package before it is built."""

    def __init__(
        self,
        root: Path,
        state: State,
        forge: Forge,
        at: datetime,
        *,
        first: bool = False,
        again: tuple[str, ...] = (),
        gate: Callable[[Path, str], None] = no_gate,
    ):
        self.root, self.state, self.forge, self.at = root, state, forge, at
        self.first, self.again, self.gate = first, again, gate
        self.policy, self.packages = load_policy(root), load_packages(root)

    def plan(self, language: str, out: Path) -> Plan:
        """Decide what to do. For a new release, leave its finished files in `out`."""
        try:
            return self._plan(language, out)
        except Exception as error:  # noqa: BLE001 - a defect in our tools must hold one package, not all of them
            return Plan(language, "failed", explain(error))

    def _plan(self, language: str, out: Path) -> Plan:
        last = self.state.latest(language)
        if last and not last.published:
            return Plan(language, "resume", "an earlier run did not finish", last)
        if last and not last.verified:
            return Plan(language, "blocked", f"{last.version} is published but not verified")
        with tempfile.TemporaryDirectory() as directory:
            built = package(self.root, language, Path(directory) / "built")
            content = fingerprint(language, built)
            if last and content == last.fingerprint and language not in self.again:
                return Plan(language, "unchanged", f"same content as {last.version}")
            if not last and not self.first:
                return Plan(language, "waiting", "the first release is started by the owner")
            contracts, api = {}, []
            after = locked_contracts(self.root, language)
            if last:
                contracts = contract_changes(self.root, language, last.contracts, after)
                (Path(directory) / "published").mkdir()
                published = self.forge.load_files(last.tag, Path(directory) / "published")
                published = [path for path in published if path.name in last.files]
                verify_checksums(last, published)
                api = compare_surfaces(surface(self.root, language, published), surface(self.root, language, built))
        severity = severity_of([Change("fix", ""), *api, *(item for changes in contracts.values() for item in changes)])
        plan = Plan(language, "waiting")
        if last:
            plan.reason, plan.frozen = self.closed(language, severity, parse_time(last.created))
            if plan.reason:
                return plan
            version = next_version(last.version, severity, stable=language in self.policy.stable)
        else:
            severity, version = "added", self.policy.initial
        self.check_commit(language)
        self.gate(self.root, language)
        plan.release = Release(
            language=language,
            name=self.packages.names[language],
            version=version,
            previous=last.version if last else None,
            severity=severity,
            created=self.at.isoformat(),
            commit=self.forge.head(),
            fingerprint=content,
            contracts=after,
            files={},
            notes=self.notes(language, version, contracts, api, after, last),
        )
        history = [plan.release, *reversed(self.state.releases(language))]
        changelog = "# Changelog\n\n" + "\n".join(release.notes for release in history)
        files = package(self.root, language, out, version=version, changelog=changelog)
        plan.release.files = checksums(files)
        plan.action = "release"
        return plan

    def check_commit(self, language: str) -> None:
        """The packages must contain what was reviewed and merged, not what this run generated differently."""
        if changed := self.forge.git("status", "--porcelain", "--", f"sdks/{language}", "specs"):
            raise ToolError(f"generating the code again gives another result than the commit has:\n{changed[:2000]}")

    def closed(self, language: str, severity: str, last: datetime) -> tuple[str, bool]:
        """Why a release has to wait, or nothing, and whether the breaking release window is the reason."""
        policy = self.policy
        if language in self.again:
            return "", False
        if not is_open(last, policy.release_days, self.at):
            return f"the next release is possible from {last + timedelta(days=policy.release_days):%Y-%m-%d}", False
        if severity == "breaking":
            breaking = self.state.last_breaking(language)
            if not is_open(breaking, policy.breaking_days, self.at):
                opens = breaking + timedelta(days=policy.breaking_days)
                return f"the next breaking release is possible from {opens:%Y-%m-%d}", True
            if self.merging():
                return "another update is about to merge, and both fit into one breaking release", False
        return "", False

    def merging(self) -> bool:
        """Whether an update that was opened recently still waits for its checks."""
        return any(
            request.branch.startswith(BRANCH) and request.auto_merge and self.at - parse_time(request.created) < MERGING
            for request in self.forge.pull_requests()
        )

    def notes(
        self, language: str, version: str, contracts: dict, api: list[Change], after: dict, last: Release | None
    ) -> str:
        titles = {slug: config.title for slug, config in load_services(self.root).items()}
        text = f"## {version} ({self.at:%Y-%m-%d})\n"
        if last is None:
            services = "".join(f"- {titles[slug]} {item['version']}\n" for slug, item in after.items())
            return f"{text}\nFirst release. It covers these official APIs:\n\n{services}"
        owner = {service_dir(language, slug): slug for slug in after}
        broken: dict[str, list[str]] = {}
        for change in api:
            if change.severity == "breaking":
                name = change.text.split("`")[1]
                area = owner.get(name.replace("::", ".").split(".")[0], "")
                broken.setdefault(area, []).append(change.text)
        for slug in sorted(set(contracts) | set(filter(None, broken))):
            now, before = after.get(slug, {}).get("version"), last.contracts.get(slug, {}).get("version")
            text += f"\n### {titles.get(slug, slug)} {now or ''}{f' (was {before})' if now != before else ''}\n"
            text += sections(contracts.get(slug, []), broken.get(slug, []))
        history = [release.notes for release in self.state.releases(language)]
        own = [line for note in load_notes(language, self.root) if (line := f"- {note}\n") not in "".join(history)]
        if own or not contracts or broken.get(""):
            listed = ("\n" + "".join(own) if own else "") + sections([], broken.get("", []))
            text += "\n### SDK\n" + (listed or "\nNo breaking changes.\n")
        if same := [f"{titles[slug]} {after[slug]['version']}" for slug in after if slug not in contracts]:
            text += f"\nUnchanged services: {', '.join(same)}.\n"
        return text


def sections(changes: list[Change], migration: list[str], limit: int = 100) -> str:
    text = ""
    for severity, title in (("breaking", "Breaking changes"), ("added", "New"), ("fix", "Fixes")):
        listed = sorted({change.text for change in changes if change.severity == severity})
        if listed:
            text += f"\n**{title}**\n\n" + "".join(f"- {item}\n" for item in listed[:limit])
            text += f"- and {len(listed) - limit} more\n" if len(listed) > limit else ""
    if migration:
        text += "\n**Migration.** Code that uses these names needs a change:\n\n"
        text += "".join(f"- {item}\n" for item in migration[:limit])
        text += f"- and {len(migration) - limit} more\n" if len(migration) > limit else ""
    return text


def prepare(
    root: Path,
    state: State,
    forge: Forge,
    out: Path,
    at: datetime,
    *,
    first: bool = False,
    again: tuple[str, ...] = (),
    gate: Callable[[Path, str], None] = no_gate,
) -> list[Plan]:
    """Build every release that is due, into `out/<language>`. Nothing is uploaded or recorded."""
    planner = Planner(root, state, forge, at, first=first, again=again, gate=gate)
    languages = selection(state, first=first, again=again)
    with ThreadPoolExecutor(len(LANGUAGES)) as pool:
        plans = list(pool.map(lambda language: planner.plan(language, out / language / "files"), languages))
    for plan in plans:
        if plan.action == "release":
            (out / plan.language / "release.json").write_text(json.dumps(asdict(plan.release), indent=2) + "\n")
    out.mkdir(parents=True, exist_ok=True)
    problems = {plan.language: problem(plan) for plan in plans if plan.action == "failed" or plan.frozen}
    (out / PROBLEMS).write_text(json.dumps(problems, indent=2) + "\n")
    return plans


def problem(plan: Plan) -> tuple[str, str]:
    """The title and text of the issue for a package that cannot be released."""
    if plan.frozen:
        text = f"The default branch contains a breaking change, and {plan.reason}. Until then every later change to "
        text += "this package waits too, including fixes. To release everything now, run\n\n"
        text += f"```sh\ngh workflow run release.yml -f again={plan.language}\n```"
        return f"The {plan.language} package waits for its next breaking release", text
    text = f"Preparing the next release failed:\n\n{fenced(plan.reason)}\n\nThe other packages keep releasing."
    return f"The {plan.language} package cannot be released", text


# Publishing. Nothing below runs project code.


def verify_checksums(release: Release, files: list[Path]) -> None:
    if checksums(files) != release.files:
        raise ToolError(f"{release.tag}: the files do not match the checksums in the release manifest")


def go_files(archive: Path) -> dict[str, bytes]:
    """The files of a finished Go module archive, at the paths they have in the repository."""
    with zipfile.ZipFile(archive) as bundle:
        return {f"sdks/go/{name.split('@', 1)[1].split('/', 1)[1]}": bundle.read(name) for name in bundle.namelist()}


def allowed(root: Path, at: Registries, switch: str) -> None:
    """Stop unless the owner allowed public releases."""
    if at.public:
        if switch != "on":
            raise ToolError("the PUBLISH switch is off")
        if "example" in json.dumps(load_packages(root).names) + load_packages(root).repository:
            raise ToolError("config/packages.toml still holds example names")


class Outdated(ToolError):
    """The prepared release does not follow from the current state, for example because an old run was repeated."""


def record(
    root: Path,
    state: State,
    forge: Forge,
    prepared: Path,
    language: str,
    at: Registries,
    started: datetime | None = None,
) -> None:
    """Store the finished files and the manifest of one release. From here on the version is fixed.

    `prepared` comes from a job that ran project code, so everything in it is checked again."""
    release = Release(**json.loads((prepared / language / "release.json").read_text()))
    last, policy = state.latest(language), load_policy(root)
    if (last.version if last else None) != release.previous or (last and not last.published):
        raise Outdated(f"{release.tag} was prepared from an outdated state")
    if not forge.contains(forge.head(), release.commit) or (last and not forge.contains(release.commit, last.commit)):
        raise Outdated(f"{release.tag} was prepared from an outdated commit")
    if not forge.same(release.commit, forge.head(), f"sdks/{language}", "specs"):
        raise Outdated(f"the default branch changed the {language} package since {release.tag} was prepared")
    if started:
        release.created = started.isoformat()
    stable = language in policy.stable
    version = next_version(last.version, release.severity, stable=stable) if last else policy.initial
    if (release.language, release.name, release.version) != (language, load_packages(root).names[language], version):
        raise ToolError(f"{release.tag}: expected {language} {version}")
    files = sorted((prepared / language / "files").iterdir())
    # The workflow adds the proofs for PyPI. They are stored too, because an interrupted release continues from there.
    names = {name + PROOF for name in release.files} if language == "python" else set()
    proofs = [path for path in files if path.name in names]
    files = [path for path in files if path not in proofs]
    verify_checksums(release, files)
    if language == "python" and at.public and len(proofs) != len(files):
        raise ToolError(f"{release.tag}: no attestation for each file; see `attest-action` in release.yml")
    sums = prepared / language / SUMS
    sums.write_text("".join(f"{digest}  {name}\n" for name, digest in release.files.items()))
    forge.store_files(release.tag, f"{TITLES[language]} {release.version}", [*files, *proofs, sums])
    release.published = release.verified = False
    state.save(release)
    forge.save_state(state.root, f"Start {release.tag}", "releases/")


def publish(
    root: Path,
    state: State,
    forge: Forge,
    prepared: Path,
    at: Registries,
    *,
    switch: str = "",
    languages: tuple[str, ...] = LANGUAGES,
    started: datetime | None = None,
) -> list[str]:
    """Record what `prepare` built, then finish every release of `languages` that is not completely published.

    `started` replaces the time in the prepared manifest, which decides when the next release may start."""
    allowed(root, at, switch)
    path, lines, problems = prepared / PROBLEMS, [], {}
    for language, (title, text) in (json.loads(path.read_text()) if path.exists() else {}).items():
        problems[f"release/publish-{language}"] = (title, text)
    for language in languages:
        key = f"release/publish-{language}"
        try:
            if (prepared / language / "release.json").exists():
                record(root, state, forge, prepared, language, at, started)
        except Outdated as error:
            lines.append(f"{language}: skipped, because {error}")
        except Exception as error:  # noqa: BLE001 - one package must not stop the others
            problems[key] = problem(Plan(language, "failed", explain(error)))
            lines.append(f"{language}: not released: {explain(error).splitlines()[0]}")
            continue
        release = state.latest(language)
        if release is None or release.published:
            continue
        try:
            uploaded = finish(forge, release, at)
            release.published = True
            state.save(release)
            forge.save_state(state.root, f"Publish {release.tag}", "releases/")
        except Exception as error:  # noqa: BLE001 - one package must not stop the others
            text = f"The release stopped partway:\n\n{fenced(explain(error))}\n\nThe next release run uploads only "
            text += f"what is missing, under the same version. Nothing else is released for {language} until then."
            problems[key] = (f"{release.name} {release.version} is incomplete", text)
            lines.append(f"{language}: {release.version} incomplete: {explain(error).splitlines()[0]}")
            continue
        lines.append(f"{language}: published {release.version} ({', '.join(uploaded) or 'nothing was missing'})")
    covered = {f"release/publish-{language}" for language in languages}
    return lines + forge.sync_issues("release/publish-", problems, known=covered.__contains__)


def finish(forge: Forge, release: Release, at: Registries) -> list[str]:
    with tempfile.TemporaryDirectory() as directory:
        files = [path for path in forge.load_files(release.tag, Path(directory)) if path.name in release.files]
        verify_checksums(release, files)
        if release.language == "go":
            message = f"Release {release.name} {release.version}"
            commit = forge.commit(release.commit, go_files(files[0]), message, clear=("sdks/go",))
            uploaded = [release.tag] if forge.tag(release.tag, commit) else []
        else:
            uploaded = upload(at, release.language, release.name, release.version, files)
            forge.tag(release.tag, release.commit)
    forge.finish_release(release.tag, release.notes)
    return uploaded


# Verification


def withdraw(release: Release) -> str:
    """The exact way to withdraw one version."""
    name, version = release.name, release.version
    return {
        "go": f"cd sdks/go && go mod edit -retract=v{version}\n# Then merge that change. The next release carries it.",
        "python": f"Open https://pypi.org/manage/project/{name}/release/{version}/ and choose Options > Yank.",
        "rust": f"cargo yank --version {version} {name}",
        "typescript": f'npm deprecate {name}@{version} "Broken release. Use another version."',
    }[release.language]


def verify(
    state: State,
    at: Registries,
    *,
    environment: Callable[[str], dict[str, str]] = lambda language: {},
    attempts: int = 1,
    pause: float = 60,
) -> dict[str, str]:
    """Install every unverified release from its registry. Return an error, or nothing, for each release tag.

    A registry can need a few minutes to serve a new version, so public releases use several attempts."""
    due = [release for language in LANGUAGES if (release := state.latest(language)) and release.published]
    due = [release for release in due if not release.verified]

    def attempt(release: Release) -> str:
        for remaining in reversed(range(attempts)):
            try:
                # The release says which services to expect. The default branch may already have another one.
                expected = {slug: item["version"] for slug, item in sorted(release.contracts.items())}
                env = environment(release.language)
                found = check(at, release.language, release.name, release.version, list(expected), env)
                break
            except Exception as error:  # noqa: BLE001 - a check that cannot run must be reported too
                if not remaining:
                    return explain(error)
                time.sleep(pause)
        return "" if found == expected else f"the installed package reports {found}, expected {expected}"

    with ThreadPoolExecutor(len(LANGUAGES)) as pool:
        return dict(zip([release.tag for release in due], pool.map(attempt, due), strict=True))


FAILED = """Installing the published package failed:

{error}

No further {language} release starts until this is resolved. Verification runs again with every release run.
If the version is really broken, withdraw it:

```sh
{command}
```

Then allow the next release with `python -m unifi_sdks release-clear {language}`. See docs/runbook.md."""


def report(state: State, forge: Forge, verified: dict[str, str]) -> list[str]:
    """Record verification results. A failure stops further releases of that package and opens an issue."""
    problems, lines, latest = {}, [], {language: state.latest(language) for language in LANGUAGES}
    for language, release in latest.items():
        if not release or not release.published or release.tag not in verified:
            continue  # Results of another version come from an old run that was repeated.
        error = verified[release.tag]
        lines.append(f"{language}: {release.version} {'failed verification' if error else 'verified'}")
        if error:
            text = FAILED.format(error=fenced(error), language=language, command=withdraw(release))
            problems[f"release/verify-{language}"] = (f"{release.name} {release.version} failed verification", text)
        else:
            release.verified = True
            state.save(release)
    forge.save_state(state.root, "Verify releases", "releases/")
    settled = {f"release/verify-{language}" for language, release in latest.items() if release and release.verified}
    return lines + forge.sync_issues("release/verify-", problems, known=settled.__contains__)


def clear(state: State, forge: Forge, language: str) -> str:
    """Accept that the newest version failed verification, so that a later version can be released."""
    release = state.latest(language)
    if not release or not release.published or release.verified:
        raise ToolError(f"{language}: no published version is waiting for verification")
    release.verified = True
    state.save(release)
    forge.save_state(state.root, f"Clear {release.tag}", "releases/")
    return f"{language}: {release.version} is no longer blocking releases"


def local_environment(root: Path, language: str, repository: Path, modules: str) -> dict[str, str]:
    """Settings that make the Go command fetch this project's module from a local git repository."""
    if language != "go":
        return {}
    packages = load_packages(root)
    return {
        "GOPROXY": f"file://{modules}/cache/download",
        "GOPRIVATE": packages.names["go"].removesuffix("/sdks/go"),
        "GOMODCACHE": str(repository.parent / "go-modules"),
        "GIT_CONFIG_COUNT": "1",
        "GIT_CONFIG_KEY_0": f"url.{repository}.insteadOf",
        "GIT_CONFIG_VALUE_0": packages.repository,
    }


__all__ = ["prepare", "publish", "report", "verify"]

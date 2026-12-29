"""The release rules, on one or two languages at a time. The registries are local and the packages are real."""

import json
import shutil
import subprocess
from dataclasses import asdict
from datetime import UTC, datetime, timedelta

import pytest
from unifi_sdks import fixture, health, local_registry, release
from unifi_sdks.config import ROOT
from unifi_sdks.errors import ToolError
from unifi_sdks.forge import LocalForge
from unifi_sdks.outbox import Outbox, send
from unifi_sdks.registries import Registries
from unifi_sdks.state import State
from unifi_sdks.update import update

DAY = timedelta(days=1)
START = datetime(2027, 1, 1, 6, 47, tzinfo=UTC)
DIST = "unifi_unofficial_sdk-0.1.0"
ERRORS = "sdks/python/src/unifi_unofficial_sdk/core/errors.py"


class Project:
    def __init__(self, path, server):
        self.path, self.server, self.at, self.runs = path, server, Registries.at(server.url), 0
        self.upstream = fixture.Upstream(path / "upstream", ROOT / "tests" / "fixtures" / "simulation")
        self.root = fixture.create(ROOT, path / "repository", self.upstream)
        self.forge = LocalForge(self.root, path / "forge")

    def state(self):
        self.runs += 1
        self.forge.open_state(self.path / f"state-{self.runs}")
        return State.load(self.path / f"state-{self.runs}")

    def plan(self, language, at, *, first=False, again=()):
        """Prepare one language and return its plan and the directory with its files."""
        out = self.path / f"release-{self.runs}"
        plan = release.Planner(self.root, self.state(), self.forge, at, first=first, again=again).plan(
            language, out / language / "files"
        )
        if plan.action == "release":
            (out / language / "release.json").write_text(json.dumps(asdict(plan.release)))
        return plan, out

    def release(self, language, at, *, first=False, verified=True, again=()):
        plan, out = self.plan(language, at, first=first, again=again)
        if plan.action == "release":
            release.publish(self.root, self.state(), self.forge, out, self.at)
            release.report(self.state(), self.forge, {plan.release.tag: "" if verified else "import failed"})
        return plan

    def edit(self, path, old, new):
        file = self.root / path
        text = file.read_text()
        assert old in text
        file.write_text(text.replace(old, new))
        fixture.commit_all(self.root, "Edit")

    def break_python(self):
        self.edit(ERRORS, "class NotFoundError(", "class MissingError(")
        self.edit("sdks/python/src/unifi_unofficial_sdk/core/__init__.py", "NotFoundError", "MissingError")
        self.edit(ERRORS, "NotFoundError", "MissingError")


@pytest.fixture
def project(tmp_path):
    with local_registry.serve() as server:
        yield Project(tmp_path, server)


def test_versions_limits_and_blocking(project):
    assert project.release("python", START).line().startswith("python: waiting: the first release")
    first = project.release("python", START, first=True)
    assert (first.release.version, first.action) == ("0.1.0", "release")
    assert project.release("python", START + DAY).action == "unchanged"

    project.edit(ERRORS, "\n\nclass", "\n\n\nclass")
    assert "next release is possible from 2027-01-02" in project.release("python", START).reason
    fix = project.release("python", START + DAY, verified=False)
    assert (fix.release.version, fix.release.severity) == ("0.1.1", "fix")
    (issue,) = project.forge.issues()
    assert "pypi.org/manage/project/unifi-unofficial-sdk/release/0.1.1" in issue.body

    project.break_python()
    assert project.release("python", START + 2 * DAY).action == "blocked"
    release.clear(project.state(), project.forge, "python")
    broken = project.release("python", START + 2 * DAY)
    assert (broken.release.version, broken.release.severity) == ("0.2.0", "breaking")
    assert "Removed `core.errors.NotFoundError`" in broken.release.notes

    project.edit("sdks/python/src/unifi_unofficial_sdk/core/__init__.py", '    "MissingError",\n', "")
    assert "next breaking release is possible from 2027-02-02" in project.release("python", START + 10 * DAY).reason
    project.edit("config/release.toml", "stable = []", 'stable = ["python"]')
    assert project.release("python", START + 40 * DAY).release.version == "1.0.0"
    assert [item.version for item in project.state().releases("python")] == ["0.1.0", "0.1.1", "0.2.0", "1.0.0"]


def test_handwritten_notes_appear_in_one_release(project):
    def note(*entries):
        text = "".join(f'[[note]]\npackages = {json.dumps(names)}\ntext = "{text}"\n' for names, text in entries)
        (project.root / "config" / "notes.toml").write_text(text)
        project.edit(ERRORS, "\n\nclass", "\n\n\nclass")

    project.release("python", START, first=True)
    entries = [(["go", "python"], "Errors say why."), (["rust"], "Exact decimals.")]
    note(*entries)
    notes = project.release("python", START + DAY).release.notes
    assert "### SDK\n\n- Errors say why.\n" in notes and "Exact decimals" not in notes
    note(*entries, (["python"], "Streams stop at once."))
    notes = project.release("python", START + 2 * DAY).release.notes
    assert "- Streams stop at once.\n" in notes and "Errors say why" not in notes
    note(*entries)
    assert "No breaking changes." in project.release("python", START + 3 * DAY).release.notes


def test_the_owner_can_release_again_without_a_change(project):
    """A new npm trusted publisher expires unless it publishes within two days."""
    project.release("typescript", START, first=True)
    assert project.release("typescript", START, again=("python",)).action == "unchanged"
    again = project.release("typescript", START, again=("typescript",))
    assert (again.action, again.release.version, again.release.severity) == ("release", "0.1.1", "fix")
    assert project.server.uploads[-1].endswith("0.1.1.tgz")


def test_an_interrupted_release_keeps_its_version_and_files(project):
    project.server.reject = [".tar.gz"]
    plan = project.release("python", START, first=True)
    assert project.server.uploads == [f"{DIST}-py3-none-any.whl"]
    (issue,) = project.forge.issues()
    assert issue.title == "unifi-unofficial-sdk 0.1.0 is incomplete"

    # Days later, with other changes on the default branch, the same files are used.
    project.edit(ERRORS, "\n\nclass", "\n\n\nclass")
    later, out = project.plan("python", START + 5 * DAY)
    assert (later.action, later.release.version) == ("resume", "0.1.0")
    release.publish(project.root, project.state(), project.forge, out, project.at)
    assert project.server.uploads == [
        f"{DIST}-py3-none-any.whl",
        f"{DIST}.tar.gz",
    ]
    assert set(plan.release.files) == set(project.server.uploads)
    assert project.forge.issues() == []
    release.publish(project.root, project.state(), project.forge, out, project.at)
    assert len(project.server.uploads) == 2


def attest(out):
    """What the release workflow does between `prepare` and `publish`."""
    for file in list((out / "python" / "files").iterdir()):
        proof = {"version": 1, "verification_material": {}, "envelope": {"statement": file.name}}
        file.with_name(f"{file.name}.publish.attestation").write_text(json.dumps(proof))


def test_pypi_receives_the_attestation_of_each_file(project):
    """An interrupted release continues in another run, which has only the files of the GitHub release."""
    _, out = project.plan("python", START, first=True)
    attest(out)
    project.server.reject = [".tar.gz"]
    release.publish(project.root, project.state(), project.forge, out, project.at)
    _, later = project.plan("python", START + DAY)
    release.publish(project.root, project.state(), project.forge, later, project.at)
    names = [f"{DIST}-py3-none-any.whl", f"{DIST}.tar.gz"]
    assert project.server.uploads == names
    found = {
        name: [item["envelope"]["statement"] for item in items] for name, items in project.server.attestations.items()
    }
    assert found == {name: [name] for name in names}


def test_a_public_python_release_needs_an_attestation_for_each_file(project):
    _, out = project.plan("python", START, first=True)

    def record():
        release.record(project.root, project.state(), project.forge, out, "python", Registries())

    with pytest.raises(ToolError, match="no attestation"):
        record()
    attest(out)
    files = out / "python" / "files"
    (files / "other.publish.attestation").write_text("{}")
    with pytest.raises(ToolError, match="do not match the checksums"):
        record()
    (files / "other.publish.attestation").unlink()
    assert project.state().latest("python") is None
    record()
    assert project.state().latest("python").version == "0.1.0"


def test_changed_files_and_outdated_plans_are_refused(project):
    plan, out = project.plan("python", START, first=True)
    wheel = next((out / "python" / "files").glob("*.whl"))
    original = wheel.read_bytes()
    wheel.write_bytes(original + b"x")

    def publish():
        return release.publish(project.root, project.state(), project.forge, out, project.at)

    assert "do not match the checksums" in publish()[0]
    assert [issue.title for issue in project.forge.issues()] == ["The python package cannot be released"]
    assert project.server.uploads == []
    wheel.write_bytes(original)
    assert "published 0.1.0" in publish()[0]
    assert project.forge.issues() == []
    uploads = len(project.server.uploads)
    assert "outdated state" in publish()[0]
    assert (len(project.server.uploads), project.forge.issues()) == (uploads, [])


def test_what_a_job_that_ran_project_code_prepared_is_checked_again(project):
    _, out = project.plan("python", START, first=True)
    path = out / "python" / "release.json"
    original = json.loads(path.read_text())
    main = project.forge.head()
    unknown = project.forge.commit(main, {"evil.py": b""}, "Not on the default branch")
    for change in ({"version": "9.0.0"}, {"name": "requests"}, {"language": "go"}, {"commit": unknown}):
        path.write_text(json.dumps(original | change))
        release.publish(project.root, project.state(), project.forge, out, project.at)
        assert project.state().latest("python") is None
        assert project.server.uploads == []
    path.write_text(json.dumps(original | {"published": True, "verified": True}))
    release.publish(project.root, project.state(), project.forge, out, project.at)
    assert len(project.server.uploads) == 2
    assert not project.state().latest("python").verified


def test_code_that_was_reverted_after_it_was_prepared_is_not_published(project):
    """Somebody reverts a change on the default branch and then repeats the failed job of an old run."""
    project.release("python", START, first=True)
    project.edit(ERRORS, "\n\nclass", "\n\n\nclass")
    _, out = project.plan("python", START + DAY)
    project.edit("sdks/typescript/src/core/errors.ts", "\n\nexport", "\n\n\nexport")
    project.edit(ERRORS, "\n\n\nclass", "\n\nclass")

    def publish():
        return release.publish(project.root, project.state(), project.forge, out, project.at)

    assert publish() == [
        "python: skipped, because the default branch changed the python package since sdks/python/v0.1.1 was prepared"
    ]
    assert project.state().latest("python").version == "0.1.0"
    project.edit(ERRORS, "\n\nclass", "\n\n\nclass")
    assert "published 0.1.1" in publish()[0]  # a change of another package does not matter


def test_a_prepared_release_cannot_choose_its_time(project):
    """A date in the future would silently hold back every later release."""
    _, out = project.plan("python", START, first=True)
    path = out / "python" / "release.json"
    path.write_text(json.dumps(json.loads(path.read_text()) | {"created": "2099-01-01T00:00:00+00:00"}))
    release.publish(project.root, project.state(), project.forge, out, project.at, started=START + DAY)
    assert project.state().latest("python").created == (START + DAY).isoformat()


def test_an_unforeseen_answer_stops_one_package_and_opens_an_issue(project, monkeypatch):
    out = project.path / "both"
    for language in ("python", "typescript"):
        plan = release.Planner(project.root, project.state(), project.forge, START, first=True).plan(
            language, out / language / "files"
        )
        (out / language / "release.json").write_text(json.dumps(asdict(plan.release)))
    upload = release.upload

    def surprise(at, language, *rest):
        if language == "python":
            raise KeyError("files")
        return upload(at, language, *rest)

    monkeypatch.setattr(release, "upload", surprise)
    lines = release.publish(project.root, project.state(), project.forge, out, project.at)
    assert "python: 0.1.0 incomplete: KeyError: 'files'" in lines
    assert any("typescript: published 0.1.0" in line for line in lines)
    assert [issue.title for issue in project.forge.issues()] == ["unifi-unofficial-sdk 0.1.0 is incomplete"]
    monkeypatch.undo()
    assert "published 0.1.0" in release.publish(project.root, project.state(), project.forge, out, project.at)[1]
    assert project.forge.issues() == []


def test_a_service_that_was_added_later_is_not_expected_in_a_release(project, monkeypatch):
    """Verification runs from the default branch, which may be ahead of the release."""
    project.release("python", START, first=True, verified=False)
    project.edit("config/services.toml", "[mobility]", '[later]\ntitle = "Later"\n\n[mobility]')
    assert release.verify(project.state(), project.at) == {"sdks/python/v0.1.0": ""}

    monkeypatch.setattr(release, "check", lambda *_: {}["surprise"])
    assert release.verify(project.state(), project.at) == {"sdks/python/v0.1.0": "KeyError: 'surprise'"}


def test_results_of_an_older_version_verify_nothing(project):
    project.release("python", START, first=True)
    project.edit(ERRORS, "\n\nclass", "\n\n\nclass")
    project.release("python", START + DAY, verified=False)
    assert release.report(project.state(), project.forge, {"sdks/python/v0.1.0": ""}) == []
    assert not project.state().latest("python").verified
    assert len(project.forge.issues()) == 1


def test_the_title_of_a_release_names_the_language(project, monkeypatch):
    """Three packages have the same name, and the name of the Go package is an address."""
    titles, store = [], project.forge.store_files
    monkeypatch.setattr(
        project.forge, "store_files", lambda tag, title, files: (titles.append(title), store(tag, title, files))
    )
    for language in ("go", "typescript"):
        project.release(language, START, first=True)
    assert titles == ["Go 0.1.0", "TypeScript 0.1.0"]


def test_a_crash_before_the_version_is_recorded_leaves_nothing_behind(project):
    """The files were stored, but the state branch does not know the version. The next run builds other bytes."""
    _, out = project.plan("python", START, first=True)
    files = sorted((out / "python" / "files").iterdir())
    project.forge.store_files("sdks/python/v0.1.0", "x", files)
    plan = project.release("python", START + DAY, first=True)
    assert plan.release.files != release.checksums(files)
    assert len(project.server.uploads) == 2
    assert project.forge.issues() == []


def test_the_owner_starts_only_what_was_asked_for(project):
    """Publishing may be switched off for everything else."""
    for language in ("python", "typescript"):
        project.release(language, START, first=True)
    state = project.state()
    assert release.selection(state) == ("go", "python", "rust", "typescript")
    assert release.selection(state, first=True) == ("go", "rust")
    assert release.selection(state, again=("python",)) == ("python",)
    project.edit(ERRORS, "\n\nclass", "\n\n\nclass")
    project.edit("sdks/typescript/src/core/errors.ts", "\n\nexport", "\n\n\nexport")
    out = project.path / "again"
    plans = release.prepare(project.root, state, project.forge, out, START, again=("python",))
    assert [plan.language for plan in plans] == ["python"]


def test_a_breaking_release_waits_for_other_updates(project):
    """Two breaking updates in one night must share a release, or the second would freeze the package for a month."""
    project.release("python", START, first=True)
    project.break_python()
    request = project.forge.open_pull_request("update/network", "Update Network", "", project.forge.head())
    project.forge._change(request, auto_merge=True, created=(START + DAY).isoformat())
    assert "another update is about to merge" in project.release("python", START + DAY).reason
    assert project.release("python", START + 3 * DAY).release.version == "0.2.0"


def test_a_frozen_package_is_reported_and_the_owner_can_release_it(project):
    project.release("python", START, first=True)
    project.break_python()
    project.release("python", START + DAY)
    project.edit("sdks/python/src/unifi_unofficial_sdk/core/__init__.py", '    "MissingError",\n', "")

    def run(name, again=()):
        out, at = project.path / name, START + 3 * DAY
        languages = again or ("python",)
        release.prepare(project.root, project.state(), project.forge, out, at, again=languages if again else ())
        for other in {"go", "rust", "typescript"}:
            shutil.rmtree(out / other, ignore_errors=True)
        release.publish(project.root, project.state(), project.forge, out, project.at, languages=languages)
        return [issue.title for issue in project.forge.issues()]

    assert run("scheduled") == ["The python package waits for its next breaking release"]
    assert run("by-hand", again=("python",)) == []
    assert project.state().latest("python").version == "0.3.0"


def test_a_release_contains_what_was_merged_and_tested(project):
    (project.root / ERRORS).write_text((project.root / ERRORS).read_text() + "\n# not committed\n")
    assert "another result than the commit" in project.release("python", START, first=True).reason
    fixture.git(project.root, "checkout", "--", ".")

    def fail(root, language):
        raise ToolError("the tests fail")

    planner = release.Planner(project.root, project.state(), project.forge, START, first=True, gate=fail)
    plan = planner.plan("python", project.path / "gate")
    assert (plan.action, plan.reason) == ("failed", "the tests fail")


def test_public_registries_need_the_switch_and_real_names(project):
    _, out = project.plan("python", START, first=True)

    def refused(match, switch):
        with pytest.raises(ToolError, match=match):
            release.publish(project.root, project.state(), project.forge, out, Registries(), switch=switch)

    refused("PUBLISH switch is off", "")
    project.edit("config/packages.toml", '"https://github.com/guidoiaquinti/', '"https://github.com/example/')
    refused("example names", "on")
    assert project.state().latest("python") is None


def test_go_changes_its_module_path_at_version_two(project):
    project.edit("config/release.toml", 'initial = "0.1.0"', 'initial = "1.4.0"')
    project.release("go", START, first=True)
    document = project.upstream.document("network")
    del document["paths"]["/v1/sites/{siteId}/acl-rules/{ruleId}"]["delete"]
    project.upstream.publish("network", document, "v2.0.0")
    for day in (1, 2):
        out = project.path / f"update-{day}"
        state = project.state()
        update(project.root, state, project.upstream, out, START + day * DAY, gate=lambda *_: None)
        send(Outbox.load(out), project.forge, auto_merge=True)
        project.forge.save_state(state.root, "Update", "candidates")
        project.forge.merge()
    plan = project.release("go", START + 2 * DAY, verified=False)
    assert (plan.release.version, plan.release.tag) == ("2.0.0", "sdks/go/v2.0.0")
    module = "github.com/guidoiaquinti/unifi-unofficial-sdk/sdks/go/v2"
    assert fixture.git(project.root, "show", "sdks/go/v2.0.0:sdks/go/go.mod").startswith(f"module {module}\n")
    assert f'"{module}/core"' in fixture.git(project.root, "show", "sdks/go/v2.0.0:sdks/go/network/client.go")
    assert f"go get {module}" in fixture.git(project.root, "show", "sdks/go/v2.0.0:sdks/go/README.md")

    modules = subprocess.run(["go", "env", "GOMODCACHE"], check=True, capture_output=True, text=True)  # noqa: S607
    env = release.local_environment(project.root, "go", project.root, modules.stdout.strip())
    verified = release.verify(project.state(), project.at, environment=lambda _: env)
    assert verified == {"sdks/go/v2.0.0": ""}


class Runs(LocalForge):
    """A local forge that also has workflow runs."""

    successes: dict = {}
    enabled: list = []

    def last_success(self, workflow):
        return self.successes.get(workflow)

    def enable(self, workflow):
        self.enabled.append(workflow)


def test_health(project):
    forge = Runs(project.root, project.path / "forge")
    recent, old = START.isoformat(), (START - 3 * DAY).isoformat()
    forge.successes = {"update.yml": recent, "release.yml": old}
    assert health.check(forge, project.state(), START, publishing=False) == {}
    assert list(health.check(forge, project.state(), START, publishing=True)) == ["health/release"]
    forge.successes = {}
    assert list(health.check(forge, project.state(), START, publishing=False)) == ["health/update"]

    fresh = datetime.now(UTC)
    assert health.keep_alive(forge, project.state(), fresh, "main") == []
    assert set(forge.enabled) == set(health.WORKFLOWS)
    before = project.forge.head()
    assert health.keep_alive(forge, project.state(), fresh + 50 * DAY, "main")
    assert project.forge.head() == before
    assert "heartbeat.json" in fixture.git(project.root, "ls-tree", "--name-only", "automation-state")


def test_every_schedule_is_kept_alive():
    workflows = (ROOT / ".github" / "workflows").iterdir()
    assert set(health.WORKFLOWS) == {path.name for path in workflows if "\n  schedule:\n" in path.read_text()}


def test_state_writers_do_not_undo_each_other(project):
    one, two = project.state(), project.state()
    one.heartbeat(START)
    two.candidates = {"network": {"sha256": "x"}}
    two.save_candidates()
    assert project.forge.save_state(two.root, "Update", "candidates")
    assert project.forge.save_state(one.root, "Heartbeat", "heartbeat")
    assert not project.forge.save_state(one.root, "Heartbeat", "heartbeat")
    assert project.state().candidates == {"network": {"sha256": "x"}}

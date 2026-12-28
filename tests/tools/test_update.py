"""Every decision of the update step, on a small copy of the repository.

Generation is real. The test gate and the API comparison are replaced, because simulate.py covers the real ones.
"""

import copy
import json
import time
from dataclasses import replace
from datetime import UTC, datetime, timedelta

import pytest
from unifi_sdks import fixture, gate
from unifi_sdks import update as update_module
from unifi_sdks.config import LANGUAGES, ROOT
from unifi_sdks.errors import ToolError
from unifi_sdks.forge import LocalForge
from unifi_sdks.lock import Lock
from unifi_sdks.outbox import Outbox, send
from unifi_sdks.state import Release, State
from unifi_sdks.update import update

DAY = timedelta(days=1)
START = datetime(2027, 1, 1, 6, 17, tzinfo=UTC)
RULE = "/v1/sites/{siteId}/acl-rules/{ruleId}"


class NoSurfaces:
    """An API comparison that sees no difference. `changed` makes one language look broken."""

    def __init__(self, changed=()):
        self.changed = changed

    def current(self, language):
        return {"x": ("old", False)}

    def of(self, root, language):
        return {"x": ("new" if language in self.changed else "old", False)}


class Project:
    def __init__(self, path):
        self.path, self.runs = path, 0
        self.upstream = fixture.Upstream(path / "upstream", ROOT / "tests" / "fixtures" / "simulation")
        self.root = fixture.create(ROOT, path / "repository", self.upstream)
        self.forge = LocalForge(self.root, path / "forge")
        self.first = Lock(self.root).targets
        self.surfaces = NoSurfaces()
        self.gate = lambda root, service, language: None

    def state(self):
        self.runs += 1
        target = self.path / f"state-{self.runs}"
        self.forge.open_state(target)
        return State.load(target)

    def run(self, at=START, *, auto_merge=True):
        """One scheduled run: evaluate, propose, and merge what may merge. Returns the report lines."""
        state = self.state()
        out = self.path / f"outbox-{self.runs}"
        update(self.root, state, self.upstream, out, at, gate=self.gate, surfaces=self.surfaces)
        self.outbox = Outbox.load(out)
        self.done = send(self.outbox, self.forge, auto_merge=auto_merge)
        self.forge.save_state(state.root, "Update state", "candidates")
        self.merged = self.forge.merge()
        return self.outbox.lines

    def released(self, language, severity, at):
        """Record an earlier release."""
        state = self.state()
        fields = {"name": "x", "previous": None, "commit": "", "fingerprint": "", "contracts": {}, "files": {}}
        state.save(Release(language, version="0.2.0", severity=severity, created=at.isoformat(), notes="", **fields))
        self.forge.save_state(state.root, "Release", "releases/")

    def change(self, service, edit, version=None):
        document = self.upstream.document(service)
        edit(document)
        self.upstream.publish(service, document, version)

    def locked(self, service):
        """Which languages still use the contract they started with."""
        old = self.first[service]
        return {x: "old" if digest == old[x] else "new" for x, digest in Lock(self.root).targets[service].items()}

    def issues(self):
        return {issue.key: issue for issue in self.forge.issues()}

    def text(self, language_root, service):
        files = (self.root / language_root / service).rglob("*.*")
        return "".join(path.read_text() for path in files if "generated" in str(path.relative_to(self.root)))


ALL_OLD, ALL_NEW = dict.fromkeys(LANGUAGES, "old"), dict.fromkeys(LANGUAGES, "new")


@pytest.fixture
def project(tmp_path):
    return Project(tmp_path)


def add_field(document, schema="Site"):
    document["components"]["schemas"][schema]["properties"]["region"] = {"type": "string"}


def add_endpoint(document):
    document["paths"]["/v1/zones"] = {"get": copy.deepcopy(document["paths"]["/v1/sites"]["get"])}
    document["paths"]["/v1/zones"]["get"]["operationId"] = "listZones"


def remove_endpoint(document):
    del document["paths"][RULE]["delete"]


def test_no_change_leaves_no_trace(project):
    before = fixture.git(project.root, "for-each-ref")
    for day in range(2):
        assert set(project.run(START + day * DAY)) == {
            f"{service}: unchanged" for service in ("innerspace", "mobility", "network", "protect", "site-manager")
        }
        assert (project.done, project.merged, project.issues()) == ([], [], {})
    assert fixture.git(project.root, "for-each-ref") == before


@pytest.mark.parametrize("edit", [add_field, add_endpoint])
def test_an_addition_merges_without_a_person(project, edit):
    project.change("network", edit, "v1.1.0")
    project.run()
    assert project.merged == ["Update Network to v1.1.0"]
    assert project.locked("network") == ALL_NEW
    assert "v1.1.0" in project.text("sdks/python/src/unifi_unofficial_sdk", "network")
    assert not project.issues()
    assert "network: unchanged" in project.run(START + DAY)
    assert project.done == []


def test_a_change_without_a_new_version_is_found(project):
    project.change("network", add_field)
    project.run()
    assert project.locked("network") == ALL_NEW


def test_formatting_alone_changes_nothing(project):
    project.upstream.publish("network", json.dumps(project.upstream.document("network"), indent=8))
    assert "network: only the formatting or the version number changed" in project.run()
    assert project.done == []


def test_a_new_version_number_alone_waits_for_the_next_real_change(project):
    def renumber(document):
        document["info"]["version"] = "1.0.1"

    project.change("network", renumber, "v1.0.1")
    assert "network: only the formatting or the version number changed" in project.run()
    assert (project.done, project.merged, project.issues()) == ([], [], {})
    assert project.locked("network") == ALL_OLD
    project.change("network", add_field, "v1.0.2")
    project.run(START + DAY)
    assert project.merged == ["Update Network to v1.0.2"]
    assert "v1.0.2" in project.text("sdks/python/src/unifi_unofficial_sdk", "network")


@pytest.mark.parametrize("kind", ["removed", "unclassified"])
def test_a_breaking_change_waits_for_confirmation(project, kind):
    def unclassified(document):
        document["servers"][0]["url"] = "https://other.example.invalid"

    project.change("network", remove_endpoint if kind == "removed" else unclassified)
    lines = project.run()
    assert "network/go: breaking, waiting for confirmation, from 2027-01-02 06:17 UTC" in lines
    assert (project.done, project.issues(), project.locked("network")) == ([], {}, ALL_OLD)
    project.run(START + DAY - timedelta(minutes=1))
    assert project.locked("network") == ALL_OLD
    project.run(START + DAY)
    assert project.locked("network") == ALL_NEW
    assert ("Delete" in project.text("sdks/go", "network")) == (kind == "unclassified")


def test_another_breaking_change_restarts_the_confirmation(project):
    project.change("network", remove_endpoint)
    project.run()
    project.change("network", lambda document: document["components"]["schemas"]["Site"]["properties"].pop("name"))
    project.run(START + DAY)
    assert project.locked("network") == ALL_OLD
    project.run(START + 2 * DAY)
    assert project.locked("network") == ALL_NEW


def test_a_contract_that_never_settles_opens_an_issue(project):
    project.change("network", remove_endpoint)
    for week in range(3):
        project.change("network", lambda document, n=week: add_field(document) or document["info"].update(title=str(n)))
        project.run(START + 7 * week * DAY)
    assert "too often" in project.issues()["update/network"].title


def test_a_breaking_change_respects_the_release_window(project):
    project.released("go", "breaking", START - 10 * DAY)
    project.change("network", remove_endpoint)
    project.run()
    lines = project.run(START + DAY)
    assert "network/go: breaking, waiting for the breaking release window, from 2027-01-21" in lines
    assert project.locked("network") == ALL_NEW | {"go": "old"}
    project.run(START + 20 * DAY)
    assert project.locked("network") == ALL_NEW


def test_a_break_in_one_service_does_not_stop_another(project):
    project.change("network", remove_endpoint)
    project.change("mobility", lambda document: add_field(document, "Workspace"))
    project.run()
    assert project.merged == ["Update Mobility to v1.0.0"]
    assert (project.locked("network"), project.locked("mobility")) == (ALL_OLD, ALL_NEW)


def test_two_services_change_without_conflict(project):
    project.change("network", add_field)
    project.change("mobility", lambda document: add_field(document, "Workspace"))
    project.run()
    assert sorted(project.merged) == ["Update Mobility to v1.0.0", "Update Network to v1.0.0"]
    assert project.locked("network") == project.locked("mobility") == ALL_NEW


def test_a_break_in_one_language_holds_only_that_language(project):
    project.surfaces = NoSurfaces(["rust"])
    project.change("network", add_field)
    project.run()
    assert project.locked("network") == ALL_NEW | {"rust": "old"}
    project.run(START + DAY)
    assert project.locked("network") == ALL_NEW


def test_a_shorter_index_keeps_the_last_good_contract(project):
    project.upstream.withdraw("network")
    project.change("mobility", lambda document: add_field(document, "Workspace"))
    project.run()
    issue = project.issues()["update/network"]
    assert issue.title == "network is missing from the official index"
    assert "network" in Lock(project.root).targets
    assert project.locked("mobility") == ALL_NEW
    project.run(START + DAY)
    assert [item.number for item in project.forge.issues()] == [issue.number]


def test_losing_many_operations_trips_the_breaker(project):
    def shrink(document):
        for path in list(document["paths"])[:2]:
            del document["paths"][path]

    project.change("network", shrink)
    for day in range(3):
        project.run(START + day * DAY)
        assert project.locked("network") == ALL_OLD
    issue = project.issues()["update/network"]
    assert "3 of 6 operations are gone" in issue.body
    digest = project.upstream.contract(project.upstream.index()["network"]).raw_sha256
    assert digest in issue.body
    config = project.root / "config" / "release.toml"
    config.write_text(config.read_text().replace("accept = []", f'accept = ["{digest}"]'))
    fixture.commit_all(project.root, "Accept the smaller contract")
    project.run(START + 3 * DAY)
    assert (project.locked("network"), project.issues()) == (ALL_NEW, {})


BROKEN = {
    "not json": (lambda document: "{", "not valid JSON"),
    "duplicate name": (
        lambda document: json.dumps(document).replace("listSites", "getInfo"),
        "GET /v1/sites",
    ),
    "clashing schema": (
        lambda document: json.dumps(document).replace('"Site page": {', '"site": {"type": "object"}, "Site page": {'),
        "'Site' and 'site'",
    ),
    "bad reference": (lambda document: json.dumps(document).replace("schemas/Site page", "schemas/Gone"), "Gone"),
}


@pytest.mark.parametrize("name", BROKEN)
def test_a_broken_contract_holds_only_its_service(project, name):
    edit, message = BROKEN[name]
    project.upstream.publish("network", edit(project.upstream.document("network")))
    project.change("mobility", lambda document: add_field(document, "Workspace"))
    project.run()
    issue = project.issues()["update/network"]
    assert "network" in issue.title
    assert message in issue.body
    assert project.locked("network") == ALL_OLD
    assert project.locked("mobility") == ALL_NEW

    project.run(START + DAY)
    assert [item.number for item in project.forge.issues()] == [issue.number]
    project.upstream.publish("network", json.loads((ROOT / "tests/fixtures/simulation/network.json").read_text()))
    project.run(START + 2 * DAY)
    assert (project.issues(), project.done) == ({}, [f"closed issue: {issue.title}"])


def test_a_failure_in_one_language_holds_only_that_pair(project):
    def gate(root, service, language):
        if (service, language) == ("network", "python"):
            raise ToolError("the generated client fails its tests:\nE  lost a field")

    project.gate = gate
    project.change("network", add_field, "v1.1.0")
    project.change("mobility", lambda document: add_field(document, "Workspace"))
    project.run()
    assert project.locked("network") == ALL_NEW | {"python": "old"}
    assert project.locked("mobility") == ALL_NEW
    assert "v1.0.0" in project.text("sdks/python/src/unifi_unofficial_sdk", "network")
    assert "v1.1.0" in project.text("sdks/go", "network")
    assert "**python**" in project.issues()["update/network"].body
    assert "lost a field" in project.issues()["update/network"].body


def test_a_contract_that_takes_forever_holds_only_its_service(project, monkeypatch):
    """Each schema consists of the next one twice, so reading it takes 2**60 steps."""
    monkeypatch.setattr(update_module, "READ_SECONDS", 1)

    def explode(document):
        schemas = document["components"]["schemas"]
        for level in range(60):
            schemas[f"L{level}"] = {"allOf": [{"$ref": f"#/components/schemas/L{level + 1}"}] * 2}
        schemas["L60"] = {"type": "object", "properties": {"x": {"type": "string"}}}
        schemas["Site"]["properties"]["deep"] = {"$ref": "#/components/schemas/L0"}

    project.change("network", explode)
    project.change("mobility", lambda document: add_field(document, "Workspace"))
    project.run()
    assert "takes longer than 1 seconds" in project.issues()["update/network"].body
    assert (project.locked("network"), project.locked("mobility")) == (ALL_OLD, ALL_NEW)


def test_tests_that_hang_are_stopped_with_everything_they_started(tmp_path):
    marker = tmp_path / "alive"
    child = f"import time, pathlib; time.sleep(4); pathlib.Path({str(marker)!r}).touch()"
    test = f"import subprocess, sys\ndef test_x():\n    subprocess.run([sys.executable, '-c', {child!r}])\n"
    (tmp_path / "test_x.py").write_text(test)
    begin = time.monotonic()
    with pytest.raises(ToolError, match="longer than 0.03 minutes"):
        gate.run_tests(tmp_path, "test_x.py", minutes=0.03)
    assert time.monotonic() - begin < 4
    time.sleep(max(0, begin + 6 - time.monotonic()))
    assert not marker.exists()

    (tmp_path / "test_x.py").write_text("def test_x():\n    assert 1 == 2\n")
    assert "assert 1 == 2" in gate.run_tests(tmp_path, "test_x.py", minutes=1)
    (tmp_path / "test_x.py").write_text("def test_x():\n    pass\n")
    assert gate.run_tests(tmp_path, "test_x.py", minutes=1) == ""


def test_the_results_of_an_old_run_are_refused(project):
    """Upstream may have withdrawn the contract since, while the lock is still the same."""
    project.change("network", add_field)
    project.run(auto_merge=False)
    project.outbox.check_age(START + timedelta(hours=1))
    with pytest.raises(ToolError, match="Start a new run"):
        project.outbox.check_age(START + timedelta(hours=12))


@pytest.mark.parametrize("error", [ToolError("offline"), KeyError("a defect")])
def test_any_problem_with_the_index_opens_an_issue(project, monkeypatch, error):
    def fail():
        raise error

    monkeypatch.setattr(project.upstream, "index", fail)
    project.run()
    assert list(project.issues()) == ["update/index"]


def test_an_unreadable_index_changes_nothing(project):
    (project.upstream.root / "llms.txt").write_text("<html>Maintenance</html>")
    project.run()
    assert list(project.issues()) == ["update/index"]
    assert "network" in Lock(project.root).targets


def test_a_new_service_is_reported_once(project):
    project.upstream.publish("carrier", project.upstream.document("mobility"), "v2.0.0")
    project.run()
    assert "carrier" in project.issues()["update/new-carrier"].title
    project.run(START + DAY)
    assert (len(project.issues()), project.done) == (1, [])


def test_the_merge_switch_only_stops_merging(project):
    project.change("network", add_field)
    project.run(auto_merge=False)
    assert (project.done, project.merged) == (["pull request opened: Update Network to v1.0.0"], [])
    project.run(START + DAY, auto_merge=False)
    assert project.done == ["pull request unchanged: Update Network to v1.0.0"]
    project.run(START + DAY)
    assert project.merged == ["Update Network to v1.0.0"]


def test_a_pull_request_is_closed_when_upstream_reverts(project):
    original = project.upstream.document("network")
    project.change("network", add_field)
    project.run(auto_merge=False)
    project.upstream.publish("network", original)
    project.run(START + DAY)
    assert project.done == ["pull request closed: Update Network to v1.0.0"]
    assert project.forge.pull_requests() == []


def test_only_owned_files_can_be_proposed(project):
    project.change("network", add_field)
    state = project.state()
    outbox = update(
        project.root, state, project.upstream, project.path / "out", START, gate=project.gate, surfaces=project.surfaces
    )
    good = outbox.proposals[0]
    evil = [
        replace(good, files=[name])
        for name in (".github/workflows/ci.yml", "specs/lock/mobility.json", "sdks/go/network/client.go", "../x")
    ]
    evil += [replace(good, clear=["sdks"]), replace(good, service="core", files=["sdks/go/core/zz_generated_x.go"])]
    for proposal in evil:
        outbox.proposals = [proposal]
        send(outbox, project.forge, auto_merge=True)
        assert project.forge.pull_requests() == []
        (issue,) = project.forge.issues()
        assert "refusing to" in issue.body


def test_an_old_proposal_is_not_sent_after_the_lock_moved_on(project):
    project.change("network", add_field, "v1.1.0")
    project.run(auto_merge=False)
    old = project.outbox
    project.run()
    assert project.merged == ["Update Network to v1.1.0"]
    assert "skipped" in send(old, project.forge, auto_merge=True)[0]
    assert project.forge.pull_requests() == []


def test_an_outage_closes_nothing(project):
    project.change("network", add_field)
    project.upstream.publish("protect", "{")
    project.run(auto_merge=False)
    assert len(project.forge.pull_requests()) == len(project.forge.issues()) == 1
    index = project.upstream.root / "llms.txt"
    text = index.read_text()
    index.write_text("Service unavailable")
    project.run(auto_merge=False)
    assert len(project.forge.pull_requests()) == 1
    assert len(project.forge.issues()) == 2  # the broken contract, and the unreadable index
    index.write_text(text)
    project.run(auto_merge=False)
    assert len(project.forge.issues()) == 1


@pytest.mark.parametrize("value", [None, "\ud800", 5, ["x"]])
@pytest.mark.parametrize("place", ["parameters", "responses", "tags", "operationId"])
def test_an_unforeseen_contract_holds_only_its_service(project, place, value):
    def edit(document):
        document["paths"]["/v1/sites"]["get"][place] = value

    project.change("network", edit)
    project.change("mobility", lambda document: document["info"].update(title="Other"))
    lines = project.run()
    assert "Update Mobility to v1.0.0" in project.merged
    if place in ("parameters", "responses"):
        assert all("failed" in line for line in lines if line.startswith("network"))
        assert len(project.forge.issues()) == 1


def test_ignored_files_stay_out_of_public_commits(project):
    """Before redistribution is settled, a pull request holds hashes and nothing derived from a contract."""
    ignore = project.root / ".gitignore"
    ignore.write_text(ignore.read_text() + "specs/raw/\nsdks/**/generated/\n**/zz_generated_*\n")
    fixture.git(project.root, "rm", "-r", "-q", "--cached", "specs/raw", "sdks")
    fixture.commit_all(project.root, "Hashes only")
    project.change("network", add_field)
    project.run(auto_merge=False)
    changed = fixture.git(project.root, "diff", "--name-only", "main", "update/network")
    assert changed == "specs/lock/network.json"

"""The GitHub adapter against a stand-in for `gh`, and a bare repository as its remote."""

import json
import os
import sys

import pytest
from unifi_sdks import fixture
from unifi_sdks.config import ROOT
from unifi_sdks.errors import ToolError
from unifi_sdks.forge import GitHubForge, key_of, marker
from unifi_sdks.outbox import merge_dependencies


@pytest.fixture
def forge(tmp_path, monkeypatch):
    (tmp_path / "bin").mkdir()
    stand_in = tmp_path / "bin" / "gh"
    stand_in.write_text(f'#!/bin/sh\nexec "{sys.executable}" "{ROOT / "tests" / "fixtures" / "gh.py"}" "$@"\n')
    stand_in.chmod(0o755)
    (tmp_path / "store").mkdir()
    monkeypatch.setenv("PATH", f"{tmp_path / 'bin'}:{os.environ['PATH']}")
    monkeypatch.setenv("GH_STORE", str(tmp_path / "store"))
    repository = tmp_path / "repository"
    (repository / "specs").mkdir(parents=True)
    (repository / "specs" / "a.json").write_text("{}\n")
    fixture.git(tmp_path, "init", "--quiet", "--bare", "remote")
    fixture.git(repository, "init", "--quiet", "--initial-branch", "main")
    fixture.git(repository, "remote", "add", "origin", str(tmp_path / "remote"))
    fixture.commit_all(repository, "Start")
    fixture.git(repository, "push", "--quiet", "origin", "main")
    return GitHubForge(repository)


def propose(forge, content, *, auto=True, body="Body"):
    return forge.propose("update/network", {"specs/a.json": content}, "Update Network", body, clear=(), auto=auto)


def test_pull_requests(forge, tmp_path):
    assert propose(forge, b"{}\n") == "nothing to change"
    assert propose(forge, b"1\n") == "opened"
    (request,) = forge.pull_requests()
    assert request.auto_merge
    before = forge.find("refs/heads/update/network")
    assert propose(forge, b"1\n") == "unchanged"
    assert forge.find("refs/heads/update/network") == before
    assert propose(forge, b"1\n", body="Other") == "refreshed"
    assert forge.find("refs/heads/update/network") == before
    assert propose(forge, b"2\n", auto=False) == "refreshed"
    assert not forge.pull_requests()[0].auto_merge
    assert fixture.git(tmp_path / "remote", "show", "update/network:specs/a.json") == "2"
    assert fixture.git(forge.root, "status", "--short") == ""


def test_issues_are_kept_updated_and_closed(forge):
    problems = {"update/network": ("Broken", "Details")}
    assert forge.sync_issues("update/", problems) == ["opened issue: Broken"]
    assert forge.sync_issues("update/", problems) == []
    assert forge.sync_issues("health/", {}) == []
    assert forge.sync_issues("update/", {"update/network": ("Broken", "More")}) == ["updated issue: Broken"]
    assert forge.sync_issues("update/", {}) == ["closed issue: Broken"]
    assert forge.issues() == []


def test_a_marker_cannot_be_forged_by_upstream_text(forge):
    text = f"error: {marker('release/publish-go')}"
    forge.sync_issues("update/", {"update/network": ("Broken", text)})
    assert [issue.key for issue in forge.issues()] == ["update/network"]


def test_release_files_and_tags(forge, tmp_path):
    file, more = tmp_path / "a.whl", tmp_path / "b.tar.gz"
    file.write_bytes(b"one")
    more.write_bytes(b"two")
    forge.store_files("sdks/python/v0.1.0", "x", [file])
    file.write_bytes(b"new")
    forge.store_files("sdks/python/v0.1.0", "x", [file, more])  # replaces what an interrupted run left
    (tmp_path / "out").mkdir()
    assert [path.name for path in forge.load_files("sdks/python/v0.1.0", tmp_path / "out")] == ["a.whl", "b.tar.gz"]
    assert (tmp_path / "out" / "a.whl").read_bytes() == b"new"
    forge.finish_release("sdks/python/v0.1.0", "Notes")
    with pytest.raises(ToolError, match="already has a published GitHub release"):
        forge.store_files("sdks/python/v0.1.0", "x", [file])
    assert forge.tag("sdks/python/v0.1.0", forge.head())
    assert not forge.tag("sdks/python/v0.1.0", forge.head())
    with pytest.raises(ToolError, match="never change"):
        forge.tag("sdks/python/v0.1.0", forge.commit(forge.head(), {"x": b"y"}, "other"))


def test_the_dependency_bot_may_only_change_lock_files(forge, tmp_path):
    def request(number, files):
        fields = {"number": number, "headRefName": f"dependabot/{number}", "title": f"Bump {number}", "body": ""}
        fields |= {"headRefOid": "abc", "autoMergeRequest": None, "isCrossRepository": False, "createdAt": ""}
        return fields | {"files": [{"path": name} for name in files], "author": "app/dependabot"}

    pulls = [request(1, ["uv.lock"]), request(2, ["sdks/rust/Cargo.lock", ".github/workflows/ci.yml"]), request(3, [])]
    (tmp_path / "store" / "gh.json").write_text(json.dumps({"next": 4, "issues": [], "pulls": pulls, "releases": {}}))
    assert merge_dependencies(forge, auto_merge=False) == []
    assert merge_dependencies(forge, auto_merge=True) == ["auto-merge on: Bump 1"]
    assert merge_dependencies(forge, auto_merge=False) == ["auto-merge off: Bump 1"]


def test_a_workflow_that_a_person_disabled_stays_disabled(forge, tmp_path):
    states = {"update.yml": "active", "release.yml": "disabled_manually", "health.yml": "disabled_inactivity"}
    (tmp_path / "store" / "gh.json").write_text(json.dumps({"workflows": states}))
    for workflow in states:
        forge.enable(workflow)
    after = json.loads((tmp_path / "store" / "gh.json").read_text())["workflows"]
    assert after == states | {"health.yml": "active"}


def test_long_texts_are_cut_and_keep_their_key(forge):
    forge.sync_issues("update/", {"update/network": ("Long", "- a line\n" * 20_000)})
    (issue,) = forge.issues()
    assert len(issue.body) < 65_536
    assert issue.key == "update/network"
    assert forge.sync_issues("update/", {"update/network": ("Long", "- a line\n" * 20_000)}) == []


def test_an_issue_stays_open_when_the_run_could_not_look(forge):
    forge.sync_issues("update/", {"update/network": ("Broken", "Details")})
    assert forge.sync_issues("update/", {}, known=lambda key: False) == []
    assert forge.sync_issues("update/", {}) == ["closed issue: Broken"]


def test_keys():
    assert key_of(marker("update/new-carrier")) == "update/new-carrier"
    assert key_of("nothing") is None

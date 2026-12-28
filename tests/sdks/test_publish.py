"""Publish each built package with the real clients, then install it from the local registry.

Go has no registry. Its test tags a local git repository and lets the Go command fetch that tag.
"""

import subprocess

import pytest
from support import ROOT, run
from unifi_sdks import local_registry
from unifi_sdks.config import LANGUAGES, load_packages, load_services
from unifi_sdks.errors import ToolError
from unifi_sdks.forge import LocalForge
from unifi_sdks.package import package
from unifi_sdks.registries import Registries, publish
from unifi_sdks.release import go_files, local_environment
from unifi_sdks.smoke import check


@pytest.fixture(scope="module", params=LANGUAGES)
def built(request, tmp_path_factory):
    out = tmp_path_factory.mktemp("built")
    return request.param, package(ROOT, request.param, out / "files", version="0.1.0", changelog="# Changelog\n"), out


def test_publish_and_install(built, tmp_path):
    language, files, out = built
    name = load_packages(ROOT).names[language]
    with local_registry.serve() as server:
        at = Registries.at(server.url)
        if language == "go":
            subprocess.run(["git", "init", "--quiet", "-b", "main", tmp_path / "repo"], check=True)  # noqa: S603, S607
            forge = LocalForge(tmp_path / "repo", tmp_path / "store")
            commit = forge.commit(None, go_files(files[0]), "release", clear=("sdks/go",))
            assert forge.tag("sdks/go/v0.1.0", commit)
            assert not forge.tag("sdks/go/v0.1.0", commit)
            other = forge.commit(commit, {"sdks/go/other.go": b"package x\n"}, "other")
            with pytest.raises(ToolError, match="published versions never change"):
                forge.tag("sdks/go/v0.1.0", other)
        else:
            server.reject = [files[-1].name]
            with pytest.raises(ToolError):
                publish(at, language, name, "0.1.0", files)
            assert publish(at, language, name, "0.1.0", files) == [files[-1].name]
            assert publish(at, language, name, "0.1.0", files) == []
            assert sorted(server.uploads) == sorted(file.name for file in files)
        env = local_environment(ROOT, language, tmp_path / "repo", run(["go", "env", "GOMODCACHE"], ROOT).strip())
        found = check(at, language, name, "0.1.0", sorted(load_services(ROOT)), env)
    assert set(found) == set(load_services(ROOT))
    assert found["network"].startswith("v")


def test_different_content_is_never_uploaded(built, tmp_path):
    language, files, out = built
    if language == "go":
        pytest.skip("covered by the tag check above")
    name = load_packages(ROOT).names[language]
    changed = package(ROOT, language, tmp_path / "changed", version="0.1.0", changelog="# Other\n")
    with local_registry.serve() as server:
        at = Registries.at(server.url)
        publish(at, language, name, "0.1.0", files)
        before = dict(server.files)
        with pytest.raises(ToolError, match="published versions never change"):
            publish(at, language, name, "0.1.0", changed)
        assert server.files == before

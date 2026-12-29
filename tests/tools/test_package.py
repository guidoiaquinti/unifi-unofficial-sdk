"""What decides the content of a package must be locked. Otherwise a new release of a tool could change it unseen."""

import tomllib

from unifi_sdks.config import ROOT
from unifi_sdks.package import package


def test_building_the_python_package_downloads_nothing(tmp_path, monkeypatch):
    monkeypatch.setenv("UV_CACHE_DIR", str(tmp_path / "cache"))
    monkeypatch.setenv("UV_DEFAULT_INDEX", "http://127.0.0.1:9/simple")  # nothing answers there
    assert len(package(ROOT, "python", tmp_path / "out")) == 2


def test_the_locked_build_tool_is_the_one_that_the_package_names():
    named = tomllib.loads((ROOT / "sdks/python/pyproject.toml").read_text())["build-system"]["requires"]
    locked = tomllib.loads((ROOT / "pyproject.toml").read_text())["dependency-groups"]["dev"]
    assert set(named) <= set(locked)

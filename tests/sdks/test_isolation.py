"""Users pay only for the services they use."""

import re
import sys

import pytest
from support import ROOT, cargo_env, run
from unifi_sdks.config import load_services

SERVICES = list(load_services(ROOT))


@pytest.mark.parametrize("slug", SERVICES)
def test_python_imports_only_what_is_asked_for(slug):
    module = slug.replace("-", "_")
    code = f"import sys, unifi_unofficial_sdk.{module}; print(*(name for name in sys.modules))"
    loaded = run([sys.executable, "-c", code], ROOT, env={"PYTHONPATH": str(ROOT / "sdks/python/src")}).split()
    parts = {name.split(".")[1] for name in loaded if name.startswith("unifi_unofficial_sdk.")}
    services = parts - {"core", "_version"}
    assert services == {module}
    assert "websockets" not in loaded


@pytest.mark.parametrize("slug", SERVICES)
def test_typescript_modules_do_not_reach_other_services(slug):
    source = ROOT / "sdks" / "typescript" / "src"
    waiting, seen = [source / slug / "index.ts"], set()
    while waiting:
        path = waiting.pop()
        if path in seen:
            continue
        seen.add(path)
        for target in re.findall(r'from "(\.[^"]+)\.js"', path.read_text()):
            waiting.append((path.parent / f"{target}.ts").resolve())
    assert {path.relative_to(source).parts[0] for path in seen} == {"core", slug}
    assert ("stream.ts" in {path.name for path in seen}) == (slug == "protect")


@pytest.mark.parametrize("slug", SERVICES)
def test_go_packages_do_not_reach_other_services(slug):
    package = slug.replace("-", "")
    module = "github.com/guidoiaquinti/unifi-unofficial-sdk/sdks/go/"
    found = run(["go", "list", "-deps", f"./{package}"], ROOT / "sdks" / "go").split()
    assert {name.removeprefix(module) for name in found if name.startswith(module)} == {"core", package}


@pytest.mark.parametrize("slug", ["", *SERVICES])
def test_rust_features_build_alone_without_warnings(slug):
    options = ["--no-default-features", "--features", slug]
    env = cargo_env() | {"RUSTFLAGS": "-Dwarnings"}
    env["CARGO_TARGET_DIR"] += "-features"
    run(["cargo", "check", "--quiet", *options], ROOT / "sdks" / "rust", env=env)
    tree = run(["cargo", "tree", "--prefix", "none", *options], ROOT / "sdks" / "rust")
    assert ("tungstenite" in tree) == (slug == "protect")

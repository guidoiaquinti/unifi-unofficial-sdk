"""How packages reach the public registries for the first time: placeholders by hand, everything else with OIDC."""

import http.client
import json
import re
import shutil
import subprocess
import sys

import pytest
from unifi_sdks import launch, local_registry, placeholder, registries
from unifi_sdks.config import ROOT
from unifi_sdks.errors import ToolError
from unifi_sdks.registries import Registries
from unifi_sdks.state import State

NAMES = {"rust": "some-sdk", "typescript": "@someone/some-sdk"}


@pytest.fixture
def root(tmp_path):
    """A checkout whose owner has chosen names and settled the permission."""
    root = tmp_path / "root"
    shutil.copytree(ROOT / "config", root / "config")
    shutil.copy(ROOT / "LICENSE", root)
    shutil.copy(ROOT / ".gitignore", root)
    (root / "config" / "packages.toml").write_text(f"""
repository = "https://github.com/someone/some-sdk"
license = "MIT"
[names]
go = "github.com/someone/some-sdk/sdks/go"
python = "some-sdk"
rust = "{NAMES["rust"]}"
typescript = "{NAMES["typescript"]}"
""")
    policy = root / "config" / "release.toml"
    policy.write_text(re.sub(r'(?m)^redistribution = ".*"', 'redistribution = "granted"', policy.read_text()))
    return root


def test_no_workflow_reads_a_registry_token():
    used = {}
    for path in (ROOT / ".github" / "workflows").iterdir():
        for name in re.findall(r"secrets\.([A-Z_]+)", path.read_text()):
            used.setdefault(name, set()).add(path.name)
    assert used == {"AUTOMATION_APP_PRIVATE_KEY": {"update.yml"}}


@pytest.fixture
def client(tmp_path, monkeypatch):
    """Stand-ins for uv and npm that write down how they were called."""
    log, directory = tmp_path / "call.json", tmp_path / "bin"
    directory.mkdir()
    for name in ("uv", "npm"):
        (directory / name).write_text(f"""#!{sys.executable} -I
import json, os, sys
config = os.environ.get("NPM_CONFIG_USERCONFIG")
settings = open(config).read() if config else None
json.dump({{"arguments": sys.argv[1:], "settings": settings}}, open({str(log)!r}, "w"))
""")
        (directory / name).chmod(0o755)
    monkeypatch.setenv("PATH", str(directory), prepend=":")
    return lambda: json.loads(log.read_text())


def test_public_python_uploads_always_use_trusted_publishing(client, tmp_path, monkeypatch):
    monkeypatch.setenv("UV_PUBLISH_TOKEN", "stored")
    registries.python_upload(Registries(), tmp_path / "x.whl")
    arguments = client()["arguments"]
    assert arguments[arguments.index("--trusted-publishing") + 1] == "always"


def test_public_npm_uploads_ignore_stored_tokens(client, tmp_path, monkeypatch):
    monkeypatch.setenv("NPM_TOKEN", "stored")
    registries.typescript_upload(Registries(), tmp_path / "x.tgz")
    assert client()["settings"] == ""


def test_a_missing_crates_token_points_to_the_trusted_publisher(tmp_path, monkeypatch):
    monkeypatch.delenv("CARGO_REGISTRY_TOKEN", raising=False)
    monkeypatch.setattr(registries, "crate_metadata", lambda _: {})
    (tmp_path / "x.crate").write_bytes(b"")
    with pytest.raises(ToolError, match="trusted publisher"):
        registries.rust_upload(Registries(), tmp_path / "x.crate")


def test_the_real_clients_accept_the_placeholders(root, tmp_path):
    out = tmp_path / "placeholders"
    placeholder.write(root, out)
    npm = ["npm", "pack", "--silent", "--pack-destination", str(tmp_path)]
    subprocess.run(npm, cwd=out / "typescript", check=True)  # noqa: S603
    cargo = ["cargo", "package", "--quiet", "--offline", "--target-dir", str(tmp_path / "target")]
    subprocess.run(cargo, cwd=out / "rust", check=True)  # noqa: S603
    files = {
        "typescript": tmp_path / "someone-some-sdk-0.0.0.tgz",
        "rust": tmp_path / "target" / "package" / "some-sdk-0.0.0.crate",
    }
    with local_registry.serve() as server:
        for language, file in files.items():
            assert registries.publish(Registries.at(server.url), language, NAMES[language], "0.0.0", [file])


def test_the_local_npm_registry_passes_on_only_dependencies():
    def ask(path):
        connection = http.client.HTTPConnection(*server.server_address[:2])
        connection.request("GET", path)
        answer = connection.getresponse()
        return answer.status, answer.getheader("Location")

    with local_registry.serve() as server:
        assert ask("/npm/ws")[0] == 404
        server.npm["ours"] = {"name": "ours", "versions": {"1.0.0": {"dependencies": {"ws": "^8"}}}}
        assert ask("/npm/ours")[0] == 200
        assert ask("/npm/ours/2.0.0")[0] == 404  # never answered by the public registry
        assert ask("/npm/unknown")[0] == 404
        assert ask("/npm/ws") == (302, "https://registry.npmjs.org/ws")
        assert ask("/npm/ws/-/ws-8.18.0.tgz") == (302, "https://registry.npmjs.org/ws/-/ws-8.18.0.tgz")


def test_placeholders_say_what_they_are(root, tmp_path):
    out = tmp_path / "placeholders"
    placeholder.write(root, out)
    for language in ("rust", "typescript"):
        text = (out / language / "README.md").read_text()
        assert "https://github.com/someone/some-sdk" in text
        assert "placeholder" in text
        assert "not affiliated with" in text


@pytest.mark.parametrize(
    ("file", "old", "new", "match"),
    [
        ("release.toml", '= "granted"', '= "undecided"', "redistribution is undecided"),
        ("packages.toml", "@someone/", "@example/", "example names"),
    ],
)
def test_no_placeholder_before_the_owner_has_decided(root, tmp_path, file, old, new, match):
    path = root / "config" / file
    text = path.read_text()
    assert text.count(old) == 1
    path.write_text(text.replace(old, new))
    with pytest.raises(ToolError, match=match):
        placeholder.write(root, tmp_path / "out")
    assert not (tmp_path / "out").exists()


def test_launch_check_asks_for_the_placeholders(root, tmp_path, monkeypatch):
    present = set()
    monkeypatch.setattr(launch, "get", lambda url, _: b"" if any(name in url for name in present) else None)

    def lines(text):
        return [line for line in launch.check(root, State.load(tmp_path / "state"), online=True) if text in line]

    assert lines("placeholders")[0].startswith("[ ] 4.")
    assert "make placeholders" in lines("placeholders")[0]
    assert all(line.startswith("[x]") for line in lines("is free"))
    assert [line.rsplit(" ", 1)[1] for line in lines("is free")] == ["PyPI", "crates.io", "npm"]
    present |= {"npm", "crates"}
    assert lines("placeholders")[0].startswith("[x] 4.")
    # Whether an existing package is the owner's own cannot be seen from here.
    assert [line[:3] for line in lines("is free")] == ["[x]", "[?]", "[?]"]


def test_launch_check_cannot_see_the_placeholders_offline(root, tmp_path):
    lines = launch.check(root, State.load(tmp_path / "state"), online=False)
    assert any(line.startswith("[?] 4.") and "placeholders" in line for line in lines)

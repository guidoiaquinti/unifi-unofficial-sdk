"""Decode and re-encode awkward payloads in every language. Nothing the server sends may be lost or changed.

The fixture contract also carries hostile descriptions, so compiling it proves they cannot escape a comment.
"""

import json
import shutil
import sys

import pytest
from support import HERE, IGNORED, ROOT, cargo_env, run
from unifi_sdks.config import load_services
from unifi_sdks.contract import parse_contract
from unifi_sdks.generate import SERVICE_ROOT, write
from unifi_sdks.ir import build
from unifi_sdks.normalize import Patch, normalize

CASES = json.loads((HERE / "roundtrip" / "cases.json").read_text())
KINDS = {"known_subtype": "Ipv4Rule", "unknown_variant": "Unknown", "variant_without_extra_fields": "PlainRule"}


def torture_service():
    raw = (ROOT / "tests" / "fixtures" / "contracts" / "torture.json").read_bytes()
    doc = normalize("torture", parse_contract("torture", raw).doc, Patch())
    return build("torture", "Torture", doc, Patch(), descriptions=True)


def python(sdk, program, stdin):
    (sdk / "src/unifi_unofficial_sdk/torture/__init__.py").touch()
    return run([sys.executable, program], sdk, stdin=stdin, env={"PYTHONPATH": str(sdk / "src")})


def typescript(sdk, program, stdin):
    modules = ROOT / "sdks" / "typescript" / "node_modules"
    (sdk / "node_modules").symlink_to(modules)
    for slug in load_services(ROOT):
        shutil.rmtree(sdk / "src" / slug)
    shutil.copy(program, sdk / "src" / "torture" / "main.ts")
    run(["node", modules / "typescript/bin/tsc", "-p", "tsconfig.json"], sdk)
    return run(["node", "dist/torture/main.js"], sdk, stdin=stdin)


def go(sdk, program, stdin):
    for slug in load_services(ROOT):
        shutil.rmtree(sdk / slug.replace("-", ""))
    (sdk / "cmd").mkdir()
    shutil.copy(program, sdk / "cmd" / "main.go")
    run(["go", "vet", "./..."], sdk)
    return run(["go", "run", "./cmd"], sdk, stdin=stdin)


def rust(sdk, program, stdin):
    source = sdk / "src"
    for slug in load_services(ROOT):
        shutil.rmtree(source / slug.replace("-", "_"))
    (source / "torture" / "mod.rs").write_text("mod generated;\npub use generated::{api::*, models::*};\n")
    (source / "lib.rs").write_text("#![allow(unused_imports, dead_code)]\npub mod core;\npub mod torture;\n")
    (source / "bin").mkdir()
    shutil.copy(program, source / "bin" / "roundtrip.rs")
    return run(["cargo", "run", "--quiet", "--bin", "roundtrip"], sdk, stdin=stdin, env=cargo_env())


@pytest.mark.parametrize(
    ("language", "execute", "suffix"),
    [("go", go, "go"), ("python", python, "py"), ("rust", rust, "rs"), ("typescript", typescript, "ts")],
    ids=["go", "python", "rust", "typescript"],
)
def test_roundtrip(tmp_path, language, execute, suffix):
    sdk = tmp_path / "sdk"
    shutil.copytree(ROOT / "sdks" / language, sdk, ignore=IGNORED)
    target = tmp_path / "sdk" / SERVICE_ROOT[language].removeprefix(f"sdks/{language}").lstrip("/") / "torture"
    target.mkdir()
    write(torture_service(), language, target)

    result = json.loads(execute(sdk, HERE / "roundtrip" / f"main.{suffix}", json.dumps(CASES)))

    # A null the contract does not allow must not fail the page. Its exact value may change.
    assert result.pop("undocumented_null")["kind"] == "MacRule"
    expected = {
        name: {"kind": KINDS.get(name, "MacRule"), "json": raw}
        for name, raw in CASES.items()
        if name != "undocumented_null"
    }
    built = {"type": "IPV4", "id": "1", "protocolFilter": ["TCP"], "note": None}
    assert result == expected | {"built": {"kind": "Ipv4Rule", "json": built}}

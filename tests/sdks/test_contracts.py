"""Call every operation of every service in every language, using cases derived from the contracts.

Each request must match the contract exactly, and each response must come back without losing a field.
"""

import itertools
import json
import shutil
import sys

import pytest
from case_server import BINARY, serve
from support import HERE, NODE, PYTHON, ROOT, cargo_env, run
from unifi_sdks.audit import validation_errors
from unifi_sdks.cases import build_cases
from unifi_sdks.config import LANGUAGES, load_services
from unifi_sdks.exercise import tables
from unifi_sdks.generate import SERVICE_ROOT, load_model, load_parts

PROGRAM = HERE / "exercise"
CONSOLE = "/v1/connector/consoles/AB12:34"


def python(work, stdin):
    env = {"PYTHONPATH": f"{ROOT / 'sdks/python/src'}:{work}:{PROGRAM}"}
    command = [PYTHON]
    if PYTHON != sys.executable:
        command = ["uv", "run", "--no-project", "--python", PYTHON, "--with", "httpx,websockets", "python"]
    return run([*command, PROGRAM / "main.py"], work, stdin=stdin, env=env)


def typescript(work, stdin):
    sdk = ROOT / "sdks" / "typescript"
    for name in ("main.ts", "calls.ts"):
        shutil.copy(PROGRAM / name, work)
    (work / "package.json").write_text('{"name": "exercise", "private": true, "type": "module"}')
    shutil.copytree(sdk / "src", work / "sdk" / "src")
    for name in ("package.json", "tsconfig.json"):
        shutil.copy(sdk / name, work / "sdk")
    (work / "sdk" / "node_modules").symlink_to(sdk / "node_modules")
    compiler = sdk / "node_modules" / "typescript" / "bin" / "tsc"
    run(["node", compiler, "-p", "tsconfig.json"], work / "sdk")
    (work / "node_modules").mkdir()
    (work / "node_modules" / "unifi-unofficial-sdk").symlink_to(work / "sdk")
    options = ["--strict", "--module", "nodenext", "--target", "es2023", "--skipLibCheck", "--types", "node"]
    run(["node", compiler, *options, "--typeRoots", sdk / "node_modules" / "@types", "main.ts"], work)
    return run([*NODE, "main.js"], work, stdin=stdin)


def go(work, stdin):
    sdk = ROOT / "sdks" / "go"
    shutil.copy(PROGRAM / "main.go", work)
    module = "github.com/guidoiaquinti/unifi-unofficial-sdk/sdks/go"
    (work / "go.mod").write_text(
        f"module exercise\n\ngo 1.26\n\nrequire {module} v0.0.0\n\nreplace {module} => {sdk}\n"
    )
    shutil.copy(sdk / "go.sum", work)
    env = {"GOFLAGS": "-mod=mod", "GOPROXY": "off", "GOWORK": "off"}
    return run(["go", "run", "."], work, stdin=stdin, env=env)


def rust(work, stdin):
    (work / "src").mkdir()
    for name in ("main.rs", "calls.rs"):
        shutil.copy(PROGRAM / name, work / "src")
    shutil.move(work / "tables.rs", work / "src")
    shutil.copy(ROOT / "sdks/rust/Cargo.lock", work)
    (work / "Cargo.toml").write_text(
        '[package]\nname = "exercise"\nversion = "0.0.0"\nedition = "2021"\n\n[dependencies]\n'
        f'unifi-unofficial-sdk = {{ path = "{ROOT / "sdks" / "rust"}" }}\nserde = "1"\nserde_json = "1"\n'
        'futures-util = { version = "0.3", default-features = false }\n'
        'tokio = { version = "1", features = ["macros", "rt"] }\n'
    )
    return run(["cargo", "run", "--quiet"], work, stdin=stdin, env=cargo_env())


def modes(config, case, repeated):
    """Cloud services have one mode. Console services run every case locally and one per operation through the cloud."""
    if "cloud" in config.modes:
        return ["direct"]
    return ["local"] if repeated or case.kind == "stream" else ["local", "cloud"]


@pytest.fixture(scope="module", params=LANGUAGES)
def outcome(request, tmp_path_factory):
    language = request.param
    only = request.config.getoption("--service")
    configs = {slug: config for slug, config in load_services(ROOT).items() if only in (None, slug)}
    services = [(config, load_model(ROOT, slug, language)) for slug, config in configs.items()]
    cases, keys, prefixes = [], [], []
    for config, service in services:
        seen = set()
        for case in build_cases(service):
            chosen = modes(config, case, case.operation in seen)
            for client, mode in itertools.product(["", "async"] if language == "python" else [""], chosen):
                keys.append({"mode": mode, "key": f"case-{len(cases)}", "client": client})
                prefixes.append({"cloud": CONSOLE + config.prefix, "local": config.prefix, "direct": ""}[mode])
                cases.append(case)
            seen.add(case.operation)
    work = tmp_path_factory.mktemp(f"exercise-{language}")
    tables(language, services, work)
    with serve(cases) as server:
        task = {
            "url": f"http://127.0.0.1:{server.server_address[1]}",
            "cases": [
                {"service": case.service, "operation": case.operation, "args": case.args} | key
                for case, key in zip(cases, keys, strict=True)
            ],
        }
        execute = {"go": go, "python": python, "rust": rust, "typescript": typescript}[language]
        results = json.loads(execute(work, json.dumps(task)))
        yield language, services, list(zip(cases, prefixes, results, strict=True)), server.requests


def problems(case, prefix, result, requests):
    if "error" in result:
        yield result["error"]
        return
    if len(requests) != 1:
        yield f"sent {len(requests)} requests"
        return
    (request,) = requests
    if (request["method"], request["path"]) != (case.method, prefix + case.path):
        yield f"sent {request['method']} {request['path']}, expected {case.method} {prefix + case.path}"
    if request["query"] != case.query:
        yield f"sent query {request['query']}, expected {case.query}"
    if missing := {name: value for name, value in case.headers.items() if request["headers"].get(name) != value}:
        yield f"did not send headers {missing}"
    if case.upload:
        if b"file data" not in request["body"] or b'name="file"' not in request["body"]:
            yield f"sent upload {request['body']!r}"
    elif (json.loads(request["body"]) if request["body"] else None) != case.body:
        yield f"sent body {request['body'][:600]!r}, expected {json.dumps(case.body)[:600]}"
    expected = {"length": len(BINARY), "contentType": "image/png"} if case.kind == "bytes" else case.expected
    if result["value"] != expected:
        yield f"returned {json.dumps(result['value'])[:900]}, expected {json.dumps(expected)[:900]}"


@pytest.mark.parametrize("language", LANGUAGES)
def test_normalized_contracts_are_valid(request, language):
    """A validator that knows both OpenAPI versions must accept what the generator reads."""
    only = request.config.getoption("--service")
    for slug in load_services(ROOT):
        if only in (None, slug):
            assert validation_errors(load_parts(ROOT, slug, language)[1]) == [], slug


def test_every_operation(outcome):
    language, services, rows, requests = outcome
    failed, passed = {}, {}
    for number, (case, prefix, result) in enumerate(rows):
        name = f"{case.service} {case.operation}"
        passed.setdefault(name, 0)
        passed[name] += 1
        for problem in problems(case, prefix, result, requests.get(number, [])):
            failed.setdefault(name, problem)
    report = {
        config.slug: {
            f"{op.method} {op.path}": f"{config.slug} {op.group}.{op.name}" not in failed for op in service.operations
        }
        for config, service in services
    }
    if len(services) < len(load_services(ROOT)):
        assert not failed, failed
        return
    target = ROOT / "build" / "results"
    target.mkdir(parents=True, exist_ok=True)
    (target / f"{language}.json").write_text(json.dumps(report, indent=2, sort_keys=True) + "\n")
    assert not failed, "\n".join(f"{name}: {problem}" for name, problem in list(failed.items())[:12])
    assert len(passed) >= sum(len(service.operations) for _, service in services)


def test_targets_cover_every_language():
    assert set(SERVICE_ROOT) == set(LANGUAGES)

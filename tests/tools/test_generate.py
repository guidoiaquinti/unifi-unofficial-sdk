import ast
import copy
import json
from dataclasses import replace
from pathlib import Path

import pytest
from unifi_sdks import cases, coverage
from unifi_sdks.config import LANGUAGES, ROOT, load_services
from unifi_sdks.contract import iter_operations, parse_contract
from unifi_sdks.errors import EmitError, ToolError
from unifi_sdks.generate import load_model, write
from unifi_sdks.ir import Field, Object, Prim, build
from unifi_sdks.lock import Lock
from unifi_sdks.normalize import Patch, normalize

TORTURE = Path(__file__).parents[1] / "fixtures" / "contracts" / "torture.json"
LOCK = Lock(ROOT)
HAVE_CONTRACTS = all(
    LOCK.raw_path(slug, digest).exists() for slug, languages in LOCK.targets.items() for digest in languages.values()
)
needs_contracts = pytest.mark.skipif(not HAVE_CONTRACTS, reason="run `make restore` to download the locked contracts")


def torture(raw=None):
    doc = parse_contract("torture", json.dumps(raw or json.loads(TORTURE.read_text())).encode()).doc
    return build("torture", "Torture", normalize("torture", doc, Patch()), Patch(), descriptions=True)


def files(directory):
    return {str(p.relative_to(directory)): p.read_bytes() for p in sorted(directory.rglob("*")) if p.is_file()}


@pytest.mark.parametrize("language", LANGUAGES)
def test_a_removed_operation_and_type_leave_nothing_behind(tmp_path, language):
    raw = json.loads(TORTURE.read_text())
    write(torture(raw), language, tmp_path)
    (tmp_path / "client.txt").write_text("handwritten")
    before = b"".join(files(tmp_path).values())
    assert b"/v1/rules/" in before
    smaller = copy.deepcopy(raw)
    del smaller["paths"]["/v1/rules/{ruleId}"]
    write(torture(smaller), language, tmp_path)
    after = files(tmp_path)
    assert b"/v1/rules/" not in b"".join(after.values())
    assert after["client.txt"] == b"handwritten"


@pytest.mark.parametrize("language", ["go", "python", "rust"])
def test_invalid_output_never_replaces_good_output(tmp_path, monkeypatch, language):
    write(torture(), language, tmp_path)
    before = files(tmp_path)
    module = __import__(f"unifi_sdks.emit.{language}", fromlist=["emit"])
    good = module.emit(torture())
    monkeypatch.setattr(module, "emit", lambda service: {name: text + "\n)(" for name, text in good.items()})
    with pytest.raises(EmitError):
        write(torture(), language, tmp_path)
    assert files(tmp_path) == before


# Each would end a string, a comment or a line in at least one language.
HOSTILE = ['x"y', "x`y", "x\\y", "x\ny", "x\u2028y", "x\u202ey", "x\x00y"]


def hostile_contracts(text):
    """The same text in every place where a contract can name something."""
    get = {"operationId": "list", "responses": {"200": {"description": "x"}}}
    shaped = {
        "200": {"description": "x", "content": {"application/json": {"schema": {"$ref": "#/components/schemas/A"}}}}
    }
    kinds = {
        "property": {"type": "object", "properties": {text: {"type": "string"}}},
        "enum": {"type": "object", "properties": {"a": {"type": "string", "enum": ["b", text]}}},
        "const": {"type": "object", "properties": {"a": {"type": "string", "const": text}}},
    }
    parameter = {"name": text, "in": "query", "schema": {"type": "string"}}
    yield "path", {"/v1/" + text: {"get": get}}, {}
    yield "parameter", {"/v1/a": {"get": get | {"parameters": [parameter]}}}, {}
    yield "tag", {"/v1/a": {"get": get | {"tags": [text]}}}, {}
    for name, schema in kinds.items():
        yield name, {"/v1/a": {"get": get | {"responses": shaped}}}, {"A": schema}


@pytest.mark.parametrize("text", HOSTILE, ids=ascii)
def test_hostile_text_is_refused_or_never_reaches_the_code(text):
    for place, paths, schemas in hostile_contracts(text):
        raw = {"openapi": "3.1.0", "info": {"title": "x", "version": "1"}, "paths": paths}
        raw["components"] = {"schemas": schemas}
        try:
            doc = parse_contract("x", json.dumps(raw).encode()).doc
            service = build("network", "Network", normalize("x", doc, Patch()), Patch(), version="v1.0.0")
        except ToolError:
            continue
        for language in LANGUAGES:
            code = "".join(__import__(f"unifi_sdks.emit.{language}", fromlist=["emit"]).emit(service).values())
            assert text not in code, (place, language)


@pytest.mark.parametrize("path", ["/v1/../x", "/v1/./x", "v1/x", "//x", "/v1/a b", "/v1/{a}{", "/v1/a?b", "/v1/%2e%2e"])
def test_paths_that_leave_their_place_are_refused(path):
    raw = {"openapi": "3.1.0", "info": {}, "paths": {path: {"get": {"responses": {}}}}}
    with pytest.raises(ToolError, match="invalid path"):
        parse_contract("x", json.dumps(raw).encode())


def test_emitters_escape_paths_by_themselves():
    """The model already refuses such a path. The emitters must not depend on that."""
    service = torture()
    evil = '/v1/a"`${}{}\\\nx'
    service = replace(
        service, operations=(replace(service.operations[0], path=evil, params=(), pagination=None, doc=""),)
    )
    emitted = {x: __import__(f"unifi_sdks.emit.{x}", fromlist=["emit"]).emit(service) for x in LANGUAGES}
    for name, code in emitted["python"].items():
        ast.parse(code, name)
    assert r'f"/v1/a\"`${{}}{{}}\\\nx"' in "".join(emitted["python"].values())
    assert r"`/v1/a\"\`\${}{}\\\nx`" in "".join(emitted["typescript"].values())
    evil_field = Object("Evil", (Field("a`b", Prim("string"), True, False),))
    tagged = __import__("unifi_sdks.emit.go", fromlist=["emit"]).emit(
        replace(service, types=(*service.types, evil_field))
    )
    assert r'"json:\"a`b\""' in "".join(tagged.values())
    for language in ("go", "rust"):
        assert not any(line.startswith("x") for line in "".join(emitted[language].values()).splitlines())


@needs_contracts
@pytest.mark.parametrize("language", LANGUAGES)
def test_generation_is_deterministic(tmp_path, language):
    for slug in load_services(ROOT):
        for attempt in ("one", "two"):
            (tmp_path / attempt / slug).mkdir(parents=True)
            write(load_model(ROOT, slug, language), language, tmp_path / attempt / slug)
    one, two = files(tmp_path / "one"), files(tmp_path / "two")
    assert one == two
    assert str(tmp_path).encode() not in b"".join(one.values())


@needs_contracts
def test_every_operation_is_covered_or_excluded():
    report = coverage.report(ROOT)
    assert len(report) == len(load_services(ROOT)) * len(LANGUAGES)
    for pair, item in report.items():
        slug, language = pair.split("/")
        _, contract = Lock(ROOT).load(slug, language)
        assert len(item["operations"]) == len(list(iter_operations(contract.doc)))


def test_cases_use_every_field_variant_and_an_unknown_field():
    found = cases.build_cases(torture())
    assert {tag for case in found for _, tag in case.variants} == {"IPV4", "MAC", "PLAIN"}
    rule = next(case.response for case in found if case.operation == "rules.list")["data"][0]
    assert set(rule) == {"type", "id", "color", "note", "terminal", "protocolFilter", "futureField"}
    assert any(case.operation == "rules.list#all" for case in found)

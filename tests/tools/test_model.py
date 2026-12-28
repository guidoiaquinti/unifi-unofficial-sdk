import copy
import json
import re
from pathlib import Path

import pytest
from unifi_sdks import naming
from unifi_sdks.contract import parse_contract
from unifi_sdks.errors import NormalizeError
from unifi_sdks.ir import Enum, Field, ListOf, Object, Prim, Ref, Union, build
from unifi_sdks.normalize import Patch, derive_operation_id, normalize

TORTURE = Path(__file__).parents[1] / "fixtures" / "contracts" / "torture.json"


@pytest.fixture
def raw():
    return json.loads(TORTURE.read_text())


def model(raw, patch=None, **options):
    patch = patch or Patch()
    doc = parse_contract("torture", json.dumps(raw).encode()).doc
    return build("torture", "Torture", normalize("torture", doc, patch), patch, **options)


def types(service):
    return {kind.name: kind for kind in service.types}


@pytest.mark.parametrize(
    ("text", "snake"),
    [
        ("hostIds[]", "host_ids"),
        ("getSDWanConfigByID", "get_sd_wan_config_by_id"),
        ("IPv4 address", "ipv4_address"),
        ("+", "plus"),
        ("-", "minus"),
        ("12v", "n12v"),
        ("x; import os", "x_import_os"),
    ],
)
def test_names(text, snake):
    assert naming.snake(text) == snake


def test_unusable_name_fails():
    with pytest.raises(NormalizeError):
        naming.words("💥")


def test_colliding_values_keep_their_names_when_another_is_added():
    before = naming.unique(["a-b", "a_b"], naming.pascal)
    after = naming.unique(["a-b", "a_b", "a b", "c"], naming.pascal)
    assert len(set(after.values())) == 4
    assert before["a-b"] == after["a-b"]


def test_normalize_leaves_raw_alone_and_reports_rules(raw):
    before = copy.deepcopy(raw)
    result = normalize("torture", raw, Patch())
    assert raw == before
    assert result.applied == {"empty-license": 0, "response-description": 0, "operation-ids": 1, "schema-names": 1}
    assert "RulePage" in result.doc["components"]["schemas"]


def test_repairs_license_and_description(raw):
    raw["info"]["license"] = {}
    del raw["paths"]["/v1/rules"]["get"]["responses"]["200"]["description"]
    result = normalize("torture", raw, Patch())
    assert "license" not in result.doc["info"]
    assert result.applied["response-description"] == 1


def test_wildcard_routes_are_excluded_with_a_reason(raw):
    raw["paths"]["/v1/proxy/{id}/*path"] = raw["paths"]["/v1/rules"]
    service = model(raw | {"paths": copy.deepcopy(raw["paths"])})
    assert [entry[:2] for entry in service.excluded] == [("GET", "/v1/proxy/{id}/*path")]
    assert len(service.operations) == 2


def test_collisions_name_both_sides(raw):
    raw["components"]["schemas"]["rule page"] = {"type": "object"}
    with pytest.raises(NormalizeError, match="'Rule page' and 'rule page'"):
        model(raw)
    assert model(raw, Patch(schemas={"rule page": "OtherPage"}))


def test_duplicate_operation_names_fail(raw):
    raw["paths"]["/v1/rules/{ruleId}"]["get"]["operationId"] = "listRules"
    with pytest.raises(NormalizeError, match="repeats GET /v1/rules"):
        model(raw)


def test_stale_reviewed_names_are_reported(raw):
    assert model(raw).stale == ()
    assert model(raw, Patch(types={"gone.response": "Gone"})).stale == ("gone.response",)


def test_discriminated_parent_becomes_a_union_and_variants_keep_every_field(raw):
    found = types(model(raw))
    assert found["Rule"] == Union("Rule", "type", (("IPV4", "Ipv4Rule"), ("MAC", "MacRule"), ("PLAIN", "PlainRule")))
    variant = found["Ipv4Rule"]
    assert [f.wire for f in variant.fields] == ["color", "id", "note", "protocolFilter", "terminal", "type"]
    fields = {f.wire: f for f in variant.fields}
    assert fields["type"].const == "IPV4"
    assert fields["protocolFilter"] == Field("protocolFilter", ListOf(Prim("string")), True, False)
    assert fields["note"].nullable and not fields["note"].required
    assert found["RuleColor"] == Enum("RuleColor", ("RED", "BLUE"))
    assert found["RulePage"] == Object(
        "RulePage",
        (
            Field("count", Prim("integer"), False, False),
            Field("data", ListOf(Ref("Rule")), True, False),
            Field("offset", Prim("integer"), False, False),
        ),
    )


def test_operations_get_predictable_names_and_pagination(raw):
    listing, single = model(raw).operations
    assert (listing.group, listing.name, listing.pagination.style) == ("rules", "list", "offset")
    assert listing.pagination.largest == 200
    assert (single.group, single.name, single.pagination) == ("rules", "get", None)
    assert derive_operation_id("GET", "/v1/cameras/{id}/ptz") == "getCamerasByIdPtz"


@pytest.mark.parametrize("maximum", [None, "200); evil(", True, 0, 1.5])
def test_an_unusable_page_size_is_ignored(raw, maximum):
    raw["paths"]["/v1/rules"]["get"]["parameters"][1]["schema"]["maximum"] = maximum
    assert model(raw).operations[0].pagination.largest is None


def test_descriptions_are_omitted_by_default_and_cleaned_when_enabled(raw):
    assert not any(op.doc for op in model(raw).operations)
    text = model(raw, descriptions=True).operations[0].doc
    assert "\n" not in text and "*/" in text


def test_variants_without_discriminator_lose_nothing(raw):
    schemas = raw["components"]["schemas"]
    for name in ("Tagged", "Same", "Mixed", "Nested"):
        schemas["Rule page"]["properties"][name.lower()] = {"$ref": f"#/components/schemas/{name}"}
    option = {"type": "object", "properties": {"kind": {"const": "a"}, "x": {"type": "string"}}}
    other = {"type": "object", "properties": {"kind": {"const": "b"}}}
    schemas["Tagged"] = {"oneOf": [option, other, {"type": "null"}]}
    same = {"type": "object", "required": ["kind"], "properties": {"kind": {"const": "a"}, "x": {"type": "integer"}}}
    schemas["Same"] = {"anyOf": [option, same]}
    schemas["Mixed"] = {"anyOf": [{"type": "string"}, option]}
    schemas["Nested"] = {"anyOf": [{"$ref": "#/components/schemas/Tagged"}]}
    service = model(raw)
    assert types(service)["Tagged"].variants == (("a", "TaggedA"), ("b", "TaggedB"))
    assert types(service)["Same"].fields == (
        Field("kind", Prim("string"), False, False, const="a"),
        Field("x", Prim("any"), False, True),
    )
    assert {f.wire: f.type for f in types(service)["RulePage"].fields}["nested"] == Ref("Tagged")
    assert service.limitations == (
        "Mixed: mixed types are exposed as raw JSON",
        "Same: variants cannot be told apart, so they share one type",
    )


def test_a_parameter_that_takes_one_or_many_is_a_list(raw):
    choices = [{"type": "string"}, {"type": "array", "items": {"type": "string"}}]
    raw["paths"]["/v1/rules"]["get"]["parameters"] = [{"name": "keys", "in": "query", "schema": {"anyOf": choices}}]
    assert model(raw).operations[0].params[0].type == ListOf(Prim("string"))


def test_types_that_no_operation_uses_are_left_out(raw):
    raw["components"]["schemas"]["Orphan"] = {"type": "object", "properties": {"x": {"type": "string"}}}
    assert "Orphan" not in types(model(raw))


@pytest.mark.parametrize(
    ("method", "path", "expected"),
    [
        ("DELETE", "/v1/sites/{siteId}/hotspot/vouchers", "hotspot.delete vouchers"),
        ("DELETE", "/v1/sites/{siteId}/hotspot/vouchers/{id}", "hotspot.delete voucher"),
        ("POST", "/v1/sites/{siteId}/hotspot/vouchers", "hotspot.create voucher"),
        ("PATCH", "/v1/arm-profiles/settings", "arm-profiles.patch settings"),
        ("POST", "/v1/sirens/{id}/test-sound", "sirens.test-sound"),
        ("PUT", "/v1/mobility/workspaces/{workspaceID}/devices/{deviceID}/wireless", "devices.update wireless"),
    ],
)
def test_names_come_from_the_path(raw, method, path, expected):
    names = re.findall(r"{(.+?)}", path)
    params = [{"name": name, "in": "path", "required": True, "schema": {"type": "string"}} for name in names]
    raw["paths"] = {path: {method.lower(): {"parameters": params, "responses": {"204": {"description": "OK"}}}}}
    (operation,) = model(raw).operations
    assert f"{operation.group}.{operation.name}" == expected


def test_one_reviewed_name_can_cover_several_equal_types(raw):
    day = {"type": "object", "properties": {"open": {"type": "boolean"}}}
    raw["components"]["schemas"]["Terminal"]["properties"] = {"mon": day, "tue": day}
    found = types(model(raw, Patch(types={"Terminal.*": "Day"})))
    assert {f.wire: f.type for f in found["Terminal"].fields} == {"mon": Ref("Day"), "tue": Ref("Day")}


def test_schemas_that_share_schemas_are_read_once(raw):
    """Each of 60 types uses the next one twice. Reading every use again would take 2**60 steps."""
    schemas = raw["components"]["schemas"]
    for level in range(60):
        inner = {"$ref": f"#/components/schemas/Level{level + 1}"}
        schemas[f"Level{level}"] = {"type": "object", "properties": {"a": inner, "b": inner}}
    schemas["Level60"] = {"type": "string"}
    rule = next(name for name, schema in schemas.items() if schema.get("properties") and not name.startswith("Level"))
    schemas[rule]["properties"]["deep"] = {"$ref": "#/components/schemas/Level0"}
    assert "Level59" in types(model(raw))

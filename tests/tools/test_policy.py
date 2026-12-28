import copy
import json
from datetime import UTC, datetime, timedelta
from pathlib import Path

import pytest
from unifi_sdks.config import LANGUAGES, load_notes, load_packages, load_policy
from unifi_sdks.diff import compare
from unifi_sdks.errors import NormalizeError, ToolError
from unifi_sdks.ir import build
from unifi_sdks.normalize import Patch, normalize
from unifi_sdks.policy import code, fenced, is_open, next_version, severity_of, too_much_removed, worst

TORTURE = json.loads((Path(__file__).parents[1] / "fixtures" / "contracts" / "torture.json").read_text())
RULE = "/v1/rules/{ruleId}"


@pytest.mark.parametrize(
    ("current", "severity", "stable", "expected"),
    [
        ("0.1.0", "fix", False, "0.1.1"),
        ("0.1.9", "added", False, "0.1.10"),
        ("0.1.9", "breaking", False, "0.2.0"),
        ("0.4.2", "fix", True, "1.0.0"),
        ("0.4.2", "breaking", True, "1.0.0"),
        ("1.2.3", "fix", True, "1.2.4"),
        ("1.2.3", "added", False, "1.3.0"),
        ("1.2.3", "breaking", False, "2.0.0"),
    ],
)
def test_versions(current, severity, stable, expected):
    assert next_version(current, severity, stable=stable) == expected


def test_a_version_needs_a_change():
    with pytest.raises(ToolError):
        next_version("0.1.0", "none")


def test_severity_order_and_windows():
    now = datetime(2026, 12, 26, tzinfo=UTC)
    assert worst([]) == "none"
    assert worst(["added", "breaking", "fix"]) == "breaking"
    assert is_open(None, 30, now)
    assert not is_open(now - timedelta(days=29), 30, now)
    assert is_open(now - timedelta(days=30), 30, now)
    assert too_much_removed(set(range(10)), set(range(7)), 0.2)
    assert not too_much_removed(set(range(10)), set(range(8)), 0.2)


def test_default_configuration():
    policy = load_policy()
    assert policy.stable == ()
    assert set(load_packages().names) == set(LANGUAGES)
    assert all(isinstance(load_notes(language), list) for language in LANGUAGES)


@pytest.mark.parametrize(
    "note", ['packages = ["java"]\ntext = "x"', 'packages = []\ntext = "x"', 'packages = ["go"]\ntext = "a\\nb"']
)
def test_a_mistake_in_the_notes_is_reported(tmp_path, note):
    (tmp_path / "config").mkdir()
    (tmp_path / "config" / "notes.toml").write_text(f"[[note]]\n{note}\n")
    with pytest.raises(ToolError, match=r"notes\.toml"):
        load_notes("go", tmp_path)


def model(raw):
    normalized = normalize("torture", raw, Patch())
    return build("torture", "Torture", normalized, Patch()), normalized.doc


def changes(edit):
    raw = copy.deepcopy(TORTURE)
    edit(raw)
    (old, old_doc), (new, new_doc) = model(TORTURE), model(raw)
    return compare(old, new, old_doc, new_doc)


def schemas(raw):
    return raw["components"]["schemas"]


def add_variant(raw):
    schemas(raw)["VlanRule"] = {"allOf": [{"$ref": "#/components/schemas/Rule"}, {"properties": {"vlan": {}}}]}
    schemas(raw)["Rule"]["discriminator"]["mapping"]["VLAN"] = "#/components/schemas/VlanRule"


def query(raw, **extra):
    raw["paths"]["/v1/rules"]["get"]["parameters"].append(
        {"name": "sort", "in": "query", "schema": {"type": "string"}} | extra
    )


def set_body(raw, required=()):
    schema = {"type": "object", "properties": {"name": {"type": "string"}}, "required": list(required)}
    body = {"required": True, "content": {"application/json": {"schema": schema}}}
    raw["paths"][RULE]["put"] = raw["paths"][RULE]["get"] | {"operationId": "updateRule", "requestBody": body}


CASES = {
    "nothing": (lambda raw: None, "none", ""),
    "description": (lambda raw: raw["info"].update(description="New text"), "fix", "documentation"),
    "limit": (
        lambda raw: raw["paths"]["/v1/rules"]["get"]["parameters"][1]["schema"].update(maximum=50),
        "fix",
        "validation limits",
    ),
    "error response": (
        lambda raw: raw["paths"][RULE]["get"]["responses"].update({"404": {"description": "None"}}),
        "fix",
        "documentation",
    ),
    "new endpoint": (
        lambda raw: (
            raw["paths"].update({"/v1/zones": copy.deepcopy(raw["paths"]["/v1/rules"])})
            or raw["paths"]["/v1/zones"]["get"].update(operationId="listZones")
        ),
        "added",
        "Added `zones.list` (`GET /v1/zones`)",
    ),
    "removed endpoint": (lambda raw: raw["paths"].pop(RULE), "breaking", "Removed `rules.get`"),
    "new field": (
        lambda raw: schemas(raw)["Rule"]["properties"].update(size={"type": "integer"}),
        "added",
        "new field `size`",
    ),
    "removed field": (lambda raw: schemas(raw)["Rule"]["properties"].pop("note"), "breaking", "removed field `note`"),
    "changed field": (
        lambda raw: schemas(raw)["Rule"]["properties"].update(note={"type": "integer"}),
        "breaking",
        "changed field `note`",
    ),
    "new value": (
        lambda raw: schemas(raw)["Rule"]["properties"]["color"]["enum"].append("GREEN"),
        "added",
        "new value `GREEN`",
    ),
    "removed value": (
        lambda raw: schemas(raw)["Rule"]["properties"]["color"]["enum"].pop(),
        "breaking",
        "removed value `BLUE`",
    ),
    "new variant": (add_variant, "added", "new variant `VLAN`"),
    "optional parameter": (query, "added", "new query parameter `sort`"),
    "required parameter": (lambda raw: query(raw, required=True), "breaking", "new required query parameter"),
    "server": (lambda raw: raw["servers"][0].update(url="https://other.invalid"), "breaking", "`servers`"),
    "authentication": (
        lambda raw: raw["components"].update(securitySchemes={"key": {"type": "http", "scheme": "basic"}}),
        "breaking",
        "authentication",
    ),
    "unknown keyword": (
        lambda raw: raw["paths"][RULE]["get"]["parameters"][0].update(style="matrix"),
        "breaking",
        "cannot classify",
    ),
}


@pytest.mark.parametrize("name", CASES)
def test_contract_changes(name):
    edit, severity, text = CASES[name]
    found = changes(edit)
    assert severity_of(found) == severity, found
    assert not text or any(text in change.text for change in found), found


def test_a_new_required_field_breaks_requests_only():
    before = copy.deepcopy(TORTURE)
    set_body(before)
    after = copy.deepcopy(TORTURE)
    set_body(after, required=["size"])
    after["paths"][RULE]["put"]["requestBody"]["content"]["application/json"]["schema"]["properties"]["size"] = {}
    (old, old_doc), (new, new_doc) = model(before), model(after)
    assert severity_of(compare(old, new, old_doc, new_doc)) == "breaking"

    def required_in_response(raw):
        schemas(raw)["Rule"]["properties"]["size"] = {"type": "integer"}
        schemas(raw)["Rule"]["required"].append("size")

    assert severity_of(changes(required_in_response)) == "added"


def with_event(edit=lambda event: None, *, sent=False):
    """A contract with data that the model keeps as plain JSON, because its variants cannot be told apart."""
    raw = copy.deepcopy(TORTURE)
    event = {
        "type": "object",
        "properties": {
            "id": {"type": "string"},
            "note": {"type": "string"},
            "state": {"type": "string", "enum": ["on", "off"]},
            "info": {"type": "object", "properties": {"size": {"type": "integer"}}},
            "parts": {"type": "array", "items": {"type": "object", "properties": {"name": {"type": "string"}}}},
        },
        "required": ["id"],
    }
    edit(event)
    schemas(raw)["Event"] = event
    variants = {"oneOf": [{"$ref": "#/components/schemas/Event"}, {"type": "string"}]}
    content = {"content": {"application/json": {"schema": variants}}}
    operation = {"operationId": "createEvent", "responses": {"200": content | {"description": "Event"}}}
    raw["paths"]["/v1/events"] = {"post": operation | ({"requestBody": content} if sent else {})}
    return model(raw)


EVENTS = {
    "new field": (lambda event: event["properties"].update(battery={"type": "integer"}), "added"),
    "new field in a field": (lambda event: event["properties"]["info"]["properties"].update(unit={}), "added"),
    "new field in a list": (lambda event: event["properties"]["parts"]["items"]["properties"].update(size={}), "added"),
    "new field named like a keyword": (lambda event: event["properties"].update(required={"type": "string"}), "added"),
    "always present": (lambda event: event["required"].append("note"), "added"),
    "new value": (lambda event: event["properties"]["state"]["enum"].append("idle"), "added"),
    "open to more fields": (lambda event: event.update(additionalProperties=True), "added"),
    "removed field": (lambda event: event["properties"].pop("note"), "breaking"),
    "changed field": (lambda event: event["properties"].update(note={"type": "integer"}), "breaking"),
    "removed field in a list": (
        lambda event: event["properties"]["parts"]["items"]["properties"].pop("name"),
        "breaking",
    ),
    "not always present": (lambda event: event["required"].clear(), "breaking"),
    "removed value": (lambda event: event["properties"]["state"]["enum"].pop(), "breaking"),
    "new and removed field": (lambda event: event.update(properties={"id": {}, "battery": {}}), "breaking"),
    "unknown keyword": (lambda event: event.update(minContains=1), "breaking"),
}


@pytest.mark.parametrize("name", EVENTS)
def test_received_data_that_the_model_does_not_describe(name):
    edit, severity = EVENTS[name]
    (old, old_doc), (new, new_doc) = with_event(), with_event(edit)
    found = compare(old, new, old_doc, new_doc)
    text = "the received data has new fields or values" if severity == "added" else "cannot classify"
    assert severity_of(found) == severity, found
    assert any(text in change.text for change in found), found


@pytest.mark.parametrize("name", EVENTS)
def test_any_change_of_data_that_is_also_sent_is_breaking(name):
    (old, old_doc), (new, new_doc) = with_event(sent=True), with_event(EVENTS[name][0], sent=True)
    assert severity_of(compare(old, new, old_doc, new_doc)) == "breaking"


def test_a_property_named_like_a_keyword_is_not_ignored():
    def edit(raw):
        schemas(raw)["Rule"]["properties"]["terminal"] = {"type": "object", "properties": {"title": {}}}

    assert severity_of(changes(edit)) == "breaking"


def test_upstream_text_cannot_leave_its_code_formatting():
    hostile = "x` @someone [link](https://example.invalid)\n# Heading"
    assert code(hostile) == "`x' @someone [link](https://example.invalid) # Heading`"
    with pytest.raises(NormalizeError, match="unsafe characters"):
        changes(lambda raw: schemas(raw)["Rule"]["properties"]["color"]["enum"].append(hostile))


def test_an_error_message_cannot_leave_its_block():
    text = fenced("line\n```\n@someone ![x](https://example.invalid)\n")
    assert text.startswith("```text\n")
    assert text.endswith("\n```")
    assert text.count("```") == 2

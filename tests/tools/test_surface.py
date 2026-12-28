"""The API comparison must call every removal and every change breaking, and only plain additions compatible."""

import sys

import pytest
from unifi_sdks import package as package_module
from unifi_sdks import surface as surface_module
from unifi_sdks.config import ROOT
from unifi_sdks.package import package
from unifi_sdks.policy import severity_of
from unifi_sdks.stamp import module_path
from unifi_sdks.surface import READERS, compare, surface

GO = """package core

type Site struct {
	ID string `json:"id"`
	hidden int
}

type Visitor interface{ Visit(site Site) error }

const Limit = 5

func Find(ctx string, id string) (*Site, error) { return nil, nil }
func (s *Site) Name() string { return "" }
func helper() {}
"""
PYTHON = '''"""Module."""


class Site:
    limit: int = 5

    def __init__(self, *, id: str) -> None: ...

    @property
    def name(self) -> str: ...

    def find(self, id: str, *, timeout: float | None = None) -> str: ...

    def _helper(self): ...
'''
TYPESCRIPT = """export interface Site { id: string; name?: string }
/** Text. */
export type State = "ON" | "OFF";
export declare class Client {
    #private;
    static cloud(options: Site): Client;
    find(id: string, options?: Site): Promise<Site>;
}
export declare const LIMIT: number;
"""
RUST = """#[derive(Clone, Default)]
#[non_exhaustive]
pub struct Site { pub id: String, hidden: u8 }
pub struct Point { pub x: u8 }
#[non_exhaustive]
pub enum State { On, Off }
pub enum Closed { One }
impl Site {
    pub fn name(&self) -> &str { "" }
    pub async fn find(id: &str) -> Option<Site> { None }
    fn helper(&self) {}
}
pub const LIMIT: u8 = 5;
"""

CARGO = """[package]
name = "unifi-unofficial-sdk"
version = "0.0.0"
edition = "2021"

[lib]
name = "unifi_unofficial_sdk"
"""


def write(language, text, target):
    """Create the smallest package that the reader for this language accepts."""
    files = {
        "go": {"core/core.go": text, "go.mod": "module example.com/x\n\ngo 1.26\n"},
        "python": {"unifi_unofficial_sdk/core/__init__.py": "__all__ = []\n", "unifi_unofficial_sdk/site/api.py": text},
        "typescript": {
            "package.json": '{"exports": {"./site": "./index.js"}}',
            "index.d.ts": 'export * from "./api.js";\nexport { Hidden as Shown } from "./other.js";\n',
            "api.d.ts": text,
            "other.d.ts": "export interface Hidden { a: string }\nexport interface Unlisted { b: string }\n",
        },
        "rust": {
            "src/lib.rs": "mod site;\npub use site::*;\n",
            "src/site.rs": text,
            "Cargo.toml": CARGO,
        },
    }[language]
    for name, content in files.items():
        path = target / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content)
    return READERS[language](target, ROOT)


SOURCES = {"go": GO, "python": PYTHON, "rust": RUST, "typescript": TYPESCRIPT}
EDITS = [
    ("go", "return nil, nil }", "return nil, nil } // comment", "none"),
    ("go", "func helper() {}", "", "none"),
    ("go", "id string) (", "identifier string) (", "none"),
    ("go", "const Limit = 5", "const Limit = 6", "none"),
    ("go", "\thidden int", "\tCount int", "added"),
    ("go", "func helper", "func Helper", "added"),
    ("go", "\tID string", "\tID int", "breaking"),
    ("go", "id string) (", "id string, limit int) (", "breaking"),
    ("go", "Visit(site Site) error", "Visit(site Site) error; Leave()", "breaking"),
    ("go", "func (s *Site) Name", "func (s *Site) name", "breaking"),
    ("python", "limit: int = 5", "limit: int = 6", "none"),
    ("python", "def _helper", "def _other", "none"),
    ("python", "def _helper", "def helper", "added"),
    ("python", "timeout: float | None = None", "timeout: float | None = None, limit: int = 1", "added"),
    ("python", "id: str, *,", "id: str, *, limit: int,", "breaking"),
    ("python", "id: str, *,", "limit: int = 1, id: str = '', *,", "breaking"),
    ("python", "def name(self) -> str", "def name(self) -> str | None", "breaking"),
    ("python", "    @property\n", "", "breaking"),
    ("typescript", "/** Text. */", "/** Other. */", "none"),
    ("typescript", "id: string; name", "id: string; size?: number; name", "added"),
    ("typescript", '| "OFF"', '| "OFF" | "IDLE"', "added"),
    ("typescript", "LIMIT: number;", "LIMIT: number;\nexport interface More {}", "added"),
    ("typescript", '| "OFF"', "", "breaking"),
    ("typescript", "options?: Site)", "limit?: number, options?: Site)", "breaking"),
    ("typescript", "name?: string", "name: string", "breaking"),
    ("typescript", "static cloud", "private static cloud", "breaking"),
    ("rust", "hidden: u8", "hidden: u16", "none"),
    ("rust", "find(id: &str)", "find(other: &str)", "none"),
    ("rust", "hidden: u8", "pub count: u8, hidden: u8", "added"),
    ("rust", "On, Off", "On, Off, Idle", "added"),
    ("rust", "fn helper", "pub fn helper", "added"),
    ("rust", "pub x: u8", "pub x: u8, pub y: u8", "breaking"),
    ("rust", "{ One }", "{ One, Two }", "breaking"),
    ("rust", "pub id: String", "pub id: Option<String>", "breaking"),
    ("rust", "Option<Site>", "Option<String>", "breaking"),
    ("rust", "derive(Clone, Default)", "derive(Default)", "breaking"),
]


@pytest.mark.parametrize("language", SOURCES)
def test_comparison(tmp_path, language):
    before = write(language, SOURCES[language], tmp_path / "old")
    assert len(before) >= 7
    for number, (_, old, new, severity) in enumerate(edit for edit in EDITS if edit[0] == language):
        assert SOURCES[language].count(old) == 1, old
        after = write(language, SOURCES[language].replace(old, new), tmp_path / str(number))
        changes = compare(before, after)
        assert severity_of(changes) == severity, (old, new, changes)


def test_only_exported_names_are_public(tmp_path):
    names = write("typescript", TYPESCRIPT, tmp_path)
    assert "site.Shown.a" in names
    assert not any("Unlisted" in name or "Hidden" in name or "private" in name for name in names)


def test_children_of_an_added_or_removed_symbol_are_not_repeated():
    small, large = {"a": ("x", False)}, {"a": ("x", False), "b": ("x", False), "b.c": ("x", True)}
    assert [change.text for change in compare(small, large)] == ["Added `b`"]
    assert [change.text for change in compare(large, small)] == ["Removed `b`"]


@pytest.mark.parametrize("language", ["go", "python", "typescript"])
def test_raising_the_oldest_supported_version_is_breaking(tmp_path, language):
    before = surface(ROOT, language, package(ROOT, language, tmp_path))
    name = f"oldest {language} version"
    assert [change.text for change in compare(before, before | {name: ("99", False)})] == [f"Changed `{name}`"]
    assert before[name][0].strip(">=") == {"go": "1.26", "python": "3.11", "typescript": "22"}[language]


def test_go_module_paths():
    assert module_path("example.com/sdk", "1.9.0") == "example.com/sdk"
    assert module_path("example.com/sdk", "2.0.0") == "example.com/sdk/v2"


@pytest.mark.parametrize("module", [package_module, surface_module])
def test_compilers_do_not_get_the_token(module, tmp_path, monkeypatch):
    """They run code of dependencies, and a release has GitHub's token to read pull requests."""
    monkeypatch.setenv("GH_TOKEN", "secret")
    monkeypatch.setenv("GITHUB_TOKEN", "secret")
    program = "import os; print([os.getenv(name) for name in ('GH_TOKEN', 'GITHUB_TOKEN')])"
    assert module.run([sys.executable, "-c", program], tmp_path).strip() == "[None, None]"

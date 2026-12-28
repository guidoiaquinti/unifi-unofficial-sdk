"""The documentation may only name files, commands and versions that exist."""

import re

import pytest
from unifi_sdks import launch
from unifi_sdks.config import LANGUAGES, ROOT, load_packages, load_services
from unifi_sdks.generate import SERVICE_ROOT
from unifi_sdks.lock import Lock

PAGES = [
    ROOT / "README.md",
    ROOT / "SECURITY.md",
    ROOT / ".github" / "pull_request_template.md",
    *(ROOT / "docs").glob("*.md"),
    *(ROOT / "docs" / "decisions").glob("*.md"),
    *(ROOT / "sdks" / language / "README.md" for language in LANGUAGES),
]


def anchors(page):
    titles = re.findall(r"^#+ (.+)$", page.read_text(), re.MULTILINE)
    return {re.sub(r"[^a-z0-9 _-]", "", title.lower()).replace(" ", "-") for title in titles}


@pytest.mark.parametrize("page", PAGES, ids=lambda page: page.relative_to(ROOT).as_posix())
def test_links_and_commands(page):
    text = page.read_text()
    for link in re.findall(r"\]\(([^)]+)\)", text):
        if not link.startswith("https://"):
            name, _, anchor = link.partition("#")
            target = (page.parent / name).resolve() if name else page
            assert target.exists(), link
            assert not anchor or anchor in anchors(target), link
    targets = re.findall(r"^([a-z-]+(?: [a-z-]+)*):", (ROOT / "Makefile").read_text(), re.MULTILINE)
    known = {name for line in targets for name in line.split()} | {"help"}
    assert set(re.findall(r"(?:^|`)make ([a-z-]+)", text, re.MULTILINE)) <= known
    source = (ROOT / "tools" / "unifi_sdks" / "__main__.py").read_text()
    assert set(re.findall(r"-m unifi_sdks ([a-z-]+)", text)) <= set(re.findall(r'add\("([a-z-]+)"', source))
    workflows = {path.name for path in (ROOT / ".github" / "workflows").iterdir()}
    assert set(re.findall(r"\b([a-z-]+\.yml)\b", text)) <= workflows | {"action.yml", "dependabot.yml"}


def test_readme_matches_the_configuration():
    text = (ROOT / "README.md").read_text()
    names = load_packages(ROOT).names
    commands = {"go": "go get", "python": "pip install", "rust": "cargo add", "typescript": "npm install"}
    pages = {
        "go": "https://pkg.go.dev/{}",
        "python": "https://pypi.org/project/{}/",
        "rust": "https://crates.io/crates/{}",
        "typescript": "https://www.npmjs.com/package/{}",
    }
    for language, command in commands.items():
        assert f"`{command} {names[language]}`" in text
        assert f"]({pages[language].format(names[language])})" in text
    for config in load_services(ROOT).values():
        assert f"\n| {config.title} |" in text


def test_no_page_states_an_api_version():
    """Updates change only the lock and generated code, so a version in a page would soon be wrong."""
    versions = {entry.url_version for entry in Lock(ROOT).contracts.values()}
    for page in PAGES:
        assert not versions & set(re.findall(r"v\d+\.\d+\.\d+", page.read_text())), page


def test_the_runbook_names_what_the_workflows_use():
    guide = (ROOT / "docs" / "runbook.md").read_text()
    for name in launch.SECRETS | launch.VARIABLES | launch.ENVIRONMENTS:
        assert name in guide
    workflows = "".join(path.read_text() for path in (ROOT / ".github" / "workflows").iterdir())
    for name in re.findall(r"(?:secrets|vars)\.([A-Z_]+)", workflows):
        assert name in guide, name
    assert set(SERVICE_ROOT) == set(LANGUAGES)

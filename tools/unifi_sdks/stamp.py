"""Give a copy of an SDK its public name and version.

The sources always hold placeholders: version 0.0.0 and the names below. Versions therefore never change
on the default branch, and pull requests for different services cannot conflict over them.
"""

import json
import re
import shutil
from pathlib import Path

from .config import Packages
from .errors import ToolError

GO_MODULE = "github.com/guidoiaquinti/unifi-unofficial-sdk/sdks/go"
NPM_NAME = "unifi-unofficial-sdk"
NAME = "unifi-unofficial-sdk"
UNRELEASED = "0.0.0"
README = "README.md"


def module_path(name: str, version: str) -> str:
    """The Go import path. From version 2 it ends in the major version, as Go requires."""
    major = int(version.split(".")[0])
    return f"{name}/v{major}" if major >= 2 else name


def replace(path: Path, pattern: str, new: str) -> None:
    text, count = re.subn(pattern, lambda _: new, path.read_text(), count=1, flags=re.MULTILINE)
    if not count:
        raise ToolError(f"{path.name}: nothing matches {pattern!r}")
    path.write_text(text)


def go(sdk: Path, packages: Packages, version: str) -> None:
    replace(sdk / "core" / "version.go", rf'"{UNRELEASED}"', f'"{version}"')
    target = module_path(packages.names["go"], version)
    for path in [*sdk.rglob("*.go"), sdk / "go.mod", sdk / README]:
        text = path.read_text()
        if GO_MODULE in text:
            path.write_text(text.replace(GO_MODULE, target))


def python(sdk: Path, packages: Packages, version: str) -> None:
    replace(sdk / "src" / "unifi_unofficial_sdk" / "_version.py", rf'"{UNRELEASED}"', f'"{version}"')
    project = f'name = "{packages.names["python"]}"\nlicense = "{packages.license}"\nlicense-files = ["LICENSE"]'
    replace(sdk / "pyproject.toml", rf'^name = "{NAME}"$', project)
    replace(sdk / "pyproject.toml", r"^\[tool\.hatch\.version\]$", urls("project.urls", packages))
    replace(sdk / README, rf"pip install {NAME}", f"pip install {packages.names['python']}")


def urls(table: str, packages: Packages) -> str:
    return f'[{table}]\nRepository = "{packages.repository}"\n\n[tool.hatch.version]'


def rust(sdk: Path, packages: Packages, version: str) -> None:
    name = packages.names["rust"]
    identity = f'license = "{packages.license}"\nrepository = "{packages.repository}"'
    replace(
        sdk / "Cargo.toml", rf'^name = "{NAME}"\nversion = "{UNRELEASED}"$', f'name = "{name}"\nversion = "{version}"'
    )
    replace(sdk / "Cargo.toml", r"^publish = false$", identity)
    replace(
        sdk / "Cargo.lock", rf'^name = "{NAME}"\nversion = "{UNRELEASED}"$', f'name = "{name}"\nversion = "{version}"'
    )
    replace(sdk / README, rf"cargo add {NAME}", f"cargo add {name}")


def typescript(sdk: Path, packages: Packages, version: str) -> None:
    path = sdk / "package.json"
    data = json.loads(path.read_text())
    if (data["name"], data["version"], data.pop("private")) != (NPM_NAME, UNRELEASED, True):
        raise ToolError("package.json: expected the placeholder name and version")
    data |= {"name": packages.names["typescript"], "version": version, "license": packages.license}
    data["repository"] = {"type": "git", "url": f"git+{packages.repository}.git", "directory": "sdks/typescript"}
    path.write_text(json.dumps(data, indent=2) + "\n")
    replace(sdk / "src" / "core" / "version.ts", rf'"{UNRELEASED}"', f'"{version}"')
    for source in (sdk / README, *(sdk / "src").rglob("*.ts")):
        text = source.read_text()
        if NPM_NAME in text:
            source.write_text(text.replace(NPM_NAME, packages.names["typescript"]))


STAMPS = {"go": go, "python": python, "rust": rust, "typescript": typescript}


def stamp(root: Path, language: str, sdk: Path, packages: Packages, version: str, changelog: str) -> None:
    STAMPS[language](sdk, packages, version)
    shutil.copy(root / "LICENSE", sdk / "LICENSE")
    if changelog:
        (sdk / "CHANGELOG.md").write_text(changelog)

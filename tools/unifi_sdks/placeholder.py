"""Write the empty packages that the owner uploads once by hand.

npm and crates.io accept trusted publishing only for a package that exists. With a placeholder in place, every real
release comes from the workflow, and GitHub never holds a registry token.
"""

import json
import shutil
from pathlib import Path

from .config import load_packages
from .registries import Registries
from .release import allowed

NOTICE = "This is an independent community project. It is not affiliated with, endorsed by or supported by Ubiquiti."
VERSION = "0.0.0"  # below every release, because the first one is at least 0.1.0
LANGUAGES = ("rust", "typescript")  # PyPI creates a package on its first trusted upload, and Go has no registry


def write(root: Path, out: Path) -> list[str]:
    allowed(root, Registries(), "on")
    packages = load_packages(root)
    text = f"This is a placeholder without code. The first release follows at {packages.repository}."
    shared = {"version": VERSION, "description": text, "license": packages.license}
    crate = {"name": packages.names["rust"], **shared, "edition": "2021", "readme": "README.md"}
    crate["repository"] = packages.repository
    package = {"name": packages.names["typescript"], **shared}
    package["repository"] = {"type": "git", "url": f"git+{packages.repository}.git"}
    files = {
        # A JSON string is also a TOML string.
        "rust/Cargo.toml": "[package]\n" + "".join(f"{key} = {json.dumps(value)}\n" for key, value in crate.items()),
        "rust/src/lib.rs": f"//! {text}\n",
        "typescript/package.json": json.dumps(package, indent=2) + "\n",
    }
    shutil.rmtree(out, ignore_errors=True)
    for name, content in files.items():
        (out / name).parent.mkdir(parents=True, exist_ok=True)
        (out / name).write_text(content)
    for language in LANGUAGES:
        (out / language / "README.md").write_text(f"# {packages.names[language]}\n\n{text}\n\n{NOTICE}\n")
        shutil.copy(root / "LICENSE", out / language)
    return [f"{packages.names[language]} {VERSION} is in {out / language}" for language in LANGUAGES]

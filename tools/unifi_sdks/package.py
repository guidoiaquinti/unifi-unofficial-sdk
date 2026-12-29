"""Build the exact files that would be published. Nothing is uploaded.

Every build runs in a stamped copy outside the repository, so it cannot pick up local paths, git state or
leftover files, and equal sources give equal packages.
"""

import hashlib
import shutil
import subprocess
import sys
import tempfile
import tomllib
import zipfile
from pathlib import Path

from .config import load_packages, without_token
from .errors import ToolError
from .stamp import UNRELEASED, stamp
from .surface import unpack

EPOCH = "1735689600"  # A fixed build time, so equal sources give equal packages.
SKIP = shutil.ignore_patterns("node_modules", "target", "dist", ".venv", "__pycache__", ".*_cache")
# Files that change without any change for users.
NOT_CONTENT = {"Cargo.lock", "WHEEL", "RECORD"}


def run(command: list[str], cwd: Path) -> str:
    env = without_token() | {"SOURCE_DATE_EPOCH": EPOCH}
    result = subprocess.run(command, cwd=cwd, env=env, capture_output=True, text=True)  # noqa: S603
    if result.returncode:
        raise ToolError(f"{' '.join(command)} failed:\n{result.stdout[-2000:]}{result.stderr[-4000:]}")
    return result.stdout


def python(sdk: Path, out: Path) -> None:
    # Without isolation, the build uses the locked tools of this environment. With it, uv would download the newest.
    run(["uv", "build", "--quiet", "--no-build-isolation", "--python", sys.executable, "--out-dir", str(out), "."], sdk)
    (out / ".gitignore").unlink(missing_ok=True)


def typescript(sdk: Path, out: Path) -> None:
    run(["npm", "run", "--silent", "build"], sdk)
    run(["npm", "pack", "--silent", "--ignore-scripts", "--pack-destination", str(out)], sdk)


def go(sdk: Path, out: Path) -> None:
    """Build the archive that a Go module proxy serves for this version."""
    module = (sdk / "go.mod").read_text().splitlines()[0].removeprefix("module ").strip()
    version = "v" + (sdk / "core" / "version.go").read_text().split('"')[1]
    with zipfile.ZipFile(out / f"{version}.zip", "w", zipfile.ZIP_DEFLATED) as bundle:
        for path in sorted(sdk.rglob("*")):
            if path.is_file() and (path.suffix in (".go", ".md") or path.name in ("go.mod", "go.sum", "LICENSE")):
                name = f"{module}@{version}/{path.relative_to(sdk).as_posix()}"
                bundle.writestr(zipfile.ZipInfo(name), path.read_bytes(), zipfile.ZIP_DEFLATED)


def rust(sdk: Path, out: Path) -> None:
    package = tomllib.loads((sdk / "Cargo.toml").read_text())["package"]
    run(["cargo", "package", "--quiet", "--allow-dirty", "--no-verify"], sdk)
    shutil.copy(sdk / "target" / "package" / f"{package['name']}-{package['version']}.crate", out)


BUILDERS = {"go": go, "python": python, "rust": rust, "typescript": typescript}


def package(root: Path, language: str, out: Path, *, version: str = UNRELEASED, changelog: str = "") -> list[Path]:
    """Build one language's package into `out` and return its files."""
    source = root / "sdks" / language
    shutil.rmtree(out, ignore_errors=True)
    out.mkdir(parents=True)
    with tempfile.TemporaryDirectory() as directory:
        sdk = Path(directory).resolve() / "sdk"
        shutil.copytree(source, sdk, ignore=SKIP)
        stamp(root, language, sdk, load_packages(root), version, changelog)
        if language == "typescript":
            (sdk / "node_modules").symlink_to((source / "node_modules").resolve())
        BUILDERS[language](sdk, out)
    return sorted(out.iterdir())


def fingerprint(language: str, files: list[Path]) -> str:
    """A hash of everything a user receives. Built from an unreleased package, it changes only with the content."""
    digest = hashlib.sha256()
    with tempfile.TemporaryDirectory() as directory:
        target = Path(directory)
        unpack(language, files, target)
        for path in sorted(target.rglob("*")):
            if path.is_file() and path.name not in NOT_CONTENT:
                content = hashlib.sha256(path.read_bytes()).hexdigest()
                digest.update(f"{content} {path.relative_to(target).as_posix()}\n".encode())
    return digest.hexdigest()


def checksums(files: list[Path]) -> dict[str, str]:
    return {path.name: hashlib.sha256(path.read_bytes()).hexdigest() for path in files}


def describe(language: str, files: list[Path]) -> str:
    return f"{language}: " + ", ".join(f"{path.name} ({path.stat().st_size / 1024:.0f} KiB)" for path in files)


__all__ = ["checksums", "describe", "fingerprint", "package"]

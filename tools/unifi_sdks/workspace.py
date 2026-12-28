"""A disposable copy of the repository, so a candidate can fail without touching the checkout."""

import contextlib
import shutil
import tempfile
from collections.abc import Iterator
from pathlib import Path

SKIP = shutil.ignore_patterns(".git", ".venv", "build", "dist", "node_modules", "target", "__pycache__", ".*_cache")
SHARED = ("sdks/typescript/node_modules", "sdks/rust/target")  # large, and safe to share between copies


@contextlib.contextmanager
def workspace(root: Path) -> Iterator[Path]:
    with tempfile.TemporaryDirectory() as directory:
        copy = Path(directory).resolve() / "repository"
        copy_repository(root, copy)
        yield copy


def copy_repository(root: Path, target: Path) -> None:
    shutil.copytree(root, target, ignore=SKIP)
    for name in SHARED:
        (root / name).mkdir(parents=True, exist_ok=True)
        (target / name).symlink_to((root / name).resolve())

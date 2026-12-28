"""Helpers shared by the SDK tests."""

import os
import shutil
import subprocess
import sys
from pathlib import Path

from unifi_sdks.config import CARGO_SETTINGS, ROOT

HERE = Path(__file__).parent
NODE = os.environ.get("SDK_NODE", "node").split()  # another version of Node.js to run the SDK on
PYTHON = os.environ.get("SDK_PYTHON", sys.executable)  # another version of Python to run the SDK on
IGNORED = shutil.ignore_patterns(
    "node_modules", "target", "dist", ".venv", "__pycache__", "zz_generated_*", "generated"
)


def run(command: list[object], cwd: Path, *, stdin: str | None = None, env: dict[str, str] | None = None) -> str:
    """Run a command and return its output. Failures show what the command printed."""
    result = subprocess.run(  # noqa: S603
        [str(part) for part in command],
        cwd=cwd,
        input=stdin,
        env=os.environ | (env or {}),
        capture_output=True,
        text=True,
        timeout=300,
    )
    if result.returncode:
        raise AssertionError(
            f"{command} failed ({result.returncode})\n{result.stdout[-3000:]}\n{result.stderr[-5000:]}"
        )
    return result.stdout


def cargo_env() -> dict[str, str]:
    """Compiled dependencies are shared between tests, which is safe because Cargo keys them by content."""
    return {"CARGO_TARGET_DIR": str(ROOT / "sdks" / "rust" / "target" / "tests")} | CARGO_SETTINGS

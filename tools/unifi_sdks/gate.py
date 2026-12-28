"""Run the SDK tests for the automation, without credentials and in a limited time."""

import os
import signal
import subprocess
import sys
from pathlib import Path

from .errors import ToolError


def run_tests(root: Path, *options: str, minutes: float) -> str:
    """Return the output if a test fails, or nothing. Tests that hang must hold one package, not the whole run."""
    command = [sys.executable, "-m", "pytest", "-q", "-x", "-p", "no:cacheprovider", *options]
    env = {name: value for name, value in os.environ.items() if name not in ("GH_TOKEN", "GITHUB_TOKEN")}
    pipes = {"stdout": subprocess.PIPE, "stderr": subprocess.STDOUT, "text": True}
    process = subprocess.Popen(command, cwd=root, env=env, start_new_session=True, **pipes)  # noqa: S603
    try:
        output, _ = process.communicate(timeout=minutes * 60)
    except BaseException as error:
        os.killpg(process.pid, signal.SIGKILL)  # with the compilers and servers that the tests started
        process.communicate()
        if isinstance(error, subprocess.TimeoutExpired):
            raise ToolError(f"the tests take longer than {minutes:g} minutes") from None
        raise
    return output if process.returncode else ""

"""Measure what a user pays for: package size, Python import time and TypeScript code per service."""

import re
import subprocess
import sys
import tempfile
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from .config import LANGUAGES, load_services
from .generate import service_dir
from .package import package
from .surface import unpack

RUNS = 5


def import_time(source: Path, module: str) -> float:
    """The best of several fresh interpreters, in milliseconds."""
    times = []
    for _ in range(RUNS):
        start = time.perf_counter()
        subprocess.run([sys.executable, "-c", f"import {module}"], check=True, env={"PYTHONPATH": str(source)})  # noqa: S603
        times.append(time.perf_counter() - start)
    return min(times) * 1000


def reachable_bytes(entry: Path) -> int:
    """The size of every JavaScript file that importing `entry` loads from this package."""
    seen, stack = set(), [entry]
    while stack:
        path = stack.pop()
        if path not in seen:
            seen.add(path)
            stack += [(path.parent / name).resolve() for name in re.findall(r'from "(\.[^"]+)"', path.read_text())]
    return sum(path.stat().st_size for path in seen)


def report(root: Path) -> list[str]:
    with tempfile.TemporaryDirectory() as directory:
        work = Path(directory).resolve()
        with ThreadPoolExecutor(len(LANGUAGES)) as pool:
            built = dict(zip(LANGUAGES, pool.map(lambda x: package(root, x, work / x), LANGUAGES), strict=True))
        lines = ["| Package file | KiB |", "|---|---|"]
        lines += [f"| {file.name} | {file.stat().st_size / 1024:.0f} |" for files in built.values() for file in files]
        python = unpack("python", built["python"], work / "python-source")
        node = unpack("typescript", built["typescript"], work / "typescript-source")
        base = import_time(python, "httpx")
        lines += [
            "",
            "| Service | Python import, ms on top of httpx | TypeScript, KiB before minifying |",
            "|---|---|---|",
        ]
        for slug in load_services(root):
            spent = import_time(python, f"unifi_unofficial_sdk.{service_dir('python', slug)}") - base
            size = reachable_bytes(node / "dist" / slug / "index.js") / 1024
            lines.append(f"| {slug} | {spent:.0f} | {size:.0f} |")
    return lines

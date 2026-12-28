"""Look up and upload finished files. Nothing here builds, unpacks for execution or runs a package.

Every upload is preceded by a lookup. A file that is already published with the same content is skipped, so
an interrupted release can simply run again. A file with different content stops the release.
"""

import base64
import hashlib
import io
import json
import os
import struct
import subprocess
import tarfile
import tempfile
import tomllib
import urllib.error
import urllib.parse
import urllib.request
from dataclasses import dataclass
from pathlib import Path

from .errors import ToolError

AGENT = "unifi-unofficial-sdk-release"
CRATES_IO = "https://github.com/rust-lang/crates.io-index"
PROOF = ".publish.attestation"  # PyPI's proof of where a file was built has the name of the file, then this


@dataclass(frozen=True)
class Registries:
    """Registry addresses. The defaults are the public ones."""

    pypi: str = "https://pypi.org/simple"
    pypi_upload: str = "https://upload.pypi.org/legacy/"
    npm: str = "https://registry.npmjs.org"
    crates: str = "https://crates.io"
    crates_index: str = "https://index.crates.io"

    @classmethod
    def at(cls, url: str) -> "Registries":
        """Local registries for tests and simulations. See local_registry.py."""
        return cls(f"{url}/pypi/simple", f"{url}/pypi/upload/", f"{url}/npm", f"{url}/crates", f"{url}/crates/index")

    @property
    def public(self) -> bool:
        return self == Registries()


def get(url: str, accept: str = "application/json") -> bytes | None:
    """Return the body, or None if there is no such thing. Any other problem is an error, never "missing"."""
    request = urllib.request.Request(url, headers={"Accept": accept, "User-Agent": AGENT})  # noqa: S310
    try:
        with urllib.request.urlopen(request, timeout=30) as response:  # noqa: S310
            return response.read()
    except urllib.error.HTTPError as error:
        if error.code in (404, 410):
            return None
        raise ToolError(f"{url}: HTTP {error.code}") from error
    except OSError as error:
        raise ToolError(f"{url}: {error}") from error


def run(command: list[str], env: dict[str, str]) -> None:
    # A workflow passes a missing secret as an empty variable, which a client could take for a token.
    present = {name: value for name, value in (os.environ | env).items() if value}
    result = subprocess.run(command, env=present, capture_output=True, text=True)  # noqa: S603
    if result.returncode:
        raise ToolError(f"{' '.join(command[:2])} failed:\n{(result.stdout + result.stderr)[-3000:]}")


# Each `published` returns whether the registry has this file: True, False, or an error if the content differs.


def python_published(at: Registries, name: str, version: str, file: Path) -> bool:
    body = get(f"{at.pypi}/{name}/", "application/vnd.pypi.simple.v1+json")
    hashes = {item["filename"]: item["hashes"].get("sha256") for item in json.loads(body or b'{"files": []}')["files"]}
    return file.name in hashes and same(file, hashes[file.name], hashlib.sha256(file.read_bytes()).hexdigest())


def python_upload(at: Registries, file: Path) -> None:
    trusted = "always" if at.public else "never"
    files = [str(path) for path in (file, file.with_name(file.name + PROOF)) if path.exists()]
    command = ["uv", "publish", "--quiet", "--trusted-publishing", trusted, "--publish-url", at.pypi_upload, *files]
    run(command, {} if at.public else {"UV_PUBLISH_USERNAME": "local", "UV_PUBLISH_PASSWORD": "local"})


def typescript_published(at: Registries, name: str, version: str, file: Path) -> bool:
    body = get(f"{at.npm}/{urllib.parse.quote(name, safe='@')}/{version}")
    actual = "sha512-" + base64.b64encode(hashlib.sha512(file.read_bytes()).digest()).decode()
    return body is not None and same(file, json.loads(body)["dist"]["integrity"], actual)


def typescript_upload(at: Registries, file: Path) -> None:
    provenance = ["--provenance"] if at.public and os.environ.get("GITHUB_ACTIONS") else []
    command = ["npm", "publish", str(file), "--registry", at.npm + "/", "--access", "public", "--ignore-scripts"]
    with tempfile.TemporaryDirectory() as directory:  # npm reads settings from the current directory
        config = Path(directory) / "npmrc"
        # npm uses trusted publishing by itself. The empty file keeps it from using a stored login instead.
        config.write_text("" if at.public else f"//{at.npm.split('://')[1]}/:_authToken=local\n")
        run([*command, *provenance], {"NPM_CONFIG_USERCONFIG": str(config)})


def rust_published(at: Registries, name: str, version: str, file: Path) -> bool:
    body = get(f"{at.crates_index}/{index_path(name)}", "text/plain")
    found = {item["vers"]: item["cksum"] for item in map(json.loads, (body or b"").splitlines())}
    return version in found and same(file, found[version], hashlib.sha256(file.read_bytes()).hexdigest())


def index_path(name: str) -> str:
    """Where a sparse Cargo index keeps a crate."""
    name = name.lower()
    if len(name) <= 3:
        return f"{len(name)}/{name}" if len(name) < 3 else f"3/{name[0]}/{name}"
    return f"{name[:2]}/{name[2:4]}/{name}"


def crate_metadata(crate: bytes) -> dict:
    """The JSON that Cargo's registry API expects next to a crate, read from the crate itself."""
    with tarfile.open(fileobj=io.BytesIO(crate)) as archive:
        names = {Path(member.name).name: member for member in archive if len(Path(member.name).parts) == 2}
        manifest = tomllib.loads(archive.extractfile(names["Cargo.toml"]).read().decode())
        readme = archive.extractfile(names["README.md"]).read().decode()
    package, deps = manifest["package"], []
    if manifest.get("target") or manifest.get("dev-dependencies") or manifest.get("build-dependencies"):
        raise ToolError("the crate has a kind of dependency that crate_metadata does not translate")
    for name, item in manifest.get("dependencies", {}).items():
        item = {"version": item} if isinstance(item, str) else item
        deps.append(
            {
                "name": item.get("package", name),
                "version_req": item["version"],
                "features": item.get("features", []),
                "optional": item.get("optional", False),
                "default_features": item.get("default-features", True),
                "target": None,
                "kind": "normal",
                "registry": None,
                "explicit_name_in_toml": name if "package" in item else None,
            }
        )
    return {
        "name": package["name"],
        "vers": package["version"],
        "deps": deps,
        "features": manifest.get("features", {}),
        "authors": package.get("authors", []),
        "description": package["description"],
        "documentation": package.get("documentation"),
        "homepage": package.get("homepage"),
        "readme": readme,
        "readme_file": "README.md",
        "keywords": package.get("keywords", []),
        "categories": package.get("categories", []),
        "license": package["license"],
        "license_file": None,
        "repository": package.get("repository"),
        "badges": {},
        "links": None,
        "rust_version": package.get("rust-version"),
    }


def rust_upload(at: Registries, file: Path) -> None:
    """Send the finished crate. `cargo publish` would build a new one, so this uses the documented web API."""
    crate = file.read_bytes()
    metadata = json.dumps(crate_metadata(crate)).encode()
    body = struct.pack("<I", len(metadata)) + metadata + struct.pack("<I", len(crate)) + crate
    token = os.environ.get("CARGO_REGISTRY_TOKEN", "") if at.public else "local"
    if not token:
        raise ToolError("crates.io gave no short-lived token; check the trusted publisher in the crate's settings")
    headers = {"Authorization": token, "User-Agent": AGENT, "Content-Type": "application/octet-stream"}
    request = urllib.request.Request(f"{at.crates}/api/v1/crates/new", body, headers, method="PUT")  # noqa: S310
    try:
        with urllib.request.urlopen(request, timeout=120) as response:  # noqa: S310
            answer = json.loads(response.read() or b"{}")
    except urllib.error.HTTPError as error:
        raise ToolError(f"{file.name}: HTTP {error.code}: {error.read()[:500]!r}") from error
    except OSError as error:
        raise ToolError(f"{file.name}: {error}") from error
    if answer.get("errors"):
        raise ToolError(f"{file.name}: {answer['errors']}")


def same(file: Path, published: str, ours: str) -> bool:
    if published != ours:
        raise ToolError(f"{file.name} is already published with different content; published versions never change")
    return True


PUBLISHED = {"python": python_published, "rust": rust_published, "typescript": typescript_published}
UPLOAD = {"python": python_upload, "rust": rust_upload, "typescript": typescript_upload}


def publish(at: Registries, language: str, name: str, version: str, files: list[Path]) -> list[str]:
    """Upload what is missing and return the names of the uploaded files."""
    missing = [file for file in files if not PUBLISHED[language](at, name, version, file)]
    for file in missing:
        UPLOAD[language](at, file)
    return [file.name for file in missing]

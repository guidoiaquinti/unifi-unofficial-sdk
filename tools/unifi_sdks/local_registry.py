"""Local stand-ins for PyPI, npm and crates.io, for tests and simulations.

They speak enough of the real protocols for uv, npm and cargo to publish and install, refuse to replace a
published file, and can be told to reject the next uploads.
"""

import base64
import contextlib
import hashlib
import json
import re
import struct
import threading
import urllib.parse
from collections.abc import Iterator
from email import message_from_bytes
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

from .registries import CRATES_IO, index_path


class Registry(ThreadingHTTPServer):
    def __init__(self):
        super().__init__(("127.0.0.1", 0), Handler)
        self.files: dict[str, bytes] = {}  # by "<registry>/<file name>"
        self.npm: dict[str, dict] = {}
        self.crates: dict[str, list[dict]] = {}
        self.reject: list[str] = []  # substrings of file names whose next upload fails
        self.uploads: list[str] = []
        self.attestations: dict[str, list] = {}  # by file name, for PyPI

    @property
    def url(self) -> str:
        return f"http://127.0.0.1:{self.server_address[1]}"

    def npm_dependencies(self) -> set[str]:
        """What the uploaded packages need from the public registry. Any other missing package stays missing, so a
        test can never get a published version of our own package."""
        versions = [item for package in self.npm.values() for item in package["versions"].values()]
        return {name for item in versions for name in item.get("dependencies", {})} - set(self.npm)

    def store(self, registry: str, name: str, content: bytes) -> tuple[int, str]:
        for item in self.reject:
            if item in name:
                self.reject.remove(item)
                return 403, "rejected"
        if f"{registry}/{name}" in self.files:
            return 409, "this file already exists"
        self.files[f"{registry}/{name}"] = content
        self.uploads.append(name)
        return 200, ""


class Handler(BaseHTTPRequestHandler):
    protocol_version = "HTTP/1.1"
    server: Registry

    def log_message(self, *args):
        pass

    def reply(self, status: int, body: bytes | dict | str = b"", kind: str = "application/json") -> None:
        if isinstance(body, dict):
            body = json.dumps(body).encode()
        elif isinstance(body, str):
            body = body.encode()
        self.send_response(status)
        self.send_header("Content-Type", kind)
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        if self.command != "HEAD":
            self.wfile.write(body)

    def redirect(self, url: str) -> None:
        self.send_response(302)
        self.send_header("Location", url)
        self.send_header("Content-Length", "0")
        self.end_headers()

    def body(self) -> bytes:
        if self.headers.get("Transfer-Encoding") == "chunked":
            parts = []
            while size := int(self.rfile.readline(), 16):
                parts.append(self.rfile.read(size))
                self.rfile.readline()
            self.rfile.readline()
            return b"".join(parts)
        return self.rfile.read(int(self.headers.get("Content-Length", 0)))

    def do_GET(self):
        path = urllib.parse.unquote(self.path.split("?")[0])
        registry = self.server
        if path.startswith("/files/"):
            content = registry.files.get(path.removeprefix("/files/"))
            return self.reply(404) if content is None else self.reply(200, content, "application/octet-stream")
        if match := re.fullmatch(r"/pypi/simple/([^/]+)/", path):
            prefix = re.sub(r"[-_.]+", "_", match[1])
            names = [name for name in registry.files if name.startswith(f"pypi/{prefix}-")]
            files = [
                {
                    "filename": name.removeprefix("pypi/"),
                    "url": f"{registry.url}/files/{name}",
                    "hashes": {"sha256": hashlib.sha256(registry.files[name]).hexdigest()},
                }
                for name in names
            ]
            answer = {"meta": {"api-version": "1.0"}, "name": match[1], "files": files}
            return self.reply(200, answer, "application/vnd.pypi.simple.v1+json") if files else self.reply(404)
        if match := re.fullmatch(r"/npm/((?:@[^/]+/)?[^/]+)(?:/([^/]+))?", path):
            package = registry.npm.get(match[1])
            found = package and (package["versions"].get(match[2]) if match[2] else package)
            if found:
                return self.reply(200, found)
        if match := re.fullmatch(r"/npm/((?:@[^/]+/)?[^/]+)(/.*)?", path):
            if match[1] in registry.npm_dependencies():
                return self.redirect(f"https://registry.npmjs.org{self.path.removeprefix('/npm')}")
            return self.reply(404, {"error": "not found"})
        if path == "/crates/index/config.json":
            return self.reply(200, {"dl": f"{registry.url}/crates/dl", "api": f"{registry.url}/crates"})
        if match := re.fullmatch(r"/crates/dl/([^/]+)/([^/]+)/download", path):
            content = registry.files.get(f"crates/{match[1]}-{match[2]}.crate")
            return self.reply(200, content, "application/octet-stream") if content else self.reply(404)
        for name, versions in registry.crates.items():
            if path == f"/crates/index/{index_path(name)}":
                return self.reply(200, "".join(json.dumps(item) + "\n" for item in versions), "text/plain")
        return self.reply(404)

    do_HEAD = do_GET

    def do_POST(self):
        """PyPI's upload form."""
        kind = f"Content-Type: {self.headers['Content-Type']}\r\n\r\n".encode()
        parts = message_from_bytes(kind + self.body()).get_payload()
        fields = {part.get_param("name", header="content-disposition"): part for part in parts}
        if "content" not in fields:
            return self.reply(400)
        name = fields["content"].get_filename()
        status, text = self.server.store("pypi", name, fields["content"].get_payload(decode=True))
        if status == 200 and "attestations" in fields:
            self.server.attestations[name] = json.loads(fields["attestations"].get_payload(decode=True))
        return self.reply(status, text, "text/plain")

    def do_PUT(self):
        if self.path == "/crates/api/v1/crates/new":
            return self.crate(self.body())
        return self.npm_package(json.loads(self.body()))

    def npm_package(self, document: dict) -> None:
        ((name, attachment),) = document["_attachments"].items()
        file = name.removeprefix("@").replace("/", "-")  # the name that `npm pack` gives the file
        status, text = self.server.store("npm", file, base64.b64decode(attachment["data"]))
        if status == 200:
            package = self.server.npm.setdefault(document["name"], {"name": document["name"], "versions": {}})
            for version, item in document["versions"].items():
                item["dist"]["tarball"] = f"{self.server.url}/files/npm/{file}"
                package["versions"][version] = item
            package["dist-tags"] = package.get("dist-tags", {}) | document["dist-tags"]
        self.reply(status, {"error": text} if text else {"ok": True})

    def crate(self, body: bytes) -> None:
        (size,) = struct.unpack_from("<I", body)
        metadata, crate = json.loads(body[4 : 4 + size]), body[8 + size :]
        status, text = self.server.store("crates", f"{metadata['name']}-{metadata['vers']}.crate", crate)
        if status != 200:
            return self.reply(status, {"errors": [{"detail": text}]})
        keep = ("name", "features", "optional", "default_features", "target", "kind")
        deps = [
            {key: dep[key] for key in keep} | {"req": dep["version_req"], "registry": CRATES_IO, "package": None}
            for dep in metadata["deps"]
        ]
        entry = {"name": metadata["name"], "vers": metadata["vers"], "deps": deps, "features": metadata["features"]}
        entry |= {"cksum": hashlib.sha256(crate).hexdigest(), "yanked": False}
        self.server.crates.setdefault(metadata["name"], []).append(entry)
        return self.reply(200, {"warnings": {}})


@contextlib.contextmanager
def serve() -> Iterator[Registry]:
    server = Registry()
    threading.Thread(target=server.serve_forever, daemon=True).start()
    try:
        yield server
    finally:
        server.shutdown()
        server.server_close()

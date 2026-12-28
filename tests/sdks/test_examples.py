"""Run the examples, and the program in each package README, against a mock console."""

import json
import re
import shutil
import sys
import threading
from contextlib import contextmanager
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import parse_qs, urlsplit

import pytest
from support import NODE, ROOT, cargo_env, run

CONSOLE = "AB12:34"
EXPECTED = ["Home: Gateway (UCG)", "Home: Switch (USW)", "Home: Lamp (U7)", "Office: Door (UA)"]
SITES = [{"id": "s1", "name": "Home"}, {"id": "s2", "name": "Office"}]
DEVICES = {
    "s1": [
        {"id": "d1", "name": "Gateway", "model": "UCG"},
        {"id": "d2", "name": "Switch", "model": "USW"},
        {"id": "d3", "name": "Lamp", "model": "U7"},
    ],
    "s2": [{"id": "d4", "name": "Door", "model": "UA"}],
}


class Console(BaseHTTPRequestHandler):
    def log_message(self, *args):
        pass

    def do_GET(self):
        url = urlsplit(self.path)
        path = url.path.removeprefix(f"/v1/connector/consoles/{CONSOLE}")
        key = "cloud-key" if path != url.path else "local-key"
        match = re.fullmatch(r"/proxy/network/integration/v1/sites(?:/(\w+)/devices)?", path)
        if self.headers["X-API-Key"] != key or not match:
            return self.reply(401, {"code": "unauthorized", "message": "bad key or path"})
        items = DEVICES[match[1]] if match[1] else SITES
        start = int(parse_qs(url.query).get("offset", ["0"])[0])
        data = items[start : start + 2]
        body = {"offset": start, "limit": 2, "count": len(data), "totalCount": len(items), "data": data}
        return self.reply(200, body)

    def reply(self, status, body):
        content = json.dumps(body).encode()
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(content)))
        self.end_headers()
        self.wfile.write(content)


@contextmanager
def console():
    server = ThreadingHTTPServer(("127.0.0.1", 0), Console)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    try:
        yield f"http://127.0.0.1:{server.server_address[1]}"
    finally:
        server.shutdown()
        server.server_close()


def readme(language, number=0):
    """A program in the README that users see in the registry."""
    text = (ROOT / "sdks" / language / "README.md").read_text()
    return re.findall(r"```(?:go|python|rust|ts)[^\n]*\n(.*?)```", text, re.DOTALL)[number]


def python(work, source):
    (work / "devices.py").write_text(source)
    path = {"PYTHONPATH": str(ROOT / "sdks/python/src")}
    return lambda env: run([sys.executable, "devices.py"], work, env=env | path)


def typescript(work, source):
    sdk = ROOT / "sdks/typescript"
    (work / "devices.ts").write_text(source)
    (work / "package.json").write_text('{"name": "example", "private": true, "type": "module"}')
    shutil.copytree(sdk / "src", work / "sdk/src")
    for name in ("package.json", "tsconfig.json"):
        shutil.copy(sdk / name, work / "sdk")
    (work / "sdk/node_modules").symlink_to(sdk / "node_modules")
    compiler = sdk / "node_modules/typescript/bin/tsc"
    run(["node", compiler, "-p", "tsconfig.json"], work / "sdk")
    (work / "node_modules").mkdir()
    (work / "node_modules/unifi-unofficial-sdk").symlink_to(work / "sdk")
    options = ["--strict", "--module", "nodenext", "--target", "es2023", "--types", "node", "--typeRoots"]
    run(["node", compiler, *options, sdk / "node_modules/@types", "devices.ts"], work)
    return lambda env: run([*NODE, "devices.js"], work, env=env)


def go(work, source):
    module, sdk = "github.com/guidoiaquinti/unifi-unofficial-sdk/sdks/go", ROOT / "sdks/go"
    (work / "main.go").write_text(source)
    shutil.copy(sdk / "go.sum", work)
    (work / "go.mod").write_text(f"module example\n\ngo 1.26\n\nrequire {module} v0.0.0\n\nreplace {module} => {sdk}\n")
    settings = {"GOFLAGS": "-mod=mod", "GOPROXY": "off", "GOWORK": "off"}
    run(["go", "build", "-o", "example", "."], work, env=settings)
    return lambda env: run([work / "example"], work, env=env)


def rust(work, source):
    (work / "src").mkdir()  # The directory name is unique, so tests that share a build cache do not collide.
    (work / "src/main.rs").write_text(source)
    shutil.copy(ROOT / "sdks/rust/Cargo.lock", work)
    (work / "Cargo.toml").write_text(
        f'[package]\nname = "{work.name}"\nversion = "0.0.0"\nedition = "2021"\n\n[dependencies]\n'
        f'unifi-unofficial-sdk = {{ path = "{ROOT / "sdks/rust"}" }}\n'
        'futures-util = { version = "0.3", default-features = false }\n'
        'tokio = { version = "1", features = ["macros", "rt"] }\n'
    )
    return lambda env: run(["cargo", "run", "--quiet"], work, env=cargo_env() | env)


BUILD = {"go": go, "python": python, "rust": rust, "typescript": typescript}
EXAMPLES = {"go": "main.go", "python": "devices.py", "rust": "devices.rs", "typescript": "devices.ts"}


@pytest.mark.parametrize("language", BUILD)
def test_example(language, tmp_path):
    execute = BUILD[language](tmp_path, (ROOT / "examples" / language / EXAMPLES[language]).read_text())
    with console() as url:
        local = execute({"UNIFI_CONSOLE_URL": url, "UNIFI_LOCAL_KEY": "local-key"})
        cloud = execute({"UNIFI_CONSOLE_ID": CONSOLE, "UNIFI_CLOUD_KEY": "cloud-key", "UNIFI_CLOUD_URL": url})
    print(f"\n{language}, connected to a mock console:\n{local}", end="")
    assert local.splitlines() == cloud.splitlines() == EXPECTED


@pytest.mark.parametrize("language", BUILD)
def test_package_readme(language, tmp_path):
    execute = BUILD[language](tmp_path, readme(language))
    with console() as url:
        output = execute({"UNIFI_CONSOLE_URL": url, "UNIFI_LOCAL_KEY": "local-key"})
    assert output.splitlines() == EXPECTED


def test_python_readme_shows_the_asynchronous_client(tmp_path):
    source = readme("python", 1)
    assert "AsyncNetwork" in source
    with console() as url:
        output = python(tmp_path, source)({"UNIFI_CONSOLE_URL": url, "UNIFI_LOCAL_KEY": "local-key"})
    assert output.splitlines() == EXPECTED

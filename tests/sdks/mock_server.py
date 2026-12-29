"""A local stand-in for the UniFi API. The fake API key selects the scenario, and every request is recorded."""

import json
import ssl
import struct
import subprocess
import threading
import time
from collections import defaultdict
from contextlib import contextmanager
from email.utils import formatdate
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qsl

from case_server import accept_websocket, send_text

KEY = "test-key-"
ESCAPED = 'escaped-key/=+"\\'  # JSON can write each of these characters, and all others, in more than one way.
HOST = {"id": "h1", "type": "console", "futureField": {"nested": [1, None]}, "ipAddress": "192.0.2.1"}


def complaint(scenario):
    """What a careless server says about a key. The key must not get into a log."""
    return f"no such key: {KEY}{scenario}"


def page(*ids, **extra):
    return 200, {}, {"data": [{"id": name} for name in ids], "httpStatusCode": 200, "traceId": "t"} | extra


def error(status, code, message, **headers):
    return status, headers, {"code": code, "httpStatusCode": status, "message": message, "traceId": "trace-1"}


HTML = "<html>upstream problem</html>"
FLOOD = 64 << 20  # More than the buffers of a connection hold.
# What a console's own certificate looks like. It is valid for a name only, and lacks what Python 3.13 demands.
CERTIFICATE = """[req]
prompt = no
distinguished_name = name
x509_extensions = console
[name]
CN = unifi.local
[console]
keyUsage = digitalSignature, nonRepudiation, keyEncipherment, dataEncipherment, keyCertSign
extendedKeyUsage = serverAuth, clientAuth, codeSigning, timeStamping
subjectAltName = DNS:unifi.local, DNS:localhost
"""


def console_certificate(directory: Path) -> Path:
    """Create a certificate like the one of a console, and return its file. The key is next to it."""
    version = subprocess.run(["openssl", "version"], capture_output=True, text=True, check=True).stdout  # noqa: S607
    # OpenSSL adds these two unless told otherwise. LibreSSL does neither.
    extra = "" if "LibreSSL" in version else "subjectKeyIdentifier = none\nauthorityKeyIdentifier = none\n"
    config, target = directory / "console.cnf", directory / "console.pem"
    config.write_text(CERTIFICATE + extra)
    command = ["openssl", "req", "-x509", "-newkey", "rsa:2048", "-nodes", "-days", "2", "-config", config]
    subprocess.run([*command, "-keyout", target.with_suffix(".key"), "-out", target], capture_output=True, check=True)  # noqa: S603
    return target


def respond(scenario, number, query):
    """The response to request `number` (from 1): a status, headers and a body."""
    match scenario:
        case "two-pages":
            return page("c") if query.get("nextToken") == "t/2 +&" else page("a", "b", nextToken="t/2 +&")
        case "empty-page":
            return page()
        case "repeated-token":
            return page(f"p{number}", nextToken="same")
        case "unauthorized":
            return error(401, "unauthorized", "bad key")
        case "echoed-key":
            return error(401, "unauthorized", complaint(scenario))
        case "key-in-status":
            return 401, {}, ""
        case "key-in-data":
            return 200, {}, {"data": complaint(scenario)}
        case scenario if scenario == ESCAPED:
            unicode = "".join(f"\\u{ord(char):04X}" for char in KEY + scenario)
            short = json.dumps(KEY + scenario)[1:-1].replace("/", "\\/")
            return (
                401,
                {},
                f'{{"code": "unauthorized", "message": "no such key: {unicode} {short}", "traceId": "trace-1"}}',
            )
        case "forbidden":
            return error(403, 403, "not yours")
        case "missing":
            return error(404, "not_found", "no such host")
        case "rate-limited" if number == 1:
            return error(429, "rate_limit", "slow down", **{"Retry-After": "1"})
        case "rate-limited-for-an-hour":
            return error(429, "rate_limit", "slow down", **{"Retry-After": formatdate(time.time() + 3600, usegmt=True)})
        case "unavailable" | "post-unavailable" | "only-retries":
            return error(503, "unavailable", "try later")
        case "recovers" if number == 1:
            return 502, {}, HTML
        case "bad-gateway":
            return 502, {}, HTML
        case "malformed":
            return 200, {}, "{"
        case "web-page":
            return 200, {}, HTML
        case "redirect":
            return 302, {"Location": "/stolen"}, ""
        case "timeout":
            time.sleep(1.5)
            return page("late")
        case "disconnect":
            return None
        case "get" | "path":
            return 200, {}, {"data": HOST, "httpStatusCode": 200, "traceId": "t"}
        case "post":
            return 200, {}, {"data": {"metrics": []}, "httpStatusCode": 200, "traceId": "t"}
    return page("a")


def respond_stream(handler, scenario, number):
    """Two connections deliver one event each and then drop. Every later one drops at once."""
    handler.protocol_version = "HTTP/1.1"  # WebSocket clients accept nothing older.
    handler.close_connection = True
    if scenario == "stream-unauthorized":
        return error(401, "unauthorized", "bad key")
    if scenario == "stream-echoed-key":
        return error(401, "unauthorized", complaint(scenario))
    if scenario == "stream-key-in-status":
        return 401, {}, ""
    if scenario == "stream-redirect":
        return 302, {"Location": "/stolen"}, ""
    request = handler.server.requests[scenario][-1]
    if scenario == "stream-endless-refusal":
        return refuse_forever(handler, request)
    if scenario == "stream-closed":
        time.sleep(0.6)  # The client stops the stream before this.
    try:
        accept_websocket(handler)
        if scenario == "stream-key-in-reason":
            reason = struct.pack("!H", 1008) + complaint(scenario).encode()
            handler.wfile.write(bytes([0x88, len(reason)]) + reason)
            return None
        if scenario == "stream-flood":
            message, request["sent"] = json.dumps({"type": "add", "item": {"id": "x" * 65_000}}).encode(), 0
            while request["sent"] < FLOOD:
                send_text(handler, message)
                request["sent"] += len(message)
            return None
        if number <= 2:
            send_text(handler, json.dumps({"type": "add", "item": {"id": f"event-{number}", "type": "ring"}}).encode())
        if scenario == "stream-quiet":  # Stay open until the client says goodbye, and answer it.
            handler.connection.settimeout(5)
            request["closed"] = bool(handler.rfile.read(1))
            handler.wfile.write(b"\x88\x00")
    except (BrokenPipeError, ConnectionResetError):
        pass  # The client is gone, which the closed stream expects.
    return None


def refuse_forever(handler, request):
    """Send an error whose body does not end. Gives up after ten seconds."""
    handler.send_response(401)
    handler.end_headers()
    start, request["open"] = time.monotonic(), 0
    try:
        while request["open"] < 10:
            handler.wfile.write(b"x")
            time.sleep(0.05)
            request["open"] = time.monotonic() - start
    except (BrokenPipeError, ConnectionResetError):
        pass  # The client gave up, as it should.


class Handler(BaseHTTPRequestHandler):
    def handle_request(self):
        path, _, query = self.path.partition("?")
        pairs = sorted(parse_qsl(query, keep_blank_values=True))
        body = self.rfile.read(int(self.headers.get("Content-Length") or 0)).decode()
        scenario = (self.headers.get("X-API-Key") or "").removeprefix(KEY)
        seen = self.server.requests[scenario]
        seen.append(
            {
                "time": time.monotonic(),
                "method": self.command,
                "path": path,
                "query": pairs,
                "body": json.loads(body) if body else None,
                "accept": self.headers.get("Accept"),
                "content_type": self.headers.get("Content-Type"),
                "agent": self.headers.get("User-Agent"),
            }
        )
        if scenario.startswith("stream"):
            response = respond_stream(self, scenario, len(seen))
        else:
            response = respond(scenario, len(seen), dict(pairs))
        if response is None:
            return
        status, headers, content = response
        data = (content if isinstance(content, str) else json.dumps(content)).encode()
        try:
            self.send_response(status, complaint(scenario) if scenario.endswith("key-in-status") else None)
            for name, value in headers.items():
                self.send_header(name, value)
            self.send_header("Content-Type", "text/html" if content == HTML else "application/json")
            self.send_header("Content-Length", str(len(data)))
            self.end_headers()
            self.wfile.write(data)
        except (BrokenPipeError, ConnectionResetError):
            pass  # The client gave up, which the timeout scenario expects.

    do_GET = do_POST = do_PUT = do_PATCH = do_DELETE = handle_request

    def log_message(self, *_):
        pass


@contextmanager
def serve(certificate: Path | None = None):
    server = ThreadingHTTPServer(("127.0.0.1", 0), Handler)
    if certificate:
        context = ssl.create_default_context(ssl.Purpose.CLIENT_AUTH)
        context.load_cert_chain(certificate, certificate.with_suffix(".key"))
        server.socket = context.wrap_socket(server.socket, server_side=True)
    server.requests = defaultdict(list)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    try:
        yield server
    finally:
        server.shutdown()
        server.server_close()

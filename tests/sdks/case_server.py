"""A mock server that answers each generated case. The API key says which case a request belongs to."""

import base64
import hashlib
import json
import threading
from contextlib import contextmanager
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import parse_qsl

BINARY = b"\x89PNG binary"


def accept_websocket(handler):
    """Answer a WebSocket handshake. This is all the server side these tests need."""
    magic = handler.headers["Sec-WebSocket-Key"] + "258EAFA5-E914-47DA-95CA-C5AB0DC85B11"
    accept = base64.b64encode(hashlib.sha1(magic.encode(), usedforsecurity=False).digest()).decode()
    handler.protocol_version = "HTTP/1.1"
    handler.send_response(101)
    handler.send_header("Upgrade", "websocket")
    handler.send_header("Connection", "Upgrade")
    handler.send_header("Sec-WebSocket-Accept", accept)
    handler.end_headers()
    handler.close_connection = True


def send_text(handler, message):
    size = len(message)
    if size < 126:
        head = bytes([0x81, size])
    else:
        head = bytes([0x81, 126]) + size.to_bytes(2) if size < 65536 else bytes([0x81, 127]) + size.to_bytes(8)
    handler.wfile.write(head + message)
    handler.wfile.flush()


class Handler(BaseHTTPRequestHandler):
    def handle_request(self):
        number = int(self.headers["X-API-Key"].removeprefix("case-"))
        case = self.server.cases[number]
        path, _, query = self.path.partition("?")
        self.server.requests.setdefault(number, []).append(
            {
                "method": self.command,
                "path": path,
                "query": sorted(parse_qsl(query, keep_blank_values=True)),
                "headers": dict(self.headers),
                "body": self.rfile.read(int(self.headers.get("Content-Length") or 0)),
            }
        )
        if case.kind == "stream":
            return self.stream(json.dumps(case.response).encode())
        self.send_response(204 if case.kind == "empty" else 200)
        data = {"json": json.dumps(case.response).encode(), "bytes": BINARY, "empty": b""}[case.kind]
        if case.kind != "empty":
            self.send_header("Content-Type", "image/png" if case.kind == "bytes" else "application/json")
            self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def stream(self, message):
        accept_websocket(self)
        send_text(self, message)
        self.connection.settimeout(5)
        try:
            if self.rfile.read(1):  # The only message a client sends is the closing one. Answer it.
                self.wfile.write(b"\x88\x00")
        except OSError:
            pass

    do_GET = do_POST = do_PUT = do_PATCH = do_DELETE = handle_request

    def log_message(self, *_):
        pass


@contextmanager
def serve(cases):
    server = ThreadingHTTPServer(("127.0.0.1", 0), Handler)
    server.cases = cases
    server.requests = {}
    threading.Thread(target=server.serve_forever, daemon=True).start()
    try:
        yield server
    finally:
        server.shutdown()
        server.server_close()

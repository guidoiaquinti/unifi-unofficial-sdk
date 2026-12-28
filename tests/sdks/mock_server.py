"""A local stand-in for the UniFi API. The fake API key selects the scenario, and every request is recorded."""

import json
import threading
import time
from collections import defaultdict
from contextlib import contextmanager
from email.utils import formatdate
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import parse_qsl

from case_server import accept_websocket, send_text

KEY = "test-key-"
HOST = {"id": "h1", "type": "console", "futureField": {"nested": [1, None]}, "ipAddress": "192.0.2.1"}


def page(*ids, **extra):
    return 200, {}, {"data": [{"id": name} for name in ids], "httpStatusCode": 200, "traceId": "t"} | extra


def error(status, code, message, **headers):
    return status, headers, {"code": code, "httpStatusCode": status, "message": message, "traceId": "trace-1"}


HTML = "<html>upstream problem</html>"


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
        case "forbidden":
            return error(403, 403, "not yours")
        case "missing":
            return error(404, "not_found", "no such host")
        case "rate-limited" if number == 1:
            return error(429, "rate_limit", "slow down", **{"Retry-After": "1"})
        case "rate-limited-for-an-hour":
            return error(429, "rate_limit", "slow down", **{"Retry-After": formatdate(time.time() + 3600, usegmt=True)})
        case "unavailable" | "post-unavailable":
            return error(503, "unavailable", "try later")
        case "recovers" if number == 1:
            return 502, {}, HTML
        case "bad-gateway":
            return 502, {}, HTML
        case "malformed":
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
    accept_websocket(handler)
    if number <= 2:
        send_text(handler, json.dumps({"type": "add", "item": {"id": f"event-{number}", "type": "ring"}}).encode())
    return None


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
            self.send_response(status)
            for name, value in headers.items():
                self.send_header(name, value)
            self.send_header("Content-Type", "text/html" if isinstance(content, str) else "application/json")
            self.send_header("Content-Length", str(len(data)))
            self.end_headers()
            self.wfile.write(data)
        except (BrokenPipeError, ConnectionResetError):
            pass  # The client gave up, which the timeout scenario expects.

    do_GET = do_POST = do_PUT = do_PATCH = do_DELETE = handle_request

    def log_message(self, *_):
        pass


@contextmanager
def serve():
    server = ThreadingHTTPServer(("127.0.0.1", 0), Handler)
    server.requests = defaultdict(list)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    try:
        yield server
    finally:
        server.shutdown()
        server.server_close()

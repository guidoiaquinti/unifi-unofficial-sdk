"""Install each built package into an empty project and use it against the mock server.

Every language runs the same scenarios and must send the same requests and report the same results.
"""

import json
import shutil
import socket
import tarfile
import zipfile

import pytest
from mock_server import ESCAPED, FLOOD, HOST, KEY, console_certificate, serve
from support import HERE, NODE, PYTHON, ROOT, cargo_env, run
from unifi_sdks.config import load_packages
from unifi_sdks.package import package
from unifi_sdks.stamp import GO_MODULE

ODD_ID = "a/b ü?#%:1"
SCENARIOS = {
    **dict.fromkeys(
        [
            "two-pages",
            "empty-page",
            "repeated-token",
            "unauthorized",
            "echoed-key",
            "key-in-data",
            "key-in-status",
            ESCAPED,
            "forbidden",
            "rate-limited",
            "rate-limited-for-an-hour",
            "unavailable",
            "recovers",
            "bad-gateway",
            "malformed",
            "web-page",
            "redirect",
            "disconnect",
            "certificate",
            "certificate-for-another-name",
            "replaced-transport",
            "replaced-transport-certificate",
        ],
        {"action": "list"},
    ),
    "refused": {"action": "list"},
    "only-retries": {"action": "list", "retries": 3},
    "timeout": {"action": "list", "timeoutMs": 700},
    "devices": {"action": "devices"},
    "get": {"action": "get", "id": "h1"},
    "missing": {"action": "get", "id": "h1"},
    "path": {"action": "get", "id": ODD_ID},
    "dot-path": {"action": "get", "id": ".."},
    "empty-id": {"action": "get", "id": ""},
    "post": {"action": "query"},
    "post-unavailable": {"action": "query"},
    "stream": {"action": "stream"},
    "stream-unauthorized": {"action": "stream"},
    "stream-echoed-key": {"action": "stream"},
    "stream-key-in-reason": {"action": "stream"},
    "stream-key-in-status": {"action": "stream"},
    "stream-endless-refusal": {"action": "stream", "timeoutMs": 700},
    "stream-flood": {"action": "stream-flood"},
    "stream-redirect": {"action": "stream"},
    "stream-refused": {"action": "stream"},
    "stream-cloud": {"action": "stream-cloud"},
    "stream-closed": {"action": "stream-closed"},
    "stream-certificate-for-another-name": {"action": "stream"},
    "plain-http": {"action": "list", "baseUrl": "http://192.0.2.1"},
    "url-with-path": {"action": "list", "baseUrl": "https://localhost/other"},
    "url-with-password": {"action": "list", "baseUrl": "https://user:pass@localhost"},
    "empty-key": {"action": "list", "apiKey": ""},
    "broken-key": {"action": "list", "apiKey": KEY + "a\r\nX-Other: 1"},
}


def python(work, files, stdin, *arguments):
    wheel = next(path for path in files if path.suffix == ".whl")
    run(["uv", "venv", "--quiet", "--python", PYTHON, "venv"], work)
    # A release runs this test next to the build, so it must not run anything that is not locked.
    run(["uv", "export", "--quiet", "--locked", "--output-file", work / "locked.txt"], ROOT)
    run(["uv", "pip", "install", "--quiet", "--python", "venv", "--constraints", "locked.txt", wheel], work)
    return run([work / "venv/bin/python", "-I", HERE / "consumers/main.py", *arguments], work, stdin=stdin)


def python_async(work, files, stdin):
    return python(work, files, stdin, "async")


def typescript(work, files, stdin):
    sdk = ROOT / "sdks" / "typescript"
    modules = sdk / "node_modules"
    (work / "package.json").write_text('{"name": "consumer", "private": true, "type": "module"}')
    # `npm ci` caches the locked files, but not the lists of versions that npm needs to resolve a range offline.
    locked = json.loads((sdk / "package-lock.json").read_text())["packages"]
    packages = {path: item for path, item in locked.items() if path and not item.get("dev")}
    (work / "package-lock.json").write_text(json.dumps({"lockfileVersion": 3, "packages": {"": {}} | packages}))
    run(["npm", "install", "--offline", "--no-audit", "--no-fund", "--ignore-scripts", files[0]], work)
    shutil.copy(HERE / "consumers/main.ts", work)
    options = ["--strict", "--module", "nodenext", "--target", "es2023", "--types", "node", "--typeRoots"]
    run(["node", modules / "typescript/bin/tsc", *options, modules / "@types", "main.ts"], work)
    return run([*NODE, "main.js"], work, stdin=stdin, env={"NODE_EXTRA_CA_CERTS": json.loads(stdin)["ca"]})


def go(work, files, stdin):
    module = load_packages(ROOT).names["go"]
    proxy = work / "proxy" / module / "@v"
    proxy.mkdir(parents=True)
    shutil.copy(files[0], proxy)
    with zipfile.ZipFile(files[0]) as bundle:
        (proxy / "v0.1.0.mod").write_bytes(bundle.read(f"{module}@v0.1.0/go.mod"))
    (proxy / "v0.1.0.info").write_text('{"Version": "v0.1.0"}')
    env = {
        "GOPROXY": f"file://{work / 'proxy'},file://{run(['go', 'env', 'GOMODCACHE'], work).strip()}/cache/download",
        "GOMODCACHE": str(work / "modules"),
        "GOFLAGS": "-mod=mod -modcacherw",
        "GOWORK": "off",
        "GOSUMDB": "off",
    }
    (work / "go.mod").write_text(f"module consumer\n\ngo 1.26\n\nrequire {module} v0.1.0\n")
    (work / "main.go").write_text((HERE / "consumers/main.go").read_text().replace(GO_MODULE, module))
    return run(["go", "run", "."], work, stdin=stdin, env=env)


def rust(work, files, stdin):
    with tarfile.open(files[0]) as archive:
        archive.extractall(work, filter="data")
    crate = files[0].name.removesuffix(".crate")
    for path in (work / crate).rglob("*"):
        path.touch()  # Packaged files carry old times, which would make Cargo reuse an earlier build.
    (work / "src").mkdir()
    shutil.copy(HERE / "consumers/main.rs", work / "src")
    shutil.copy(ROOT / "sdks/rust/Cargo.lock", work)
    (work / "Cargo.toml").write_text(
        '[package]\nname = "consumer"\nversion = "0.0.0"\nedition = "2021"\n\n[dependencies]\n'
        f'unifi-unofficial-sdk = {{ path = "{crate}" }}\nserde_json = "1"\n'
        'reqwest = { version = "0.12", default-features = false, features = ["rustls-tls"] }\n'
        'futures-util = { version = "0.3", default-features = false }\n'
        'tokio = { version = "1", features = ["macros", "rt", "time"] }\n'
    )
    return run(["cargo", "run", "--quiet"], work, stdin=stdin, env=cargo_env())


CLIENTS = {"go": go, "python": python, "python-async": python_async, "rust": rust, "typescript": typescript}


@pytest.fixture(scope="module", params=CLIENTS)
def outcome(request, tmp_path_factory):
    language = request.param.partition("-")[0]
    files = package(ROOT, language, tmp_path_factory.mktemp("dist") / language, version="0.1.0")
    certificate = console_certificate(tmp_path_factory.mktemp("certificate"))
    with socket.create_server(("127.0.0.1", 0)) as listener:
        closed = listener.getsockname()[1]  # Nothing listens here afterwards, so connections are refused.
    with serve() as server, serve(certificate) as console:
        port = console.server_address[1]
        urls = {
            "refused": f"http://127.0.0.1:{closed}",
            "stream-refused": f"http://127.0.0.1:{closed}",
            "certificate": f"https://localhost:{port}",
            "certificate-for-another-name": f"https://127.0.0.1:{port}",
            "replaced-transport-certificate": f"https://localhost:{port}",
            "stream-certificate-for-another-name": f"https://127.0.0.1:{port}",
        }
        url = f"http://127.0.0.1:{server.server_address[1]}"
        # A long timeout, so that a busy machine does not change what the other scenarios observe.
        scenarios = [
            {"name": name, "apiKey": KEY + name, "baseUrl": urls.get(name, url), "timeoutMs": 30_000} | item
            for name, item in SCENARIOS.items()
        ]
        task = {"ca": str(certificate), "scenarios": scenarios}
        output = CLIENTS[request.param](tmp_path_factory.mktemp(language), files, json.dumps(task))
        yield language, json.loads(output), server.requests | console.requests, output


def failure(result):
    return {name: value for name, value in result["error"].items() if name not in ("text", "body")}


def api_failure(kind, status, code=None, trace="trace-1", retry_after=None):
    return {"kind": kind, "status": status, "code": code, "traceId": trace, "retryAfter": retry_after}


def test_pagination(outcome):
    _, results, requests, _ = outcome
    assert results["two-pages"]["ids"] == ["a", "b", "c"]
    assert [request["query"] for request in requests["two-pages"]] == [
        [("pageSize", "2")],
        [("nextToken", "t/2 +&"), ("pageSize", "2")],
    ]
    assert results["empty-page"]["ids"] == []
    assert results["repeated-token"]["ids"] == ["p1", "p2"]
    assert failure(results["repeated-token"]) == {"kind": "pagination"}


def test_errors(outcome):
    _, results, requests, _ = outcome
    assert failure(results["unauthorized"]) == api_failure("authentication", 401, "unauthorized")
    assert failure(results["forbidden"]) == api_failure("permission", 403, "403")
    assert failure(results["missing"]) == api_failure("not_found", 404, "not_found")
    assert failure(results["bad-gateway"]) == api_failure("server", 502, trace=None)
    assert "upstream problem" in results["bad-gateway"]["error"]["body"]
    for name, expected in (("malformed", False), ("web-page", True)):
        assert failure(results[name]) == {"kind": "decode"}, name
        assert ("application is not installed" in results[name]["error"]["text"]) == expected, name
    assert failure(results["redirect"]) == api_failure("api", 302, trace=None)
    for name in ("unauthorized", "forbidden", "missing", "malformed", "web-page", "redirect"):
        assert len(requests[name]) == 1, name


def test_retries(outcome):
    _, results, requests, _ = outcome
    first, second = requests["rate-limited"]
    assert results["rate-limited"]["ids"] == ["a"]
    assert second["time"] - first["time"] >= 1
    assert results["recovers"]["ids"] == ["a"]
    assert len(requests["recovers"]) == 2
    assert failure(results["unavailable"]) == api_failure("server", 503, "unavailable")
    assert failure(results["timeout"]) == {"kind": "timeout"}
    assert failure(results["disconnect"]) == {"kind": "transport"}
    for name in ("unavailable", "bad-gateway", "timeout", "disconnect"):
        assert len(requests[name]) == 3, name


def test_a_retry_policy_with_only_a_count_still_waits(outcome):
    _, _, requests, _ = outcome
    times = [request["time"] for request in requests["only-retries"]]
    assert len(times) == 4
    assert times[-1] - times[0] > 0.02  # Random waits of up to 0.5, 1 and 2 seconds.


def test_long_waits_are_left_to_the_caller(outcome):
    _, results, requests, _ = outcome
    result = failure(results["rate-limited-for-an-hour"])
    assert 3500 < result.pop("retryAfter") <= 3600
    assert result["kind"] == "rate_limit"
    assert len(requests["rate-limited-for-an-hour"]) == 1


def test_writes_are_sent_once(outcome):
    _, results, requests, _ = outcome
    assert "error" not in results["post"]
    (request,) = requests["post"]
    assert request["method"] == "POST"
    assert request["path"] == "/v1/isp-metrics/5m/query"
    assert request["body"] == {"sites": [{"hostId": "h", "siteId": "s"}]}
    assert request["content_type"] == "application/json"
    assert failure(results["post-unavailable"]) == api_failure("server", 503, "unavailable")
    assert len(requests["post-unavailable"]) == 1


def test_requests(outcome):
    language, results, requests, _ = outcome
    assert requests["path"][0]["path"] == "/v1/hosts/a%2Fb%20%C3%BC%3F%23%25:1"
    assert requests["devices"][0]["query"] == [("hostIds[]", "a"), ("hostIds[]", "b&c")]
    assert requests["get"][0]["accept"] == "application/json"
    assert requests["get"][0]["agent"] == f"unifi-unofficial-sdk-{language}/0.1.0"
    assert results["get"]["json"] == {"data": HOST, "httpStatusCode": 200, "traceId": "t"}


def test_streams_reconnect_a_bounded_number_of_times(outcome):
    _, results, requests, _ = outcome
    assert results["stream"]["ids"] == ["add", "add"]
    assert failure(results["stream"]) == {"kind": "transport"}
    assert len(requests["stream"]) == 4  # Two that delivered an event, then the two allowed retries.
    assert requests["stream"][0]["path"] == "/proxy/protect/integration/v1/subscribe/events"
    assert failure(results["stream-unauthorized"]) == api_failure("authentication", 401, "unauthorized")
    assert len(requests["stream-unauthorized"]) == 1


def test_streams_do_not_follow_redirects(outcome):
    """The other address would receive the API key."""
    _, results, requests, _ = outcome
    assert [request["path"] for request in requests["stream-redirect"]] == [
        "/proxy/protect/integration/v1/subscribe/events"
    ]
    assert failure(results["stream-redirect"]) == api_failure("api", 302, trace=None)


def test_an_endless_refusal_of_a_stream_ends_in_time(outcome):
    _, results, requests, _ = outcome
    assert results["stream-endless-refusal"]["error"]["kind"] in ("authentication", "timeout")
    assert all(request["open"] < 5 for request in requests["stream-endless-refusal"])


def test_a_busy_program_does_not_collect_events(outcome):
    """The program handles the first event for a second. Meanwhile the client must stop reading."""
    _, results, requests, _ = outcome
    assert results["stream-flood"]["ids"] == ["add"]
    assert 0 < requests["stream-flood"][0]["sent"] < FLOOD


def test_a_stream_can_be_stopped_while_it_connects(outcome):
    _, results, _, _ = outcome
    assert results["stream-closed"]["ids"] == []
    assert "error" not in results["stream-closed"]


def test_streams_notice_a_lost_console(outcome):
    """Go and Rust switch on TCP keepalive by default, and Python's library sends pings."""
    language, results, _, _ = outcome
    if language == "typescript":
        assert results["stream"]["keepAlive"]


def test_connection_errors_say_why(outcome):
    _, results, _, _ = outcome
    expected = {
        "refused": "refused",
        "stream-refused": "refused",
        "certificate-for-another-name": "certificate",
        "stream-certificate-for-another-name": "certificate",
    }
    for name, reason in expected.items():
        assert failure(results[name]) == {"kind": "transport"}, name
        assert reason in results[name]["error"]["text"].lower(), name


def test_go_programs_may_replace_the_default_transport(outcome):
    """Tracing tools do this. A replaced transport cannot trust another certificate, so then it is not used."""
    language, results, _, _ = outcome
    assert results["replaced-transport"]["ids"] == ["a"]
    assert results["replaced-transport-certificate"]["ids"] == ["a"]
    if language == "go":
        assert (results["replaced-transport"]["traced"], results["replaced-transport-certificate"]["traced"]) == (1, 0)


def test_invalid_input_is_refused_before_sending(outcome):
    _, results, requests, _ = outcome
    names = [
        "stream-cloud",
        "dot-path",
        "empty-id",
        "plain-http",
        "url-with-path",
        "url-with-password",
        "empty-key",
        "broken-key",
    ]
    for name in names:
        assert failure(results[name]) == {"kind": "configuration"}, name
        assert name not in requests
    unreachable = {"certificate-for-another-name", "stream-certificate-for-another-name", "refused", "stream-refused"}
    assert set(requests) == set(SCENARIOS) - {*names, *unreachable}


def test_a_console_certificate_is_trusted_only_for_its_name(outcome):
    """Each program follows docs/certificates.md."""
    _, results, requests, _ = outcome
    assert results["certificate"] | {"debug": ""} == {"ids": ["a"], "debug": ""}
    assert failure(results["certificate-for-another-name"]) == {"kind": "transport"}
    assert "certificate-for-another-name" not in requests


def test_the_api_key_is_never_shown(outcome):
    """Not even if the server repeats it in an error."""
    _, results, _, output = outcome
    for name in ("echoed-key", "stream-echoed-key"):
        assert failure(results[name]) == api_failure("authentication", 401, "unauthorized"), name
        assert "no such key: ***" in results[name]["error"]["text"], name
    assert "no such key: *** ***" in results[ESCAPED]["error"]["text"]
    assert "u002D" not in results[ESCAPED]["error"]["body"]
    for name in ("key-in-status", "stream-key-in-status"):
        assert results[name]["error"]["kind"] == "authentication", name
    assert failure(results["stream-key-in-reason"]) == {"kind": "transport"}
    assert results["get"]["debug"]
    assert KEY not in output
    assert "pass" not in json.dumps(results["url-with-password"])

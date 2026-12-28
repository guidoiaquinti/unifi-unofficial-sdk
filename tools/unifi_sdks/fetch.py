"""Bounded HTTPS downloads from the official documentation host only."""

import http.client
import re
import time
import urllib.error
import urllib.request
from urllib.parse import urlsplit

from .errors import FetchError

ALLOWED_HOSTS = frozenset({"developer.ui.com"})
INDEX_URL = "https://developer.ui.com/llms.txt"
MAX_INDEX_BYTES = 2 * 1024 * 1024
MAX_CONTRACT_BYTES = 20 * 1024 * 1024
TIMEOUT_SECONDS = 30
_PATH = re.compile(r"/[A-Za-z0-9._/-]*")


def check_url(url: str) -> None:
    parts = urlsplit(url)
    if parts.scheme != "https":
        raise FetchError(f"refusing non-HTTPS URL: {url}")
    if parts.hostname not in ALLOWED_HOSTS or parts.netloc != parts.hostname:
        raise FetchError(f"refusing host outside the allowlist: {url}")
    if not _PATH.fullmatch(parts.path) or ".." in parts.path.split("/") or parts.query or parts.fragment:
        raise FetchError(f"refusing unexpected URL path: {url}")


class _CheckedRedirects(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        check_url(newurl)
        return super().redirect_request(req, fp, code, msg, headers, newurl)


def _open(url: str):
    request = urllib.request.Request(url, headers={"User-Agent": "unifi-unofficial-sdk-sync"})  # noqa: S310
    return urllib.request.build_opener(_CheckedRedirects).open(request, timeout=TIMEOUT_SECONDS)


def fetch(url: str, *, max_bytes: int, content_type: str, attempts: int = 4, opener=_open, sleep=time.sleep) -> bytes:
    """Return the body, or raise FetchError. `content_type` is a required prefix such as "text/"."""
    check_url(url)
    problem = "no attempt made"
    for attempt in range(attempts):
        if attempt:
            sleep(min(2 ** (attempt - 1), 8))
        try:
            with opener(url) as response:
                return _read(response, url, max_bytes, content_type)
        except urllib.error.HTTPError as error:
            problem = f"HTTP {error.code}"
            if error.code != 429 and error.code < 500:
                break
        except (urllib.error.URLError, TimeoutError, ConnectionError, http.client.HTTPException) as error:
            problem = f"{type(error).__name__}: {error}"
    raise FetchError(f"could not download {url}: {problem}")


def _read(response, url: str, max_bytes: int, content_type: str) -> bytes:
    actual = (response.headers.get("Content-Type") or "").lower()
    if not actual.startswith(content_type):
        raise FetchError(f"{url} returned content type {actual!r}, expected {content_type!r}")
    body = response.read(max_bytes + 1)
    if len(body) > max_bytes:
        raise FetchError(f"{url} is larger than the {max_bytes} byte limit")
    declared = response.headers.get("Content-Length")
    if declared and not response.headers.get("Content-Encoding") and int(declared) != len(body):
        raise ConnectionError(f"truncated download: {len(body)} of {declared} bytes")
    if not body:
        raise FetchError(f"{url} returned an empty body")
    return body

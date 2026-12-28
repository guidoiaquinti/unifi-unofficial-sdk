from __future__ import annotations

from collections.abc import Callable, Iterator
from typing import Any

from .errors import PaginationError


def iterate_token(fetch: Callable[[Any], Any]) -> Iterator[Any]:
    token: str | None = None
    seen: set[str] = set()
    while True:
        page = fetch(token)
        yield from (item for item in page.data or [] if item is not None)
        token = page.next_token
        if not token:
            return
        if token in seen:
            raise PaginationError("the server returned the same page token twice")
        seen.add(token)


def iterate_offset(fetch: Callable[[Any], Any], total: str | None = None) -> Iterator[Any]:
    offset = 0
    while True:
        page = fetch(offset)
        items = page.data or []
        if items and page.raw.get("offset", offset) != offset:
            raise PaginationError(f"asked for offset {offset} but received offset {page.raw['offset']}")
        yield from (item for item in items if item is not None)
        offset += len(items)
        count = page.raw.get(total) if total else None
        if not items or (count is not None and offset >= count):
            return

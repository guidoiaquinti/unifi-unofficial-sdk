from __future__ import annotations

from collections.abc import AsyncIterator, Awaitable, Callable, Iterator
from typing import Any

from .errors import PaginationError


def iterate_token(fetch: Callable[[Any], Any]) -> Iterator[Any]:
    token: str | None = None
    seen: set[str] = set()
    while True:
        page = fetch(token)
        yield from _items(page)
        token = _next_token(page, seen)
        if not token:
            return


async def iterate_token_async(fetch: Callable[[Any], Awaitable[Any]]) -> AsyncIterator[Any]:
    token: str | None = None
    seen: set[str] = set()
    while True:
        page = await fetch(token)
        for item in _items(page):
            yield item
        token = _next_token(page, seen)
        if not token:
            return


def iterate_offset(fetch: Callable[[Any], Any], total: str | None = None) -> Iterator[Any]:
    offset: int | None = 0
    while offset is not None:
        page = fetch(offset)
        offset = _next_offset(page, offset, total)
        yield from _items(page)


async def iterate_offset_async(fetch: Callable[[Any], Awaitable[Any]], total: str | None = None) -> AsyncIterator[Any]:
    offset: int | None = 0
    while offset is not None:
        page = await fetch(offset)
        offset = _next_offset(page, offset, total)
        for item in _items(page):
            yield item


def _items(page: Any) -> list[Any]:
    return [item for item in page.data or [] if item is not None]


def _next_token(page: Any, seen: set[str]) -> str | None:
    token: str | None = page.next_token
    if token in seen:
        raise PaginationError("the server returned the same page token twice")
    if token:
        seen.add(token)
    return token


def _next_offset(page: Any, offset: int, total: str | None) -> int | None:
    items = page.raw.get("data") or []
    if items and page.raw.get("offset", offset) != offset:
        raise PaginationError(f"asked for offset {offset} but received offset {page.raw['offset']}")
    offset += len(items)
    count = page.raw.get(total) if total else None
    return None if not items or (count is not None and offset >= count) else offset

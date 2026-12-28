"""Typed views over raw JSON. The raw data is kept, so nothing the server sends is ever lost."""

from __future__ import annotations

from collections.abc import Callable, Mapping
from enum import Enum
from typing import Any, Final, Self, TypeVar

T = TypeVar("T")
E = TypeVar("E", bound=Enum)


class Unset:
    """Marks an argument that was not given, which is different from None (JSON null)."""

    def __repr__(self) -> str:
        return "UNSET"


UNSET: Final = Unset()


def to_raw(value: Any) -> Any:
    if isinstance(value, Model):
        return value.raw
    if isinstance(value, Enum):
        return value.value
    if isinstance(value, Mapping):
        return {key: to_raw(item) for key, item in value.items()}
    if isinstance(value, (list, tuple)):
        return [to_raw(item) for item in value]
    return value


class Model:
    """Base class for API objects. `raw` holds the exact JSON, including fields this SDK does not know."""

    __slots__ = ("_raw",)
    _raw: dict[str, Any]

    def __init__(self, values: Mapping[str, Any] | None = None) -> None:
        self._raw = {key: to_raw(value) for key, value in (values or {}).items() if value is not UNSET}

    @classmethod
    def from_raw(cls, raw: Any) -> Self:
        model = cls.__new__(cls)
        model._raw = raw if isinstance(raw, dict) else {}
        return model

    @property
    def raw(self) -> dict[str, Any]:
        return self._raw

    def _optional(self, key: str, decode: Callable[[Any], Any] | None = None) -> Any:
        value = self._raw.get(key)
        return value if value is None or decode is None else decode(value)

    def _required(self, key: str, decode: Callable[[Any], Any] | None = None) -> Any:
        if key not in self._raw:
            raise AttributeError(f"{type(self).__name__}: the server did not send the documented field {key!r}")
        return self._optional(key, decode)

    def __eq__(self, other: object) -> bool:
        return type(self) is type(other) and self._raw == other._raw  # type: ignore[attr-defined]

    __hash__ = None  # type: ignore[assignment]

    def __repr__(self) -> str:
        return f"{type(self).__name__}({self._raw!r})"


class UnknownVariant(Model):
    """A union value whose type is newer than this SDK. Read it through `raw`."""

    __slots__ = ()


def list_of(decode: Callable[[Any], T]) -> Callable[[Any], list[T]]:
    return lambda raw: [item if item is None else decode(item) for item in raw]


def map_of(decode: Callable[[Any], T]) -> Callable[[Any], dict[str, T]]:
    return lambda raw: {key: item if item is None else decode(item) for key, item in raw.items()}


def open_enum(kind: type[E]) -> Callable[[Any], E | str]:
    def decode(raw: Any) -> E | str:
        try:
            return kind(raw)
        except ValueError:
            return raw

    return decode


def decode_variant(raw: Any, tag: str, variants: Mapping[str, type[Model]]) -> Any:
    value = raw.get(tag) if isinstance(raw, dict) else None
    return variants.get(value, UnknownVariant).from_raw(raw) if isinstance(value, str) else UnknownVariant.from_raw(raw)

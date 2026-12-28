"""Turn untrusted upstream names into safe identifiers. Every generated name passes through here."""

import hashlib
import re

from .errors import NormalizeError

_WORD = re.compile(r"[A-Z]+(?=[A-Z][a-z])|[A-Z]?[a-z]+\d*|[A-Z]+\d*|\d+[a-z]*")
_BRANDS = (("IPv", "Ipv"), ("WiFi", "Wifi"), ("UniFi", "Unifi"), ("IDs", "Ids"), ("VPNs", "Vpns"))
_SYMBOLS = {"+": "plus", "-": "minus", "": "empty", "*": "any"}


def words(text: str) -> tuple[str, ...]:
    """Split a name into lowercase ASCII words. Fails instead of guessing when nothing usable is left."""
    if text in _SYMBOLS:
        return (_SYMBOLS[text],)
    for brand, plain in _BRANDS:
        text = text.replace(brand, plain)
    found = tuple(word.lower() for part in re.split(r"[^A-Za-z0-9]+", text) for word in _WORD.findall(part))
    if not found:
        raise NormalizeError(f"cannot derive an identifier from {text!r}")
    return found if not found[0][0].isdigit() else ("n" + found[0], *found[1:])


def pascal(text: str) -> str:
    return "".join(word.capitalize() for word in words(text))


def camel(text: str) -> str:
    first, *rest = words(text)
    return first + "".join(word.capitalize() for word in rest)


def snake(text: str) -> str:
    return "_".join(words(text))


def singular(word: str) -> str:
    if word in ("settings", "statistics", "status", "wireless"):
        return word
    if word.endswith("ies") and len(word) > 4:
        return word[:-3] + "y"
    if word.endswith(("sses", "xes", "ches", "shes")):
        return word[:-2]
    if word.endswith("s") and not word.endswith(("ss", "us", "is")):
        return word[:-1]
    return word


def unique(values: list[str], convert) -> dict[str, str]:
    """Name each value. Colliding names get a suffix from the value itself, so adding a value never renames others."""
    names = {value: convert(value) for value in values}
    counts: dict[str, int] = {}
    for name in names.values():
        counts[name] = counts.get(name, 0) + 1
    return {
        value: name if counts[name] == 1 else f"{name}X{hashlib.sha256(value.encode()).hexdigest()[:4]}"
        for value, name in names.items()
    }

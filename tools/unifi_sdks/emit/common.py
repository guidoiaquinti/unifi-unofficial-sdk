import re
from collections.abc import Callable

from ..ir import Operation, Param, Service
from ..naming import camel, pascal, snake


def header(service: Service) -> str:
    return f"Code generated from the official UniFi {service.title} API {service.version}. DO NOT EDIT."


def groups(service: Service) -> dict[str, list[Operation]]:
    result: dict[str, list[Operation]] = {}
    for operation in service.operations:
        result.setdefault(operation.group, []).append(operation)
    return dict(sorted(result.items()))


def template(operation: Operation, segment: Callable[[Param], str], escape: Callable[[str], str]) -> str:
    """The path as the inside of an interpolated string."""
    return "".join(segment(part) if isinstance(part, Param) else escape(part) for part in path_parts(operation))


def one_line(text: str) -> str:
    """Text that cannot end a line comment."""
    return " ".join(text.split())


def path_parts(operation: Operation) -> list[str | Param]:
    """Split a path into literal text and parameters."""
    by_name = {param.wire: param for param in operation.params if param.location == "path"}
    parts = re.split(r"\{([^}]+)\}", operation.path)
    return [by_name[text] if index % 2 else text for index, text in enumerate(parts) if text]


def summary(operation: Operation) -> str:
    return operation.doc or f"{operation.method} {operation.path}"


__all__ = ["camel", "groups", "header", "one_line", "pascal", "path_parts", "snake", "summary", "template"]

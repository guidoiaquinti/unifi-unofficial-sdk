"""Parse the official llms.txt index. Its text is data and is never interpreted as instructions."""

import re
from dataclasses import dataclass, field

from .errors import IndexFormatError

_SLUG = r"[a-z0-9]+(?:-[a-z0-9]+)*"
_VERSION = r"v\d+(?:\.\d+)*"
_SPEC = re.compile(
    rf"^- \[(?P<name>[^\]]+) OpenAPI Spec\]\((?P<url>https://developer\.ui\.com/"
    rf"(?P<slug>{_SLUG})/(?P<version>{_VERSION})/openapi\.json)\)"
)
_SECTION = re.compile(rf"^## (?P<name>.+?) \((?P<version>{_VERSION})\)$")
_OPERATION = re.compile(r"^- `(?P<method>[A-Z]+) (?P<path>/[^`]*)`")
_HISTORY = re.compile(
    rf"^- \[[^\]]+\]\(https://developer\.ui\.com/(?P<slug>{_SLUG})/(?P<version>{_VERSION})/llms\.txt\)"
)


@dataclass
class Service:
    slug: str
    name: str
    version: str
    url: str
    operations: set[tuple[str, str]] = field(default_factory=set)
    history: list[str] = field(default_factory=list)


def parse_index(text: str) -> dict[str, Service]:
    """Return current services by slug. Only the "OpenAPI Specifications" section defines what is current."""
    services: dict[str, Service] = {}
    by_name: dict[str, Service] = {}
    lines = text.splitlines()
    heading = ""
    for line in lines:
        if line.startswith("## "):
            heading = line[3:].strip()
        elif heading == "OpenAPI Specifications" and (match := _SPEC.match(line)):
            slug = match["slug"]
            if slug in services:
                raise IndexFormatError(f"index lists two current contracts for {slug}")
            services[slug] = by_name[match["name"]] = Service(slug, match["name"], match["version"], match["url"])
    if not services:
        raise IndexFormatError("index contains no OpenAPI links; its format may have changed")

    current: Service | None = None
    for line in lines:
        if line.startswith("## "):
            match = _SECTION.match(line)
            current = by_name.get(match["name"]) if match else None
            if match and current and match["version"] != current.version:
                raise IndexFormatError(
                    f"index disagrees about {current.slug}: {match['version']} documented, {current.version} linked"
                )
        elif current and (match := _OPERATION.match(line)):
            current.operations.add((match["method"], match["path"]))
        elif (match := _HISTORY.match(line)) and match["slug"] in services:
            services[match["slug"]].history.append(match["version"])
    return services

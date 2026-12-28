"""Compare the live index with the lock, and deliberately move the lock forward."""

from pathlib import Path

from .config import LANGUAGES, load_services
from .contract import Contract, parse_contract
from .errors import FetchError, IndexFormatError, LockError
from .fetch import INDEX_URL, MAX_CONTRACT_BYTES, MAX_INDEX_BYTES, fetch
from .index import Service, parse_index
from .lock import Lock


def read_index() -> dict[str, Service]:
    body = fetch(INDEX_URL, max_bytes=MAX_INDEX_BYTES, content_type="text/")
    try:
        return parse_index(body.decode("utf-8"))
    except UnicodeDecodeError:
        raise IndexFormatError("the index is not valid UTF-8") from None


def read_contract(service: Service) -> Contract:
    body = fetch(service.url, max_bytes=MAX_CONTRACT_BYTES, content_type="application/json")
    return parse_contract(service.slug, body)


def describe_change(lock: Lock, contract: Contract, url_version: str, language: str) -> str:
    digest = lock.targets.get(contract.service, {}).get(language)
    if digest is None:
        return "new"
    old = lock.contracts[digest]
    if old.raw_sha256 == contract.raw_sha256:
        return "unchanged"
    if old.semantic_sha256 == contract.semantic_sha256:
        return "only the formatting or the version number changed"
    return f"changed without a new version ({url_version})" if old.url_version == url_version else "new version"


def discover(root: Path) -> tuple[list[str], bool]:
    """Report every difference from the lock. Nothing is written."""
    services, lock, lines, changed = read_index(), Lock(root), [], False
    configured = load_services(root)
    for slug in sorted(services):
        if slug not in configured:
            lines.append(
                f"{slug}: new service in the index at {services[slug].version}; onboarding is a manual decision"
            )
            continue
        contract = read_contract(services[slug])
        states = {describe_change(lock, contract, services[slug].version, language) for language in LANGUAGES}
        changed |= states != {"unchanged"}
        lines.append(f"{slug}: {services[slug].version}, {', '.join(sorted(states))}")
    for slug in sorted((set(configured) | set(lock.targets)) - set(services)):
        lines.append(f"{slug}: missing from the index; keeping the last good contract")
        changed = True
    return lines, changed


def sync(root: Path, only: str | None, languages: list[str]) -> list[str]:
    services, lock = read_index(), Lock(root)
    if gone := lock.missing_services(set(services)):
        raise LockError(f"the index no longer lists {gone}; the lock was not changed")
    wanted = [only] if only else sorted(set(load_services(root)) & set(services))
    lines = []
    for slug in wanted:
        if slug not in services:
            raise FetchError(f"{slug} is not in the official index")
        contract = read_contract(services[slug])
        state = describe_change(lock, contract, services[slug].version, languages[0])
        lock.add(contract, url_version=services[slug].version, source_url=services[slug].url, languages=languages)
        lines.append(f"{slug}: locked {services[slug].version} ({state})")
    lock.save()
    return lines


def restore(root: Path) -> list[str]:
    """Download contracts that are locked but not stored here, and accept only the locked bytes."""
    lock, lines = Lock(root), []
    for digest, entry in sorted(lock.contracts.items(), key=lambda item: item[1].service):
        if lock.raw_path(entry.service, digest).exists():
            continue
        body = fetch(entry.source_url, max_bytes=MAX_CONTRACT_BYTES, content_type="application/json")
        contract = parse_contract(entry.service, body)
        if contract.raw_sha256 != digest:
            raise LockError(
                f"{entry.service}: {entry.source_url} no longer serves the locked contract {digest}. "
                f"Restore specs/raw from a backup, or run: make sync SERVICE={entry.service}"
            )
        lock.add(contract, url_version=entry.url_version, source_url=entry.source_url, languages=[])
        lines.append(f"{entry.service}: restored {entry.url_version}")
    return lines or ["every locked contract is already stored"]


class Official:
    """The live index and contracts."""

    def index(self) -> dict[str, Service]:
        return read_index()

    def contract(self, service: Service) -> Contract:
        return read_contract(service)


class Fixture:
    """An index and contracts in a directory that mirrors the official layout, for tests and simulations."""

    def __init__(self, root: Path):
        self.root = root

    def index(self) -> dict[str, Service]:
        return parse_index((self.root / "llms.txt").read_text())

    def contract(self, service: Service) -> Contract:
        return parse_contract(service.slug, (self.root / service.url.split("/", 3)[3]).read_bytes())

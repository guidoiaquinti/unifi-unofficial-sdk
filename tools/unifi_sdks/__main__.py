"""Command line entry point: python -m unifi_sdks <command>."""

import argparse
import json
import os
import shutil
import sys
from pathlib import Path

from . import (
    audit,
    coverage,
    footprint,
    generate,
    health,
    launch,
    outbox,
    package,
    placeholder,
    release,
    simulate,
    sync,
    update,
)
from .config import LANGUAGES, ROOT, load_policy
from .errors import ToolError
from .forge import GitHubForge
from .registries import Registries
from .state import State, now

BUILD = ROOT / "build"


def parse(argv: list[str] | None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(prog="unifi_sdks")
    commands = parser.add_subparsers(dest="command", required=True)

    def add(name: str, text: str, *options: str) -> argparse.ArgumentParser:
        command = commands.add_parser(name, help=text, description=text)
        if "service" in options:
            command.add_argument("--service")
        if "language" in options:
            command.add_argument("--language", choices=LANGUAGES)
        if "state" in options:
            command.add_argument("--state", type=Path, default=BUILD / "state", help="copy of the state branch")
        return command

    add("discover", "Report differences between the live index and the lock.")
    add("restore", "Download locked contracts that are missing locally.")
    add("sync", "Lock the current official contracts.", "service", "language")
    add("generate", "Regenerate clients from the locked contracts.", "service", "language")
    add("package", "Build the publishable files into dist/.", "language").add_argument("--version", default="0.0.0")
    add("coverage", "Write the compatibility report.")
    add("footprint", "Measure package size, import time and code per service.")
    add("audit", "Measure the locked contracts as JSON.").add_argument("--offline", action="store_true")
    add("simulate", "Run the whole loop on fixtures and local registries.").add_argument(
        "--part", choices=simulate.PARTS, required=True
    )
    command = add("launch-check", "Report which owner setup steps remain.", "state")
    command.add_argument("--offline", action="store_true")
    add("placeholders", "Write the empty packages that the owner uploads once, before the first release.")
    # Steps of the workflows, in order. Only those marked with [credentials] write to GitHub or a registry.
    add("state-open", "Download the state branch.", "state")
    add("update", "Evaluate changed contracts and write proposals to build/update.", "state")
    add("propose", "[credentials] Open pull requests and issues from build/update.", "state")
    command = add("release-prepare", "Build every release that is due into build/release.", "state")
    command.add_argument("--first", action="store_true", help="allow the first release of a package")
    command.add_argument(
        "--again", choices=["none", *LANGUAGES, "all"], default="none", help="release a package even if nothing changed"
    )
    command = add("release-publish", "[credentials] Record and upload what release-prepare built.", "state")
    command.add_argument("--first", action="store_true", help="the owner started a first release")
    command.add_argument(
        "--again", choices=["none", *LANGUAGES, "all"], default="none", help="the same as in release-prepare"
    )
    add("release-verify", "Install new releases from their registries.", "state")
    add("release-report", "[credentials] Record the verification results.", "state")
    add("release-clear", "[credentials] Stop a failed verification from blocking releases.", "state").add_argument(
        "language", choices=LANGUAGES
    )
    add("health", "[credentials] Report stalled automation and keep its schedules alive.", "state")
    return parser.parse_args(argv)


def switch(name: str) -> str:
    """A repository switch. Anything but "on" is off."""
    return "on" if os.environ.get(name) == "on" else "off"


def requested(again: str) -> tuple[str, ...]:
    return {"none": (), "all": LANGUAGES}.get(again, (again,))


def current_state(forge: GitHubForge) -> State:
    """The state branch as it is now. Steps with credentials never take it from an earlier job, because that job ran
    project code, and because somebody may repeat an old run."""
    target = BUILD / "current-state"
    shutil.rmtree(target, ignore_errors=True)
    forge.open_state(target)
    return State.load(target)


def execute(args: argparse.Namespace) -> list[str]:
    languages = [args.language] if getattr(args, "language", None) else list(LANGUAGES)
    forge = GitHubForge(ROOT)
    match args.command:
        case "discover":
            return sync.discover(ROOT)[0]
        case "restore":
            return sync.restore(ROOT)
        case "sync":
            return sync.sync(ROOT, args.service, languages)
        case "generate":
            return generate.generate_all(ROOT, args.service, args.language)
        case "package":
            built = {x: package.package(ROOT, x, ROOT / "dist" / x, version=args.version) for x in languages}
            return [package.describe(language, files) for language, files in built.items()]
        case "coverage":
            return coverage.write(ROOT)
        case "footprint":
            return footprint.report(ROOT)
        case "audit":
            return [audit.to_json(audit.audit_all(ROOT, None if args.offline else sync.read_index())).rstrip()]
        case "simulate":
            simulate.simulate(ROOT, BUILD / "simulation", args.part)
            return []
        case "launch-check":
            return launch.check(ROOT, State.load(args.state), online=not args.offline)
        case "placeholders":
            return placeholder.write(ROOT, BUILD / "placeholders")
        case "state-open":
            if not launch.origin(ROOT):
                return ["this checkout has no remote, so there is no state yet"]
            forge.open_state(args.state)
            return [f"state is in {args.state}"]
        case "update":
            return update.update(ROOT, State.load(args.state), sync.Official(), BUILD / "update", now()).lines
        case "propose":
            automatic, results = switch("AUTO_MERGE") == "on", outbox.Outbox.load(BUILD / "update")
            results.check_age(now())
            forge.save_state(args.state, "Update candidates", "candidates")
            done = outbox.send(results, forge, auto_merge=automatic)
            return [*done, *outbox.merge_dependencies(forge, auto_merge=automatic)]
        case "release-prepare":
            state, out = State.load(args.state), BUILD / "release"
            options = {"first": args.first, "again": requested(args.again), "gate": release.run_tests}
            plans = release.prepare(ROOT, state, forge, out, now(), **options)
            return [plan.line() for plan in plans]
        case "release-publish":
            # The owner starts the first release and `again` by hand, also while publishing is switched off.
            state, again = current_state(forge), requested(args.again)
            languages = release.selection(state, first=args.first, again=again)
            allowed = "on" if args.first or again else switch("PUBLISH")
            at, out = Registries(), BUILD / "release"
            options = {"switch": allowed, "languages": languages, "started": now()}
            return release.publish(ROOT, state, forge, out, at, **options)
        case "release-verify":
            verified = release.verify(State.load(args.state), Registries(), attempts=8)
            (BUILD / "verified.json").write_text(json.dumps(verified, indent=2) + "\n")
            return [f"{language}: {error or 'verified'}" for language, error in verified.items()]
        case "release-report":
            verified = json.loads((BUILD / "verified.json").read_text())
            return release.report(current_state(forge), forge, verified)
        case "release-clear":
            return [release.clear(current_state(forge), forge, args.language)]
        case "health":
            state, at = State.load(args.state), now()
            problems = health.check(forge, state, at, publishing=switch("PUBLISH") == "on")
            kept = health.keep_alive(forge, state, at, "main")
            return [*kept, *forge.sync_issues("health/", problems)]
    raise ToolError(f"unknown command {args.command}")


def main(argv: list[str] | None = None) -> int:
    args = parse(argv)
    try:
        BUILD.mkdir(exist_ok=True)
        load_policy(ROOT)
        print("\n".join(execute(args) or ["nothing to do"]))
    except ToolError as error:
        print(f"error: {error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())

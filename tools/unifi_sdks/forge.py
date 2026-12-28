"""Branches, tags, pull requests, issues and release files.

`Forge` does everything git can do. `LocalForge` keeps the rest in a directory, for tests and simulations.
`GitHubForge` uses the `gh` command. Commits are built directly in git's object store, so the working tree
is never touched and generated code is never run.
"""

import json
import os
import re
import shutil
import subprocess
import tempfile
from collections.abc import Callable
from dataclasses import asdict, dataclass
from pathlib import Path

from .errors import ToolError

LABEL = "automation"
STATE_BRANCH = "automation-state"
PUSH_ATTEMPTS = 3  # another workflow may push to the state branch at the same moment
IDENTITY = {
    "GIT_AUTHOR_NAME": "unifi-unofficial-sdk automation",
    "GIT_AUTHOR_EMAIL": "automation@unifi-unofficial-sdk.invalid",
    "GIT_COMMITTER_NAME": "unifi-unofficial-sdk automation",
    "GIT_COMMITTER_EMAIL": "automation@unifi-unofficial-sdk.invalid",
}


@dataclass
class Issue:
    number: int
    key: str
    title: str
    body: str


@dataclass
class PullRequest:
    number: int
    branch: str
    title: str
    body: str
    commit: str
    auto_merge: bool = False
    created: str = ""
    files: tuple[str, ...] = ()


def clip(text: str, limit: int = 60_000) -> str:
    """GitHub refuses longer texts: 65,536 characters for issues and pull requests, 125,000 for releases."""
    if len(text) <= limit:
        return text
    return text[:limit].rsplit("\n", 1)[0] + "\n\nThe rest was cut, because GitHub limits the length."


def marker(key: str) -> str:
    return f"<!-- unifi-unofficial-sdk: {key} -->"


def key_of(body: str) -> str | None:
    """The key at the very end of a body. Text above it can come from upstream and is never trusted."""
    match = re.search(r"<!-- unifi-unofficial-sdk: ([a-z0-9/-]+) -->\s*\Z", body)
    return match[1] if match else None


class Forge:
    """Shared git operations. `remote` is where branches and tags go."""

    remote = "origin"

    def __init__(self, root: Path):
        self.root = root

    def git(self, *args: str, data: bytes | None = None, env: dict[str, str] | None = None) -> str:
        command = ["git", *args]
        result = subprocess.run(  # noqa: S603
            command, cwd=self.root, input=data, capture_output=True, env=os.environ | IDENTITY | (env or {})
        )
        if result.returncode:
            raise ToolError(f"{' '.join(command[:3])} failed: {result.stderr.decode()[-1500:]}")
        return result.stdout.decode().strip()

    def head(self) -> str:
        return self.git("rev-parse", "HEAD")

    def find(self, ref: str) -> str | None:
        """The commit a remote branch or tag points to, after fetching it."""
        listed = self.git("ls-remote", self.remote, ref)
        if not listed:
            return None
        commit = listed.split()[0]
        self.git("fetch", "--quiet", "--no-tags", self.remote, commit)
        return commit

    def push(self, commit: str, ref: str, *, force: bool = False) -> None:
        self.git("push", "--quiet", self.remote, f"{'+' if force else ''}{commit}:{ref}")

    def contains(self, newer: str, older: str) -> bool:
        """Whether `older` is `newer` or one of its ancestors."""
        return self.git("merge-base", newer, older) == self.git("rev-parse", older)

    def same(self, one: str, two: str, *paths: str) -> bool:
        """Whether two commits have the same files at these paths."""
        return not self.git("diff", "--name-only", one, two, "--", *paths)

    def tree(self, commit: str) -> str:
        return self.git("rev-parse", f"{commit}^{{tree}}")

    def commit(
        self, base: str | None, files: dict[str, bytes | None], message: str, *, clear: tuple[str, ...] = ()
    ) -> str:
        """Create a commit on top of `base`. None deletes a file. `clear` empties directories first."""
        with tempfile.TemporaryDirectory() as directory:
            env = {"GIT_INDEX_FILE": str(Path(directory) / "index")}
            self.git("read-tree", base or "--empty", env=env)
            if clear:
                self.git("rm", "-r", "--quiet", "--cached", "--ignore-unmatch", "--", *clear, env=env)
            for path, content in files.items():
                if content is None:
                    self.git("update-index", "--force-remove", "--", path, env=env)
                else:
                    blob = self.git("hash-object", "-w", "--stdin", data=content)
                    self.git("update-index", "--add", "--cacheinfo", f"100644,{blob},{path}", env=env)
            tree = self.git("write-tree", env=env)
        parent = ["-p", base] if base else []
        return self.git("commit-tree", tree, *parent, "-F", "-", data=message.encode())

    def committable(self, paths: list[str]) -> list[str]:
        """Drop paths that .gitignore excludes. Before redistribution is settled, that is everything derived
        from a contract."""
        if not paths:
            return []
        command = ["git", "check-ignore", "--no-index", "--stdin", "-z"]
        result = subprocess.run(command, cwd=self.root, input="\0".join(paths).encode(), capture_output=True)  # noqa: S603
        if result.returncode not in (0, 1):
            raise ToolError(f"git check-ignore failed: {result.stderr.decode()}")
        ignored = set(result.stdout.decode().split("\0"))
        return [path for path in paths if path not in ignored]

    # State

    def open_state(self, target: Path) -> None:
        """Write the files of the state branch into an empty directory."""
        target.mkdir(parents=True, exist_ok=True)
        if commit := self.find(f"refs/heads/{STATE_BRANCH}"):
            for name in filter(None, self.git("ls-tree", "-r", "--name-only", "-z", commit).split("\0")):
                path = target / name
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text(self.git("show", f"{commit}:{name}") + "\n")

    def save_state(self, source: Path, message: str, owned: str) -> bool:
        """Commit the state files whose names start with `owned`. Return False if nothing changed.

        Each workflow owns different files, so two that run at the same time cannot undo each other.
        """
        names = [path.relative_to(source).as_posix() for path in sorted(source.rglob("*.json"))]
        files = {name: (source / name).read_bytes() for name in names if name.startswith(owned)}
        if not files:
            return False
        for attempt in range(PUSH_ATTEMPTS):
            base = self.find(f"refs/heads/{STATE_BRANCH}")
            commit = self.commit(base, files, message)
            if base and self.tree(base) == self.tree(commit):
                return False
            try:
                self.push(commit, f"refs/heads/{STATE_BRANCH}")
                return True
            except ToolError:
                if attempt == PUSH_ATTEMPTS - 1:
                    raise
        return False

    # Tags

    def tag(self, name: str, commit: str) -> bool:
        """Create a tag once. Return False if it already exists with the same files."""
        existing = self.find(f"refs/tags/{name}")
        if existing is None:
            self.push(commit, f"refs/tags/{name}")
            return True
        if self.tree(existing) != self.tree(commit):
            raise ToolError(f"tag {name} already exists with different content; published versions never change")
        return False

    # Pull requests

    def propose(
        self, branch: str, files: dict[str, bytes | None], title: str, body: str, *, clear: tuple[str, ...], auto: bool
    ) -> str:
        """Open or refresh one pull request against the checked-out commit. Return what happened."""
        kept = set(self.committable(list(files)))
        files = {path: content for path, content in files.items() if path in kept}
        base = self.head()
        commit = self.commit(base, files, title, clear=clear)
        current, request = self.find(f"refs/heads/{branch}"), self.pull_request(branch)
        if self.tree(commit) == self.tree(base):
            return "nothing to change"
        same = current and self.tree(current) == self.tree(commit) and self.git("rev-parse", f"{current}^") == base
        if same:
            commit = current
        else:
            self.push(commit, f"refs/heads/{branch}", force=True)
        if request is None:
            request = self.open_pull_request(branch, title, body, commit)
            result = "opened"
        elif same and (request.title, request.body.strip()) == (title, clip(body).strip()):
            result = "unchanged"
        else:
            self.edit_pull_request(request, title, body, commit)
            result = "refreshed"
        if auto != request.auto_merge:
            self.set_auto_merge(request, commit, auto)
        return result

    def dependency_requests(self) -> list[PullRequest]:
        """Open pull requests of the dependency bot."""
        return []

    def age(self, ref: str) -> int:
        """The time of the newest commit of a remote branch, in seconds since 1970."""
        commit = self.find(f"refs/heads/{ref}")
        return int(self.git("show", "--no-patch", "--format=%ct", commit)) if commit else 0

    # Issues

    def sync_issues(
        self, scope: str, problems: dict[str, tuple[str, str]], *, known: Callable[[str], bool] = lambda key: True
    ) -> list[str]:
        """Keep exactly one open issue for each problem whose key starts with `scope`. An issue is closed only if
        this run knows about its key, so a run that could not look does not report success."""
        done, existing = [], {issue.key: issue for issue in self.issues() if issue.key.startswith(scope)}
        for key, (title, text) in problems.items():
            body = f"{clip(text.strip())}\n\n{marker(key)}\n"
            if key not in existing:
                self.open_issue(key, title, body)
                done.append(f"opened issue: {title}")
            elif (existing[key].title, existing[key].body.strip()) != (title, body.strip()):
                self.edit_issue(existing[key], title, body)
                done.append(f"updated issue: {title}")
        for key, issue in existing.items():
            if key not in problems and known(key):
                self.close_issue(issue, "This is no longer happening, so the automation closed the issue.")
                done.append(f"closed issue: {issue.title}")
        return done


class LocalForge(Forge):
    """Pull requests, issues and release files in a directory. The repository is its own remote."""

    remote = "."

    def __init__(self, root: Path, store: Path):
        super().__init__(root)
        self.store = store
        self.path = store / "forge.json"
        store.mkdir(parents=True, exist_ok=True)
        self.data = json.loads(self.path.read_text()) if self.path.exists() else {"next": 1, "issues": [], "pulls": []}

    def save(self) -> None:
        self.path.write_text(json.dumps(self.data, indent=2) + "\n")

    def number(self) -> int:
        self.data["next"] += 1
        return self.data["next"] - 1

    def issues(self) -> list[Issue]:
        return [Issue(**item) for item in self.data["issues"]]

    def open_issue(self, key: str, title: str, body: str) -> None:
        self.data["issues"].append(asdict(Issue(self.number(), key, title, body)))
        self.save()

    def edit_issue(self, issue: Issue, title: str, body: str) -> None:
        for item in self.data["issues"]:
            if item["number"] == issue.number:
                item |= {"title": title, "body": body}
        self.save()

    def close_issue(self, issue: Issue, comment: str) -> None:
        self.data["issues"] = [item for item in self.data["issues"] if item["number"] != issue.number]
        self.save()

    def pull_requests(self) -> list[PullRequest]:
        return [PullRequest(**item) for item in self.data["pulls"]]

    def pull_request(self, branch: str) -> PullRequest | None:
        return next((item for item in self.pull_requests() if item.branch == branch), None)

    def open_pull_request(self, branch: str, title: str, body: str, commit: str) -> PullRequest:
        request = PullRequest(self.number(), branch, title, body, commit)
        self.data["pulls"].append(asdict(request))
        self.save()
        return request

    def _change(self, request: PullRequest, **values) -> None:
        for item in self.data["pulls"]:
            if item["number"] == request.number:
                item |= values
        self.save()

    def edit_pull_request(self, request: PullRequest, title: str, body: str, commit: str) -> None:
        self._change(request, title=title, body=body, commit=commit)

    def set_auto_merge(self, request: PullRequest, commit: str, enabled: bool) -> None:
        self._change(request, auto_merge=enabled)

    def close_pull_request(self, request: PullRequest, comment: str) -> None:
        self.data["pulls"] = [item for item in self.data["pulls"] if item["number"] != request.number]
        self.save()
        self.git("branch", "-D", request.branch)

    def merge(self) -> list[str]:
        """Do what GitHub does once every required check has passed: squash the requests that may merge."""
        merged = []
        for request in self.pull_requests():
            if request.auto_merge:
                self.git("merge", "--quiet", "--squash", request.branch)
                self.git("commit", "--quiet", "-m", request.title)
                self.close_pull_request(request, "merged")
                merged.append(request.title)
        return merged

    def store_files(self, tag: str, title: str, files: list[Path]) -> None:
        target = self.store / "releases" / tag
        shutil.rmtree(target, ignore_errors=True)
        target.mkdir(parents=True)
        for file in files:
            shutil.copy(file, target)

    def load_files(self, tag: str, target: Path) -> list[Path]:
        source = self.store / "releases" / tag
        return sorted(Path(shutil.copy(file, target)) for file in source.iterdir()) if source.exists() else []

    def finish_release(self, tag: str, notes: str) -> None:
        (self.store / "releases" / f"{tag.replace('/', '-')}.md").write_text(notes)


class GitHubForge(Forge):
    """The same operations through `gh`, which reads its token from GH_TOKEN."""

    def gh(self, *args: str, data: str | None = None) -> str:
        result = subprocess.run(["gh", *args], cwd=self.root, input=data, capture_output=True, text=True)  # noqa: S603, S607
        if result.returncode:
            raise ToolError(f"gh {' '.join(args[:2])} failed: {result.stderr[-1500:]}")
        return result.stdout

    def issues(self) -> list[Issue]:
        listed = self.gh("issue", "list", "--label", LABEL, "--limit", "500", "--json", "number,title,body")
        found = [(item, key_of(item["body"])) for item in json.loads(listed)]
        return [Issue(item["number"], key, item["title"], item["body"]) for item, key in found if key]

    def open_issue(self, key: str, title: str, body: str) -> None:
        self.gh("label", "create", LABEL, "--force", "--description", "Opened and closed by the automation")
        self.gh("issue", "create", "--title", title, "--label", LABEL, "--body-file", "-", data=body)

    def edit_issue(self, issue: Issue, title: str, body: str) -> None:
        self.gh("issue", "edit", str(issue.number), "--title", title, "--body-file", "-", data=body)

    def close_issue(self, issue: Issue, comment: str) -> None:
        self.gh("issue", "close", str(issue.number), "--comment", comment)

    def pull_requests(self) -> list[PullRequest]:
        return self._requests()

    def dependency_requests(self) -> list[PullRequest]:
        return self._requests("--author", "app/dependabot")

    def _requests(self, *options: str) -> list[PullRequest]:
        fields = "number,headRefName,title,body,headRefOid,autoMergeRequest,isCrossRepository,createdAt,files"
        # Anybody can open pull requests, so the limit has to be higher than what could hide our own.
        listed = json.loads(self.gh("pr", "list", "--limit", "1000", "--json", fields, *options))
        return [
            PullRequest(
                item["number"],
                item["headRefName"],
                item["title"],
                item["body"],
                item["headRefOid"],
                item["autoMergeRequest"] is not None,
                item["createdAt"],
                tuple(file["path"] for file in item["files"]),
            )
            for item in listed
            if not item["isCrossRepository"]  # a fork may use the same branch name
        ]

    def pull_request(self, branch: str) -> PullRequest | None:
        return next((item for item in self.pull_requests() if item.branch == branch), None)

    def open_pull_request(self, branch: str, title: str, body: str, commit: str) -> PullRequest:
        self.gh("pr", "create", "--head", branch, "--title", title, "--body-file", "-", data=clip(body))
        request = self.pull_request(branch)
        if request is None:
            raise ToolError(f"the pull request for {branch} was created but cannot be found")
        return request

    def edit_pull_request(self, request: PullRequest, title: str, body: str, commit: str) -> None:
        self.gh("pr", "edit", str(request.number), "--title", title, "--body-file", "-", data=clip(body))

    def set_auto_merge(self, request: PullRequest, commit: str, enabled: bool) -> None:
        options = ["--auto", "--squash", "--match-head-commit", commit] if enabled else ["--disable-auto"]
        self.gh("pr", "merge", str(request.number), *options)

    def close_pull_request(self, request: PullRequest, comment: str) -> None:
        self.gh("pr", "close", str(request.number), "--delete-branch", "--comment", comment)

    def store_files(self, tag: str, title: str, files: list[Path]) -> None:
        """Keep the files in a draft release, which only maintainers can see until it is finished. An older draft
        is replaced: it comes from a run that stopped before it recorded the version, so nothing used it."""
        listed = json.loads(self.gh("release", "list", "--limit", "1000", "--json", "tagName,isDraft"))
        found = [item["isDraft"] for item in listed if item["tagName"] == tag]
        if not all(found):
            raise ToolError(f"{tag} already has a published GitHub release, but no manifest on the state branch")
        for _ in found:
            self.gh("release", "delete", tag, "--yes")
        self.gh("release", "create", tag, "--draft", "--title", title, "--notes", "Publishing is in progress.")
        self.gh("release", "upload", tag, *map(str, files))

    def load_files(self, tag: str, target: Path) -> list[Path]:
        self.gh("release", "download", tag, "--dir", str(target))
        return sorted(target.iterdir())

    def finish_release(self, tag: str, notes: str) -> None:
        self.gh("release", "edit", tag, "--draft=false", "--notes-file", "-", data=clip(notes, 120_000))

    # Health

    def last_success(self, workflow: str) -> str | None:
        """When the last successful run of a workflow started."""
        options = ["--workflow", workflow, "--status", "success", "--limit", "1", "--json", "createdAt"]
        found = json.loads(self.gh("run", "list", *options))
        return found[0]["createdAt"] if found else None

    def enable(self, workflow: str) -> None:
        """Enable a workflow, which also restarts the period after which GitHub disables its schedule. One that a
        person disabled stays disabled."""
        path = f"repos/{{owner}}/{{repo}}/actions/workflows/{workflow}"
        if json.loads(self.gh("api", path))["state"] != "disabled_manually":
            self.gh("api", "--method", "PUT", f"{path}/enable")

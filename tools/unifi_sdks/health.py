"""Notice when the automation stops, and keep its schedules alive."""

from datetime import datetime, timedelta

from .config import LANGUAGES
from .forge import STATE_BRANCH, Forge
from .outbox import BRANCH
from .state import State, parse_time

LATE = timedelta(days=2)  # updates and releases run at least once a day
WORKFLOWS = ("update.yml", "release.yml", "health.yml", "security.yml", "test-gh-workflows.yml")
QUIET = timedelta(days=45)  # GitHub disables schedules after 60 days without activity


def check(forge: Forge, state: State, at: datetime, *, publishing: bool) -> dict[str, tuple[str, str]]:
    """Return one problem for each thing that stopped moving."""
    problems = {}
    watched = {"update.yml": "Updates"} | ({"release.yml": "Releases"} if publishing else {})
    for workflow, name in watched.items():
        last = forge.last_success(workflow)
        if last is None or at - parse_time(last) > LATE:
            text = f"The last successful run of `{workflow}` was {last or 'never'}. Open its latest run to see why."
            problems[f"health/{workflow.removesuffix('.yml')}"] = (f"{name} stopped succeeding", text)
    for request in forge.pull_requests():
        if request.branch.startswith(BRANCH) and request.auto_merge and at - parse_time(request.created) > LATE:
            text = f"Pull request #{request.number} may merge by itself but has been open since {request.created}. "
            text += "Look at its required checks."
            key = f"health/pull-{request.branch.removeprefix(BRANCH)}"
            problems[key] = (f"{request.title} does not merge", text)
    for language in LANGUAGES:
        release = state.latest(language)
        if publishing and release and not release.published and at - parse_time(release.created) > LATE:
            text = f"{release.tag} started at {release.created} and is still not completely published."
            problems[f"health/release-{language}"] = (f"{release.name} {release.version} is stuck", text)
    return problems


def keep_alive(forge: Forge, state: State, at: datetime, default_branch: str) -> list[str]:
    """Restart GitHub's inactivity period without a release or a commit on the default branch.

    GitHub does not promise that enabling a workflow restarts the period. The heartbeat commit on the state
    branch is the second measure, and it is made only when the repository has been quiet for a long time."""
    for workflow in WORKFLOWS:
        forge.enable(workflow)
    newest = max(forge.age(default_branch), forge.age(STATE_BRANCH))
    if at.timestamp() - newest < QUIET.total_seconds():
        return []
    state.heartbeat(at)
    forge.save_state(state.root, "Heartbeat", "heartbeat")
    return ["heartbeat committed to the state branch"]

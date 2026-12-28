# Automation plan (milestones D and E)

**Goal:** a new official contract goes from detection to published packages with no human step, and anything
suspicious stops with one clear issue.

## Design

| Module in `tools/unifi_sdks/` | Responsibility |
|---|---|
| `diff.py` | Compare two service models. Returns changes with a severity: `fix`, `added`, `breaking` |
| `surface.py` | Compare two built packages with a language-specific tool. A tool failure counts as breaking |
| `policy.py` | Pure functions: next version, confirmation, circuit breaker, release and breaking-release limits |
| `state.py` | Pending updates and release manifests, as JSON |
| `update.py` | detect, fetch, build, test, classify, then propose one change per service |
| `release.py` | Plan, assign versions, build once, publish, verify, resume |
| `registries.py` | Upload finished files to PyPI, npm and crates.io, and look up what exists. Go uses tags |
| `forge.py` | Issues and pull requests: GitHub through `gh`, or a local directory |
| `simulate.py` | The whole loop in a temporary copy, with fixture contracts and local registries |
| `launch.py` | Report which owner steps remain |

## Decisions

The plan changed while it was built. The current design is in [architecture.md](../architecture.md).

- **State:** contracts that wait and release manifests live on the `automation-state` branch, so nothing is committed
  to the default branch for bookkeeping.
- **Baseline:** API comparison uses the files that were published, never regenerated code.
- **Release:** the version and hashes are written to the manifest before anything is uploaded. The finished files are
  stored first, and a resumed release uploads those same files. It never builds them again.
- **Publishing job:** uploads finished files over each registry's documented HTTP API or official uploader. It never
  runs generated code. Tokens come from OIDC.
- **Holds:** a hold applies to one service in one language. The lock already allows that.
- **Keepalive:** the health job enables the scheduled workflows again through the API, and commits a heartbeat to the
  state branch after 45 quiet days.

## Tasks

- [x] D1 `diff.py`, `surface.py`, `policy.py` with tests for every row of the policy table
- [x] D2 `state.py`, `update.py`, `forge.py` with tests for hold, confirm, breaker and one-language failure
- [x] D3 `registries.py`, `release.py` with a local registry that speaks the real upload protocols
- [x] D4 `simulate.py` covering the five demonstrations in section 9 of `prompt.md`
- [x] D5 Workflows, dependency updates, health, permissions check with `actionlint`
- [x] E1 `launch.py`, owner setup guide, runbook, contributor guide, README, license choice

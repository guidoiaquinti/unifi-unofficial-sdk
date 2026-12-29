# Architecture

One official contract becomes four clients. Every step works on files, so any step can run again.

```text
official contract -> locked by hash -> normalized copy -> model -> one emitter per language
                                                                         |
                      published package <- stamped copy <- handwritten core + generated code
```

## Where things are

| Path | What it holds |
|---|---|
| `config/services.toml` | The services, how they connect and their path prefix |
| `config/packages.toml` | Public package names |
| `config/release.toml` | The release policy |
| `config/notes.toml` | Changelog entries for the handwritten code |
| `specs/lock/` | The contract that each service and language uses, by SHA-256 |
| `specs/raw/` | The unchanged contracts |
| `patches/` | Reviewed names, for the few cases where the official name does not work |
| `sdks/<language>/` | Handwritten runtime (`core`), one small client per service, and generated code |
| `tools/unifi_sdks/` | The generator and the automation. It uses only Python's standard library |
| `tests/tools/`, `tests/sdks/` | Tests of the tools, and tests of the clients against mock servers |

Generated files are in `generated/` directories, or start with `zz_generated_` in Go. Never edit them.

## Generation

| Step | Module | Result |
|---|---|---|
| Download | `fetch.py`, `index.py`, `contract.py` | A valid contract from `developer.ui.com`, or an error |
| Lock | `lock.py` | A hash for each service and language. A build refuses any other content |
| Normalize | `normalize.py` | A copy with legal names and an ID for every operation |
| Model | `ir.py` | Types and operations, the same for all languages |
| Emit | `emit/<language>.py` | Source code |

A schema feature that the model cannot express gets a simpler type, and `make coverage` lists it.

## Packages

Sources always have version `0.0.0`. `package.py` builds from a temporary copy, in which `stamp.py` puts the real
version, the public name and Go's `/v2` path. So a release needs no commit on the default branch.

The same input always gives the same bytes. That is how the tools know that a package did not change.

## Automation

| Workflow | Job | Credentials | What it does |
|---|---|---|---|
| Update | evaluate | None | Generates, tests and compares, then writes proposals to files |
| | propose | GitHub App | Opens or closes pull requests and issues from those files |
| Release | prepare | None | Chooses versions, tests again and builds packages |
| | publish | Registries (OIDC), tags | Checks the hashes and uploads the finished files |
| | verify | None | Installs the packages from the registries and runs them |
| | report | Issues, state | Records the result |
| Health | check | Issues, state | Reports stalled automation and keeps the schedules alive |

**Separation.** Jobs that run generated code have no credentials, and jobs with credentials never run generated code or
trust what they receive. A proposal may change only the files of one known service. A release must have the expected
name and version, matching hashes and a commit from the default branch. Results of an old run are refused, so repeating
one cannot publish code that was reverted since.

**Registries.** The publish job proves its identity with OIDC and gets tokens that expire within minutes. GitHub stores
no registry token. npm and crates.io accept OIDC only for a package that exists, so `placeholder.py` writes empty ones
for the first release.

**What this does not cover.** A compromised development tool or test dependency could publish bad code, because it runs
in the jobs that decide what a package contains. It could not read a credential. The lock files pin every dependency by
hash, and new versions are used only after seven days.

Anybody with write access can publish. The rules ask for a pull request and passing checks, but not for an approval,
because the only maintainer cannot approve their own pull requests, and a pull request can change the checks themselves.
Before you give somebody else write access, require an approval. Contract updates then wait for one too.

**Upstream text.** Contracts are untrusted, and packages are published without a review. `contract.py` and `ir.py`
refuse paths and names with characters that could end a string, a comment or a line, and each emitter escapes what it
writes. A contract that takes too long to process is an error.

**State.** The `automation-state` branch holds the contracts that wait for confirmation and one manifest per release.
The manifest fixes the version and the hashes before the first upload. The finished files are stored in a draft GitHub
release, so a later run uploads the same files and never builds them again.

**Classification.** `diff.py` compares two contracts, and `surface.py` compares the public API of two built packages.
The more severe result counts, and a change that cannot be explained counts as breaking ([decision
0002](decisions/0002-api-comparison.md)).

**Version numbers.** Most new versions of a contract change only the number inside it. Those cause no pull request and
no release. The next real change brings the current number with it.

**Holds.** A failure holds one service in one language. Everything else in the package keeps releasing.

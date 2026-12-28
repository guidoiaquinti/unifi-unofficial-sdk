# Runbook

For the maintainer. The automation opens one issue per problem with the label `automation`, and closes it when the
problem is gone. If there is no open issue, there is nothing to do.

Every workflow can be started again at any time. Runs never publish the same thing twice. Start a new run instead of
repeating an old one: a repeated run is harmless, but outdated results are skipped or refused.

| Workflow | Runs (UTC) | Start it by hand |
|---|---|---|
| Update | 05:17 and 17:17 | `gh workflow run update.yml` |
| Release | 06:47, and after each merge | `gh workflow run release.yml` |
| Health | 09:23 | `gh workflow run health.yml` |

## Pause the system

| To stop | Run |
|---|---|
| Publishing | `gh variable set PUBLISH --body off` |
| Automatic merging | `gh variable set AUTO_MERGE --body off`, then `gh workflow run update.yml` |
| Everything | Both of the above, then `gh workflow disable` for `update.yml` and `release.yml` |

- The second command for merging matters. Without it, a pull request that is already allowed to merge still can.
- A release that is already uploading is not stopped by the switch. Cancel its run: `gh run cancel <run>`.
- The health workflow does not turn a workflow back on that you disabled.

To resume, set the switches to `on` and enable the workflows. Everything missed in between is picked up.

## Clear a hold

The affected service stays on its last good contract, and the others keep releasing. Find the issue by its title:

| Issue | What to do |
|---|---|
| The official … contract cannot be used | Usually wait. The issue closes when Ubiquiti fixes the document. If the document is fine and our tools reject it, add a [normalization rule](contributing.md#add-a-normalization-rule) |
| … cannot be updated to … | Generation, tests or the comparison failed for the languages in the issue. Reproduce it with the commands below |
| The official … contract lost many operations | Compare with the official documentation. If the loss is intended, add the hash from the issue to `accept` in `config/release.toml` |
| … is missing from the official index | Often temporary. If the service was withdrawn, see below |
| … changes too often to confirm | Nothing is broken. Look at what keeps changing, and decide whether to wait |
| … cannot be evaluated, or The update of … cannot be proposed | A defect in our tools, or an unusual contract. The issue contains the error |
| The … package waits for its next breaking release | A breaking change is on `main`, and the last breaking release is less than 30 days old. Later fixes wait too. Do nothing, or release now with the command in the issue |
| New official service: … | [Add it](contributing.md#add-a-service), or list it under `ignore_services` |
| The … package cannot be released | Building or comparing the package failed. Reproduce it with `make package LANG_TARGET=<language>` |
| … does not merge | Look at the required checks of the pull request |
| Updates (or Releases) stopped succeeding | Open the latest run of that workflow |

```sh
make sync SERVICE=<service>
make generate SERVICE=<service>
make test SERVICE=<service>
```

These commands change only your checkout.

**A breaking change that waits needs no action.** It is merged after the same contract was seen for 24 hours, and at
most one breaking release per package happens every 30 days. To review breaking changes yourself, set
`breaking = "hold"` in `config/release.toml`. The pull request is still opened, and you merge it. Merging is the
approval: the next release run publishes it.

**A withdrawn service.** To keep the client as it is, add the service to nothing and leave the issue open. To remove
it, delete the files listed under [Add a service](contributing.md#add-a-service), its lock file and its generated
code. That is a breaking release.

## Recover from a partial release

The issue is called "… is incomplete". A registry failed after others had succeeded.

1. Do nothing at first. The next daily run uploads only the missing files, with the same version and content.
2. To try now, run `gh workflow run release.yml`. During the first release, add `-f first_release=true`.
3. If it keeps failing, the error in the issue names the registry. Common causes are an outage and a changed or
   expired trusted publisher ([setup, step 3](owner-setup.md#3-first-release)).

**"Already published with different content"** means that the registry has this version from somewhere else. Treat it
as a security incident: turn publishing off, and check the registry's history and account access. When that is
resolved, skip the version:

1. On the `automation-state` branch, set `published` and `verified` to `true` in `releases/<language>/<version>.json`.
2. Publish the draft release with the stored files: `gh release edit sdks/<language>/v<version> --draft=false`.
3. Withdraw the foreign version as described below. The next change gets the next version.

## Withdraw a bad version

Published versions cannot be replaced. Withdraw the bad one, then release a fix.

| Package | Withdraw a version |
|---|---|
| Go | `cd sdks/go && go mod edit -retract=v<version>`, then merge that change. The next release carries it |
| Python | On pypi.org, open the release and choose Options > Yank |
| Rust | `cargo yank --version <version> <crate>` |
| TypeScript | `npm deprecate <package>@<version> "Broken release. Use another version."` |

If the automation found the problem, the issue "… failed verification" contains the exact command. No further version
of that package is released until you decide:

- The registry was only slow: run `gh workflow run release.yml`. It verifies again and closes the issue.
- The version is broken: withdraw it, merge the fix, and then let releases continue:

```sh
export PYTHONPATH=tools
uv run python -m unifi_sdks state-open
uv run python -m unifi_sdks release-clear <language>
```

A package is released at most once a day. To publish a fix right away, use
`gh workflow run release.yml -f again=<language>`. This ignores the time limits and the publishing switch, but only for
that package.

## Move to 1.0

Add the language to `stable` in `config/release.toml`. Its next release is `1.0.0`. The automation never does this by
itself, and it cannot be undone. From then on, additions raise the minor version and breaking changes the major version.

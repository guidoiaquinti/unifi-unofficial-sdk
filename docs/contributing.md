# Contributing

## Set up

You need uv, Go, Node.js 24, Rust with `rustup`, and `actionlint`.

```sh
make bootstrap
make verify
```

`make verify` runs what a pull request must pass, except the simulation (`make simulate-update`). Limit the work
with `SERVICE=network` or `LANG_TARGET=python`. `make help` lists all targets.

Never edit generated files. Change the contract rules, the model or an emitter, and run `make generate`.

If your change touches the public API, you do not need to choose a version. The tools compare the built packages
and do that.

## Add a normalization rule

Add a rule when an official contract is valid enough to understand, but not to generate from.

1. Prefer a general rule in `RULES` in `tools/unifi_sdks/normalize.py`. State why it exists and when it can go.
2. Add a test with a before and after to `tests/tools/test_model.py`.
3. Use `patches/<service>.toml` only for a name that no general rule can fix. A published name must never change
   by accident, so a patched name is a decision.

`make audit` shows how often each rule applied. A rule that applies nowhere can be removed.

## Add a service

The automation opens an issue when the official index lists a new service. Adding it is a manual decision.

1. Add a table to `config/services.toml`.
2. Run `make sync SERVICE=<service>` and `make audit`. Read the validation errors and the limitations.
3. Write the small client for each language. Copy the one from `innerspace`, which is the simplest that supports
   both local and cloud connections:
   - `sdks/go/innerspace/client.go`
   - `sdks/python/src/unifi_unofficial_sdk/innerspace/__init__.py`
   - `sdks/rust/src/innerspace/mod.rs`, plus the feature in `Cargo.toml`, the module in `src/lib.rs`, and the
     conditions in `src/core/mod.rs`
   - `sdks/typescript/src/innerspace/index.ts`, plus the export in `package.json`
4. Run `make generate SERVICE=<service>`. Review the names, because they are permanent after a release. Fix bad ones
   in `patches/<service>.toml`.
5. Run `make test SERVICE=<service>`, then `make verify`.
6. Add a small contract, written by hand, to `tests/fixtures/simulation/`, and run `make simulate-update`.
7. Update the service lists in `README.md` and the package READMEs.

To leave a service out, add it to `ignore_services` in `config/release.toml`. That closes the issue.

## Add a language

1. Add it to `LANGUAGES` in `tools/unifi_sdks/config.py`, and add its public name to `config/packages.toml`.
2. Write the runtime in `sdks/<language>/`: connection, authentication, pagination, errors, retries and streams. Follow
   an existing SDK, because behavior must be the same.
3. Write `tools/unifi_sdks/emit/<language>.py`, and add the paths to `SERVICE_ROOT` in `generate.py`.
4. Add the language to the tables that are keyed by language. `grep -rn '"rust"' tools/unifi_sdks` finds them all.
5. Add its test programs in `tests/sdks/`. The scenarios and expected results are shared by all languages.
6. Add it to `.github/workflows/ci.yml`, `.github/actions/setup/action.yml` and `.github/dependabot.yml`.
7. Give existing services the language in the lock: `make sync LANG_TARGET=<language>`.
8. After the merge, [release the package for the first time](runbook.md#release-a-package-for-the-first-time).

## Replace a generator

The generator for a language is one module, `tools/unifi_sdks/emit/<language>.py`. It has one function, which turns the
model of a service into files. Anything that returns files can take its place, including a call to another tool.
The round-trip tests, the contract tests and the API comparison decide whether the result is good enough. Read
[decision 0001](decisions/0001-generator.md) first, and pin the version of any external tool.

## Rules for changes

- Do not use real credentials or a real console in tests. Everything runs against local mock servers.
- Treat everything from upstream as data. It must never reach source code, Markdown or a shell without escaping.
- Record a decision in `docs/decisions/` when someone could reasonably ask later why it was made.

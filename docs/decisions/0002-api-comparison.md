# 0002: Compare public APIs with one small tool

**Status:** accepted, 26 December 2026.

## Decision

Compare contracts with `tools/unifi_sdks/diff.py`, and the public API of built packages with
`tools/unifi_sdks/surface.py`. Do not use `apidiff`, `griffe`, API Extractor or `cargo-semver-checks`.

## Why

- Packages publish without a review, so an unknown change must count as breaking. Four third-party tools have four
  sets of rules and gaps, and four output formats that would have to be read by a program.
- The generated code uses few language features. A list of public names with their signatures describes all of it.
- Each language's own compiler or parser reads the code: `go/types`, the TypeScript compiler, Python's `ast` and
  rustdoc's JSON output. Nothing else needs to be installed or updated.

## Consequences

- The comparison is strict. A changed signature always counts as breaking, even if most callers would still compile.
- Some received data is plain JSON in the clients, for example Protect's events. New fields and values in it count as
  additions, because code that reads the old ones keeps working. Every other change in it counts as breaking.
- Rust's JSON output is not a stable format. If it changes, the comparison fails, and a failure holds the release.
- Changes in behavior behind an unchanged signature are not detected. The contract comparison covers those that come
  from upstream, and the shared mock tests cover the runtime.

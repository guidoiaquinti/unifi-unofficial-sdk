# 0001: Use a small purpose-built generator

**Status:** accepted, 26 December 2026.

## Decision

Generate all four SDKs from one intermediate representation (`tools/unifi_sdks/ir.py`) with one
compact emitter per language (`tools/unifi_sdks/emit/`). Do not use OpenAPI Generator.

## Evidence

OpenAPI Generator 7.28.0 was tested in two ways.

**Official contracts.** Network and Protect failed validation in every language. After renaming illegal
schema names and adding one missing description, Protect still did not compile in Go, TypeScript or
Rust or import in Python, and Network had 453 TypeScript errors.

**Lossless round trip.** `tests/fixtures/contracts/torture.json` was first corrected by hand: explicit
`oneOf`, legal names, open objects, name mappings for `+` and `-`, and the generator's option for unknown
enum values. Each payload was decoded and encoded again.

| Payload | Go | Python | TypeScript | Rust |
|---|---|---|---|---|
| Known union subtype | Fails to decode | Fails to decode | OK | OK |
| Unknown enum value | Fails to decode | Fails to decode | OK | Value replaced |
| Unknown union variant | Decoded as the wrong type | Decoded as the wrong type | OK | Fails to decode |
| Unknown field | OK | Adds a `null` | Dropped | Dropped |
| Explicit `null` | OK | OK | OK | OK |
| Properties named `+` and `-` | Dropped | Adds a `null` | Duplicated keys | OK |

**Hostile text.** A `*/` in an upstream description ended the TypeScript comment early, so upstream text
became source code. That is unacceptable in packages that are published without review.

## Why not one better generator per language

Four third-party generators would mean four sets of contract workarounds and four upgrade streams, and
behavior would still differ between SDKs. The remaining needs (lossless decoding, stable names, central
escaping, the same pagination and errors everywhere) are the same in every language.

## Consequences

- We maintain the emitters. The round-trip tests run in all four languages and guard them.
- No Java is needed, and output is deterministic because we control the ordering.
- Schema features the generator does not model fall back to raw JSON and are listed in the coverage report.

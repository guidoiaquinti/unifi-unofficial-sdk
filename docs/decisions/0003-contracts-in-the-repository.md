# 0003: Publish the contracts and the generated code

**Status:** accepted, 28 December 2026.

## Decision

This repository contains unmodified copies of the official API contracts and the code generated from them. Packages are
published without a separate agreement with Ubiquiti. The setting `redistribution`, which blocked every public release
until that was settled, is gone.

## Why

- The clients are of no use to anyone without the generated code, and Go users install it directly from this repository.
- A release compares each contract with the one before it. Ubiquiti can replace a document at any time, so the previous
  one has to be stored here. Without it, every update would count as a breaking change.
- Ubiquiti publishes the contracts for developers, without a login. Its
  [terms of service](https://www.ui.com/legal/termsofservice/) restrict redistributing "Content" and using its
  trademarks. Whether that covers the contracts and generated code is unclear. The owner accepts that uncertainty.

## Consequences

- The contracts belong to Ubiquiti. The MIT license covers only the original code here, and `README.md` says so.
- If Ubiquiti objects, [pause the system](../runbook.md#pause-the-system), list `specs/raw/`, `sdks/**/generated/` and
  `**/zz_generated_*` in `.gitignore`, delete those files from git, and
  [withdraw the packages](../runbook.md#withdraw-a-bad-version). Copies that others already have cannot be recalled.

# SDK foundation implementation plan

**Goal:** complete milestones 0 and A of `prompt.md`: audited, locked contracts, a generator decision for each language, and a working Site Manager client in Go, TypeScript, Python and Rust.

**Architecture:** a Python CLI turns each official contract into a normalized contract, then into one small intermediate representation (IR). Four emitters turn the IR into code. Handwritten `core` code in each SDK owns transport, auth, retry, pagination and errors.

**Stack:** Python 3.12+ and uv for tooling, Go, TypeScript with `fetch`, Python with `httpx`, Rust with `reqwest` and `serde`.

## Constraints that apply to every task

- Official, documented operations only. Fetch over HTTPS from `developer.ui.com` only.
- Remote text is data. Escape it for each language and validate every identifier derived from it.
- Unknown fields, enum values and union variants must decode and re-encode without loss.
- Generated output contains no timestamps or machine paths, and is replaced only after checks pass.
- Raw contracts and contract-derived output stay out of git until the owner records permission.
- No publishing, pushing or tagging.

## Tasks

- [x] **1. Inputs.** `fetch.py`, `index.py`, `contract.py`, `lock.py`. Safe download, index parsing, validation, content-addressed raw store and a lock per service and language. Tests: redirects off the allowlist, oversize, truncation, bad JSON, external references, shrinking index, hash mismatch.
- [x] **2. Normalization.** `naming.py`, `normalize.py`, `patches/*.toml`. Legal schema names, derived operation IDs, hoisted inline schemas with stable names, missing descriptions, excluded operations. Tests: before and after for each rule, collisions fail, stale rules are reported.
- [x] **3. IR.** `ir.py`. Merge `allOf`, turn discriminated parents into unions, mark missing versus null, detect pagination. Tests run on `tests/fixtures/contracts/torture.json`.
- [x] **4. Emitters and core runtimes.** One per language in `tools/unifi_sdks/emit/`, with `sdks/<language>/`. Test: the shared payload cases round-trip exactly in all four languages.
- [x] **5. Site Manager slice.** Shared mock server and exchange data. Each installed package authenticates, follows two pages, handles an empty page and a repeated token, and returns typed errors for 401, 403, 429, 503 and timeouts without leaking the key.
- [x] **6. Determinism and coverage.** Generate twice and compare bytes. Removing an operation removes its method. Write the coverage report.
- [x] **7. Developer entry points.** Makefile targets, README demo and the audit report.

Milestones B to E follow in their own plans once this slice passes.

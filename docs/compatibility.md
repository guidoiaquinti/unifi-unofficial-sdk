# Compatibility

## What is supported

The packages cover every operation in the official contracts of all five services, with one exception. Site Manager's
wildcard connector route is left out, because the typed clients already reach a console through it.

Run `make coverage` after `make test` for the exact versions and operations. It writes a summary to
`build/compatibility.md` and the full list to `build/coverage.json`. CI shows the summary of every run.

| Level | Meaning | Status |
|---|---|---|
| Generated and compiled | The client has a typed method for the operation | All operations, all languages |
| Mock-tested | The method sent the documented request to a local server, and returned the response without losing a field | All operations, all languages |
| Hardware-tested | The method worked on a real console | None |

CI fails when an operation has no method, no test, or no stated reason for being left out.

## Known limits

- The contracts are the only source. If a console behaves differently from its contract, the client does too.
- Protect's contract lists the cloud connector, but does not say if it carries event streams. The clients support that
  and pass their tests against a mock server, but it may not work on the real service.
- Some variants in the contracts cannot be told apart, so they share one type. The summary lists them.

## Consoles with another version

A console may be older or newer than the contract a package was built from. Each package states that API version
(`API_VERSION`, or `APIVersion` in Go). Ubiquiti often publishes a new version that changes nothing but the number. The
packages are not released again for that, so the stated version can be older than the newest official one.

- **Newer console.** Fields, enum values and variants that the package does not know never make a response fail. The
  client keeps them.
- **Older console.** An operation that it does not have returns the "not found" error (HTTP 404). Fields that it does not
  send are missing in the result.

## Language versions

| Language | Oldest | Newest tested |
|---|---|---|
| Go | 1.26 | 1.27 |
| Python | 3.11 | 3.15 |
| Rust | 1.88 | 1.100 |
| Node.js | 22 | 26 |

CI tests both ends of each range. Raising the oldest version counts as a breaking change, and a person makes it.
TypeScript users need `moduleResolution` set to `nodenext`, `node16` or `bundler`.

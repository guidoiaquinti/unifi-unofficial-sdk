# Compatibility

## What is supported

The packages cover every operation in the official contracts of all five services, except Site Manager's wildcard
connector route: the typed clients already reach a console through it.

| Level | Meaning | Status |
|---|---|---|
| Generated and compiled | The client has a typed method for the operation | All operations, all languages |
| Mock-tested | The method sent the documented request to a local server, and lost no field of the response | All operations, all languages |
| Hardware-tested | The method read from a real console or the real cloud, and lost no field of the response | Network: 35 of 43 reads, directly and through the cloud. Site Manager: 7 of 10 operations. All languages |

For the exact versions and operations, run `make test` and `make coverage`, or read the summary of any CI run.

The hardware tests ran by hand on 28 December 2026, on one console directly and on another through the cloud, both with
Network 11.1.65:

- **Network:** 12 of the 35 responses were empty lists. The other 8 reads had nothing to look up.
- **Site Manager:** the account had no SD-WAN, so that list was empty and 2 reads had nothing to look up. The ISP
  metrics query was left out, because it sends a POST request.
- **Rust:** up to version 0.1.1, the package changed the last digit of some long decimals.
- **Not tested:** writes, Protect, Mobility and the asynchronous Python client. InnerSpace answered only with errors.

## Known limits

- If a console behaves differently from its official contract, the client is wrong too.
- InnerSpace may refuse every API key on a direct connection, with HTTP 403 and "Headers missing. Access denied". Our
  console did, and [another project reports the same](https://github.com/tinkerologie/ha-unifi-insights/issues/470).
  There, the cloud worked. For us it answered HTTP 503, with InnerSpace installed but not set up.
- The cloud reaches only consoles with firmware 5.0.3 or later. Older ones answer HTTP 400.
- Site Manager can list more consoles when you ask for small pages: 6 instead of 3 for our account, all with different
  IDs. Leave the page size unset unless you need it.
- Protect's event streams need a direct connection. Its contract does not say whether the cloud carries them.
- Some variants in the contracts cannot be told apart, so they share one type. `make coverage` lists them.

## Consoles with another version

Each package states the API version it was built from (`API_VERSION`, or `APIVersion` in Go). It can be older than the
newest official one, because a new version that changes only the number causes no release.

- **Newer console.** Fields, enum values and variants that the package does not know are kept, and never cause an error.
- **Older console.** A missing operation returns the "not found" error (HTTP 404). Missing fields are missing in the
  result.

## Language versions

| Language | Oldest | Newest tested |
|---|---|---|
| Go | 1.26 | 1.27 |
| Python | 3.11 | 3.15 |
| Rust | 1.88 | 1.100 |
| Node.js | 22 | 26 |

CI tests both ends of each range. Raising the oldest version counts as a breaking change. TypeScript needs
`moduleResolution` set to `nodenext`, `node16` or `bundler`.

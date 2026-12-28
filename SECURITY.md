# Security

Report problems in this project privately [on
GitHub](https://github.com/guidoiaquinti/unifi-unofficial-sdk/security/advisories/new), not in a public issue. Name the
package and its version, and say how to reproduce the problem. Remove API keys, addresses and device names first.

Report problems in a console, in the UniFi cloud or in the official API to [Ubiquiti](https://www.ui.com/security).

## What counts

- An API key that reaches a log, an error message or a server other than the one you chose.
- A connection that accepts a certificate it should refuse.
- A response that makes an SDK do more than return data or an error.
- A way to change a published package, or to make the automation publish or merge something it should not.

A server you chose that answers with more data than your program can hold does not count.

## Supported versions

Only the newest version of each package gets fixes.

## Check a package

Each GitHub release has the package files, with a proof of where they were built:

```sh
gh attestation verify <file> --repo guidoiaquinti/unifi-unofficial-sdk
```

npm and PyPI show such a proof too, except for the first two versions on PyPI.

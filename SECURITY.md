# Security

This is an unofficial project. Report a problem in a console, in the UniFi cloud or in the official API to
[Ubiquiti](https://www.ui.com/security).

## Report a vulnerability

Report it privately [on GitHub](https://github.com/guidoiaquinti/unifi-unofficial-sdk/security/advisories/new), and
not in a public issue. Name the package and its version, and say how to reproduce the problem. Remove API keys,
addresses and device names first.

## What counts

- An API key that reaches a log, an error message or a server other than the one you chose.
- A connection that accepts a certificate it should refuse.
- A console's response that makes an SDK do more than return data or an error.
- A way to change a published package, or to make the automation publish or merge something it should not.

## Supported versions

Only the newest version of each package gets fixes. Before 1.0, updating can need changes in your code.

## Check a package

The files of each release are on its GitHub release page, with a proof of where they were built. To check one:

```sh
gh attestation verify <file> --repo guidoiaquinti/unifi-unofficial-sdk
```

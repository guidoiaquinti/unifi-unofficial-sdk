# Changelog

## 0.1.3 (2026-12-30)

### SDK

- Errors no longer contain the API key if the server repeats it with escaped characters, for example `\/`.
- Errors no longer contain the API key if the server repeats it when it closes an event stream.

Unchanged services: InnerSpace v1.3.23, Mobility v1.0.0, Network v11.1.65, Protect v7.4.119, Site Manager v1.0.0.

## 0.1.2 (2026-12-29)

### SDK

- Connection errors say what went wrong, for example that a certificate is not trusted.
- Iterators over whole lists ask for the largest page the API allows, so they send up to eight times fewer requests.
- Creating a client no longer panics when the program replaced `http.DefaultTransport`.
- A `RetryPolicy` with only `MaxRetries` waits between attempts, with the default delays.
- Errors no longer contain the API key if the server repeats it in its answer.

Unchanged services: InnerSpace v1.3.23, Mobility v1.0.0, Network v11.1.65, Protect v7.4.119, Site Manager v1.0.0.

## 0.1.1 (2026-12-28)

### SDK

Internal changes only.

Unchanged services: InnerSpace v1.3.23, Mobility v1.0.0, Network v11.1.65, Protect v7.4.119, Site Manager v1.0.0.

## 0.1.0 (2026-12-28)

First release. It covers these official APIs:

- InnerSpace v1.3.23
- Mobility v1.0.0
- Network v11.1.65
- Protect v7.4.119
- Site Manager v1.0.0

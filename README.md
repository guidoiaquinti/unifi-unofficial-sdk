# unifi-unofficial-sdk

Typed SDKs for the official UniFi APIs in Go, Python, Rust and TypeScript, kept up to date automatically.

> **This is not an official Ubiquiti repository.** It is an independent community project, not affiliated with, endorsed
> by or supported by Ubiquiti. Ubiquiti and UniFi are trademarks of Ubiquiti Inc.

Each package has a typed client for all five services:

| Service | Connects to |
|---|---|
| Network | A console, directly or through the cloud |
| Protect | A console, directly or through the cloud |
| InnerSpace | A console, directly ([may be refused](docs/compatibility.md#known-limits)) or through the cloud |
| Mobility | The cloud |
| Site Manager | The cloud |

Every operation is tested against a mock server. Against real consoles and the real cloud, only reading from Network and
Site Manager was tested ([details](docs/compatibility.md)). Before 1.0, a new minor version can break code.

## Use an SDK

| Package | Install | Needs | Read |
|---|---|---|---|
| [Go](https://pkg.go.dev/github.com/guidoiaquinti/unifi-unofficial-sdk/sdks/go) | `go get github.com/guidoiaquinti/unifi-unofficial-sdk/sdks/go` | Go 1.26 | [Guide](sdks/go/README.md), [example](examples/go/main.go) |
| [Python](https://pypi.org/project/unifi-unofficial-sdk/) | `pip install unifi-unofficial-sdk` | Python 3.11 | [Guide](sdks/python/README.md), [example](examples/python/devices.py) |
| [Rust](https://crates.io/crates/unifi-unofficial-sdk) | `cargo add unifi-unofficial-sdk` | Rust 1.88 | [Guide](sdks/rust/README.md), [example](examples/rust/devices.rs) |
| [TypeScript](https://www.npmjs.com/package/unifi-unofficial-sdk) | `npm install unifi-unofficial-sdk` | Node.js 22 | [Guide](sdks/typescript/README.md), [example](examples/typescript/devices.ts) |

```python
import os

from unifi_unofficial_sdk.network import Network

with Network.local(
    base_url=os.environ["UNIFI_CONSOLE_URL"],
    api_key=os.environ["UNIFI_LOCAL_KEY"],
) as client:
    for site in client.sites.iter_all():
        for device in client.devices.iter_all(site_id=site.id):
            print(f"{site.name}: {device.name} ({device.model})")
```

A console usually has its own certificate, which you [have to trust first](docs/certificates.md). To go through the
cloud instead, replace the constructor with `Network.cloud(console_id=..., api_key=...)`.

## Try it without a console

You need [uv](https://docs.astral.sh/uv/), Go, Node.js and Rust.

```sh
make bootstrap         # install dependencies and generate the clients
make demo              # run one program in all four languages against a mock console
make simulate-update   # watch the automation release, update and repair packages in local registries
```

## How it stays up to date

Twice a day the repository checks the official contracts. When one changed, it generates and tests the clients again and
opens a pull request, which merges by itself if every check passes. The changed packages are then released, with a
version that says whether code can break. If something is wrong, the affected service stays on its last good version and
an issue explains why.

## More

- [Compatibility](docs/compatibility.md): what is supported and tested
- [Architecture](docs/architecture.md): how it works
- [Contributing](docs/contributing.md): change something, or add a service or language
- [Runbook](docs/runbook.md): operate it, or fix a problem
- [Security](SECURITY.md): report a vulnerability

## License

The original code is available under the [MIT license](LICENSE). The API contracts in `specs/raw/` are unmodified copies
that belong to Ubiquiti, and this project grants no rights to them ([decision
0003](docs/decisions/0003-contracts-in-the-repository.md)).

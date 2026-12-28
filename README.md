# unifi-unofficial-sdk

Typed SDKs for the official UniFi APIs in Go, Python, Rust and TypeScript, kept up to date automatically.

> **This is not an official Ubiquiti repository.** It is an independent community project, used to automate UniFi
> installations programmatically. We are not affiliated with, endorsed by or supported by Ubiquiti. Ubiquiti and UniFi
> are trademarks of Ubiquiti Inc.

**Status:** not published yet, so the install commands below do not work yet. What is left to do is in
[docs/owner-setup.md](docs/owner-setup.md).

There is one package per language, and each contains a typed client for all five services:

| Service | Connects to |
|---|---|
| Network | A console, directly or through the cloud |
| Protect | A console, directly or through the cloud |
| InnerSpace | A console, directly or through the cloud |
| Mobility | The cloud |
| Site Manager | The cloud |

Every documented operation is tested against a local mock server in all four languages. Nothing has been tested on
real hardware. See [compatibility](docs/compatibility.md) for the exact versions and limits.

## Use an SDK

| Language | Install | Needs | Guide | Example |
|---|---|---|---|---|
| Go | `go get github.com/guidoiaquinti/unifi-unofficial-sdk/sdks/go` | Go 1.26 | [Go](sdks/go/README.md) | [main.go](examples/go/main.go) |
| Python | `pip install unifi-unofficial-sdk` | Python 3.11 | [Python](sdks/python/README.md) | [devices.py](examples/python/devices.py) |
| Rust | `cargo add unifi-unofficial-sdk` | Rust 1.88 | [Rust](sdks/rust/README.md) | [devices.rs](examples/rust/devices.rs) |
| TypeScript | `npm install unifi-unofficial-sdk` | Node.js 22 | [TypeScript](sdks/typescript/README.md) | [devices.ts](examples/typescript/devices.ts) |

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

To reach the same console through the cloud, replace the constructor with
`Network.cloud(console_id=..., api_key=...)`. The rest of the program stays the same.

## Five-minute demo

You need [uv](https://docs.astral.sh/uv/), Go, Node.js and Rust. No console, account or API key is involved.

```sh
make bootstrap   # install dependencies, download the official contracts and generate the clients
make demo        # run one program in all four languages against a local mock console
```

To see the automation work, run `make simulate-update`. It starts local package registries, publishes a first
release, and then changes, breaks and repairs fake API contracts. It takes about a minute.

## How it stays up to date

Twice a day the repository compares the official contracts with the ones it uses. When one changed, it generates
the clients again, tests them, works out whether users' code can break, and opens a pull request. The pull
request merges by itself if every check passes. A release then updates only the packages that changed. When
something is wrong, the affected service stays on its last good version and an issue explains why.

Versions follow Semantic Versioning and are chosen by the tools. Before 1.0, a new minor version can break code.

| To | Read |
|---|---|
| Know what is supported and tested | [docs/compatibility.md](docs/compatibility.md) |
| Understand the design | [docs/architecture.md](docs/architecture.md) |
| Change something, or add a service or language | [docs/contributing.md](docs/contributing.md) |
| Launch the project | [docs/owner-setup.md](docs/owner-setup.md) |
| Run it, or fix a problem | [docs/runbook.md](docs/runbook.md) |

## License

The original code in this repository is available under the [MIT license](LICENSE). The official API contracts
belong to Ubiquiti, and this project does not grant rights to them. Until redistribution is settled, neither the
contracts nor the code generated from them are part of this repository. `make bootstrap` creates both on your
computer.

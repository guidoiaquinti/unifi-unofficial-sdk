# Connect to a console

A console on your network has a certificate that it made itself. Your computer does not trust it, and it is valid for a
name, usually `unifi.local`, but not for the console's address. The SDKs always verify certificates, so you need both
the certificate and the name.

If your console has a certificate from a public authority, use the name in that certificate and skip this page.

## 1. Save the certificate

Do this on a network you trust, because whoever answers at that address decides what you get. Replace `192.168.1.1` with
the address of your console.

```sh
echo | openssl s_client -connect 192.168.1.1:443 2>/dev/null | openssl x509 > console.pem
openssl x509 -in console.pem -noout -text | grep DNS:
```

The second command shows the names that the certificate is valid for. When the console gets a new certificate,
save it again.

## 2. Make the name work

Your computer has to find the console under that name. Add a record to your DNS server, or this line to `/etc/hosts`
(on Windows, `C:\Windows\System32\drivers\etc\hosts`):

```text
192.168.1.1 unifi.local
```

## 3. Use both

Go:

```go
pem, err := os.ReadFile("console.pem")
if err != nil {
	log.Fatal(err)
}
roots := x509.NewCertPool()
roots.AppendCertsFromPEM(pem)
client, err := network.NewLocal("https://unifi.local", apiKey, core.WithRootCAs(roots))
```

Python:

```python
context = ssl.create_default_context(cafile="console.pem")
context.verify_flags &= ~ssl.VERIFY_X509_STRICT
client = Network.local(base_url="https://unifi.local", api_key=api_key, ssl_context=context)
```

Python 3.13 and later refuse a console's certificate without the second line, because it lacks optional details. The
certificate and its name are still verified.

Rust, with `reqwest` 0.12 as a dependency of your program:

```rust
let certificate = reqwest::Certificate::from_pem(&std::fs::read("console.pem")?)?;
let client = Network::local("https://unifi.local", Options::new(api_key).root_certificate(certificate))?;
```

TypeScript needs no change in the program. Use `https://unifi.local` as `baseUrl`, and start Node.js with the certificate:

```sh
NODE_EXTRA_CA_CERTS=console.pem node main.js
```

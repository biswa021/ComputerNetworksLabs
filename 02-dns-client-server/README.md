# Experiment 2 – DNS-Based Client–Server Application

A TCP client sends a domain name to a local server. The server resolves it with
Python's socket DNS lookup function and returns the IPv4 addresses.

Run `python dns_server.py` first, then run `python dns_client.py` in another terminal.
Use a domain such as `www.google.com`. Internet/DNS access is needed for public domains.

## Output screenshots

**Server (`python dns_server.py`)** – server running on 127.0.0.1:5000, receives the domain and sends back the resolved IP addresses

![DNS server output](screenshots/01-dns-server-output.png)

**Client (`python dns_client.py`)** – DNS resolution result for `www.google.com`

![DNS client output](screenshots/02-dns-client-output.png)

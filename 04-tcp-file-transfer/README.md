# Experiment 4 – TCP File Transfer

This experiment transfers a file reliably over a TCP connection.

1. Run `python tcp_server.py` in the server terminal.
2. Run `python tcp_client.py` in a second terminal.
3. Enter the full path to a test file when prompted.
4. Confirm the received file appears in `received_files/` beside the server script.

For same-computer testing, leave `SERVER_HOST = "127.0.0.1"`.
For two-computer testing, set it to the server computer's IPv4 address (find it with
`ipconfig`). Allow inbound TCP port 5001 through the server firewall if required.

## Output screenshots

**Server (`python tcp_server.py`)**

![TCP server output](screenshots/01-tcp-server-output.png)

**Client (`python tcp_client.py`)**

![TCP client output](screenshots/02-tcp-client-output.png)

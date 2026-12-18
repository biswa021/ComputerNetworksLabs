# Experiment 3 – UDP Client–Server Application

UDP is connectionless. The client sends datagrams with `sendto()` and the server
receives them with `recvfrom()`, then replies to the sender.

Run `python udp_server.py` first. In another terminal run `python udp_client.py`.
Send messages and enter `exit` to stop the client. The server remains running until
you stop it with Ctrl+C.

## Output screenshots

**Server (`python udp_server.py`)** – server waits for client messages, receives "Hello Server" and shows the client address

![UDP server output](screenshots/01-udp-server-output.png)

**Client (`python udp_client.py`)** – message sent, server response received, and `exit` stops the client

![UDP client output](screenshots/02-udp-client-output.png)

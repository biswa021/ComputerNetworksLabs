import os
import socket
import struct

SERVER_HOST = "127.0.0.1"  # Change to the server computer's IPv4 address for LAN testing.
SERVER_PORT = 5001

file_path = input("Enter the full path of the file to send: ").strip().strip('"')

if not os.path.isfile(file_path):
    print("File not found.")
    raise SystemExit(1)

filename = os.path.basename(file_path)
name_bytes = filename.encode("utf-8")

if not name_bytes or len(name_bytes) > 65535:
    print("Invalid or excessively long filename.")
    raise SystemExit(1)

file_size = os.path.getsize(file_path)

try:
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as client:
        client.connect((SERVER_HOST, SERVER_PORT))
        print("Connected to TCP server.")

        # Send 2-byte filename length, filename, then 8-byte file size.
        client.sendall(struct.pack("!H", len(name_bytes)))
        client.sendall(name_bytes)
        client.sendall(struct.pack("!Q", file_size))

        with open(file_path, "rb") as input_file:
            while True:
                chunk = input_file.read(4096)
                if not chunk:
                    break
                client.sendall(chunk)

        response = client.recv(1024).decode("utf-8", errors="replace")
        print("Server:", response)

    print("File transfer completed.")

except ConnectionRefusedError:
    print("Error: TCP server is not running or the connection was refused.")
except OSError as error:
    print("Network error:", error)

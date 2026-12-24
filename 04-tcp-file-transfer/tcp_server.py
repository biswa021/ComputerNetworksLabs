import os
import socket
import struct

HOST = "0.0.0.0"
PORT = 5001
SAVE_DIR = "received_files"
os.makedirs(SAVE_DIR, exist_ok=True)


def receive_exact(connection, size):
    data = bytearray()
    while len(data) < size:
        chunk = connection.recv(min(4096, size - len(data)))
        if not chunk:
            raise ConnectionError("Client disconnected before transfer completed.")
        data.extend(chunk)
    return bytes(data)


with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server:
    server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    server.bind((HOST, PORT))
    server.listen(5)
    print(f"TCP File Server listening on port {PORT}...")

    try:
        while True:
            connection, address = server.accept()
            print("Connected by:", address)

            with connection:
                try:
                    name_length = struct.unpack("!H", receive_exact(connection, 2))[0]
                    if name_length == 0:
                        raise ValueError("Invalid filename.")

                    filename = receive_exact(connection, name_length).decode("utf-8")
                    # Keep only the filename, preventing directory traversal.
                    filename = os.path.basename(filename)
                    if not filename:
                        raise ValueError("Invalid filename.")

                    file_size = struct.unpack("!Q", receive_exact(connection, 8))[0]
                    save_path = os.path.join(SAVE_DIR, filename)
                    remaining = file_size

                    with open(save_path, "wb") as output_file:
                        while remaining > 0:
                            chunk = connection.recv(min(4096, remaining))
                            if not chunk:
                                raise ConnectionError("Incomplete file received.")
                            output_file.write(chunk)
                            remaining -= len(chunk)

                    print(f"Received {filename} ({file_size} bytes)")
                    connection.sendall(b"File received successfully")

                except (OSError, ValueError, UnicodeDecodeError, ConnectionError) as error:
                    print("Transfer error:", error)
                    try:
                        connection.sendall(f"Transfer failed: {error}".encode("utf-8"))
                    except OSError:
                        pass
    except KeyboardInterrupt:
        print("\nServer stopped.")

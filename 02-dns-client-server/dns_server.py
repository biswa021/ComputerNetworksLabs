import socket

HOST = "127.0.0.1"
PORT = 5000

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server_socket:
    server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    server_socket.bind((HOST, PORT))
    server_socket.listen(5)

    print(f"DNS Server is running on {HOST}:{PORT}")
    print("Waiting for client connections...")

    while True:
        client_socket, address = server_socket.accept()
        with client_socket:
            print("Connected to:", address)
            try:
                domain = client_socket.recv(1024).decode("utf-8").strip()
                print("Received domain:", domain)

                if not domain:
                    response = "Error: Empty domain name."
                else:
                    try:
                        ip_addresses = socket.gethostbyname_ex(domain)[2]
                        response = (
                            "IP Address(es): " + ", ".join(ip_addresses)
                            if ip_addresses else "No IP address found."
                        )
                    except socket.gaierror:
                        response = "Error: Domain name could not be resolved."

            except UnicodeDecodeError:
                response = "Error: Invalid query received."

            client_socket.sendall(response.encode("utf-8"))
            print("Response sent:", response)

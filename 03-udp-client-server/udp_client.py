import socket

SERVER_ADDRESS = ("127.0.0.1", 12345)

with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as client_socket:
    client_socket.settimeout(5)
    print("UDP Client Started")

    while True:
        message = input("Enter message (exit to quit): ").strip()

        if message.lower() == "exit":
            print("Client stopped.")
            break

        try:
            client_socket.sendto(message.encode("utf-8"), SERVER_ADDRESS)
            response, server_address = client_socket.recvfrom(1024)
            print("Server Response:", response.decode("utf-8", errors="replace"))
        except socket.timeout:
            print("No response received from server.")

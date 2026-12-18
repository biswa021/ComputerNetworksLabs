import socket

SERVER_ADDRESS = ("127.0.0.1", 12345)

with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as server_socket:
    server_socket.bind(SERVER_ADDRESS)
    print("UDP Server is running...")
    print("Waiting for client messages...")

    while True:
        message, client_address = server_socket.recvfrom(1024)
        decoded_message = message.decode("utf-8", errors="replace")
        print("Client:", decoded_message)
        print("Client Address:", client_address)

        response = "Message received by UDP Server"
        server_socket.sendto(response.encode("utf-8"), client_address)

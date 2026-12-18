import socket

HOST = "127.0.0.1"
PORT = 5000

domain = input("Enter domain name: ").strip()

try:
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as client_socket:
        client_socket.settimeout(10)
        client_socket.connect((HOST, PORT))
        client_socket.sendall(domain.encode("utf-8"))

        response = client_socket.recv(4096).decode("utf-8")
        print("\nDNS Resolution Result:")
        print(response)

except ConnectionRefusedError:
    print("Error: DNS server is not running.")
except socket.timeout:
    print("Error: The server did not respond in time.")
except OSError as error:
    print("Network error:", error)

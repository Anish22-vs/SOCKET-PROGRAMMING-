"""
Socket Programming Demo
-----------------------
A small Python networking project that runs on localhost and demonstrates:
  1. TCP client-server communication
  2. UDP client-server communication
  3. A multi-client TCP server
  4. A simulated "secure" connection (SSL is only printed, not real encryption)

Run:  python main.py
"""

import socket
import threading
import time

HOST = "localhost"
TCP_PORT = 65432
UDP_PORT = 65433
MULTI_PORT = 65434
BUFFER_SIZE = 1024


# ---------------------------------------------------------------
# 1. TCP (connection-oriented)
# ---------------------------------------------------------------
def tcp_server():
    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server_socket.bind((HOST, TCP_PORT))
    server_socket.listen()
    print("TCP Server is listening...")

    conn, addr = server_socket.accept()
    print("TCP Connected by:", addr)

    data = conn.recv(BUFFER_SIZE)
    print("TCP Server received:", data.decode())

    conn.send(b"Hello Client! Message received securely.")
    conn.close()
    server_socket.close()


def tcp_client():
    time.sleep(1)  # give the server time to start listening
    client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    client_socket.connect((HOST, TCP_PORT))

    client_socket.send(b"Hello Server!")
    data = client_socket.recv(BUFFER_SIZE)

    print("TCP Client received:", data.decode())
    client_socket.close()


# ---------------------------------------------------------------
# 2. UDP (connectionless)
# ---------------------------------------------------------------
def udp_server():
    udp_socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    udp_socket.bind((HOST, UDP_PORT))
    print("UDP Server is ready...")

    data, addr = udp_socket.recvfrom(BUFFER_SIZE)
    print("UDP Server received:", data.decode(), "from", addr)
    udp_socket.close()


def udp_client():
    time.sleep(1)
    udp_socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    udp_socket.sendto(b"High-speed data packet", (HOST, UDP_PORT))
    udp_socket.close()


# ---------------------------------------------------------------
# 3. Multi-client TCP server
# ---------------------------------------------------------------
def handle_multi_client(conn, addr):
    print("Multi-client connected:", addr)
    data = conn.recv(BUFFER_SIZE)
    print("Multi-client received:", data.decode())
    conn.send(b"Message received by multi-client server")
    conn.close()


def multi_server(max_clients=1):
    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server_socket.bind((HOST, MULTI_PORT))
    server_socket.listen()
    print("Multi-client server running...")

    # max_clients lets the demo exit; remove the limit for a long-running server
    for _ in range(max_clients):
        conn, addr = server_socket.accept()
        threading.Thread(target=handle_multi_client, args=(conn, addr)).start()

    server_socket.close()


def multi_client():
    time.sleep(1)
    client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    client_socket.connect((HOST, MULTI_PORT))
    client_socket.send(b"Hello from multi client")
    response = client_socket.recv(BUFFER_SIZE)
    print("Multi-client response:", response.decode())
    client_socket.close()


# ---------------------------------------------------------------
# 4. Simulated secure connection
# ---------------------------------------------------------------
def simulate_ssl():
    # Real SSL/TLS would use ssl.wrap_socket / ssl.SSLContext.
    # This project only prints the message to illustrate the idea.
    print("Secure connection established using SSL (simulated)")


# ---------------------------------------------------------------
# Main: run each demo in order
# ---------------------------------------------------------------
def run_pair(server_fn, client_fn):
    server = threading.Thread(target=server_fn)
    client = threading.Thread(target=client_fn)
    server.start()
    client.start()
    server.join()
    client.join()


if __name__ == "__main__":
    run_pair(tcp_server, tcp_client)
    run_pair(udp_server, udp_client)
    run_pair(lambda: multi_server(1), multi_client)
    simulate_ssl()

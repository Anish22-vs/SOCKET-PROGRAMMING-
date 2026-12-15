# Socket Programming in Python

A second-year project that compares TCP and UDP and demonstrates how a TCP server can assign connections to separate threads. The client and server run on `localhost` inside one Python process using only the standard library.

## Run locally

Use Python 3.8 or later. There are no packages to install.

```bash
git clone https://github.com/Anish22-vs/SOCKET-PROGRAMMING-.git
cd SOCKET-PROGRAMMING-
python main.py
```

The script runs the demos in order and exits. Use `python3 main.py` if your system exposes Python under that command. If a port is busy, change its constant at the top of [`main.py`](main.py).

## What each demo shows

| Demo | Port | Behavior |
| --- | --- | --- |
| TCP request and reply | 65432 | The client opens a connection, sends a greeting, and reads the server’s reply. |
| UDP datagram | 65433 | The client sends one datagram without a connection handshake. The server prints the message and sender address. |
| Thread-per-client TCP server | 65434 | The server dispatches each accepted connection to its own thread. The default run launches one client. |
| Simulated SSL | — | The program prints an SSL status message as an illustration. It performs no TLS handshake or encryption. |

The TCP example uses `bind()`, `listen()`, `accept()`, and `connect()` to establish the connection, then `send()` and `recv()` to exchange short messages. The UDP example uses `sendto()` and `recvfrom()` to send and receive a single datagram. UDP provides no delivery or ordering guarantee. In the threaded TCP example, `multi_server(max_clients)` controls how many connections the server accepts before it closes the listening socket.

### Example output

```text
TCP Server received: Hello Server!
TCP Client received: Hello Client! Message received securely.
UDP Server received: High-speed data packet from ('127.0.0.1', 54344)
Multi-client response: Message received by multi-client server
Secure connection established using SSL (simulated)
```

The UDP sender port varies on each run. Both TCP examples send plaintext. The word “securely” in the greeting is part of the sample message.

## Files

- [`main.py`](main.py) contains the four demonstrations.
- [`.gitignore`](.gitignore) excludes Python bytecode and local editor files.

## References

- [Python Socket Programming HOWTO](https://docs.python.org/3/howto/sockets.html)
- [Python threading documentation](https://docs.python.org/3/library/threading.html)

## Screenshots

### Complete demo output

The output shows the TCP greeting and reply, the UDP datagram, and the threaded TCP server’s response on localhost. The final SSL line is a simulation.

![Complete socket programming demo output in Programiz](screenshots/full_output.png)

### TCP server and console

![Python TCP server code and console output, with a recorder overlay](screenshots/code_and_output.png)

### TCP client and UDP server

![Python TCP client and UDP server code alongside the console output](screenshots/tcp_server_code.png)

### UDP and threaded TCP results

![UDP datagram and threaded TCP response shown in the console](screenshots/udp_and_multi_client_code.png)

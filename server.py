import socket

HOST = "127.0.0.1"  # Listen on localhost
PORT = 65432        # Non-privileged port (> 1024)


def start_server():
    """Start a simple TCP server that accepts one client and echoes a message."""
    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    try:
        # Bind the socket to the address and port
        server_socket.bind((HOST, PORT))
        print(f"[SERVER] Bound to {HOST}:{PORT}")

        # Start listening for incoming connections
        server_socket.listen(1)  # backlog of 1 is fine for this demo
        print("[SERVER] Listening for incoming connections...")

        # Accept a client connection (blocking call)
        conn, addr = server_socket.accept()
        print(f"[SERVER] Connected by {addr}")

        # Use context manager so conn closes automatically
        with conn:
            # Receive data from the client
            data = conn.recv(1024)  # up to 1024 bytes
            if not data:
                print("[SERVER] No data received. Closing connection.")
                return

            message = data.decode("utf-8")
            print(f"[SERVER] Received from client: {message}")

            # Prepare and send a response
            response = f"Server received: {message}"
            conn.sendall(response.encode("utf-8"))
            print("[SERVER] Response sent. Closing connection.")

    except OSError as e:
        print(f"[SERVER] Socket error: {e}")
    except Exception as e:
        print(f"[SERVER] Unexpected error: {e}")
    finally:
        server_socket.close()
        print("[SERVER] Server socket closed. Shutting down.")


if __name__ == "__main__":
    start_server()

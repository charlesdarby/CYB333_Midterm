import socket

HOST = "127.0.0.1"  # Server address (localhost)
PORT = 65432        # Must match server port


def run_client():
    """Connect to the server, send a message, and print the response."""
    client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    try:
        print(f"[CLIENT] Connecting to {HOST}:{PORT} ...")
        client_socket.connect((HOST, PORT))
        print("[CLIENT] Connected to server.")

        # You can hard-code a test message or ask the user
        message = input("[CLIENT] Enter a message to send to the server: ")
        if not message:
            message = "Hello from client!"

        # Send the message
        client_socket.sendall(message.encode("utf-8"))
        print(f"[CLIENT] Sent: {message}")

        # Wait for response
        data = client_socket.recv(1024)
        if not data:
            print("[CLIENT] No response received from server.")
            return

        response = data.decode("utf-8")
        print(f"[CLIENT] Received from server: {response}")

    except ConnectionRefusedError:
        print("[CLIENT] Connection refused. Is the server running?")
    except OSError as e:
        print(f"[CLIENT] Socket error: {e}")
    except Exception as e:
        print(f"[CLIENT] Unexpected error: {e}")
    finally:
        client_socket.close()
        print("[CLIENT] Connection closed.")


if __name__ == "__main__":
    run_client()


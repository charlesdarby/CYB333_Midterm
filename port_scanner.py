import socket
import time
from datetime import datetime


def scan_port(host: str, port: int, timeout: float = 1.0) -> bool:
    """Return True if a port is open, False otherwise."""
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
        sock.settimeout(timeout)
        result = sock.connect_ex((host, port))
        return result == 0  # 0 means connection success (port appears open)


def run_scanner():
    print("=== SIMPLE PYTHON PORT SCANNER ===")

    # Get host input
    host = input("Enter host to scan (e.g., 127.0.0.1 or scanme.nmap.org): ").strip()

    # Validate host (DNS resolution)
    try:
        socket.gethostbyname(host)
    except socket.gaierror:
        print("[ERROR] Hostname cannot be resolved. Please check the host name.")
        return

    # Get port range input
    try:
        start_port = int(input("Enter start port: "))
        end_port = int(input("Enter end port: "))

        if start_port < 1 or end_port > 65535 or start_port > end_port:
            print("[ERROR] Invalid port range. Ports must be 1–65535 and start <= end.")
            return

    except ValueError:
        print("[ERROR] Port numbers must be integers.")
        return

    print(f"\n[SCANNER] {datetime.now()} - Scanning {host} from port {start_port} to {end_port}...\n")

    for port in range(start_port, end_port + 1):
        try:
            is_open = scan_port(host, port)
            timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

            if is_open:
                print(f"{timestamp}  [OPEN]   Port {port} is OPEN")
            else:
                print(f"{timestamp}  [CLOSED] Port {port} is closed")

        except TimeoutError:
            print(f"[WARN] Port {port} timed out.")
        except Exception as e:
            print(f"[ERROR] Unexpected error on port {port}: {e}")
            return

        # Polite delay for ethical scanning (and to avoid hammering the host)
        time.sleep(0.1)


if __name__ == "__main__":
    run_scanner()

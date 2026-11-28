import socket

def scan_port(host, port, timeout=1):
    """
    Attempts to connect to a specific port on the target host.
    Returns True if open, False otherwise.
    """
    try:
        # Create a TCP socket
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            s.settimeout(timeout)
            # Returns 0 if connection is successful
            result = s.connect_ex((host, port))
            return result == 0
    except Exception:
        return False

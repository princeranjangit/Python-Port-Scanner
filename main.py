import threading
import queue
from scanner import scan_port

# Thread-safe queue to store open ports
open_ports = []
port_queue = queue.Queue()

def worker(target):
    """Worker function for threads to pull from the queue."""
    while not port_queue.empty():
        try:
            port = port_queue.get(timeout=1)
            if scan_port(target, port):
                open_ports.append(port)
                print(f"[+] Port {port} is OPEN")
            port_queue.task_done()
        except:
            break

if __name__ == "__main__":
    print("--- Python Port Scanner ---")
    target = input("Enter target IP or hostname: ")

    try:
        start_port = int(input("Enter start port: "))
        end_port = int(input("Enter end port: "))
        if start_port > end_port:
            raise ValueError
    except ValueError:
        print("Invalid port range. Please enter valid integers.")
        exit()

    # Populate the queue
    for port in range(start_port, end_port + 1):
        port_queue.put(port)

    # Use 10 threads for faster scanning
    thread_list = []
    print(f"Scanning {target} from port {start_port} to {end_port}...")

    for _ in range(10):
        t = threading.Thread(target=worker, args=(target,))
        t.start()
        thread_list.append(t)

    # Wait for all threads to finish
    for t in thread_list:
        t.join()

    print("\n--- Scan Complete ---")
    if open_ports:
        print(f"Open ports: {sorted(open_ports)}")
    else:
        print("No open ports found in the specified range.")

import socket
import threading
from queue import Queue
import argparse
import sys
import time

# Thread-safe print lock to prevent text from overlapping in the console
print_lock = threading.Lock()
open_ports = []

def scan_port(target, port, timeout):
    """Attempts to connect to a specific port on the target host."""
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.settimeout(timeout)
        result = s.connect_ex((target, port))
        
        if result == 0:
            with print_lock:
                print(f"[+] Port {port:5} is OPEN")
            open_ports.append(port)
        s.close()
    except Exception:
        pass

def thread_manager(target, queue, timeout):
    """Pulls ports from the queue and passes them to the scanner."""
    while not queue.empty():
        try:
            port = queue.get_nowait()
            scan_port(target, port, timeout)
            queue.task_done()
        except Exception:
            break

def main():
    # Setup Command-Line Arguments (Makes it look and feel like a real tool)
    parser = argparse.ArgumentParser(description="A professional, multi-threaded TCP Port Scanner.")
    parser.add_argument("target", help="Target IP address or domain name (e.g., 127.0.0.1 or scanme.nmap.org)")
    parser.add_argument("-p", "--ports", default="1-1024", help="Port range to scan. Default is 1-1024 (e.g., 80-443)")
    parser.add_argument("-t", "--threads", type=int, default=50, help="Number of concurrent threads. Default is 50")
    parser.add_argument("--timeout", type=float, default=0.5, help="Connection timeout in seconds. Default is 0.5")
    
    args = parser.parse_args()

    # Parse and validate the port range
    try:
        if "-" in args.ports:
            start_port, end_port = map(int, args.ports.split("-"))
        else:
            start_port = end_port = int(args.ports)
        
        if start_port < 1 or end_port > 65535 or start_port > end_port:
            raise ValueError
    except ValueError:
        print("[ERROR] Invalid port range. Please use a format like 1-1024 (Range: 1-65535).")
        sys.exit(1)

    # Resolve target hostname to IP address
    try:
        target_ip = socket.gethostbyname(args.target)
    except socket.gaierror:
        print(f"[ERROR] Could not resolve hostname: {args.target}")
        sys.exit(1)

    print(f"\n{'='*40}")
    print(f" Scanning Target : {target_ip} ({args.target})")
    print(f" Ports Checked   : {start_port} to {end_port}")
    print(f" Active Threads  : {args.threads}")
    print(f"{'='*40}\n")

    start_time = time.time()

    # Queue up the ports
    queue = Queue()
    for port in range(start_port, end_port + 1):
        queue.put(port)

    # Spawn and start threads
    threads = []
    for _ in range(min(args.threads, queue.qsize())):
        t = threading.Thread(target=thread_manager, args=(target_ip, queue, args.timeout))
        t.daemon = True  # Allows script to exit cleanly if interrupted (Ctrl+C)
        threads.append(t)
        t.start()

    # Wait for all jobs to complete
    try:
        while not queue.empty():
            time.sleep(0.1)
        queue.join()
    except KeyboardInterrupt:
        print("\n[WARNING] Scan cancelled by user. Exiting...")
        sys.exit(0)

    end_time = time.time()

    # Final Report
    print(f"\n{'='*40}")
    print(f" Scan finished in: {round(end_time - start_time, 2)} seconds")
    print(f" Open Ports Found: {sorted(open_ports)}")
    print(f"{'='*40}\n")

if __name__ == "__main__":
    main()

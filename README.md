# Fast-TCP-Network-Scanner

A high-performance, multi-threaded network reconnaissance tool engineered in Python. This utility allows security analysts and network administrators to rapidly map network footprints by executing parallel TCP port scans. 

By leveraging concurrent threads and task queues, this scanner reduces host latency checkpoints for standard administrative ports (1–1024) from several minutes to under 5 seconds.

## Key Features
* **Multi-Threaded Architecture:** Utilizes Python's `threading` and `queue` libraries for parallel execution, maximizing throughput without CPU starvation.
* **Production-Grade CLI:** Dynamic command-line interface powered by `argparse` for customizable target, port range, thread count, and timeout limits.
* **Thread-Safe Logging:** Implements console printing synchronization locks (`threading.Lock`) to prevent text overlapping during high-speed scans.
* **Graceful Exception Handling:** Features input validation for standard port boundaries (1–65535), DNS resolution error catchings, and clean `Ctrl+C` keyboard interrupt handling.

## Core Cybersecurity Concepts Demonstrated
* **Active Reconnaissance:** Simulates the initial footprinting phases of a penetration test or vulnerability assessment.
* **Transport Layer Protocols:** Practical implementation of the TCP three-way handshake using raw socket objects and `connect_ex` error code tracking.
* **Network Latency Handling:** Optimizing network I/O blockings by fine-tuning socket connection timeouts.

## Installation & Requirements

No external dependencies are required. This project relies entirely on the standard Python 3 library.

1. Clone the repository:
```bash
git clone https://github.com
cd Fast-TCP-Network-Scanner
```

## Usage Examples

Run the tool from your terminal by passing the target IP address or hostname.

### Basic Scan (Scans standard ports 1-1024 using 50 threads)
```bash
python network_scanner.py 127.0.0.1
```

### Custom Port Range and High Thread Count
```bash
python network_scanner.py scanme.nmap.org -p 20-443 -t 100
```

### Specific Port Scan with Increased Timeout (for slower networks)
```bash
python network_scanner.py 192.168.1.1 -p 80 --timeout 1.5
```

## Disclaimer
This tool is developed strictly for educational purposes and authorized security auditing. Scanning networks without explicit prior permission from the owner is illegal and unethical.

import socket
from datetime import datetime

from .services import COMMON_PORTS


def scan_port(target,port,timeout=1):
    """Scans single port and returns tuple(port,status,service)"""

    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(timeout)

        result = sock.connect_ex((target, port))

        service = COMMON_PORTS.get(port, "unknown")

        if(result==0):
            status="OPEN"
        else:
            status= "CLOSED"

        sock.close()
        return port, status, service

    except socket.gaierror:
        return port, "ERROR", "Hostname resolution failed"
    except socket.error:
        return port, "ERROR", "Connection error"


 ## scan single port
def scan_single_port(target, port):
    print(f"\n[*] Scanning {target} on port {port}...")
    print(f"[*] Scan started at {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")

    port_num, status, service = scan_port(target, port)

    if status == "OPEN":
        print(f"[+] Port {port_num}/{service}: {status}")
    elif status == "CLOSED":
        print(f"[-] Port {port_num}/{service}: {status}")
    else:
        print(f"[!] Port {port_num}: {status} - {service}")

## scan multiple ports 
def scan_multiple_ports(target, port):
    print(f"\n[*] Scanning {target} on {len(ports)} ports...")
    print(f"[*] Scan started at {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("-" * 50)

    open_ports = []
    closed_ports = []

    for port in ports:
        port_num, status, service = scan_port(target, port)

        if status == "OPEN":
            print(f"[+] Port {port_num}/{service}: {status}")
            open_ports.append((port_num, service))
        elif status == "CLOSED":
            print(f"[-] Port {port_num}/{service}: {status}")
            closed_ports.append(port_num)
        else:
            print(f"[!] Port {port_num}: {status} - {service}")

    #Display summary
    print("-" * 50)
    print(f"\n[*] Scan completed at {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"[*] Total ports scanned: {len(ports)}")
    print(f"[*] Open ports: {len(open_ports)}")
    print(f"[*] Closed ports: {len(closed_ports)}")

    if open_ports:
        print("\n[+] Open ports found:")
        for port, service in open_ports:
            print(f"    {port}/{service}")

def scan_common_ports(target):
    ##Scan common ports
    ports = list(COMMON_PORTS.keys())
    print(f"\n[*] Scanning common ports on {target}...")
    scan_multiple_ports(target, ports)
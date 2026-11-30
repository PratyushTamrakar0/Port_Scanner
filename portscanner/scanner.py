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
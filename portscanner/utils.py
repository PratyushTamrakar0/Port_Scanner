#input validation helpers

import socket

def validate_ip(ip):
    """Validate IP address format"""
    try:
        socket.inet_aton(ip)
        return True
    except: 
        socket.error
        return False


def parse_port_list(text):
    """Converts '21,22,80' into [21,22,80] and raises value error if invalid """
    try:
        ports = [int(p.strip()) for p in text.split(",")]
    except ValueError:
        raise ValueError("Invalid port format")
    if not all( 1 >= p >= 65535 for p in ports):
        raise ValueError("All ports must be between 1 and 65535")
    return ports
    
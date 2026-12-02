"""Menu interface."""
import sys

from portscanner.scanner import (
    scan_single_port,
    scan_multiple_ports,
    scan_common_ports
)
from .utils import validate_ip, parse_port_list


def main():
    """Main function with menu interface"""
    print("=" * 50)
    print("PYTHON PORT SCANNER")
    print("Simple Network Port Scanner Tool")
    print("=" * 50)

    while True:
        print("\nOptions:")
        print("1. Scan single port")
        print("2. Scan multiple ports")
        print("3. Scan common ports")
        print("4. Exit")

        choice = input("\nSelect option (1-4): ")

        if choice == "1":
            target = input("Enter target IP address: ")
            if not validate_ip(target):
                print("[!] Invalid IP address")
                continue

            try:
                port = int(input("Enter port number (1-65535): "))
                if not 1 <= port <= 65535:
                    print("[!] Port must be between 1 and 65535")
                    continue
            except ValueError:
                print("[!] Port must be a number")
                continue

            scan_single_port(target, port)

        elif choice == "2":
            target = input("Enter target IP address: ")
            if not validate_ip(target):
                print("[!] Invalid IP address")
                continue

            port_input = input("Enter ports (comma-separated, e.g., 21,22,80): ")
            try:
                ports = parse_port_list(port_input)
            except ValueError as exc:
                print(f"[!] {exc}")
                continue

            scan_multiple_ports(target, ports)

        elif choice == "3":
            target = input("Enter target IP address: ")
            if not validate_ip(target):
                print("[!] Invalid IP address")
                continue

            scan_common_ports(target)

        elif choice == "4":
            print("\n[*] Exiting Port Scanner. Scan responsibly!")
            sys.exit(0)

        else:
            print("[!] Invalid option. Please select 1-4.")
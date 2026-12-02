import sys

from .cli import main

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n[!][!] Scan interupted by the user")
        print("[*] Exiting...")
        sys.exit(0)
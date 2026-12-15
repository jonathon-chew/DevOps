"""DNS lookup.

Report:

- Resolved IPv4 and IPv6 addresses
- Reverse DNS names
- Resolver errors and timeouts
"""

import argparse
import socket

def main(args: argparse.Namespace):
    """Main entry point."""

    try:
        if args.ip[:3] != "10." and args.ip[:4] != "172." and args.ip[:4] != "192.":
            print(socket.gethostbyaddr(args.ip))
    except Exception as e:
        print(e)

    try:
        print(socket.getaddrinfo(host=args.ip, port=args.port))
    except Exception as e:
        print(e)

if __name__ == "__main__":

    flags = argparse.ArgumentParser()
    flags.add_argument("--ip", "--ip-address", required=True)
    flags.add_argument("--port", required=False)
    args = flags.parse_args()

    main(args)

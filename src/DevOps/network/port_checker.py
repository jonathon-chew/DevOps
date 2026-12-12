"""Check one or more hosts for reachable TCP ports.

Users can scan selected ports or ranges to troubleshoot connectivity and
confirm which services are exposed on a host.
"""

import re
import socket
import sys
from typing import Any

from pyflags.flag import Flags
import Adonis


RANGE_DEFAULT = list(range(0, 80))
PORT_DEFAULT = [53, 80, 443]


def is_ip_address(value: str) -> bool:
    """Return whether *value* is an IPv4 address."""
    return bool(re.match(r"^(?:(?:25[0-5]|2[0-4][0-9]|[01]?[0-9][0-9]?)\.){3}(?:25[0-5]|2[0-4][0-9]|[01]?[0-9][0-9]?)$", value))


def cli() -> Flags:
    """Parse command-line options for the scanner."""
    flags = Flags()
    flags.add(["--range"], "The range of ports that should be scanned", list[int], default=RANGE_DEFAULT, custom_parse=int, validator=lambda value: value <= 65535)
    flags.add(["--ports"], "The list of ports that should be scanned", list[int], default=PORT_DEFAULT, custom_parse=int, validator=lambda value: value <= 65535)
    flags.add(["--ip"], "The IP to be scanned", str, validator=is_ip_address)
    flags.add(["--timeout"], "The number of seconds before the scan should time out", float, default=0.2)
    flags.add(["--ip-range"], "The IP range to be scanned", list[str], validator=is_ip_address)
    flags.add(["--help", "-h"], "Display the help menu", bool)
    flags.add(["--verbose"], "Print every port result", bool, False)
    flags.parse_and_resolve(sys.argv[1:])
    return flags


def is_port_open(host: str, port: int, flags: Flags) -> dict[str, Any]:
    """Try to connect to *host*:*port* and return the result."""
    connection = socket.socket()
    try:
        connection.settimeout(flags.timeout)
        connection.connect((host, port))
        return {"open": True, "reason": ""}
    except Exception as error:
        return {"open": False, "reason": str(error)}
    finally:
        connection.close()


def print_port_result(ip: str, port: int, flags: Flags) -> bool:
    """Print one port result and return whether the port is open."""
    response = is_port_open(ip, port, flags)
    if response["open"]:
        Adonis.PrintInfo(f"\n[+] {ip}:{port} is open", end="\n")
        return True
    message = f"[!] {ip}:{port} is closed {response['reason']}"
    if "timed out" in response["reason"]:
        message = f"[!] {ip}:{port} timed out {response['reason']}"
    Adonis.PrintWarning(f"\x1b[2K{message}", end="\n" if flags.verbose else "\r")
    return False


def scan_ports(ip: str, flags: Flags) -> bool:
    """Scan the requested ports on *ip* and return whether any are open."""
    if flags.range != RANGE_DEFAULT:
        ports = range(min(flags.range), max(flags.range) + 1)
    elif flags.ports != PORT_DEFAULT:
        ports = flags.ports
    else:
        ports = PORT_DEFAULT
    return any(print_port_result(ip, port, flags) for port in ports)


def main() -> None:
    """Run the port scanner CLI."""
    flags = cli()
    if flags.help:
        print(flags.help_text_ordered())
        return
    if flags.ip is None and len(flags.ip_range) == 0:
        Adonis.PrintError("No IP addresses found in the input")
        print(flags.help_text_ordered())
        return
    hosts = flags.ip_range or [flags.ip]
    seen = False
    for ip in hosts:
        try:
            print(f"Looking at: {socket.gethostbyaddr(ip)[0]}") # type:ignore
        except Exception:
            pass
        seen = scan_ports(ip, flags) or seen # type:ignore
    if not seen:
        print(f"No open ports found: {', '.join(hosts)}") # type:ignore


if __name__ == "__main__":
    main()

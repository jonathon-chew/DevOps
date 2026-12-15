"""SSL/TLS certificate checker.

Report:

- Certificate subject and issuer
- Certificate expiry date
- Days remaining before expiry
- Validation and connection errors
"""

import argparse
from datetime import datetime, timezone
import socket
import ssl

def main(args: argparse.Namespace):

    host = args.host
    context = ssl.create_default_context()

    with socket.create_connection((host, 443)) as sock:
        with context.wrap_socket(sock, server_hostname=host) as tls:
            print("TLS version:", tls.version())
            print("Cipher:", tls.cipher()[0])  # type: ignore

            cert = tls.getpeercert()

            assert isinstance(cert, dict)

            expiry = datetime.strptime(
                cert["notAfter"], "%b %d %H:%M:%S %Y %Z"  # type: ignore
            ).replace(tzinfo=timezone.utc)
            print(
                f"Expires: {expiry} in {(datetime(expiry.year, expiry.month, expiry.day) - datetime.now()).days} days"
            )

            print(f"Issued by: {cert.get("issuer", None)[1][0][1]}") # type: ignore


if __name__ == "__main__":

    flags = argparse.ArgumentParser()
    flags.add_argument("--host", required=True)
    args = flags.parse_args()

    main(args)

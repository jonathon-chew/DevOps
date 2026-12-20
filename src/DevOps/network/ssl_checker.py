"""SSL/TLS certificate checker.

Report:

- Certificate subject and issuer
- Certificate expiry date
- Days remaining before expiry
- Validation and connection errors
"""

import argparse
from datetime import datetime, timezone
import json
import socket
import ssl

def main(args: argparse.Namespace) -> int:

    host = args.host
    context = ssl.create_default_context()

    try:
        with socket.create_connection((host, 443), timeout=10) as sock:
            with context.wrap_socket(sock, server_hostname=host) as tls:
                print("TLS version:", tls.version())
                print("Cipher:", tls.cipher()[0])  # type: ignore

                cert = tls.getpeercert()

                assert isinstance(cert, dict)

                expiry = datetime.strptime(
                    cert["notAfter"], "%b %d %H:%M:%S %Y %Z"  # type: ignore
                ).replace(tzinfo=timezone.utc)
                remaining = expiry - datetime.now(timezone.utc)
                print(
                    f"Expires: {expiry} in {remaining.days} days"
                )

                issuer = dict(
                    (key, value)
                    for rdn in cert.get("issuer", ())
                    for key, value in rdn
                )

                print(f"Issued by: {issuer.get('organizationName', 'Unknown')}")
    
    except socket.gaierror as e:
        print(f"DNS resolution failed: {e}")
        return 2

    except TimeoutError as e:
        print(f"Connection timed out: {e}")
        return 2

    except ConnectionRefusedError as e:
        print(f"Connection refused: {e}")
        return 2

    except ssl.SSLCertVerificationError as e:
        print(f"Certificate verification failed: {e}")
        return 2
    
    except ssl.SSLError as e:
        print(f"TLS/SSL error: {e}")
        return 2

    except OSError as e:
        print(f"Socket/network error: {e}")
        print(f"Errno: {e.errno}")
        if isinstance(e.errno, int):
            return e.errno
        return 2

    except Exception as e:
        print(e)
        return 2

    return 0


if __name__ == "__main__":

    flags = argparse.ArgumentParser()
    flags.add_argument("--host", default=None)
    flags.add_argument("--json", default=None)
    flags.add_argument("--yaml", default=None)
    flags.add_argument("--toml", default=None)
    args = flags.parse_args()

    if args.host is None and args.json is None and args.yaml is None and args.toml is None:
        print(flags.print_help())
        raise SystemExit(1)

    if not args.json and not args.yaml and args.toml:
        raise SystemExit(main(args))

    if args.json:
        with open(args.json, "r") as r:
            file = json.loads(r.read())

        for host in file.get("hosts", None):
            main(host)
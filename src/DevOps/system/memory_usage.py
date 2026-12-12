"""Make current memory pressure visible during troubleshooting.

Users can report RAM usage and related memory statistics to understand whether
the host is under memory pressure.
"""

import psutil

import utils

def main():
    """Main entry point."""
    cpu = psutil.cpu_percent(interval=1)
    ram = psutil.virtual_memory()

    print(f"CPU Useage (%) {cpu}")

    print(f"RAM Useage (%): {ram.percent}")
    print(f"RAM used: {utils.human_readable(ram.used)}")


if __name__ == "__main__":
    main()

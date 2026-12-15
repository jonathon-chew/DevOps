"""Memory usage report.

Report:

- Total memory
- Used memory
- Available memory
- Used and available percentages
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

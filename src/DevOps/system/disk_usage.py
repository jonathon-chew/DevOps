"""Measure disk usage and report capacity, free space, and warning levels.

Users can inspect a path, apply warning and critical thresholds, and optionally
write the result as JSON for monitoring or follow-up automation.
"""

import argparse
from dataclasses import dataclass
import json
import os
import shutil

import utils


@dataclass
class DiskUsage:
    total: int
    used: int
    free: int

    @property
    def percent_free(self) -> float:
        return (self.free / self.total) * 100

    @property
    def percent_used(self) -> float:
        return (self.used / self.total) * 100

    def status(self, warning: float, critical: float) -> str:

        if warning > self.percent_used:
            return "WARNING" if self.percent_used > warning else "OK"

        if critical > self.percent_used:
            return "CRITICAL" if self.percent_used > critical else "OK"

        return "OK"

    def as_dict(self, human_readable= True):
        return {
            "total_bytes": utils.human_readable(self.total) if human_readable else self.total,
            "used_bytes": utils.human_readable(self.used) if human_readable else self.used,
            "free_bytes": utils.human_readable(self.free) if human_readable else self.free,
            "percent_free": round(self.percent_free, 2),
            "percent_used": round(self.percent_used, 2),
        }

def get_disk_usage(path: str = "/") -> DiskUsage:
    usage = shutil.disk_usage(path)

    return DiskUsage(total=usage.total, used=usage.used, free=usage.free)


def main(args: argparse.Namespace) -> int:

    disk = get_disk_usage(args.path)
    exit_code = 0

    if args.human:
        print(f"Disk usage: {disk.percent_used:.2f}%")
        print(f"Disk free:  {disk.percent_free:.2f}%")

    print(f"Disk total: {utils.human_readable(disk.total, 2)}")

    if args.warn is not None and disk.percent_used > args.warn:
        print(f"Disk usage: {disk.percent_used:.2f}%")
        exit_code = 1

    if args.critical is not None and disk.percent_used > args.critical:
        print(f"Disk usage: {disk.percent_used:.2f}%")
        exit_code = 2

    if args.json:
        with open("./output.json", "w") as w:
            json.dump(disk.as_dict(), w, indent=2)

    return exit_code


if __name__ == "__main__":

    flags = argparse.ArgumentParser()

    flags.add_argument("--path", default="/")
    flags.add_argument("--warn", type=float)
    flags.add_argument("--critical", type=float)
    flags.add_argument("--json", action="store_true", default=False)
    flags.add_argument("--human", action="store_true", default=False, help="Display human-readable disk information.")

    args = flags.parse_args()

    if not os.path.isdir(args.path):
        raise OSError("Folder not found")

    raise SystemExit(main(args))

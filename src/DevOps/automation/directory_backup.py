"""Create a separate copy of a directory tree for recovery or migration.

Users can back up a directory to a new destination before maintenance,
deployment, or other changes that could put the original data at risk.
"""

import argparse
import shutil
from pathlib import Path


def backup_directory(source: str | Path, destination: str | Path) -> Path:
    """Copy *source* recursively to *destination* and return the destination."""
    source_path = Path(source).expanduser().resolve()
    destination_path = Path(destination).expanduser().resolve()
    if not source_path.is_dir():
        raise NotADirectoryError(source_path)
    if destination_path.exists():
        raise FileExistsError(destination_path)
    shutil.copytree(source_path, destination_path)
    return destination_path


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", help="Directory to back up")
    parser.add_argument("destination", help="Directory where the backup is created")
    args = parser.parse_args()
    print(f"Created backup at {backup_directory(args.source, args.destination)}")


if __name__ == "__main__":
    main()

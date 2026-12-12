"""Find empty files and files above a configurable size threshold."""

import argparse
import os
from dataclasses import dataclass, field
from pathlib import Path


@dataclass
class FileReport:
    """Collected filesystem findings."""

    empty_files: list[Path] = field(default_factory=list)
    large_files: list[tuple[Path, int]] = field(default_factory=list)


def gitignore_entries(root: Path) -> list[str]:
    """Read non-comment entries from all `.gitignore` files below *root*."""
    entries: list[str] = []
    for ignore_file in root.rglob(".gitignore"):
        try:
            entries.extend(
                line.split("#", 1)[0].strip()
                for line in ignore_file.read_text().splitlines()
                if line.split("#", 1)[0].strip()
            )
        except OSError:
            continue
    return entries


def is_ignored(path: Path, root: Path, entries: list[str]) -> bool:
    """Apply the project's simple path/name-based ignore behavior."""
    relative = path.relative_to(root)
    parts = set(relative.parts)
    return any(entry in parts or entry == str(relative) for entry in entries)


def scan_files(
    folder: str | os.PathLike[str],
    large_file_size: int = 1024**2,
    use_gitignore: bool = True,
) -> FileReport:
    """Scan *folder* for empty and oversized files."""
    root = Path(folder).expanduser().resolve()
    if not root.is_dir():
        raise NotADirectoryError(root)

    ignored = gitignore_entries(root) if use_gitignore else []
    report = FileReport()
    for path in root.rglob("*"):
        if not path.is_file() or (use_gitignore and is_ignored(path, root, ignored)):
            continue
        try:
            size = path.stat().st_size
        except OSError:
            continue
        if size == 0:
            report.empty_files.append(path)
        elif size > large_file_size:
            report.large_files.append((path, size))
    return report


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--folder-path", "-f", default=".")
    parser.add_argument("--large-files", "-l", type=int, default=1024**2)
    parser.add_argument("--dont-use-git-ignore", "-i", action="store_true")
    args = parser.parse_args()

    report = scan_files(
        args.folder_path,
        large_file_size=args.large_files,
        use_gitignore=not args.dont_use_git_ignore,
    )
    for path in report.empty_files:
        print(f"EMPTY, {path}")
    for path, size in report.large_files:
        print(f"LARGE, {path}, {size} bytes")


if __name__ == "__main__":
    main()

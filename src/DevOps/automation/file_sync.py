"""File synchronisation.

Report:

- Source and destination paths
- Files added or updated
- Files removed or skipped
- Synchronisation errors
"""

import argparse
import filecmp
import os
import shutil

def main(arguments: argparse.Namespace) -> int:
    """Main entry point."""

    exit_code = 0

    f1_same, f2_same = False, False

    if arguments.master == arguments.file2:
        f1_same = filecmp.cmp(f1=arguments.master, f2=arguments.file1, shallow=False)
        f2_same = True

    elif arguments.master == arguments.file1:
        f2_same = filecmp.cmp(f1=arguments.master, f2=arguments.file2, shallow=False)
        f1_same = True
    
    if f1_same and f2_same:
        return exit_code

    if arguments.master == arguments.file1:
        shutil.copy2(src=arguments.file1, dst=arguments.file2)
    elif arguments.master == arguments.file2:
        shutil.copy2(src=arguments.file2, dst=arguments.file1)
    elif arguments.master != arguments.file1 and arguments.master != arguments.file2:
        shutil.copy2(src=arguments.file1, dst=arguments.file2)
        shutil.copy2(src=arguments.file2, dst=arguments.file1)
    
    return exit_code

if __name__ == "__main__":

    flags = argparse.ArgumentParser()
    flags.add_argument("--file1", required=True)
    flags.add_argument("--file2", required=True)
    flags.add_argument("--master", required=True)
    args = flags.parse_args()

    if not os.path.isfile(args.file1) or not os.path.isfile(args.file2):
        print(f"Does file 1 exist? {os.path.isfile(args.file1)}\nDoes file 2 exist? {os.path.isfile(args.file2)}")
        raise SystemExit(2)

    if not os.path.isfile(args.master):
        print("master is not set")
        raise SystemExit(2)

    raise SystemExit(main(args))

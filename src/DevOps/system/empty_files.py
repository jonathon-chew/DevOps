"""Find empty files in a directory while respecting project ignore patterns.

Users can locate files that consume no storage and may be safe to remove,
without scanning paths excluded by the project's ignore configuration.
"""

import argparse
import os

import utils

class RepoStats():
    def __init__(self):
        self.files, self.small_files = [], []
        self.counter = 0
        self.file_and_size = {}

    def add_file(self, file_name):
        self.files.append(file_name)
        self.counter += 1

        if not os.path.exists(file_name):
            errorValue = f"{file_name} is not a file name"
            raise ValueError(errorValue)

        if os.stat(file_name).st_size == 0:
            self.file_and_size[file_name] = utils.human_readable(os.stat(file_name).st_size)
            self.small_files = file_name

    def return_file(self):
        return self.files

    def return_file_numbers(self):
        return self.counter

    def return_stats(self):
        return self.file_and_size


def find_git_ignore() -> list[str]:
    contents: list[str] = []
    for root, _, files in os.walk("."):
        for file in files:
            if not file == ".gitignore":
                continue

            file_path = os.path.join(root, file)

            with open(file_path, "r") as r:
                contents.extend(r.readlines())

    if not contents:
        return []

    return_files_and_folders: list[str] = []

    for i in contents:
        # Stop at comments
        up_to_comment = i.strip().split("#")[0]
        if len(up_to_comment) == 0:
            continue
        return_files_and_folders.append(up_to_comment)

    return return_files_and_folders


def main():

    gitIgnoreFile = find_git_ignore()

    flags = argparse.ArgumentParser()
    flags.add_argument("--folder-path", "-f")
    flags.add_argument("--dont-use-git-ignore", "-i", action="store_false", default=True)
    args = flags.parse_args()

    if not args.folder_path:
        path = input("What folder do you want to look for empty/large files in?\n")
    else:
        path = args.folder_path

    stats = RepoStats()

    if not os.path.exists(path):
        errorValue = f"{path} is not appear to exist"
        raise FileNotFoundError(errorValue)

    for root, _, files in os.walk(path):
        for file in files:
            file_path = os.path.join(root, file)

            if args.dont_use_git_ignore:
                if file_path in gitIgnoreFile or root in gitIgnoreFile or file in gitIgnoreFile or any(dir in file_path.split(os.sep) for dir in gitIgnoreFile if not os.path.isfile(dir)):
                    continue

            if not os.path.exists(file_path):
                continue

            if os.stat(file_path).st_size == 0:
                stats.add_file(file_path)

    print("\n".join([f"{k}, {v}" for k, v in stats.return_stats().items()]))


if __name__ == "__main__":
    main()

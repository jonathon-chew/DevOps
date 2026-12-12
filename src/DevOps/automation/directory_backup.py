"""Back up the Projects and Documentation directories."""

import os
import shutil


def main() -> None:
    """Copy the original backup script's two directory trees."""
    original_location = "/Users/hunteradder626/Desktop/Python/Projects"
    new_location = "/Users/hunteradder626/Desktop/BackUp/Projects"

    # Getting all the files in the source directory.
    os.listdir(original_location)
    shutil.copytree(original_location, new_location)

    original_location = "/Users/hunteradder626/Desktop/Python/Documentation"
    new_location = "/Users/hunteradder626/Desktop/BackUp/Documentation"

    # Getting all the files in the source directory.
    os.listdir(original_location)
    shutil.copytree(original_location, new_location)


if __name__ == "__main__":
    main()

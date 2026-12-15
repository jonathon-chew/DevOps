"""Tests for directory backup behavior."""

import tempfile
import unittest
from pathlib import Path

import path_setup
from DevOps.automation.directory_backup import backup_directory


class TestDirectoryBackup(unittest.TestCase):
    def test_copies_directory_tree(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            source = root / "source"
            destination = root / "destination"
            (source / "nested").mkdir(parents=True)
            (source / "nested" / "file.txt").write_text("contents")

            result = backup_directory(source, destination)

            self.assertEqual(result, destination.resolve())
            self.assertEqual((destination / "nested" / "file.txt").read_text(), "contents")

    def test_rejects_existing_destination(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            source = root / "source"
            destination = root / "destination"
            source.mkdir()
            destination.mkdir()

            with self.assertRaises(FileExistsError):
                backup_directory(source, destination)


if __name__ == "__main__":
    unittest.main()


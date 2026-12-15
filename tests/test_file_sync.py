"""Tests for file synchronisation behavior."""

import argparse
import tempfile
import unittest
from pathlib import Path

import path_setup
from DevOps.automation import file_sync


class TestFileSync(unittest.TestCase):
    def test_copies_master_to_other_file(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            file1 = root / "file1.txt"
            file2 = root / "file2.txt"
            file1.write_text("master")
            file2.write_text("old")

            result = file_sync.main(argparse.Namespace(
                master=str(file1), file1=str(file1), file2=str(file2)
            ))

            self.assertEqual(result, 0)
            self.assertEqual(file2.read_text(), "master")

    def test_does_not_copy_when_files_match(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            file1 = root / "file1.txt"
            file2 = root / "file2.txt"
            file1.write_text("same")
            file2.write_text("same")

            with unittest.mock.patch.object(file_sync.shutil, "copy2") as copy:
                result = file_sync.main(argparse.Namespace(
                    master=str(file1), file1=str(file1), file2=str(file2)
                ))

            self.assertEqual(result, 0)
            copy.assert_not_called()


if __name__ == "__main__":
    unittest.main()


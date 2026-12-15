"""Tests for largest-file tracking."""

import unittest

import path_setup
from DevOps.system.large_files import LargestFiles


class TestLargeFiles(unittest.TestCase):
    def test_keeps_largest_entries_sorted(self):
        files = LargestFiles(2)
        files.add("small", 10, False, "")
        files.add("large", 30, False, "")
        files.add("medium", 20, False, "")
        self.assertEqual(
            [(entry.file_path, entry.file_size) for entry in files.snapshot()],
            [("large", 30), ("medium", 20)],
        )

    def test_converts_bytes_for_display(self):
        self.assertEqual(LargestFiles(1)._convert_bytes(1024), "1.02 Kb")


if __name__ == "__main__":
    unittest.main()


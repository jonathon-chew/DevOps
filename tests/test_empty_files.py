"""Tests for empty-file tracking."""

import tempfile
import unittest
from pathlib import Path

import path_setup
from DevOps.system.empty_files import RepoStats


class TestEmptyFiles(unittest.TestCase):
    def test_tracks_empty_file(self):
        with tempfile.TemporaryDirectory() as temporary:
            file_path = Path(temporary) / "empty.txt"
            file_path.touch()
            stats = RepoStats()
            stats.add_file(str(file_path))
            self.assertEqual(stats.return_file_numbers(), 1)
            self.assertIn(str(file_path), stats.return_stats())

    def test_rejects_missing_file(self):
        with self.assertRaises(ValueError):
            RepoStats().add_file("/path/that/does/not/exist")


if __name__ == "__main__":
    unittest.main()


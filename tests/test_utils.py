"""Tests for byte formatting helpers."""

import unittest

import path_setup
from DevOps.system.utils import human_readable


class TestUtils(unittest.TestCase):
    def test_formats_bytes(self):
        self.assertEqual(human_readable(512), "512b")
        self.assertEqual(human_readable(1024), "1.0 Kb")
        self.assertEqual(human_readable(1024**2), "1.0 Mb")


if __name__ == "__main__":
    unittest.main()


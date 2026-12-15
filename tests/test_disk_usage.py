"""Tests for disk usage calculations."""

import unittest

import path_setup
from DevOps.system.disk_usage import DiskUsage


class TestDiskUsage(unittest.TestCase):
    def test_calculates_percentages(self):
        usage = DiskUsage(total=1000, used=250, free=750)
        self.assertEqual(usage.percent_used, 25)
        self.assertEqual(usage.percent_free, 75)

    def test_serializes_raw_values(self):
        usage = DiskUsage(total=1000, used=250, free=750)
        self.assertEqual(usage.as_dict(human_readable=False), {
            "total_bytes": 1000, "used_bytes": 250, "free_bytes": 750,
            "percent_free": 75.0, "percent_used": 25.0,
        })


if __name__ == "__main__":
    unittest.main()


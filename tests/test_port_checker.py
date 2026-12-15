"""Tests for TCP port checker validation."""

import unittest

import path_setup
try:
    from DevOps.network.port_checker import is_ip_address
except ModuleNotFoundError:
    is_ip_address = None


@unittest.skipUnless(is_ip_address is not None, "port checker dependencies are not installed")
class TestPortChecker(unittest.TestCase):
    def test_accepts_valid_ipv4_address(self):
        assert(is_ip_address is not None)
        self.assertTrue(is_ip_address("192.168.1.10"))

    def test_rejects_invalid_ipv4_address(self):
        assert(is_ip_address is not None)
        self.assertFalse(is_ip_address("999.1.1.1"))
        self.assertFalse(is_ip_address("localhost"))


if __name__ == "__main__":
    unittest.main()


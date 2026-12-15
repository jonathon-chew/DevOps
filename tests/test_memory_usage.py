"""Tests for memory usage output."""

import unittest
from unittest.mock import patch

import path_setup
try:
    from DevOps.system import memory_usage
except ModuleNotFoundError:
    memory_usage = None


@unittest.skipUnless(memory_usage is not None, "psutil is not installed")
class TestMemoryUsage(unittest.TestCase):
    @patch("DevOps.system.memory_usage.utils.human_readable", return_value="1 Gb")
    @patch("DevOps.system.memory_usage.psutil.virtual_memory")
    @patch("DevOps.system.memory_usage.psutil.cpu_percent", return_value=12.5)
    def test_reports_cpu_and_memory(self, cpu_percent, virtual_memory, human_readable):
        virtual_memory.return_value = type("Memory", (), {"percent": 50, "used": 1})()

        with patch("builtins.print") as print_output:
            assert(memory_usage is not None)
            memory_usage.main()

        self.assertTrue(any("12.5" in call.args[0] for call in print_output.call_args_list))
        self.assertTrue(any("50" in call.args[0] for call in print_output.call_args_list))
        virtual_memory.assert_called_once_with()


if __name__ == "__main__":
    unittest.main()


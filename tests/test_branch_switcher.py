"""Tests for Git branch switching behavior."""

import unittest
from unittest.mock import patch

import path_setup
try:
    from DevOps.git import branch_switcher
except ModuleNotFoundError:
    branch_switcher = None


@unittest.skipUnless(branch_switcher is not None, "questionary is not installed")
class TestBranchSwitcher(unittest.TestCase):
    @patch("DevOps.git.branch_switcher.questionary.select")
    @patch("DevOps.git.branch_switcher.subprocess.run")
    def test_switches_to_selected_branch(self, run, select):
        run.side_effect = [
            type("Result", (), {"returncode": 0, "stdout": "* main\n  feature", "stderr": ""})(),
            type("Result", (), {"returncode": 0, "stdout": "", "stderr": ""})(),
        ]
        select.return_value.ask.return_value = "  feature"

        assert(branch_switcher is not None)
        self.assertEqual(branch_switcher.main(), 0)
        self.assertEqual(run.call_args_list[1].args[0], ["git", "switch", "feature"])

    @patch("DevOps.git.branch_switcher.subprocess.run")
    def test_returns_error_when_branch_listing_fails(self, run):
        run.return_value = type(
            "Result", (), {"returncode": 1, "stdout": "", "stderr": "not a repository"}
        )()
        assert(branch_switcher is not None)
        self.assertEqual(branch_switcher.main(), 1)


if __name__ == "__main__":
    unittest.main()


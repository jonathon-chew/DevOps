"""Interactive Git branch switcher.

Provide:

- Local branch listing
- Branch selection
- Switching to the selected branch with ``git switch``
- Clear handling for the current branch and uncommitted changes
"""

import subprocess

import questionary


def main() -> int:
    """Main entry point."""

    cmd = subprocess.run(["git", "branch"], capture_output=True, text=True)

    if cmd.returncode != 0:
        print(f"[ERROR] {cmd.stderr}")
        return 1

    branches = [branch for branch in cmd.stdout.split("\n") if branch]

    response = questionary.select(
        "Which branch do you want to switch to?", choices=branches
    ).ask()

    if response is None:
        return 2

    if response[0] == "*":
        response = response[1:]

    switch = subprocess.run(
        ["git", "switch", response.strip()], capture_output=True, text=True
    )

    if switch.returncode != 0:
        print(switch.stderr)
        return 1

    return 0


if __name__ == "__main__":
    raise SystemExit(main())

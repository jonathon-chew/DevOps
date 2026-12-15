# DevOps Utilities

Focused command-line utilities for routine development and operations work.
They are designed to be run directly from a terminal or called from shell and
CI scripts without requiring a larger monitoring platform.

## Implemented utilities

The following scripts currently contain runnable implementations:

- `automation/directory_backup.py` — copy a directory tree to a new destination.
- `automation/file_sync.py` — synchronise two files using a selected master.
- `network/port_checker.py` — scan hosts for open TCP ports.
- `system/cpu_usage.py` — report current CPU usage.
- `system/disk_usage.py` — report capacity, thresholds, and optional JSON output.
- `system/empty_files.py` — find empty files while respecting ignore patterns.
- `system/large_files.py` — find the largest files in a directory tree.
- `system/memory_usage.py` — report current RAM usage.

These utilities are useful for pre-deployment checks, troubleshooting, basic
host inspection, cleanup, backup preparation, and small automation jobs.

## Examples

Create a directory backup:

~~~bash
python3 src/DevOps/automation/directory_backup.py ./project ./project-backup
~~~

Synchronise two files using the first file as the master:

~~~bash
python3 src/DevOps/automation/file_sync.py \
  --file1 ./config.local \
  --file2 ./config.backup \
  --master ./config.local
~~~

Check common service ports on a host:

~~~bash
python3 src/DevOps/network/port_checker.py --ip 192.168.1.10
~~~

Check disk usage and thresholds:

~~~bash
python3 src/DevOps/system/disk_usage.py --path / --warn 80 --critical 90 --human
~~~

Write disk information to `output.json`:

~~~bash
python3 src/DevOps/system/disk_usage.py --path . --json
~~~

Find empty files:

~~~bash
python3 src/DevOps/system/empty_files.py --folder-path .
~~~

Report the ten largest files:

~~~bash
python3 src/DevOps/system/large_files.py --count 10
~~~

## Design targets

The remaining modules document the intended user-facing design for backup
verification and configuration backup, server inventory, Docker inspection,
log analysis, DNS and HTTP checks, SSL checks, security auditing, process
monitoring, system information, and uptime reporting. They currently contain
scaffolding rather than complete commands and are not advertised as usable
features yet.

## Project layout

~~~text
src/DevOps/
├── automation/   directory backups and file synchronisation
├── docker/       planned container and image checks
├── logs/         planned log scanning and analysis
├── network/      port checks; other checks are planned
├── security/     planned login and account auditing
└── system/       CPU, disk, memory, and file checks
tests/            unittest modules corresponding to source modules
~~~

## Running tests

~~~bash
python3 -m unittest discover -s tests -p 'test_*.py'
~~~

The current test files provide the unittest structure for each source module.

## Requirements

Install dependencies before using utilities that rely on external packages:

~~~bash
python3 -m pip install -r requirements.txt
~~~

Dependencies include `psutil` for system metrics and the project utilities
`Adonis` and `pyflags` for terminal output and command-line parsing.

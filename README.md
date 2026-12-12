# DevOps Utilities

Small command-line utilities for routine work operating, checking, and
troubleshooting development and production environments.

The project is useful when a full monitoring platform would be unnecessary:
each utility does one focused job, can be run from a terminal, and can be used
as a building block in a shell script or CI job. The tools are organised by
the question they answer rather than by a single all-in-one command.

## What you can do today

### Inspect a system

- Check disk capacity and free space for a path.
- Apply warning and critical disk-usage thresholds for scripts or monitoring.
- Export disk-usage details as JSON.
- Display current memory usage.
- Find empty files that may be safe to remove.
- Scan a directory tree and report its largest files.

### Check a network

- Scan a host, a list of hosts, selected TCP ports, or a port range.
- Distinguish open, closed, and timed-out port checks.
- Check HTTP endpoint availability.
- Inspect DNS results, network interfaces, and SSL/TLS certificate state.

### Protect and understand operational data

- Copy a directory tree to a new backup destination.
- Verify and manage backup workflows.
- Synchronise files and protect configuration data.
- Review server inventory and Docker container or image state.
- Scan, summarise, and analyse operational logs.

The directory-backup, port-checking, disk-usage, empty-file, largest-file,
and memory-usage utilities contain the current working implementations. The
remaining modules define the same focused interfaces and user-facing intent
while their implementation is being completed.

## Examples

Create a directory backup:

~~~bash
python3 src/DevOps/automation/directory_backup.py ./project ./project-backup
~~~

Check common service ports on a host:

~~~bash
python3 src/DevOps/network/port_checker.py --ip 192.168.1.10
~~~

Scan a custom port range:

~~~bash
python3 src/DevOps/network/port_checker.py --ip 192.168.1.10 --range 8000 8100
~~~

Check disk usage and return a critical exit code when required:

~~~bash
python3 src/DevOps/system/disk_usage.py --path / --warn 80 --critical 90 --human
~~~

Write disk information to output.json:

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

## Project layout

~~~text
src/DevOps/
├── automation/   backups, synchronisation, and inventory
├── docker/       container and image checks
├── logs/         log scanning and analysis
├── network/      DNS, HTTP, ports, ping, and SSL
├── security/     login and account auditing
└── system/       CPU, disk, memory, process, and file checks
tests/            unittest modules corresponding to source modules
~~~

## Running tests

Run the current unittest suite with:

~~~bash
python3 -m unittest discover -s tests -p 'test_*.py'
~~~

The test modules currently provide the test structure for each source module,
so new behaviour can be added without first having to establish the test
layout.

## Requirements

Install the project dependencies before using utilities that rely on optional
system or terminal integrations:

~~~bash
python3 -m pip install -r requirements.txt
~~~

The utilities are intentionally independent. You can use one script directly
without adopting a larger service, scheduler, or monitoring stack.

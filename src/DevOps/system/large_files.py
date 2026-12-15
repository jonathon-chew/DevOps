"""Large file report.

Report:

- Largest files in a directory tree
- File paths and sizes
- A configurable number of results
- Files that cannot be accessed
"""

import argparse
import json
import os
import queue
import threading
import time
from bisect import bisect_right
from dataclasses import dataclass


@dataclass
class Entry:
    file_path: str
    file_size: int


class LargestFiles:
    """Maintain a thread-safe, sorted top-N list of files."""

    def __init__(self, size: int):
        self.size = size
        self.LOF: list[Entry] = []
        self.lock = threading.Lock()

    def _convert_bytes(self, number: int) -> str:
        if number == 0:
            return "0 b"
        for divisor, suffix in [(1000**3, "Gb"), (1000**2, "Mb"), (1000, "Kb")]:
            if number >= divisor:
                return f"{round(number / divisor, 2)} {suffix}"
        return f"{number} b"

    def add(self, entry: str, file_size: int, relative_paths: bool, origional_path: str) -> None:
        if self.size <= 0:
            return
        if relative_paths:
            entry = entry.replace(origional_path, ".")
        item = Entry(entry, file_size)
        with self.lock:
            if len(self.LOF) == self.size and file_size < self.LOF[0].file_size:
                return
            sizes = [item.file_size for item in self.LOF]
            position = bisect_right(sizes, file_size)
            self.LOF.insert(position, item)
            if len(self.LOF) > self.size:
                self.LOF.pop(0)

    def print_list(self) -> None:
        with self.lock:
            entries = list(reversed(self.LOF))
        for entry in entries:
            print(f"{entry.file_path}, {self._convert_bytes(entry.file_size)}")

    def json(self) -> dict:
        with self.lock:
            entries = list(reversed(self.LOF))
        output = {}
        for entry in entries:
            output[entry.file_path] = self._convert_bytes(entry.file_size)

        return output

    def snapshot(self) -> list[Entry]:
        with self.lock:
            return list(reversed(self.LOF))


class FileScanner:
    """Discover and process files using a bounded queue and worker threads."""

    def __init__(self, track: LargestFiles, workers: int = 4, path: str=".", output: str="", relative_paths=False):
        self.track = track
        self.workers = workers
        self.file_queue = queue.Queue(maxsize=1000)
        self.lock = threading.Lock()
        self.seen = 0
        self.processed = 0
        self.errors = 0
        self.finished = threading.Event()
        self.path = path
        self.output = output
        self.relative_paths=relative_paths

    def discover(self) -> None:
        for root, _, files in os.walk(self.path, onerror=self.walk_error):
            for file in files:
                file_path = os.path.join(root, file)
                with self.lock:
                    self.seen += 1
                self.file_queue.put(file_path)
        for _ in range(self.workers):
            self.file_queue.put(None)

    def walk_error(self, error: OSError) -> None:
        with self.lock:
            self.errors += 1

    def process(self) -> None:
        while True:
            file_path = self.file_queue.get()
            if file_path is None:
                break
            use_relative_paths = self.relative_paths
            origional_path = self.path
            try:
                self.track.add(file_path, os.path.getsize(file_path), relative_paths=use_relative_paths, origional_path=origional_path)
            except OSError:
                with self.lock:
                    self.errors += 1
            finally:
                with self.lock:
                    self.processed += 1

    def display(self) -> None:
        start_time = time.time()
        while not self.finished.is_set():
            with self.lock:
                seen, processed, errors = self.seen, self.processed, self.errors
            elapsed = time.time() - start_time
            rate = processed / elapsed if elapsed else 0
            os.system("clear" if os.name != "nt" else "cls")
            print("=" * 50)
            print("         LARGEST FILES SCANNER")
            print("=" * 50)
            print(f"Files discovered : {seen:,}")
            print(f"Files processed  : {processed:,}")
            print(f"Files remaining  : {seen - processed:,}")
            print(f"Errors           : {errors:,}")
            print(f"Processing rate  : {rate:.2f} files/sec")
            print(f"Elapsed time     : {elapsed:.1f}s")
            print("=" * 50)
            time.sleep(1)

    def run(self) -> None:
        discovery = threading.Thread(target=self.discover)
        workers = [threading.Thread(target=self.process) for _ in range(self.workers)]
        if self.output == "":
            display = threading.Thread(target=self.display)
            display.start()

        for worker in workers:
            worker.start()
        discovery.start()
        discovery.join()
        for worker in workers:
            worker.join()
        self.finished.set()

        if self.output == "" and "display" in locals().keys():
            display.join() # type: ignore

        if self.output == "json":
            print(json.dumps(self.track.json()))
        else:
            print("\n\nScan complete!")
            print(f"Total discovered: {self.seen:,}")
            print(f"Total processed: {self.processed:,}")
            print(f"Total errors: {self.errors:,}")
            print("\nLargest files:")
            self.track.print_list()


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--count", required=True, type=int)
    parser.add_argument("--workers", default=4, type=int)
    parser.add_argument("--path", default=".")
    parser.add_argument("--relative-path", action="store_true")
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()

    if not os.path.isdir(args.path):
        print(f"[ERROR]: {args.path} is not a valid path")
        raise SystemExit(2)

    output = "json" if args.json else ""
    relative_path = True if args.relative_path else False

    FileScanner(LargestFiles(args.count), workers=args.workers, path=args.path, output=output, relative_paths=relative_path).run()


if __name__ == "__main__":
    main()
    raise SystemExit(0)

"""
source:
    author: miltonwater
    date: 20251205
    client: (Fall2025) COMI-1240-600:
    subject: Python - Object-Oriented Programming
    title: ConsoleLogFileIO
    hashtag:
    description: <p>add to csv log file</p>
    libs:
    section: Utility
    group: script
    topics: csv, file, sys, os, datetime
    version: 1.0.0 (v100)
    url: https://docs.python.org/3/library/csv.html
"""

import csv
from datetime import datetime, timezone
from pathlib import Path

FIELDNAMES = ("timestamp", "level", "message")


def console_log(output: str = "", *, path: str | Path, level: str = "INFO") -> None:
    """Append an event to a UTF-8 CSV without requiring a console."""
    log_path = Path(path)
    with log_path.open("a", encoding="utf-8", newline="") as log_file:
        writer = csv.DictWriter(log_file, fieldnames=FIELDNAMES)
        if log_file.tell() == 0:
            writer.writeheader()
        writer.writerow({
            "timestamp": datetime.now(timezone.utc).isoformat(timespec="seconds"),
            "level": level,
            "message": output,
        })


def read_log(path: str | Path) -> list[dict[str, str]]:
    """Read back structured events from a log created by console_log."""
    with Path(path).open(encoding="utf-8", newline="") as log_file:
        return list(csv.DictReader(log_file))

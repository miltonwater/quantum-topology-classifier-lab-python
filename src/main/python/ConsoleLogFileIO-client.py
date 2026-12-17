"""
source:
    author: miltonwater
    date: ConsoleLogFileIO-client
    client: (Fall2025) COMI-1240-600:
    subject: Python - Object-Oriented Programming
    title: ConsoleLogFileIO
    hashtag:
    description: <p>add to csv log file</p>
    libs:
    section: Utility
    group: main
    topics: csv, file, sys, os, datetime
    version: 1.0.0 (v100)
    url: https://docs.python.org/3/library/csv.html
"""

import argparse
from pathlib import Path

from ConsoleLogFileIO import console_log, read_log


def main() -> None:
    """Record a diagnostic even when no console is available."""
    parser = argparse.ArgumentParser(description="Append a diagnostic event to a CSV log.")
    parser.add_argument("path", type=Path, help="Where to append the CSV log")
    parser.add_argument("--message", default="Example diagnostic")
    parser.add_argument("--show", action="store_true", help="Print the saved event")
    args = parser.parse_args()

    console_log(args.message, path=args.path)
    if args.show:
        print(read_log(args.path)[-1]["message"])


if __name__ == "__main__":
    main()

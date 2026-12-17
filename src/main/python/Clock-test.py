# Encoding declarations
# -*- coding: utf-8 -*-
# vim:fileencoding=utf-8

"""
# TODO https://docs.python.org/3.12/library/cmath.html#module-cmath
# TODO https://docs.python.org/3.12/library/cmath.html#module-cmath
"""

# https://typing.python.org/en/latest/
from typing import (List,
                    Dict,
                    TextIO,
                    Final,
                    Tuple,
                    TypedDict,
                    Optional,
                    Mapping,
                    MutableMapping,
                    Sequence,
                    Iterable,
                    IO,
                    override)
# https://docs.python.org/3.12/library/math.html#math.isinf
import math
# https://docs.python.org/3/library/os.html
import os
# https://docs.python.org/3/library/sys.html
import sys
# https://docs.python.org/3/library/random.html
import random
# https://docs.python.org/3/library/secrets.html#module-secrets
import secrets
# https://docs.python.org/3/library/datetime.html
import datetime

"""
source:
    author: miltonwater
    date: 20251011
    client: (Fall2025) COMI-1240-600:
    subject: Python - Object-Oriented Programming
    title: TITLE: str
    hashtag: HASHTAG: List[str]
    description: DESCRIPTION
    libs:
    section: Documentation
    group: class or function or module or script or test or main or snip
    topics: List, Dict, TextIO, Final
    version: 0.0.1 (v001)
    url: URL
"""

from click.chronocurrents.dev.Clock import Clock

def check_time(clock: Clock, expected_hours: int, expected_minutes: int) -> None:
    """Fail the launcher rather than only printing a mismatch."""
    actual = (clock.get_hours(), clock.get_minutes())
    expected = (expected_hours, expected_minutes)
    assert actual == expected, f"Expected {expected}, got {actual}"
    print(f"Passed: {actual[0]:02d}:{actual[1]:02d}")


def main() -> None:
    """Exercise state changes, including the last minute before midnight."""
    clock = Clock()
    check_time(clock, 0, 0)
    for _ in range(100):
        clock.pulse()
    check_time(clock, 1, 40)
    for _ in range(70):
        clock.pulse()
    check_time(clock, 2, 50)
    for _ in range(1269):
        clock.pulse()
    check_time(clock, 23, 59)
    clock.pulse()
    check_time(clock, 0, 0)


if __name__ == "__main__":
    main()

# Encoding declarations
# -*- coding: utf-8 -*-
# vim:fileencoding=utf-8

"""
# TODO https://docs.python.org/3.12/library/cmath.html#module-cmath
# TODO https://docs.python.org/3.12/library/cmath.html#module-cmath
"""

# https://typing.python.org/en/latest/
from typing import (
    List,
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
    override,
)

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
    date: 20251102
    client: (Fall2025) COMI-1240-600:
    subject: Python - Object-Oriented Programming
    title: Clock
    hashtag: HASHTAG: List[str]
    description: A simulated digital clock.
    libs:
    section: Documentation
    group: class or function or module or script or test or main or snip
    topics: List, Dict, TextIO, Final
    version: 0.0.1 (v001)
    url: URL
"""


class Clock:
    """A simulated digital clock."""

    _hours: int
    _minutes: int

    def __init__(self):
        """Constructs a clock with both the hours and minutes set to 0."""
        self._hours = 0
        self._minutes = 0

    def pulse(self):
        """Advances this clock to the next minute."""
        self._minutes += 1
        if self._minutes % 60 == 0:
            self._minutes = 0
            self._hours += 1
            if self._hours % 24 == 0:
                self._hours = 0

    def get_hours(self):
        """
        Gets the hours of this clock.
        @return the hours (between 0 and 23)
        """
        return self._hours

    def get_minutes(self):
        """Gets the minutes of this clock.
        @return the minutes (between 0 and 59)
        """
        return self._minutes

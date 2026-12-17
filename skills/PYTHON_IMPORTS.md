# Python import register

Keep teaching-only imports here as copyable examples rather than making each script import unused modules. For a new import, add its documentation link and why it is useful, or link to its entry from the code. For a project module, link to the corresponding source file.

## Standard library: no pip install

| Example | Official documentation | When to use it |
| --- | --- | --- |
| `import argparse` | [argparse](https://docs.python.org/3.12/library/argparse.html) | Parse command-line options and generate help. |
| `from pathlib import Path` | [pathlib](https://docs.python.org/3.12/library/pathlib.html) | Build paths and read or write files without hardcoded OS separators. |
| `from dataclasses import dataclass` | [dataclasses](https://docs.python.org/3.12/library/dataclasses.html) | Define a structured record such as a Movie. |
| `import csv` | [csv](https://docs.python.org/3.12/library/csv.html) | Handle quoting, separators, and embedded newlines in tabular text. |
| `from datetime import datetime, timezone` | [datetime](https://docs.python.org/3.12/library/datetime.html) | Create timezone-aware timestamps for logs. |
| `import math` | [math](https://docs.python.org/3.12/library/math.html) | Use standard numeric functions and constants. |
| `import os` | [os](https://docs.python.org/3.12/library/os.html) | Read environment variables or use OS-level interfaces. |
| `import random` | [random](https://docs.python.org/3.12/library/random.html) | Generate seeded, repeatable teaching data; not suitable for credentials. |
| `import secrets` | [secrets](https://docs.python.org/3.12/library/secrets.html) | Generate security-sensitive random values; not needed for simulations. |
| `import sys` | [sys](https://docs.python.org/3.12/library/sys.html) | Inspect the interpreter and use its standard streams. |
| `from typing import Final` | [typing](https://docs.python.org/3.12/library/typing.html) | Add type annotations; prefer built-in generics such as `list[int]` on Python 3.12. |

## Third-party: example-specific installation

| Example | Official documentation | When to use it |
| --- | --- | --- |
| `import numpy as np` | [NumPy user guide](https://numpy.org/doc/stable/user/) | Work with numerical arrays in notebooks. |
| `import scipy.constants as const` | [SciPy constants](https://docs.scipy.org/doc/scipy/reference/constants.html) | Look up physical constants in physics notebooks. |
| `import requests` | [Requests quickstart](https://requests.readthedocs.io/en/latest/user/quickstart/) | Call an HTTP API in an optional example. Not needed by the standalone scripts. |

## Project imports: no extra package

| Module | Source |
| --- | --- |
| `Clock` | [Clock.py](../src/main/python/click/chronocurrents/dev/Clock.py) |
| `ConsoleLogFileIO` | [ConsoleLogFileIO.py](../src/main/python/ConsoleLogFileIO.py) |
| `TVShow` | [TVShow.py](../src/main/python/TVShow.py) |

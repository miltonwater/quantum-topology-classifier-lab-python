# Encoding declarations
# -*- coding: utf-8 -*-
# vim:fileencoding=utf-8

"""Fetch OMDb records and export typed movie objects to CSV.

source:
    author: miltonwater
    date: 20251011
    client: (Fall2025) COMI-1240-600:
    subject: Python - Object-Oriented Programming
    title: MovieRequestClass
    hashtag: HASHTAG: List[str]
    description: call movie api using requests library
    libs: requests, os
    section: Documentation
    group: class or function or module or script or test or main or snip
    group: class
    version: 0.0.2 (v002)
    url: https://www.omdbapi.com/
"""

import argparse
import csv
import os
import sys
from dataclasses import dataclass
from pathlib import Path
from typing import Final

# See ../skills/PYTHON_IMPORTS.md for import references.
# Install the optional dependency with python -m pip install -r depend-requests/requirements.txt.
import requests

OMDB_URL: Final = "https://www.omdbapi.com/"
KEY_VARIABLE: Final = "OMDB_API_KEY"
REQUEST_TIMEOUT: Final = 10


@dataclass(frozen=True)
class Movie:
    """A movie record parsed from OMDb data."""

    title: str
    release_date: str | None
    runtime: str | None
    rating: float | None
    box_office_usd: int | None


def optional_text(value: object) -> str | None:
    """Treat an absent field and OMDb's N/A marker as missing."""
    return value if isinstance(value, str) and value.strip() not in {"", "N/A"} else None


def parse_movie(payload: dict[str, object]) -> Movie:
    """Convert the API JSON to a Movie without turning missing data into zero."""
    title = optional_text(payload.get("Title"))
    if title is None:
        raise ValueError("Missing movie title.")
    rating = optional_text(payload.get("imdbRating"))
    box_office = optional_text(payload.get("BoxOffice"))
    return Movie(
        title=title,
        release_date=optional_text(payload.get("Released")),
        runtime=optional_text(payload.get("Runtime")),
        rating=float(rating) if rating is not None else None,
        box_office_usd=int(box_office.replace("$", "").replace(",", "")) if box_office is not None else None,
    )


def fetch_movie(title: str, api_key: str) -> Movie:
    """Request one title and avoid logging credential-bearing URLs."""
    try:
        response = requests.get(
            OMDB_URL,
            params={"apikey": api_key, "t": title},
            timeout=REQUEST_TIMEOUT,
            allow_redirects=False,
        )
    except requests.RequestException:
        raise RuntimeError("Could not connect to OMDb.") from None

    if response.status_code in (401, 403):
        raise RuntimeError("OMDb did not accept the key. Check OMDB_API_KEY.")
    if response.status_code != 200:
        raise RuntimeError(f"OMDb returned HTTP {response.status_code}.")

    try:
        payload = response.json()
    except ValueError:
        raise RuntimeError("OMDb returned invalid JSON.") from None
    if not isinstance(payload, dict):
        raise RuntimeError("OMDb returned an unexpected response.")
    if payload.get("Response") != "True":
        raise RuntimeError("OMDb declined the lookup. Check the title, key, and API quota.")
    try:
        return parse_movie(payload)
    except (ValueError, TypeError):
        raise RuntimeError("OMDb returned an unexpected movie record.") from None


def write_movies(path: Path, movies: list[Movie]) -> None:
    """Write the CSV without hand-built quoting."""
    with path.open("x", encoding="utf-8", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(("title", "release_date", "runtime", "imdb_rating", "box_office_usd"))
        for movie in movies:
            writer.writerow((movie.title, movie.release_date, movie.runtime, movie.rating, movie.box_office_usd))


def main() -> int:
    """Fetch each requested movie and write a new CSV only after all succeed."""
    parser = argparse.ArgumentParser(description="Fetch OMDb records and write a CSV.")
    parser.add_argument("titles", nargs="+")
    parser.add_argument("--output", type=Path, required=True, help="Path to a new CSV file.")
    args = parser.parse_args()

    api_key = os.environ.get(KEY_VARIABLE, "").strip()
    if not api_key:
        print(f"Set {KEY_VARIABLE} before running this example.", file=sys.stderr)
        return 1

    try:
        # Keep the parsed movie objects in a list in the requested order.
        movies = [fetch_movie(title, api_key) for title in args.titles]
        write_movies(args.output, movies)
    except RuntimeError as exc:
        print(exc, file=sys.stderr)
        return 1
    except FileExistsError:
        print("The CSV already exists. Choose a new output path.", file=sys.stderr)
        return 1
    except OSError:
        print("Could not write the CSV. Check the output directory and permissions.", file=sys.stderr)
        return 1

    print(f"Saved {len(movies)} movie record(s).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())


# IDLE
# >>> import requests
# >>> r = requests.get('https://httpbin.org/basic-auth/user/pass', auth=('user', 'pass'))
# >>> r.status_code
# 200
# >>> r.headers['content-type']
# 'application/json; charset=utf8'
# >>> r.encoding
# 'utf-8'
# >>> r.text
# '{"authenticated": true, ...'
# >>> r.json()
# {'authenticated': True, ...}

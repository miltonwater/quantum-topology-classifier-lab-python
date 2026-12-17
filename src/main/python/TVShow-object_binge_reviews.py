# Encoding declarations
# -*- coding: utf-8 -*-
# vim:fileencoding=utf-8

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
    author: AUTHOR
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

from pathlib import Path

from TVShow import TVShow


DEFAULT_SHOWS_PATH = Path(__file__).resolve().parents[1] / "resources" / "TVShows.txt"


def read_shows(path: str | Path = DEFAULT_SHOWS_PATH) -> list[TVShow]:
    """Read five-line records, preserving blank ratings and hashtag fields."""
    path = Path(path)
    contents = path.read_text(encoding="utf-8")
    if not contents:
        return []

    # A trailing newline can terminate a record or represent its final blank field.
    lines = contents.split("\n")
    if len(lines) % 5 == 1 and lines[-1] == "":
        lines.pop()

    shows: list[TVShow] = []
    for start in range(0, len(lines), 5):
        fields = [field.strip() for field in lines[start:start + 5]]
        if len(fields) != 5:
            raise ValueError(f"{path}:{start + 1}: incomplete TV show record")

        title, seasons_text, genre, ratings_text, hashtags_text = fields
        if not title:
            raise ValueError(f"{path}:{start + 1}: missing show title")
        try:
            seasons = int(seasons_text)
        except ValueError as exc:
            raise ValueError(f"{path}:{start + 2}: invalid season count") from exc
        try:
            ratings = [int(value) for value in ratings_text.split(",")] if ratings_text else []
        except ValueError as exc:
            raise ValueError(f"{path}:{start + 4}: invalid rating") from exc
        hashtags = [tag.strip() for tag in hashtags_text.split(",") if tag.strip()]
        shows.append(TVShow(title, seasons, genre, ratings, hashtags))

    return shows


DISPLAY: Final[int] = 1
FIND_SHOWS: Final[int] = 2
ADD_TAG: Final[int] = 3
QUIT: Final[int] = 4
MENU_TEXT: Final[str] = (
    "1. Display all show titles\n"
    + "2. Find shows\n"
    + "3. Add tag\n"
    + "4. Quit")
PROMPT: Final[str] = "Please enter your choice: "


def menu() -> int:
    """
    main menu while function
    :return: 1|2|3|4
    """
    choice: int = 0
    valid_flag: bool = False

    # while 1|2|3|4
    while not valid_flag:
        # print
        print(MENU_TEXT)
        # prompt
        input_str: str = input(PROMPT).strip()
        # if num
        if input_str.isdigit():
            # safe int
            choice = int(input_str)
            # check range
            if DISPLAY <= choice <= QUIT:
                # int in range!
                valid_flag = True

    return choice


def display_all(shows: List[TVShow]) -> None:
    """
    display class title(s)
    :param shows: list of TVShow class
    """
    # for object in List[class]
    for show in shows:
        print(show.get_title())


def find_shows(shows: List[TVShow]) -> None:
    """
    prompt for search tag to show title
    :param shows: List[TVShow]
    """
    show: TVShow
    tag_input: str = ""
    # while None or empty
    while tag_input is None or tag_input == "":
        # prompt tag
        tag_input = input(
            "Please enter the tag you want to search for: ")
        tag_input = tag_input.strip()

    # for item in List[class]
    for show in shows:
        # if str in List[str]
        if show.is_tagged(tag_input):
            # display title
            print(show.get_title())


def add_tag(shows: list[TVShow]) -> None:
    """Prompt for a show title and add a tag to the matching object."""
    title = ""
    while not title:
        title = input("Enter the title of the show you want to tag: ").strip()

    for show in shows:
        if show.get_title() == title:
            tag = ""
            while not tag:
                tag = input("Enter the tag: ").strip()
            show.add_hashtag(tag)
            print(show)
            return
    print(f"No show found with title: {title}")


def main() -> None:
    """
    read new line delimited to populate List[object] from TVShow class
    main menu loop to display, find, add tag, quit
    """
    choice: int = 0
    # def __init__(self, title: str, num_seasons: int, genre: str, ratings: List[int], hashtags: List[str]) -> None:
    try:
        shows = read_shows()
    except (OSError, ValueError) as exc:
        print(f"Could not load TV shows: {exc}", file=sys.stderr)
        raise SystemExit(1) from exc

    # exit on 4
    while choice != QUIT:
        # main menu 1|2|3|4
        choice = menu()
        # show title(s)
        if choice == DISPLAY:
            display_all(shows)
        # find title by tag
        elif choice == FIND_SHOWS:
            find_shows(shows)
        # add tag by title
        elif choice == ADD_TAG:
            add_tag(shows)


# launch
if __name__ == "__main__":
    main()

# def print_table(shows: List[TVShow]) -> None:
#     for show in shows:
#         print(show)

#
# def add_data(shows: List[TVShow]) -> None:
#     shows.append(TVShow("Brooklyn Nine Nine", 3, "Comedy", [3], ["SciFi", "Kids", "Gore"]))
#
#

# with open(file_name, "r", encodings.utf_8) as shows_file:

# shows: List[dict] = []
# shows: List[TVShow] = []
# show1: TVShow = TVShow("Stranger Things",
#                        3,
#                        "Fantasy",
#                        [5, 4, 2, 5],
#                        ["SciFi", "Kids", "Gore"])
# show2: TVShow = TVShow("Brooklyn Nine Nine",
#                        8,
#                        "Comedy",
#                        [5, 5, 1],
#                        ["Crime", "TerryCrews"])

# shows.append(TVShow("Brooklyn Nine Nine", 3, "Comedy", [3], ["SciFi", "Kids", "Gore"]))


# show1: TVShow = TVShow("Stranger Things",
#                        3,
#                        "Fantasy",
#                        [5, 4, 2, 5],
#                        ["SciFi", "Kids", "Gore"])
# show2: TVShow = TVShow("Brooklyn Nine Nine",
#                        8,
#                        "Comedy",
#                        [5, 5, 1],
#                        ["Crime", "TerryCrews"])
#
# #
# shows.append(show1)
# shows.append(show2)

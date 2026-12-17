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


class TVShow:
    """
    TVShow
     -   _title: str
     -   _num_seasons: int
     -   _genre: str
     -   _ratings: List[int]
     -   _hashtags: List[str]

    + __init__(title: str,
               num_seasons: int,
               genre: str,
               ratings: List[int],
               hashtags: List[str])
    + get_average_rating(): float
    + is_tagged(tag: str): bool
    + get_num_seasons(): int
    + get_genre(): str
    + get_title(): str
    + add_rating(new_rating: int)
    + add_hashtag(new_tag: str)
    + __str__(): str
    Responsibilities:
    -- Maintain title, number of seasons, genre, and lists of ratings and hashtags
    -- Calculate and give access to the average of ratings
    -- Allow access to title, number of seasons, and genre
    -- Determine if a hashtag is within the list of hashtags
    -- Allow addition of a rating or hashtag
    """
    _NO_RATING: Final[float] = -1.0
    _title: str = ""
    _num_seasons: int = 1
    _genre: str = ""
    _ratings: List[int]
    _hashtags: List[str]

    def __init__(self, title: str, num_seasons: int, genre: str,
                 ratings: List[int], hashtags: List[str]) -> None:
        """
        The __init__ method simply assigns values to the object’s fields from parameters.
        """
        # self._NO_RATING = -1
        self._title = title
        self._num_seasons = num_seasons
        self._genre = genre
        self._ratings = list(ratings)
        self._hashtags = list(hashtags)

    def get_average_rating(self) -> float:
        """
        arithmetic mean
        :description: average_ratings: if for range: count++  += accumulator
        :return: returned_average: float or -1
        """
        # TODO return type float mismatch -1.
        #  there is a word for this type of casting.
        returned_average: float = self._NO_RATING
        rating_counter: int = 0
        rating_accumulator: float = 0

        # if None or 0 length
        if self._ratings is not None and len(self._ratings) > 0:
            # for range len
            for i in range(len(self._ratings)):
                # n
                rating_counter += 1
                # sum
                rating_accumulator += self._ratings[i]
            # TODO sum / len
            if rating_counter != 0:
                # sum / n
                returned_average = rating_accumulator / rating_counter

        return returned_average

    def is_tagged(self, tag: str) -> bool:
        """
        method to determine if a tag is tagged or not.
        :param tag: str
        :return: bool
        """
        found_flag: bool = False

        # https://docs.python.org/3/library/operator.html
        # Containment Test | obj in seq | contains(seq, obj)
        if tag in self._hashtags:
            # return
            found_flag = True

        return found_flag

    def get_num_seasons(self) -> int:
        """
        return the value stored in the fields
        :return: int
        """
        return self._num_seasons

    def get_genre(self) -> str:
        """
        return the value stored in the fields
        :return: str
        """
        return self._genre

    def get_title(self) -> str:
        """
        return the value stored in the fields
        :return: str
        """
        return self._title

    def add_rating(self, new_rating: int) -> None:
        """
        append rating list of int(s) with new rating
        :param new_rating: int
        :return: None
        """
        self._ratings.append(new_rating)

    def add_hashtag(self, new_tag: str) -> None:
        """
        append tag list of str(s) with new tag
        :param new_tag: str
        :return: None
        """
        self._hashtags.append(new_tag)

    @override
    def __str__(self) -> str:
        """Return a string representation of the object."""
        result: str = "{:15s}: {:s}\n".format("Title", self._title)
        result += "{:15s}: {:d}\n".format("Seasons", self._num_seasons)
        result += "{:15s}: {:s}\n".format("Genre", self._genre)
        rating: float = self.get_average_rating()
        # DONE added or -1.0
        if rating != self._NO_RATING:
            result += "{:15s}: {:.2f}\n".format("Rating", rating)
        else:
            result += "{:15s}: {:s}\n".format("Rating", "No ratings")
        result += "{:15s}: {:s}\n".format("Tags", str(self._hashtags))
        return result

        # # no break loop while len
        # while not found_flag and i < len(self._hashtags):
        #     # https://docs.python.org/3/library/operator.html
        #     # Containment Test | obj in seq | contains(seq, obj)
        #     if tag in self._hashtags:
        #         # break
        #         found_flag = True
        #     # increment
        #     i += 1

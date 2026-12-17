# Encoding declarations
# -*- coding: utf-8 -*-
# vim:fileencoding=utf-8

# Teaching-only imports and official links: ../../../../skills/PYTHON_IMPORTS.md
import math
import random
from typing import Dict, Final, List, Tuple

"""
author: miltonwater
date: 20251108
client: (Fall2025) COMI-1240-600:
subject: Python - Object-Oriented Programming
title: TITLE
hashtag: HASHTAGS
description: DESCRIPTION
libs:
section: Documentation
group: class or function or module or script or test or main or snip
topics: List, Dict, TextIO, Final
version: 0.0.1 (v001)
url: URL
TODO:
"""

def valid_int(value: object, min_range: int | None = None,
              max_range: int | None = None) -> bool:
    """Accept integers and finite whole floats, but not text or booleans."""
    if type(value) is int:
        number = value
    elif isinstance(value, float) and math.isfinite(value) and value.is_integer():
        number = int(value)
    else:
        return False
    return (min_range is None or min_range <= number) and (
        max_range is None or number <= max_range
    )


class StudentList:
    """

    """
    _first_name: str
    _last_name: str
    _gender: str

    def __init__(self, first_name: str, last_name: str, gender: str) -> None:
        """

        """
        self._first_name = first_name
        self._last_name = last_name
        self._gender = gender

    def get_first_name(self) -> str:
        return self._first_name

    def get_last_name(self) -> str:
        return self._last_name

    def get_gender(self) -> str:
        return self._gender


_classRoster: List[StudentList] = []


def insert_class_to_list() -> None:
    _classRoster.insert(len(_classRoster),
                        StudentList('John', 'Doe', 'Male'))
    _classRoster.insert(len(_classRoster),
                        StudentList('Jane', 'Doe', 'Female'))


def print_list() -> None:
    _i: int = 0
    while _i < len(_classRoster):
        print(
            f'The {_i} Student in the Class is {_classRoster[_i].get_last_name()}, {_classRoster[_i].get_first_name()} is '
            f'identified as a {_classRoster[_i].get_gender()}')
        _i += 1


class Cat:
    name: str
    _name: str
    __name: str
    _age: int
    _points: list[tuple[int, int]]

    def __init__(self, name: str, age: int) -> None:
        self.name = name          # Public example
        self._name = name         # Internal by convention
        self.__name = name        # Python name-mangles this to _Cat__name
        self._age = age
        self._points = []

    @property
    def points(self) -> tuple[tuple[int, int], ...]:
        """Return a read-only snapshot of the stored coordinates."""
        return tuple(self._points)

    def meow(self) -> None:
        print(f"{self._name} says meow!")

    def do_something(self, x: int, y: int) -> None:
        """
        Append a pair of coordinates to the cat's internal point list.

        :param x: x-coord
        :type x: int
        :param y: y-coord
        :type y: int
        :rtype: None
        """
        self._points.append((x, y))

class Generic:
    """
    boilerplate generic class
    """
    _count: int = 0

    def __init__(self):
        """
        init class
        increment _count
        """
        Generic._count += 1

    def get_count(self):
        """
        accessor method
        :return: count
        """
        return Generic._count

class LibraryItem:
    item_count = 0

    def __init__(self):
        LibraryItem.item_count += 1

    def get_item_count(self):
        return LibraryItem.item_count


class Rental:
    def __init__(self, boat, customer, hours):
        self._boat = boat
        self._customer = customer
        self._hours = hours

    def get_cost(self):
        return self._hours * self._boat.get_hourly_rate()


SENTINEL: Final[int] = -1

_foo: List[int] = [1, 2, 3]
_bar: Dict[str, int] = {"foo": 1, "bar": 2}

i: int = 1
index: int = 0
counter: int = 0
counter += 1  # Python has no increment operator.
accumulator: int = counter


def bar(param: object) -> object:
    return param


def foo(param: object) -> object:
    b = bar(param)
    return b


class FooBar:
    """
    class FooBar
    """
    foo: object = None
    bar: int = 0
    _foo: List[int] = [1, 2, 3]
    _bar: Dict[str, int] = {"foo": 1, "bar": 2}
    __foo: int = 0

    def __init__(self, parameter: object) -> None:
        """
        initialize FooBar
        :param parameter:
        :return None:
        """
        self.foo = parameter
        FooBar.__foo += 1

    def get_foo(self) -> object:
        return self.foo

    @property
    def bar(self):
        return self.foo

    def __str__(self) -> str:
        """
        override __str__
        :return: print("Euler's number (e) {:.5f}".format(e))
        :rtype: str
        """
        e: float = 2.71828
        output: str = "Euler's number (e) {:.5f}".format(e)
        return output


class Base:
    def op1(self):
        self.op2()

    def op2(self):
        print("Base", end="")


class SubA(Base):
    def op2(self):
        print("SubA", end="")


class SubB(SubA):
    def op2(self):
        print("SubB", end="")
        super().op2()

    def op3(self):
        print("Ok", end="")

        
def compare(_val1: int, _val2: int) -> int:
    """
    method compare
    :param _val1:
    :param _val2:
    :return: return_int: postive if val1>val2, a negative int if val2>val1, and 0 otherwise.
    """
    return_int: int = 0
    return _val1 - _val2



def guess_pi_monte_carlo(samples: int, *, rng: random.Random | None = None
                         ) -> tuple[float, list[tuple[float, float, bool]]]:
    """
    function guess_pi_monte_carlo
    :param samples: number of samples
    :return (pi, samples)
    """
    if samples <= 0:
        raise ValueError("samples must be positive")
    rng = rng if rng is not None else random.Random()
    inside = 0
    points: list[tuple[float, float, bool]] = []
    i: int
    x: float
    y: float

    for i in range(samples):
        x = rng.uniform(-1, 1)
        y = rng.uniform(-1, 1)
        if x ** 2 + y ** 2 <= 1:
            inside += 1
            points.append((x, y, True))
        else:
            points.append((x, y, False))
    return 4 * inside / samples, points


def added_to_stage() -> None:
    """
    func added_to_stage
    """
    c = FooBar("bar").foo
    d = FooBar("foo")
    print(c)
    print(d)

    pi: Final[Tuple[float, list]] = guess_pi_monte_carlo(314159)
    print("Monte Carlo {:.5f}".format(pi[0]))

    obj = Base()
    obj.op1()
    obj = SubA()
    obj.op1()
    obj = SubB()
    obj.op1()
    obj.op3()

    num1: int
    num2: int
    comparison: int

    # prompt int
    num1 = int(input("Please enter the first number: "))
    num2 = int(input("Please enter the second number: "))

    # Compare and report the result.
    comparison = compare(num1, num2)
    if comparison > 0:
        print("The first number is larger.")
    elif comparison < 0:
        print("The second number is larger.")
    else:
        print("The numbers are equal.")


def main() -> None:
    """Try the class, validation function and simulation without prompting."""
    cat = Cat("Mochi", 3)
    cat.meow()
    cat.do_something(2, 4)
    print(f"Coordinates: {cat.points}")

    print(f"Is 4.0 a whole number from 1 to 5? {valid_int(4.0, 1, 5)}")
    estimate, points = guess_pi_monte_carlo(1_000, rng=random.Random(42))
    print(f"Seeded pi estimate: {estimate:.3f} from {len(points)} samples")


# launch
if __name__ == "__main__":
    main()

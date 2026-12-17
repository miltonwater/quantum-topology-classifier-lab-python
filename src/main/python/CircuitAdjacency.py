# Encoding declarations
# -*- coding: utf-8 -*-
# vim:fileencoding=utf-8

"""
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

"""
source:
    author: miltonwater
    date: 20261217
    client: (Fall2026) CSC310:
    subject: Juypter - Programming for Data Science
    title: CircuitAdjacency test script
    hashtag: neighbors, neighbors_by_qubit, unique_neighbor_pairs, assert 
    description: Test a class with assert
    libs:
    section: Code Review
    group: class or function or module or script or test or main or snip
    topics: List, Dict, TextIO, Final
    version: 0.0.1 (v001)
    ref: https://networkx.org/documentation/stable/reference/classes/generated/networkx.Graph.degree.html
    source: https://docs.python.org/3.12/tutorial/datastructures.html
"""

def neighbors_by_qubit(gate_edges: list[tuple[int, int]]) -> dict[int, set[int]]:
    """
    relation to land
    :description: Return undirected neighbors for each qubit participating in a gate.
    :return: dict[int, set[int]]
    """
    neighbors: dict[int, set[int]] = {}

    # for each tuple int, int in list
    for left, right in gate_edges:
        # setdefault(key: int, default: set[int],) -> set[int]
        neighbors.setdefault(left, set()).add(right)
        # add an element to a set.
        neighbors.setdefault(right, set()).add(left)
    return neighbors

def unique_neighbor_pairs(neighbors: dict[int, set[int]]) -> set[tuple[int, int]]:
    """
    relation to land
    :description: Return each undirected connection once, with its smaller index first.
    :return: set[tuple[int, int]]
    """ 
    pairs: set[tuple[int, int]] = set()

    for qubit, linked in neighbors.items():
        for neighbor in linked:
            pair = (min(qubit, neighbor), max(qubit, neighbor))
            pairs.add(pair)

    return pairs

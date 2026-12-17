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
    ref: 
    source: https://docs.python.org/3.12/tutorial/datastructures.html
"""

from CircuitAdjacency import neighbors_by_qubit, unique_neighbor_pairs

def main() -> None:
    """
    launcher
    :description: show that repeated gates do not create new neighbors.
    """
    gate_edges: list[tuple[int, int]]  = [(0, 1), (1, 2), (0, 1)]
    neighbors: dict[int, set[int]] = neighbors_by_qubit(gate_edges)

    print(f"Gate order: {gate_edges}")
    # Return a new list containing all items from the iterable in ascending order.
    print(f"Qubit 1 neighbors: {sorted(neighbors[1])}")

    pairs: set[tuple[int, int]] = unique_neighbor_pairs(neighbors)
    assert neighbors[1] == {0, 2}
    assert pairs == {(0, 1), (1, 2)}

    print(f"Unique neighbor pairs: {sorted(pairs)}")
    print(f"{len(gate_edges)} gate operations, {len(pairs)} unique connections")


if __name__ == "__main__":
    main()

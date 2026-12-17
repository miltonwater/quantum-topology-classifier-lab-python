# Encoding declarations
# -*- coding: utf-8 -*-
# vim:fileencoding=utf-8
"""Build connectivity from synthetic two-qubit gate pairs.

Source: https://docs.python.org/3.12/tutorial/datastructures.html
"""


def neighbors_by_qubit(gate_edges: list[tuple[int, int]]) -> dict[int, set[int]]:
    """Return undirected neighbors for each qubit participating in a gate."""
    neighbors: dict[int, set[int]] = {}
    for left, right in gate_edges:
        neighbors.setdefault(left, set()).add(right)
        neighbors.setdefault(right, set()).add(left)
    return neighbors


def unique_neighbor_pairs(neighbors: dict[int, set[int]]) -> set[tuple[int, int]]:
    """Return each undirected connection once, with its smaller index first."""
    return {
        (min(qubit, neighbor), max(qubit, neighbor))
        for qubit, linked in neighbors.items()
        for neighbor in linked
    }

# Encoding declarations
# -*- coding: utf-8 -*-
# vim:fileencoding=utf-8
"""Contrast a synthetic two-qubit gate sequence with its connectivity.

Source: https://docs.python.org/3.12/tutorial/datastructures.html
"""

from CircuitAdjacency import neighbors_by_qubit, unique_neighbor_pairs

def main() -> None:
    """Show that repeated gates do not create new neighbors."""
    gate_edges = [(0, 1), (1, 2), (0, 1)]
    neighbors = neighbors_by_qubit(gate_edges)
    print(f"Gate order: {gate_edges}")
    print(f"Qubit 1 neighbors: {sorted(neighbors[1])}")
    pairs = unique_neighbor_pairs(neighbors)
    assert neighbors[1] == {0, 2}
    assert pairs == {(0, 1), (1, 2)}
    print(f"Unique neighbor pairs: {sorted(pairs)}")
    print(f"{len(gate_edges)} gate operations, {len(pairs)} unique connections")


if __name__ == "__main__":
    main()

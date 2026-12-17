# Python coding standard

## Examples to learn from

| Example | Pattern to keep |
| --- | --- |
| [Clock launcher](../src/main/python/Clock-test.py) | Keep the class separate from the launcher. Assert observable behavior, including the midnight boundary. |
| [TVShows parser](../src/main/python/TVShow-object_binge_reviews.py) | Parse and validate records before constructing typed objects. Keep file resolution separate from model behavior. |
| [CSV logger](../src/main/python/ConsoleLogFileIO.py) | Pass a log path explicitly and verify that the reader recovers the original data. Don't depend on a console or write machine details. |
| [Teaching template](../src/main/python/templates/template.py) | Keep public examples small, deterministic, and safe to import. Put working demonstrations in guarded `main()`. |
| [Circuit adjacency](../src/main/python/CircuitAdjacency-test.py) | Keep ordered and repeated gate pairs; derive distinct neighbors separately. |

## Write each step explicitly

Write Python in explicit, debugger-friendly steps. At the start of a function, after its docstring, declare and initialize any return accumulator with a descriptive name and a type annotation. Build the result in named steps and return the variable. A return annotation describes the type. The assignment creates the value. Expand nested comprehensions, inline lambdas, and call arguments that hide meaningful work into ordinary loops, conditions, or intermediate assignments. Name and annotate important containers and intermediate values. Use comments to explain why an argument, data revision, file pattern, or assumption matters. Link to the relevant official API documentation beside the first use in teaching examples.

```python
def unique_neighbor_pairs(neighbors: dict[int, set[int]]) -> set[tuple[int, int]]:
    """Return each undirected connection once, with its smaller index first."""
    pairs: set[tuple[int, int]] = set()

    for qubit, linked_qubits in neighbors.items():
        for neighbor in linked_qubits:
            # Normalize both directions to the same set entry.
            pair: tuple[int, int] = (min(qubit, neighbor), max(qubit, neighbor))
            pairs.add(pair)

    return pairs
```

See [Python data structures](https://docs.python.org/3.12/tutorial/datastructures.html) for sets and dictionary iteration. See the [QSBench loader](../src/main/juypter/README.md#dataset-loading) for a data-loading example with named parameters and source comments.

## Practical rules

- Annotate inputs and results. Keep comments that explain choices, assumptions, or edge cases. Keep unused teaching imports in the [import register](PYTHON_IMPORTS.md) rather than copying them into new modules. Don't copy course answers or placeholder fields.
- For new Python 3.12 annotations, prefer built-in generics such as `list[int]`, `dict[str, int]`, and `tuple[int, int]`. `list[int]` expresses the same type as `typing.List[int]`; Python 3.9 added bracket syntax to built-in collections. Keep importing `Final`, `TypedDict`, and `Protocol` from `typing` when needed. [PEP 585](https://peps.python.org/pep-0585/).
- Use `snake_case` for importable modules and `PascalCase` for classes. See [naming conventions](NAMING_CONVENTIONS.md) for the script-launcher exception.
- Separate pure operations from input, printing, network access, and file writes. Use explicit paths or packaged resources, and test from a different working directory.
- Give each instance its own mutable data. Use tuples for fixed-shaped records and lists when order matters. Use a dictionary for key lookup and a set for unique neighbors or membership. [Python data structures](https://docs.python.org/3.12/tutorial/datastructures.html)
- For a small synthetic circuit, keep a `list[tuple[int, int]]` of gate edges and derive a `dict[int, set[int]]` for adjacency. Document whether edges are directed. A set intentionally discards repeated edges, so keep the ordered list if repetitions carry information.
- Write one normal case, one boundary case, and one invalid or missing input test. Give random examples a seeded generator for repeatable checks.
- Credit actual sources in the file and [source register](../SOURCES.md); never copy private data, instructor solutions, or material with unresolved rights into a public review.

# Python coding standard

## Examples to learn from

| Example | Pattern to keep |
| --- | --- |
| [Clock launcher](../src/main/python/Clock-test.py) | Keep the class separate from the launcher. Assert observable behavior, including the midnight boundary. |
| [TVShows parser](../src/main/python/TVShow-object_binge_reviews.py) | Parse and validate records before constructing typed objects. Keep file resolution separate from model behavior. |
| [CSV logger](../src/main/python/ConsoleLogFileIO.py) | Pass a log path explicitly and verify that the reader recovers the original data. Don't depend on a console or write machine details. |
| [Teaching template](../src/main/python/templates/template.py) | Keep public examples small, deterministic, and safe to import. Put working demonstrations in guarded `main()`. |
| [Circuit adjacency](../src/main/python/CircuitAdjacency-test.py) | Keep ordered and repeated gate pairs; derive distinct neighbors separately. |

## Week 2 Python for Data Science

Source: Professor Indrani Mandal's [Python for Data Science](https://github.com/IndraniMandal/CSC310-S20/blob/master/02_python_programming.ipynb). Cell numbers count Markdown and code from 1. The QSBench applications below are project suggestions.

- **Imports, cells 23–34.** “Never use `from <module> import *` - you have no control over your name space! Always use fully qualified function names for import.” Use a module alias such as `pd` in `pd.read_csv` so readers can identify the library.
- **Lists of lists, cells 65–67.** The professor's comprehension builds one row per word with its uppercase form, lowercase form, and length. In project code, build each row in an explicit loop. For `qasm_raw`, retain the sample ID, original token and position. Use derived forms only for exploration. Splitting on whitespace alone cannot distinguish a gate definition from a gate applied to qubits.
- **Named columns, cells 95–97.** Build the rows and column labels separately, then use [`pd.DataFrame(data=rows, columns=column_names)`](https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.html). For QSBench, create a separate guide with one row per observable column. Preserve the original name and split it from the right at the last two underscores with [`str.rsplit`](https://docs.python.org/3/library/stdtypes.html#str.rsplit). For example, `sign_ideal_Z_global` gives `sign_ideal`, `Z`, and `global`. Keep the original values in the circuit table.

- **Sets, cells 80–85.** Build one [set](https://docs.python.org/3/tutorial/datastructures.html#sets) of ordered qubit pairs per circuit with `unique_neighbor_pairs`. For two circuits, `A | B` contains every distinct connection, `A & B` contains shared connections, and `A - B` contains connections unique to A. Reverse the operands to find those unique to B. Keep gate counts separately because sets discard repetitions.
- **DataFrame selection, cells 98–103.** Use [`iloc`](https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.iloc.html) for zero-based row and column positions. For example, `QSBench_df.iloc[:5, :3]` previews the first five rows and first three columns. The stop position is excluded. Select measurements such as `error_Z_q0` by name so a column reorder cannot change what a graph shows.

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

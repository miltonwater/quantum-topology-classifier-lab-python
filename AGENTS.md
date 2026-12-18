# Project instructions

For data science work in Jupyter notebooks, follow the [data science notebook outline](skills/data-science-notebook-outline/SKILL.md). Preserve the author's existing headings and order.

Keep background learning notes separate from the QSBench analysis. Follow [notebook governance](skills/NOTEBOOK_GOVERNANCE.md#talks-and-personal-notes) before using material from a talk.

For exposed credentials, restricted materials, or unintended publication in Git history, follow the [repository history cleanup skill](skills/repository-history-cleanup/SKILL.md). Report findings before corrective action. Obtain explicit authorization before rewriting history, deleting refs, or force-pushing.

## Python coding standard

Use this standard for project Python source, notebook code cells, and Python examples in chat or Markdown. Use the simplest course-supported approach and cite the professor's notebook when it supplies the method.

- Never use wildcard imports. Call imported functions through their module or its alias, as in `pd.read_csv`.
- Follow the [Week 2 examples](skills/PYTHON_CODING_STANDARD.md#week-2-python-for-data-science) for building rows and naming DataFrame columns. For QSBench, distinguish inspecting `qasm_raw` tokens from parsing circuit instructions. Split observable names from the right before building a column guide.
- Compare unique undirected qubit pairs with set union, intersection, and difference. Use `iloc` for positional inspection and column names for measurements selected by meaning.

- For each function that returns a value, declare and initialize a descriptively named, typed result immediately after its docstring. Populate it in steps and return the named variable on its own line. Use a meaningful starting value such as an empty set or list. For scalar results, use an initializer that fits the function's behavior and assign the computed value to the result before returning.
- Use ordinary loops, explicit assignments, and descriptive names. Expand comprehensions, lambdas, chained transformations, nested calls in arguments, and computed expressions inside `return`. Name intermediate values when they represent distinct operations, such as finding bounds, constructing a tuple, or building a URL. Use standard pandas or NumPy operations for whole columns and arrays where the course examples support them.
- Declare important containers, arrays, and DataFrames in named, typed assignments. When an API constructs a DataFrame, assign its result directly to a typed variable. Build the API inputs first.
- Comment on why consequential arguments, assumptions, and data revisions matter. Put official API links next to unfamiliar calls in a short comment or an adjacent Markdown cell. Trace methods to course examples where available. Keep the author's wording and attribution when citing or adapting course material.
- Keep dataset identity, branch or pinned revision, and shard path visible. Verify shard filenames and count before claiming the loader works. Preserve the selected source when reformatting. State any proposed source change and its effect on reproducibility.

### Undirected neighbors

See [the implementation](src/main/python/CircuitAdjacency.py) and [the test](src/main/python/CircuitAdjacency-test.py). The result set collapses repeated and reverse-direction connections. The ordered tuple gives each connection one representation.

```python
# Python sets and dictionaries
# https://docs.python.org/3/tutorial/datastructures.html
def unique_neighbor_pairs(
    neighbors: dict[int, set[int]],
) -> set[tuple[int, int]]:
    """Return each undirected connection once, ordered by qubit index."""
    unique_pairs: set[tuple[int, int]] = set()

    for qubit, connected_qubits in neighbors.items():
        for neighbor in connected_qubits:
            smaller_qubit = min(qubit, neighbor)
            larger_qubit = max(qubit, neighbor)
            neighbor_pair: tuple[int, int] = (smaller_qubit, larger_qubit)
            unique_pairs.add(neighbor_pair)

    return unique_pairs
```

### QSBench Parquet shards

The QSBench notebook reads eight Parquet shards directly from Hugging Face using `main`. The files can change between runs. The example below preserves an earlier pinned snapshot for comparison. Keep the notebook on its selected branch unless the author requests a change.

```python
import pandas as pd

dataset_name: str = "QSBench-Core-v1.0.0-demo"
dataset_repo_url: str = f"https://huggingface.co/datasets/QSBench/{dataset_name}"

# The full commit identifies the dataset snapshot used by this notebook.
# https://huggingface.co/docs/huggingface_hub/guides/download
dataset_revision: str = "9f84981ecfdbc66abcef0070f73134c142e7f15c"
shard_directory: str = "data/shards"
shard_count: int = 8

# The resolve endpoint serves file contents from that snapshot.
shard_base_url: str = (
    f"{dataset_repo_url}/resolve/{dataset_revision}/{shard_directory}"
)
shard_frames: list[pd.DataFrame] = []

for shard_index in range(shard_count):
    # The filename uses five digits, starting with 00000.
    shard_filename: str = f"{dataset_name}_shard_{shard_index:05d}.parquet"
    shard_url: str = f"{shard_base_url}/{shard_filename}"

    # Read one remote Parquet file into a DataFrame.
    # https://pandas.pydata.org/docs/reference/api/pandas.read_parquet.html
    shard_frame: pd.DataFrame = pd.read_parquet(shard_url)
    shard_frames.append(shard_frame)

# Stack the shards by row and assign a fresh row index across the full dataset.
# https://pandas.pydata.org/docs/reference/api/pandas.concat.html
QSBench_df: pd.DataFrame = pd.concat(shard_frames, ignore_index=True)
```

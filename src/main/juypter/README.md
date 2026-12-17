# Run the QSBench notebook

## Requirements

- **Colab:** A browser and internet access. No local Python, Git, or Hugging Face token needed.
- **VS Code:** Git, Python 3.12, and the Python and Jupyter extensions. Pick one Python environment.

## Setup

### Google Colab

[Open the GitHub notebook in Colab](https://colab.research.google.com/github/miltonwater/quantum-topology-classifier-lab-python/blob/main/src/main/juypter/QSBench-QuantumTopologyClassifer-juypter.ipynb). That opens the published copy. To test unpublished local edits, upload the local `.ipynb` through Colab instead. Neither approach needs `git clone`. Run from a fresh runtime before sharing the notebook for grading.

### Local VS Code with Git Bash

Clone once; if you already have a checkout, open that folder instead.

```bash
git clone https://github.com/miltonwater/quantum-topology-classifier-lab-python.git
cd quantum-topology-classifier-lab-python
```

Open the repo folder in VS Code, then open [QSBench-QuantumTopologyClassifer-juypter.ipynb](QSBench-QuantumTopologyClassifer-juypter.ipynb) and select the Python kernel you intend to use. For the notebook's current Hub loader, run `%pip install datasets` in that kernel if it isn't installed. For the direct Parquet approach below, use `%pip install pandas pyarrow` if needed. The three-model comparison also needs [XGBoost](https://xgboost.readthedocs.io/en/stable/python/python_api.html#xgboost.XGBClassifier); run `%pip install -q xgboost` in the notebook kernel if it is missing.

If you already use Anaconda, you can select a Python 3.12 conda environment with `ipykernel` as the VS Code kernel. It is an alternative to a Python virtual environment, not an extra requirement. Colab uses its own runtime either way.

## Dataset loading

The current branch does not bundle QSBench. Use the upstream files below, or see [the data guide](../../../data/README.md) for a local example and publishing checks.

The [upstream QSBench repository](https://huggingface.co/datasets/QSBench/QSBench-Core-v1.0.0-demo/tree/main/data/shards) contains eight Parquet shards and eight CSV shards. Read one format, not both. For a stalled Hub loader, read the eight pinned Parquet shards directly with pandas. This avoids the Hub dataset-building step and works with the same URLs in Colab and locally.

For the code below, use the original [data revision](https://huggingface.co/datasets/QSBench/QSBench-Core-v1.0.0-demo/tree/9f84981ecfdbc66abcef0070f73134c142e7f15c/data/shards). The dataset name contains the publisher's release label `v1.0.0-demo`. The revision is the full Git commit that pins the exact files. The Hub uses `/resolve/` to serve file contents. This example uses pandas and PyArrow to read the files directly. This is an AI-assisted setup example, not project analysis. [Hugging Face Hub download guide](https://huggingface.co/docs/huggingface_hub/en/guides/download)

```python
import pandas as pd

dataset_name: str = "QSBench-Core-v1.0.0-demo"
dataset_repository_url: str = f"https://huggingface.co/datasets/QSBench/{dataset_name}"

# Pin all eight downloads to the same full Git commit for reproducibility.
dataset_revision: str = "9f84981ecfdbc66abcef0070f73134c142e7f15c"
shard_directory: str = "data/shards"
shard_count: int = 8

# The Hub's /resolve/ route serves the file at the specified revision.
# https://huggingface.co/docs/huggingface_hub/en/guides/download
shard_directory_url: str = (
    f"{dataset_repository_url}/resolve/{dataset_revision}/{shard_directory}"
)

shard_frames: list[pd.DataFrame] = []

for shard_number in range(shard_count):
    # The publisher uses five digits, from 00000 through 00007.
    shard_suffix: str = str(shard_number).zfill(5)
    shard_filename: str = f"{dataset_name}_shard_{shard_suffix}.parquet"
    shard_url: str = f"{shard_directory_url}/{shard_filename}"

    # path accepts an HTTPS URL. engine selects the Parquet reader.
    # https://pandas.pydata.org/docs/reference/api/pandas.read_parquet.html
    shard_frame: pd.DataFrame = pd.read_parquet(path=shard_url, engine="pyarrow")
    shard_frames.append(shard_frame)

# axis=0 stacks rows. ignore_index=True assigns one continuous row index.
# The publisher's split column stays intact.
# https://pandas.pydata.org/docs/reference/api/pandas.concat.html
QSBench_df: pd.DataFrame = pd.concat(shard_frames, axis=0, ignore_index=True)

split_counts: pd.Series = QSBench_df["split"].value_counts()
print(QSBench_df.shape)
print(split_counts)
```

Use the existing `split` column for train, validation, and test. Keep setup paths and credentials out of the notebook. If the download is slow on your local network, try the same cell in a fresh Colab runtime.

References: [Colab FAQ](https://research.google.com/colaboratory/faq.html), [VS Code Jupyter guide](https://code.visualstudio.com/docs/datascience/jupyter-notebooks), [conda environments](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html), and [pandas Parquet docs](https://pandas.pydata.org/docs/reference/api/pandas.read_parquet.html).

## Notebook maintenance checklist

- Follow the [repository instructions](../../../AGENTS.md) and [Python coding standard](../../../skills/PYTHON_CODING_STANDARD.md). Use typed result variables, named intermediate steps, and cited APIs.
- Keep the pinned QSBench dataset and publisher splits. Compare baseline and graph features on validation, then use test only for final evaluation. Report the actual selected features and score.
- Preserve the author's analysis, notes, and figures. Cite adapted methods beside the notebook cells; keep instructor notebooks out of the public repository. Record AI-assisted debugging in the companion help log.
- Use a fresh kernel before hand-in. Check split counts, graph features, the test report, and the confusion matrix. Report what ran separately from anything still proposed.

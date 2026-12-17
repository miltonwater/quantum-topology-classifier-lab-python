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

Open the repo folder in VS Code, then open [QSBench-QuantumTopologyClassifer-juypter.ipynb](QSBench-QuantumTopologyClassifer-juypter.ipynb) and select the Python kernel you intend to use. For the notebook's current Hub loader, run `%pip install datasets` in that kernel if it isn't installed. For the direct Parquet approach below, use `%pip install pandas pyarrow` if needed.

If you already use Anaconda, you can select a Python 3.12 conda environment with `ipykernel` as the VS Code kernel. It is an alternative to a Python virtual environment, not an extra requirement. Colab uses its own runtime either way.

## Dataset loading

The current branch does not bundle QSBench. Use the upstream files below, or see [the data guide](../../../data/README.md) for a local example and publishing checks.

The [upstream QSBench repository](https://huggingface.co/datasets/QSBench/QSBench-Core-v1.0.0-demo/tree/main/data/shards) contains eight Parquet shards and eight CSV shards. Read one format, not both. For a stalled Hub loader, read the eight pinned Parquet shards directly with pandas. This avoids the Hub dataset-building step and works with the same URLs in Colab and locally.

For the code below, use the original [data revision](https://huggingface.co/datasets/QSBench/QSBench-Core-v1.0.0-demo/tree/9f84981ecfdbc66abcef0070f73134c142e7f15c/data/shards). This is an AI-assisted setup example, not project analysis.

```python
import pandas as pd

base = (
    "https://huggingface.co/datasets/QSBench/QSBench-Core-v1.0.0-demo"
    "/resolve/9f84981ecfdbc66abcef0070f73134c142e7f15c/data/shards"
)
df = pd.concat(
    [pd.read_parquet(f"{base}/QSBench-Core-v1.0.0-demo_shard_{i:05d}.parquet")
     for i in range(8)],
    ignore_index=True,
)
print(df.shape)
print(df["split"].value_counts())
```

Use the existing `split` column for train, validation, and test. Keep setup paths and credentials out of the notebook. If the download is slow on your local network, try the same cell in a fresh Colab runtime.

References: [Colab FAQ](https://research.google.com/colaboratory/faq.html), [VS Code Jupyter guide](https://code.visualstudio.com/docs/datascience/jupyter-notebooks), [conda environments](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html), and [pandas Parquet docs](https://pandas.pydata.org/docs/reference/api/pandas.read_parquet.html).

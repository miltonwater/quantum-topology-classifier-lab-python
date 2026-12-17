# Quantum Topology Classifier Lab

“Calculators plot points. Humans draw shapes.”

Bridge quantum physics notebooks to machine learning with interactive
visuals. Start with a reproducible circuit-family baseline, then use
lattice simulations to explain what the model can and can’t see.

## Requirements

- Git and Python 3.12 for the local Jupyter workflow.
- R, RStudio, and Quarto if you’re working with the RStudio project or
  rendering Quarto notebooks.
- QuSpin and Kwant are optional native Python tools for the physics
  examples. They’re not required for the baseline or the browser viewer.

## Setup

- [Setup guide](docs/setup.qmd): choose Python/Jupyter or
  RStudio/Quarto.
- [Troubleshooting](docs/troubleshooting.qmd): check the active Python,
  Jupyter kernel, or R environment before rebuilding anything.
- [Notebook notes](notebooks/README.md): keep inputs, expected outputs,
  and citations with each notebook.

## Project layout

| Path                                                                                            | Purpose                                                             |
| ----------------------------------------------------------------------------------------------- | ------------------------------------------------------------------- |
| [notebooks/](notebooks/README.md)                                                               | Jupyter and Quarto research notebooks; includes the RStudio project |
| [src/main/python/click/chronocurrents/dev/](src/main/python/click/chronocurrents/dev/README.md) | Python computation, classifier, simulations, and data export        |
| [web/](web/README.md)                                                                           | Layered SVG and browser graphics                                    |
| [src/app/cpp/click/chronocurrents/prod/](src/app/cpp/click/chronocurrents/prod/README.md)       | Placeholder for a separate native C++ app                           |
| [data/](data/README.md), [db/](db/README.md), [tools/](tools/README.md)                         | Data, optional database schema, and developer tools                 |

## Python examples

- The [synthetic circuit adjacency](src/main/python/CircuitAdjacency-test.py) example runs on standard Python. See the [import register](skills/PYTHON_IMPORTS.md) for linked documentation.
- [Optional MovieList API demo](depend-requests/README.md): install Requests from its own `requirements.txt` and supply your own key at runtime. The core examples do not need Requests or an API key.

## Sources and research

- [Sources and attribution](SOURCES.md) tracks the materials used in
  this repo. Cite adapted code, figures, and claims next to where they
  appear.
- [References and tutorials](docs/references.qmd) keeps official docs
  and research leads together. A reading-list entry doesn’t mean we used
  that source.
- [Skills](SKILLS.md) is the index for contributor workflows such as
  notebook provenance review. [Backlog](BACKLOG.md) tracks work to do.

The [Apache-2.0 license](LICENSE) applies to original material we have
the right to license. Data, third-party examples, figures, and course
materials keep their own terms.

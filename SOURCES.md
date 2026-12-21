# Sources and attribution

This register lists sources for public material in the lab. This register isn't a claim that every tracked file is cleared. Verify existing data and figures before reuse, and record the actual source and rights for each item you include.

| Used in | Author or organization | Title and link | Version or date | License or permission | What was used or changed |
| --- | --- | --- | --- | --- | --- | --- |
| [QSBench notebook](src/main/juypter/QSBench-QuantumTopologyClassifer-juypter.ipynb), SHAP section | [Professor Indrani Mandal](https://github.com/IndraniMandal) | `CSC310_wk14_shap.ipynb`, CSC 310 Week 14 | Fall 2026 | Instructor material, redistribution permission unverified | Adapted the waterfall and beeswarm examples to explain the scaled kNN model's `hea` class probability, using a training background sample and held-out test examples. Codex assisted with this code adaptation; the new cells have not been run. |
| [QSBench notebook](src/main/juypter/QSBench-QuantumTopologyClassifer-juypter.ipynb), report headings | Professor Lutz Hamel | [Structure of a Data Analysis Report](https://nbviewer.org/github/lutzhamel/ds/blob/master/notes/24-report-writing.ipynb) | 24-report-writing.ipynb | Public link for attribution | Added report headings based on the introduction, analysis, results and discussion outline. |

Add a short citation next to each adapted cell, quote, or figure and link to the corresponding source here. Distinguish original notes, AI-assisted material, instructor material, and third-party sources. Do not publish course solutions, private source links, or material you have not cleared for reuse.

## Documentation used by this project

| Used in | Organization | Reference | How used |
| --- | --- | --- | --- |
| [Setup](docs/setup.qmd) and [troubleshooting](docs/troubleshooting.qmd) | Quarto | [Virtual Environments](https://quarto.org/docs/projects/virtual-environments.html) | Reference for Python interpreter and environment selection |
| [Setup](docs/setup.qmd) | renv | [Restore project library from a lockfile](https://rstudio.github.io/renv/reference/restore.html) | Reference for restoring the R library |
| [Setup](docs/setup.qmd) | usethis | [Create README files](https://usethis.r-lib.org/reference/use_readme_rmd.html) | Reference for the README source/render workflow |
| [Skills](SKILLS.md) | Agent Skills | [Specification](https://agentskills.io/specification) | Reference for the individual skill file format |

A technical manual, standard, lecture, dataset, code example, and paper can all be cited here. Identify what kind of source it is and what it supports. Prefer a DOI or versioned primary link for research and record the relevant version or section for docs. An inline link identifies the source; it does not grant permission to copy it. See [the reading list](docs/references.qmd) for material under consideration.

## Physics notebook provenance

| Notes | What is established | What needs verification |
| --- | --- | --- |
| [Net work and friction](notebooks/physics/PHY111_net_work_and_friction.qmd), [Heat and heat transfer](notebooks/physics/PHY111_heat_and_heat_transfer.qmd) | Student-typed class notes; existing technology links and separately labeled textbook reading are listed at the end of each notebook. | Exact source and reuse rights for problem statements, borrowed figures, and template material. |
| [Topological protection](notebooks/physics/topological_protection_in_quantum_devices.qmd), [Quantum error correction](notebooks/physics/limits_and_prospects_of_quantum_error_correction.qmd), [Quantum sensing](notebooks/physics/quantum_sensing.qmd) | Student-typed presentation notes, with existing links and related primary research labeled separately. | Event dates and slide links, exact reuse rights, and uncredited examples. These notes aren't transcripts. |

Use the citation closest to the claim, code, or figure, and preserve the required notice if reusing material. A related paper or official library manual does not, by itself, establish that it was the source of the original notes.

## Physics presenters and related research

| Notebook | Presenter and talk | Sources and limits |
| --- | --- | --- |
| [Topological protection](notebooks/physics/topological_protection_in_quantum_devices.qmd) | Jasmin Bedow, “Topological Protection in Quantum Devices: Applications and Limits,” as titled in the notes. | [UBC Quantum Matter Institute committee listing](https://qmi.ubc.ca/edi-committee/) and [ORCID](https://orcid.org/0000-0002-2010-8567) support the spelling. The [npj Quantum Materials article](https://www.nature.com/articles/s41535-024-00703-w) is related research, not a verified slide source. The talk date and public slides are unconfirmed. The note author's follow-up names [QuSpin](https://quspin.github.io/QuSpin/) and [Kwant](https://kwant-project.org/doc/latest/); no individual figure is attributed to either tool. |
| [Quantum error correction](notebooks/physics/limits_and_prospects_of_quantum_error_correction.qmd) | Shouzhen (Bailey) Gu, “Limits and Prospects of Quantum Error Correction with Low-Density Parity-Check Codes,” as recorded in the note body. | [Gu's Caltech dissertation](https://thesis.caltech.edu/16388/) is a related primary source, not a record of the talk. December 11, 2026 is the note author's reported date, not independently confirmed. The notebook front matter has a different title; it was not used for attribution. |
| [Quantum sensing](notebooks/physics/quantum_sensing.qmd) | URI presenter and date **unconfirmed**. | The notes link to [McMahon Lab](https://github.com/mcmahon-lab), [Hu et al. (2023), *Physical Review X*](https://journals.aps.org/prx/abstract/10.1103/PhysRevX.13.041020), and [Tianyang Chen's April 24, 2026 Princeton talk](https://quantum.princeton.edu/events/quantum-group-meeting-representation-learning-optical-readout-using-eigentasks-tianyang-chen). These are separate sources, not evidence of who spoke at URI or who authored the repeated lattice example. |

### Background reading on the Kitaev chain

Ayukaryana, N. R., Fauzi, M. H., & Hasdeo, E. H. (2020). *The quest and hope of Majorana zero modes in topological superconductor for fault-tolerant quantum computing: An introductory overview* (Version 2) [Preprint]. arXiv. [https://doi.org/10.48550/arXiv.2009.07764](https://doi.org/10.48550/arXiv.2009.07764)

[Figure 3 and equations 38–45, p. 10](https://arxiv.org/pdf/2009.07764v2#page=10) illustrate Majorana modes paired within and across sites. The open chain provides a visual analogy for a path in a qubit interaction graph. QSBench adjacency records gate connections and cannot establish Majorana pairing or a topological phase. Citation only. Figure reuse rights have not been verified.

### Textbook and instructor materials

- Paul Peter Urone and Roger Hinrichs, OpenStax, [*College Physics*](https://openstax.org/books/college-physics/pages/index). Sections linked from the notes: [§7.1 Work](https://openstax.org/books/college-physics/pages/7-1-work-the-scientific-definition), [§7.2 Work–Energy Theorem](https://openstax.org/books/college-physics/pages/7-2-kinetic-energy-and-the-work-energy-theorem), [§14.2 Temperature Change and Heat Capacity](https://openstax.org/books/college-physics/pages/14-2-temperature-change-and-heat-capacity), and [§14.5 Conduction](https://openstax.org/books/college-physics/pages/14-5-conduction). These are reading references, not attribution for every problem. Confirm the assigned edition and exact source before reusing a problem or figure.
- **Instructor/course materials:** Verify the instructor's name, material title, and week or date before adding a specific citation. Use the course copy to verify those details; don't link to private course materials or reproduce instructor notebooks, slides, or solutions without permission.

## QSBench dataset and notebook documentation

- [QSBench Core v1.0.0 demo dataset card](https://huggingface.co/datasets/QSBench/QSBench-Core-v1.0.0-demo), published by QSBench under [Creative Commons Attribution-NonCommercial 4.0 International (CC BY-NC 4.0)](https://creativecommons.org/licenses/by-nc/4.0/). The [documented direct Parquet loader](src/main/juypter/README.md#dataset-loading) references [revision `9f84981ecfdbc66abcef0070f73134c142e7f15c`](https://huggingface.co/datasets/QSBench/QSBench-Core-v1.0.0-demo/tree/9f84981ecfdbc66abcef0070f73134c142e7f15c/data/shards). This identifies the example's pinned input, not the revision of every notebook run. The [local example instructions](data/README.md#qsbench-local-example) link to one unmodified publisher shard for illustration, not the complete demo. The current branch does not bundle that shard. The data license is separate from the repository's code license. See [local example instructions](data/README.md).
- [Hugging Face Datasets: loading Parquet](https://huggingface.co/docs/datasets/loading#parquet), [pandas `read_parquet`](https://pandas.pydata.org/docs/reference/api/pandas.read_parquet.html), and [pandas `concat`](https://pandas.pydata.org/docs/reference/api/pandas.concat.html) document file selection, reading a shard, and stacking the rows. Add modeling library references beside the methods actually used.
- The [notebook governance policy](skills/NOTEBOOK_GOVERNANCE.md) links to citation guidance; the [AI assistance log](src/main/juypter/QSBench-QuantumTopologyClassifer-juypter-HELP_LOG.md) records assistance rather than attributing outside sources.

## Web naming and UI guidance

The [project conventions](skills/NAMING_CONVENTIONS.md) reference [Google Search Central: URL structure](https://developers.google.com/search/docs/crawling-indexing/url-structure) and [title links](https://developers.google.com/search/docs/appearance/title-link), and W3C's WCAG 2.2 guidance on [target size](https://www.w3.org/WAI/WCAG22/Understanding/target-size-enhanced.html), [contrast](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html), and [status messages](https://www.w3.org/WAI/WCAG22/Understanding/status-messages.html). Project-specific conventions are not requirements imposed by those sources.

## Python review and coding standard

- [OpenAI Codex review-agent sample](https://github.com/openai/codex/blob/main/codex-rs/skills/src/assets/samples/review-agent/SKILL.md): workflow inspiration for evidence-first findings; no skill text copied.
- [Python 3.12 tutorial: Data Structures](https://docs.python.org/3.12/tutorial/datastructures.html): public reference for list, tuple, dictionary, and set examples.

- [Python 3.12 library reference](https://docs.python.org/3.12/library/): the [import register](skills/PYTHON_IMPORTS.md) links each standard-library module to its documentation.
- [Circuit adjacency](src/main/python/CircuitAdjacency.py) uses synthetic input; it is not a reproduction of a presenter’s image.

## API documentation

- [OMDb API](https://www.omdbapi.com/): source for request parameters and the response fields used in [MovieList](depend-requests/README.md).
- [Requests quickstart](https://requests.readthedocs.io/en/latest/user/quickstart/): optional dependency reference, not a runtime requirement for the core examples.
- [GitHub sensitive data guidance](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/removing-sensitive-data-from-a-repository): basis for the repository rule to revoke or rotate exposed keys first.

## Final notebook figures

- Fourier comic: Randall Munroe, [“Fourier,” xkcd #26](https://xkcd.com/26/), [CC BY-NC 2.5](https://creativecommons.org/licenses/by-nc/2.5/). The comic's license is separate from the repository's code license.
- Same number of links, different wiring (previously included): original AI-assisted illustration of two synthetic graphs. Uses no QSBench records or presenter artwork.
- Paper reference: Jasmin Bedow and Dirk K. Morr (2025), [“Solving the Bernstein-Vazirani problem using Majorana-based topological quantum algorithms,” Figure 2](https://www.nature.com/articles/s41534-025-01120-y/figures/2).

### Background references for former screenshots

These notes preserve the source credits available for the removed screenshots. Verify rights before reusing any image.

- Königsberg bridges: [Scientific American: How the Seven Bridges of Königsberg Spawned New Math](https://www.scientificamerican.com/article/how-the-seven-bridges-of-koenigsberg-spawned-new-math/).
- Lattice illustration: Source credit not shown in the screenshot.
- Reciprocal lattice: [Wikipedia: Reciprocal lattice](https://en.wikipedia.org/wiki/Reciprocal_lattice).
- Reciprocal space: Source credit not confirmed from the screenshot.
- Topology overview: Pragyaan, as credited in the screenshot.
- Bloch sphere: ResearchGate preview; original figure credit not confirmed.
- Majorana zero modes: University of Luxembourg repository preview, as credited in the screenshot.
- Bernstein–Vazirani circuit: Excerpted screenshot of [Bedow and Morr (2025), Figure 2](https://www.nature.com/articles/s41534-025-01120-y/figures/2).
- Bicycle chain code: [Fast and Parallel High-Rate STAR Architecture for Megaquop Quantum Simulation](https://arxiv.org/abs/2606.25011).
- Medallion data architecture: Background for future data work; not a pipeline implemented in this notebook.

### Final notebook evaluation APIs

- [SciPy binomtest](https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.binomtest.html) and [Statsmodels McNemar documentation](https://www.statsmodels.org/stable/generated/statsmodels.stats.contingency_tables.mcnemar.html): exact paired correctness check. Statsmodels is a reference, not a notebook dependency.
- [SHAP Explainer](https://shap.readthedocs.io/en/latest/generated/shap.Explainer.html), [beeswarm API](https://shap.readthedocs.io/en/latest/generated/shap.plots.beeswarm.html), and [waterfall API](https://shap.readthedocs.io/en/latest/generated/shap.plots.waterfall.html): permutation explanations and global/local plots for one selected class probability.

## XGBoost comparison references

- [XGBoost Python API: XGBClassifier](https://xgboost.readthedocs.io/en/stable/python/python_api.html#xgboost.XGBClassifier) for the multiclass estimator and raw class scores.
- [scikit-learn LabelEncoder](https://scikit-learn.org/stable/modules/generated/sklearn.preprocessing.LabelEncoder.html) for training-only target encoding and prediction decoding.

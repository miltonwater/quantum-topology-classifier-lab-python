# AI assistance log - QuantumTopologyClassifer - QSBench

Each entry records the date, tool, task, changes or checks, and what was not verified. Entries describe individual sessions, not the full history of the project. Earlier AI-generated drafts and starter artifacts are separate from the review sessions below. This log does not establish whether any generated material was incorporated into the final notebook; the submitted notebook's AI Use Statement should identify what was actually used.

## 2026-12-16: Rubric and setup review (Codex)

- Compared the rubric and two instructor notebooks. Checked the GitHub checkout, local proposal, separate starter and saved split counts against the QSBench Core demo schema.
- Explained split handling, multiclass metrics, feature filtering and potential leakage. Suggested small debugging checks and identified rubric gaps.
- Review only. No project code changed or run, no analysis or report written, and nothing published or submitted.

This entry covers this session only.

## 2026-12-21: Cross-validation and SHAP update (Codex)

- Set the shared five-fold `KFold` splitter to `shuffle=False` and removed `random_state`, which is invalid when shuffling is disabled.
- Added SHAP permutation explanations for the scaled kNN model's `hea` probability: training rows form the background sample and held-out test rows are explained. Added waterfall and beeswarm plotting cells, attributed to the attached Week 14 course notebook, and updated `SOURCES.md`.
- The notebook was not run after these edits. SHAP compatibility, runtime, and rendered plots remain unverified; the student must inspect the outputs and write the interpretation and required AI Use Statement.

## 2026-12-16: Notebook and adjacency review (Codex)

- Reviewed the notebook, local course examples as references, and the QSBench dataset card. Found two loaders and no model or evaluation cells.
- Checked the local shard schema and training examples. In 20 training examples, adjacency matched the symmetric, zero-diagonal graph of transpiled CX pairs.
- Suggested small checks for gate-count features, publisher splits, macro-F1 selection, a neighbor-feature comparison, final test metrics, and significance testing.
- No notebook cells were changed or executed, no models were trained, and nothing was published or submitted. The full dataset and a formal grading rubric were not independently verified.




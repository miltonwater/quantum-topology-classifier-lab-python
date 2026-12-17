# AI assistance log - QuantumTopologyClassifer - QSBench

Each entry records the date, tool, task, changes or checks, and what was not verified. Entries describe individual sessions, not the full history of the project. Earlier AI-generated drafts and starter artifacts are separate from the review sessions below. This log does not establish whether any generated material was incorporated into the final notebook; the submitted notebook's AI Use Statement should identify what was actually used.

## 2026-12-16: Rubric and setup review (Codex)

- Compared the rubric and two instructor notebooks. Checked the GitHub checkout, local proposal, separate starter and saved split counts against the QSBench Core demo schema.
- Explained split handling, multiclass metrics, feature filtering and potential leakage. Suggested small debugging checks and identified rubric gaps.
- Review only. No project code changed or run, no analysis or report written, and nothing published or submitted.

This entry covers this session only.

## 2026-12-16: Notebook and adjacency review (Codex)

- Reviewed the notebook, local course examples as references, and the QSBench dataset card. Found two loaders and no model or evaluation cells.
- Checked the local shard schema and training examples. In 20 training examples, adjacency matched the symmetric, zero-diagonal graph of transpiled CX pairs.
- Suggested small checks for gate-count features, publisher splits, macro-F1 selection, a neighbor-feature comparison, final test metrics, and significance testing.
- No notebook cells were changed or executed, no models were trained, and nothing was published or submitted. The full dataset and a formal grading rubric were not independently verified.

## 2026-12-17: Notebook runtime and reproducibility repair (ChatGPT)

- Fixed the adjacency diagnostic to stack Parquet row arrays within each circuit first. Updated the reproducibility record to show the feature list and validation score of the selected configuration.
- Made unused experimental packages optional in the core run. Preserved the classifier comparison, publisher splits, and author-written interpretation. No human feedback or MLflow runs were collected.

## 2026-12-17: Device scope and experiment tracking (ChatGPT)

- Added factual notes on the benchmark's device scope and reproducibility, and an opt-in helper for local MLflow run metadata. Did not change model selection, analysis, or split handling or collect human feedback.

## 2026-12-17: Evaluation helpers (ChatGPT)

- Added clearly labeled AI-assisted helpers for per-model and paired bootstrap confidence intervals, exact McNemar, and one multiclass SHAP waterfall. Preserved the existing split and model-selection workflow. The student's interpretation is separate from these helpers.

## 2026-12-17: Three-model comparison (ChatGPT)

- Added an AI-assisted XGBoost implementation and training-only label conversion. Updated the common split evaluation, bootstrap intervals and SHAP helper to support it. No student interpretation or conclusion was written or submitted.

## 2026-12-17: Revised proposal and feature plots (ChatGPT)

- Added a labeled planning draft and a training-only plotting helper for the top-feature scatter matrix and histograms. Preserved the author's discussion and model code; no student interpretation was written or submitted.

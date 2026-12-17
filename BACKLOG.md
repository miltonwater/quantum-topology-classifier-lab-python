# Backlog

## Commands to run

From the repository root:

```sh
quarto preview docs
quarto render docs
```

## Now

- [ ] **LAB-001: Review source notebooks.** Done when each candidate has a proposed name, provenance notes, and a ready-for-review or hold status. Keep the source inventory private.
- [ ] **LAB-002: Reproduce one QSBench baseline.** Done when a clean environment can rerun the notebook against a pinned dataset revision and reproduce the reported metrics.

## Next

- [ ] **LAB-003: Export one physics simulation and display it in SVG.** Done when a browser loads the versioned JSON and shows sites, bonds, and a labeled probability layer.

- [ ] **LAB-006: Track and review the QSBench classifier.** Optional tracking is in the notebook; the model card and human review are proposed. Keep the core notebook runnable without new dependencies.
  - **Track:** Verify the optional local MLflow run logs the dataset revision, seed, model, selected features, and validation macro-F1. Summarize use and limitations in a model card. [MLflow Tracking](https://mlflow.org/docs/latest/ml/tracking/) · [Model Cards](https://research.google/pubs/model-cards-for-model-reporting/)
  - **Check bias:** Show per-family recall and sample counts, especially the `efficient` / `hea` confusion. Treat the synthetic benchmark as a limit on what the results say about real hardware.
  - **Review:** Pilot a local CSV with a mix of uncertain and randomly sampled validation cases. Record the reviewer’s initial judgment before showing the prediction. Log flags and reasons separately from publisher labels; leave the test split untouched. [NIST AI RMF](https://airc.nist.gov/airmf-resources/airmf/5-sec-core/)

## Later

- [ ] **LAB-004: Test a browser notebook.** Verify one small calculation in JupyterLite/Pyodide without depending on compiled native physics packages.
- [ ] **LAB-005: Evaluate storage and tooling separately.** Start with local Parquet and DuckDB. Add Postgres, MCP or a native app only when there is a concrete use case.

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

## Later

- [ ] **LAB-004: Test a browser notebook.** Verify one small calculation in JupyterLite/Pyodide without depending on compiled native physics packages.
- [ ] **LAB-005: Evaluate storage and tooling separately.** Start with local Parquet and DuckDB. Add Postgres, MCP or a native app only when there is a concrete use case.

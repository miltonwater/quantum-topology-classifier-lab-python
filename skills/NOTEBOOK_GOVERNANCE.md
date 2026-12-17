# Notebook governance

This policy covers Jupyter and Quarto notebooks and their accompanying figures, code, and data. Use the [notebook provenance skill](notebook-provenance/SKILL.md) to review a notebook against it.

## Authorship and attribution

- Preserve original student notes and comments. Put new source notes, corrections, and AI-assisted summaries in separately labeled sections rather than silently replacing the original text.
- Distinguish student notes, instructor or course material, third-party work, AI-assisted content, and material of unknown origin. Don't infer authorship from writing style or mismatched notebook metadata.
- Cite a source beside the claim, quotation, adapted cell, dataset, or figure it supports. Record its author, title, link or DOI, date or revision, license or permission, and specific use in [SOURCES.md](../SOURCES.md). Put only references actually used in the deliverable's reference list. Label reading leads separately.
- Use APA 7 for references. Cite recoverable public material normally and use [APA's personal-communication guidance](https://apastyle.apa.org/style-grammar-guidelines/citations/personal-communications/) for material readers cannot recover. Use readable references in Jupyter/Colab and, where a bibliography is configured, [Quarto citation syntax](https://quarto.org/docs/authoring/citations.html). Do not guess a missing speaker, date, or source.

## Public release and reproducibility

- Attribution is not permission. Do not publish instructor notebooks, solutions, slides, private course links, or third-party materials without verifying reuse rights. Review outputs, metadata, and figures as well as source cells. An underscore in a folder name does not make it private on GitHub.
- Prefer pinned upstream downloads to checked-in data. Inspect the staged file list, including notebook outputs and archives, before publishing. A removal commit does not remove data from older commits. See [dataset attribution and licenses](../SKILLS.md#dataset-attribution-and-licenses).
- Record the dataset revision and license separately from the code license. Document the inputs, environment, and checks run. Restart the kernel and run the release candidate from top to bottom before describing it as reproducible. State what was not run or verified.

## AI disclosure

Keep each document's assistance log beside it. Use the exact document filename stem plus `-HELP_LOG.md`: for `example.ipynb`, use `example-HELP_LOG.md`. If the document is renamed, rename its log and update inbound links in the same commit.

- Record assistance in the [AI assistance log](../src/main/juypter/QSBench-QuantumTopologyClassifer-juypter-HELP_LOG.md): date, tool, task, what changed or was checked, and what was not verified. Distinguish review and debugging from generated or adapted material.
- Follow the applicable course policy and include a short **AI Use Statement** in the submitted notebook. State what assistance actually informed the work and identify any incorporated AI-generated material, as permitted. The log is not a substitute for that statement.

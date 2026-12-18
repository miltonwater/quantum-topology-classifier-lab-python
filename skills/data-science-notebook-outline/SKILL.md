---
name: data-science-notebook-outline
description: Use when organizing, editing, or reviewing data science Jupyter notebooks, including placing graphs, interpretations, and model comparisons under the appropriate headings.
---

Read the [notebook outline](references/notebook-outline.md) and the target notebook's Markdown cells. The outline follows the author's heading hierarchy in the [presentation checklist](../comprehensive_presentation_checklist.txt).

For QSBench, cover data loading under the existing data headings. Explain where the Parquet shards come from, how pandas combines them, and how the notebook checks dimensions and preserves the supplied splits. Keep unrelated infrastructure and [personal learning notes](../NOTEBOOK_GOVERNANCE.md#talks-and-personal-notes) outside the presentation.

- For QSBench data descriptions, consult the [Week 2 examples](../PYTHON_CODING_STANDARD.md#week-2-python-for-data-science) for exploring circuit text and explaining observable columns. Keep the author's headings.
- For exploratory analysis, use sets to compare shared and distinct qubit connections. Identify the circuits being compared. Use `iloc` for a positional preview and named columns for measurement plots.
- For a new notebook, follow the outline in order. Replace `# TITLE` with the project title. Preserve all other heading text, spelling, punctuation, and levels.
- For an existing notebook, keep its headings and order intact. Match sections by meaning within their parent section. Ignore comments in fenced code blocks.
- For predictive analysis, check that the notebook covers at least 4 models. Keep `Model Interpretation` and `Bias` as separate sections.
- Place requested work under the closest existing heading. Follow each graph with an interpretation grounded in its observed results. If the graph has not run, flag the missing interpretation.
- Before adding a screenshot or figure, follow [Images and screenshots](../NOTEBOOK_GOVERNANCE.md#images-and-screenshots). Keep the credit beside the image and explain the finding in the surrounding analysis.
- For a review, report missing content under its existing heading. Flag missing or ambiguous sections before changing the hierarchy. Stop after the requested section or review.

---
name: notebook-provenance
description: Review Jupyter and Quarto notebooks, screenshots, and figures for authorship, image credits, privacy, citations, and reuse rights before inclusion or publication.
---

# Review notebook provenance

For each image, follow [Images and screenshots](../NOTEBOOK_GOVERNANCE.md#images-and-screenshots). Record the cell, creator, source, permission, edits, and credit in the private review inventory. Hold any unresolved image. If private material was previously tracked, consult the [repository history cleanup skill](../repository-history-cleanup/SKILL.md) before proposing remediation.

Follow the [notebook governance policy](../NOTEBOOK_GOVERNANCE.md). Preserve original notes and label additions separately. Use the [AI assistance log](../../src/main/juypter/QSBench-QuantumTopologyClassifer-juypter-HELP_LOG.md) for the scope of AI review and checks; don't treat it as the submitted notebook's AI Use Statement.

1. Read source repositories without modifying them. Keep the audit inventory private. Record each original path and revision, suggested filename, conspicuous evidence, and a proposed destination under [notebooks/](../../notebooks/).
2. Review cells, markdown, figures, outputs, attachments and notebook metadata. Label material **author notes**, **AI-assisted**, **instructor/course**, **third-party**, or **unknown**. If provenance is mixed, tag the relevant section or cell. Never guess from writing style.
3. Cite adapted material next to the relevant cell or figure. Add author, title, URL or DOI, revision, license or permission, and what changed in [SOURCES.md](../../SOURCES.md), but only for sources cleared to be public. Preserve required notices. Attribution is not permission.
4. Hold instructor solutions, slides, copied course prompts, unclear licenses, restricted data and anything private. Remove secrets, personal information, sensitive outputs and local paths from a separate staging copy. Do not assume source-repository licenses cover imported material.
5. Use consistent names: `PHY457_short_topic.qmd` for course talk notes or `qsbench_circuit_family.ipynb` for project notebooks. Keep the course prefix and title metadata accurate. Do not silently rename tracked source files.
6. After review, restart the local kernel and run all in a clean environment with pinned inputs. Record what was verified and what was not. Report **ready for owner review** or **hold** with reasons. Stop before copying or publishing.

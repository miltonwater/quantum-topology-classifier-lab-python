# Repository skills

[Notebook provenance review](skills/notebook-provenance/SKILL.md) is the first project skill. This file is the human-readable index; each portable skill uses the [Agent Skills specification](https://agentskills.io/specification) and lives in its own directory as `SKILL.md`.

| Skill | Use when |
| --- | --- |
| [Data science notebook outline](skills/data-science-notebook-outline/SKILL.md) | Organizing or reviewing Jupyter notebooks against the [presentation checklist](skills/data-science-notebook-outline/references/notebook-outline.md) |
| [Notebook provenance review](skills/notebook-provenance/SKILL.md) | Checking notebooks for names, citations, reuse rights, and review status before copying to this public repository |
| [Python code review](skills/python-code-review/SKILL.md) | Reviewing Python diffs, examples, runtime behavior, tests, and attribution |
| [Repository history cleanup](skills/repository-history-cleanup/SKILL.md) | Assessing unintended publication and planning cleanup of affected Git history |

Start in [notebooks/](./notebooks/) for native Jupyter. See the [skills directory guide](skills/README.md) for paths and how to add a skill.

See [naming and web UI conventions](skills/NAMING_CONVENTIONS.md) when naming files, writing headings, or adding navigation and interactive controls.

See the [Python coding standard](skills/PYTHON_CODING_STANDARD.md) for examples from this repository.
See the [Python import register](skills/PYTHON_IMPORTS.md) for documentation and teaching-only imports.

See [notebook governance](skills/NOTEBOOK_GOVERNANCE.md) for authorship, citations, reuse rights, and AI disclosure.

## Dataset attribution and licenses

- Record the dataset creator or publisher, title, upstream URL, exact version or revision, and license link in `SOURCES.md`. Identify whether the project used a full dataset, subset, conversion, or modified copy, and say what changed.
- Keep the data license separate from the repository's code license. Cite material where it is used, retain required notices, and verify that the intended use and any sharing are permitted. Attribution alone does not grant permission. If terms are unclear, keep the data private until verified.
- Publishing a downloaded shard in a public Git repository is redistribution, even if it is only an example. If the goal is local use, commit the download instructions and attribution, not the data. See [the QSBench local example](data/README.md).
- Before pushing a public change, inspect the staged file list with `git diff --cached --name-only`. Don't rely on ignore rules for publication decisions. If a dataset was already published, a removal commit does not remove it from earlier commits; do not rewrite history without explicit approval.

## Public history cleanup

Use the [repository history cleanup skill](skills/repository-history-cleanup/SKILL.md) to assess exposure and report findings. The [cleanup runbook](skills/repository-history-cleanup/references/REPOSITORY_HISTORY_CLEANUP.md) covers credential revocation, licensing checks, local previews, and verification.

## Handling API credentials

- Read credentials from runtime environment variables or a secret manager. Keep real `.env` files out of Git; commit only a placeholder-only `.env.example` if the example needs one.
- Never expose keys in browser code, logged URLs, notebooks, or screenshots. Test with fake values and mocked responses.
- If a key reaches GitHub, revoke or rotate it at the provider first. Deleting the file or replacing the value does not revoke it. See [GitHub's sensitive data guidance](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/removing-sensitive-data-from-a-repository).
- See the [MovieList demo](depend-requests/README.md) for setting a key in a local session without saving it in the repo.

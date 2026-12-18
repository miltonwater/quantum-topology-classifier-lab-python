---
name: repository-history-cleanup
description: Assess exposed credentials, restricted datasets, third-party materials, or unintended publication in Git history. Plan remediation and verify explicitly authorized history changes.
---

# Repository history cleanup

Read the [cleanup runbook](references/REPOSITORY_HISTORY_CLEANUP.md) before investigating the reported path, commit, or publication.

1. Start with read-only checks. Identify affected paths, commits, branches, tags, and published copies. Record what remains unverified. Never reproduce credential values in reports.
2. For exposed credentials, prioritize revocation or rotation with the provider. For third-party material, check the source, redistribution terms, and intended audience.
3. Report the findings, the least disruptive remedy, and any effects on collaborators. Explain whether a current-tree correction is sufficient. Stop here for a review request.
4. Obtain explicit authorization for the affected refs and operations before rewriting history, deleting refs, or force-pushing. Approval for a local preview covers only that preview.
5. After authorized changes, verify the resulting tree and affected refs against the plan. Report remaining exposure, including copies outside the repository, and any follow-up for collaborators.

# Repository history cleanup

## When to consider a rewrite

- **Credentials:** Treat a key that appeared in public Git history as exposed even if it seemed broken. Revoke or confirm revocation with the provider first. Rotate any affected credentials and do not copy values into issues, documentation, or chat. Rewriting Git does not revoke a key.
- **Data or other third-party content:** A separate license is not automatically a reason to rewrite history. Verify the exact source, terms, and any required notices. If sharing is allowed and intentional, record attribution and keep the licenses separate. If sharing was not authorized, the terms are uncertain, or the owner chooses not to host the material, stop sharing it on current branches and assess historical exposure. QSBench's [CC BY-NC 4.0 license](https://creativecommons.org/licenses/by-nc/4.0/) is not a blanket ban on sharing; use the upstream download if the project does not intend to redistribute it.

## Prepare a one-commit replacement

1. Pause pushes and check collaborators, open pull requests, branch protections, branches, tags, releases, and forks. A reset of `main` alone leaves any other refs that still reach the old commits. Make a private, access-controlled backup only if retention is permitted; never publish that backup.
2. Review the intended snapshot before reusing it. Check the tracked file list and scan for secrets, downloaded datasets, uncleared course materials, and notebook outputs or attachments containing restricted content. A root commit preserves all content in its input tree, including anything you missed. Keep required attribution and download links.
3. In a clean checkout, create and inspect a **local** preview. These Git Bash commands do not push:

```bash
git fetch origin --prune --tags
git status --short
git ls-remote --heads --tags origin
base=$(git rev-parse refs/remotes/origin/main)
git ls-tree -r --name-only "$base"
# Stop here if the tree needs cleanup. Create the preview only after reviewing it.
clean=$(git commit-tree "$base^{tree}" -m "Start repository from reviewed snapshot")
git branch clean-history-preview "$clean"
git diff --exit-code "$base" "$clean"
git rev-list --count clean-history-preview   # Must print 1
```

## Apply only with explicit approval

Record the exact reviewed tree and old `main` SHA. Get the owner's explicit approval for the history rewrite, the refs to remove or rebuild, and the effect on open work. Branch protection may require a planned temporary exception. Do not bypass or change it without approval.

If the owner approves replacing `main` and the old SHA still matches the reviewed one:

```bash
git push --force-with-lease="refs/heads/main:$base" origin \
  clean-history-preview:refs/heads/main
```

Never replace a rejected lease with an unconditional force push. Assess other affected refs individually and reconnect collaborators using a fresh clone rather than merging old history back in. Verify the result from a fresh clone, compare the tracked file list to the approved snapshot, and confirm all intended refs. Old commit URLs, pull request refs, cached views, forks, and existing clones may still expose copies. For truly sensitive content that remains accessible, follow GitHub's support guidance; a rewrite cannot recall copies other people already have.

## Sources

- [GitHub: Removing sensitive data from a repository](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/removing-sensitive-data-from-a-repository)
- [Git: commit-tree](https://git-scm.com/docs/git-commit-tree) and [push with an explicit lease](https://git-scm.com/docs/git-push)
- [QSBench data attribution](../../../data/README.md#qsbench-local-example)

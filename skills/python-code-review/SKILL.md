---
name: python-code-review
description: Review Python diffs, teaching examples, notebooks with Python, and data tools for regressions, import behavior, correctness, reproducibility, and source credits.
---

# Review Python changes

For set comparisons, check that repeated connections can safely collapse and that the order of set difference matches the claim. For `iloc`, verify the intended positions and exclusive slice bounds. Flag plots that depend on a measurement staying at a fixed column position.

Apply the [Week 2 guidance](../PYTHON_CODING_STANDARD.md#week-2-python-for-data-science). Flag wildcard imports and unqualified calls to imported functions. Check that each constructed row matches its column labels in length and order.

1. Establish the base and target revision, requested behavior, and affected files. Review the whole diff and enough callers and tests to understand the change. Use the merge base for a branch comparison.
2. Read the [Python coding standard](../PYTHON_CODING_STANDARD.md) when checking project conventions. Focus first on behavior: module imports, boundary and malformed inputs, instance state, and errors a caller can act on. For file I/O, check that it works from another directory and that diagnostic output cannot expose private information.
3. Check that functions initialize a named, typed return accumulator where they build a result. Prefer explicit loops and named intermediate values over dense expressions that hide iteration, data loading, or transformations. Verify comments explain nonobvious arguments and link to official API documentation where the example relies on library behavior.
4. Check the smallest relevant tests or examples when authorized. Confirm input and expected output, including a failure case. Prefer a clean Python environment and local, synthetic fixtures. Report commands actually run, observed results, and checks not run. Compilation alone doesn't exercise imports or runtime behavior.
5. For public changes, verify attribution and reuse terms. Use the [notebook provenance skill](../notebook-provenance/SKILL.md) if notebooks or teaching material are moving across repositories. Keep private findings and files out of the public review.
6. Return findings first, in severity order. For each, cite the narrowest `path:line`, give the user-visible failure or wrong result, and suggest a fix. Put optional style ideas after actionable findings. If there are no findings, say so and name any test gaps. Don't edit or post a review without authorization.

Format reference: [Agent Skills specification](https://agentskills.io/specification). Workflow inspiration: [OpenAI Codex review-agent sample](https://github.com/openai/codex/blob/main/codex-rs/skills/src/assets/samples/review-agent/SKILL.md). This is an original project checklist.

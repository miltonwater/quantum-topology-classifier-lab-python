# Data

Reserved for local inputs and generated tables. Keep bulk downloads and generated outputs out of Git. Record upstream revisions and terms in [SOURCES.md](../SOURCES.md) and document how to regenerate any shared artifacts.

## QSBench local example

**Attribution:** QSBench, [*QSBench Core v1.0.0 demo*](https://huggingface.co/datasets/QSBench/QSBench-Core-v1.0.0-demo), [revision `9f84981ecfdbc66abcef0070f73134c142e7f15c`](https://huggingface.co/datasets/QSBench/QSBench-Core-v1.0.0-demo/tree/9f84981ecfdbc66abcef0070f73134c142e7f15c/data/shards), licensed under [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/). The source file is not relicensed under the repository's code license.

- **Full demo:** The eight original publisher files under `data/shards/` together contain 2,000 rows. Use the internal `split` column: 1,606 train, 200 val, 194 test. A single file, whether a publisher shard or a Hub conversion file, should not be assumed complete. Do not mix the two sets. See the [pinned full-demo loader](../src/main/juypter/README.md#dataset-loading).
- **One local example:** Download the [unmodified publisher shard `QSBench-Core-v1.0.0-demo_shard_00000.parquet`](https://huggingface.co/datasets/QSBench/QSBench-Core-v1.0.0-demo/resolve/9f84981ecfdbc66abcef0070f73134c142e7f15c/data/shards/QSBench-Core-v1.0.0-demo_shard_00000.parquet). It is a subset, not a trained model or a substitute for the full-demo loader.

## Before publishing

Use the upstream download for QSBench. Keep local copies outside the public checkout when possible. If you work in `data/bronze/`, stage code and docs by explicit path, then run `git diff --cached --name-only`. The Bronze `.gitignore` allows Parquet files by design; it does not stop an accidental dataset push. If any unintended data is staged, unstage it before committing.

Deleting a previously published file in a normal commit removes it from new checkouts, not earlier commits or copies others already made. The current branch does not bundle a QSBench shard; earlier commits are not rewritten.

# Three streaming jobs, two shuffle implementations

[Back to the project](../README.md)

Each pair runs as independent programs connected through standard input and standard output. The mappers never load a dataset into memory. Each reducer keeps the current key and a small integer vector, emits the aggregate when the key changes and flushes once at end of input.

## Why the first tab matters

A streaming mapper emits a key, a tab, then its values. Hadoop partitions by the key. If counts were included in the key, two rows for New York with different counts could reach different reducers. A tab also preserves spaces within a state name.

```mermaid
sequenceDiagram
    participant M as Mapper
    participant S as Shuffle
    participant R as Reducer
    M->>S: New York · 1 0 0
    M->>S: California · 0 0 1
    M->>S: New York · 0 1 0
    S->>R: New York · 1 0 0
    S->>R: New York · 0 1 0
    R->>R: Sum counts, then divide by 2
    Note over R: New York · 0.5 0.5 0.0 2
```

The diagram follows one key. California is grouped separately. In the [local runner](../demo.py), the sort materializes all intermediate rows and emulates one reducer. The [Hadoop runner](../streaming.sh) uses the real local job runner with two reducers and a final sort solely for deterministic comparison. Neither test measures cluster throughput.

## Input and output contracts

Input uses one CSV record per physical line and exactly 21 fields. The [fixture builder](../demo.py) leaves unused fields blank. Quoted commas are supported. Embedded newlines are outside the input contract.

| Zero-based index | Meaning | Used by |
| --- | --- | --- |
| 0 | Timestamp in YYYY-MM-DD HH:MM:SS format | Jobs 2 and 3 |
| 2 | Text for case-insensitive substring matching | All jobs |
| 3, 4 | Likes and retweets | Job 1 |
| 5 | Client name | Job 1 |
| 13, 14 | Latitude and longitude | Job 3 |
| 18 | State name | Job 2 |

- [Reducer 1](../s1/red1.py) sums five fields per mention group. The fixture produces 14 likes for Biden-only posts, 14 for posts mentioning both and 16 for Trump-only posts.
- [Reducer 2](../s2/red2.py) and [Reducer 3](../s3/red3.py) return region, fraction mentioning both, fraction mentioning Biden alone, fraction mentioning Trump alone, and total matches. They sum integer counts before calculating shares.
- Header rows, malformed rows and unmatched text are skipped. Unknown platforms affect only Job 1. Invalid coordinates affect only Job 3. An empty partition produces no output.

## Reproducibility

```sh
python demo.py --input
python demo.py
python -m unittest -v
```

The tests lock down the expected totals, hour boundaries, missing locations, empty partitions, zero totals and input order. CI also regenerates the SVG and checks it against the committed file. Running the Hadoop comparison on the same small fixture catches delimiter and partitioning errors that a Python-only simulation could miss.

The supplied coordinate tests use strict inequalities. Points on the edges are excluded, and a box can include locations outside the state. Exact geographic classification would need a different spatial model.

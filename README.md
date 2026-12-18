[![make.fun](https://make.fun/badge/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88.svg)](https://make.fun/c/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88)
[![Rank](https://make.fun/badge/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88/Saripudin7/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88/rank.svg)](https://make.fun/c/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88)
[![Reward](https://make.fun/badge/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88/Saripudin7/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88/reward.svg)](https://make.fun/c/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88)

# JSON Cleanup Sprint: One Program, Perfect Output

A Node.js 22 standard-library program (the entry text itself) that reads a
JSON array of records from stdin, keeps the first record per id via a guarded
Map, sorts survivors by ascending numeric id (negatives handled numerically),
and writes the array to stdout with every field preserved. For the make.fun
bounty [u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88](https://make.fun/c/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88).

## How to run

```sh
python3 main.py
```

Writes the JavaScript source to `$MAKEFUN_OUTPUT_DIR/entry.txt`
(default `/output/entry.txt`). Python standard library only, no network
access, deterministic output.

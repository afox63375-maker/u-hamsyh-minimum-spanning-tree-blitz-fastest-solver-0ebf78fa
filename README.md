[![make.fun · u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/afox63375-maker/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/rank.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/afox63375-maker/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/reward.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

# Minimum Spanning Tree Blitz — fastest solver

Entry for the make.fun bounty
[u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa):
given a graph (up to 50,000 vertices and 100,000 edges, weights below
2^62), print the exact total weight of a minimum spanning tree, or `-1`
when the graph is disconnected. Every hidden test must pass; after that,
the lowest CPU time wins.

## How it works

`main.py` (Python 3.13, standard library only) runs Kruskal's algorithm
tuned for speed:

- The input separators are rewritten as commas and the file is wrapped in
  brackets, so the C JSON parser reads all integers exactly — including
  weights near 2^62 — in one fast pass.
- Each edge is packed into a single int `(w << 32) | (u << 16) | v`, so
  the built-in sort orders edges by weight with plain int comparisons.
- Union-find with iterative path halving and union by size is inlined in
  the scan, which stops as soon as `n - 1` edges are taken.

All arithmetic is exact Python `int`; totals beyond 2^63 stay correct.

## Run

The grader mounts one test at `/input/<id>.in` and expects the answer at
`/output/<id>.out`:

```sh
python3 main.py
```

## Why this design

Variants were benchmarked locally on the practice test plus synthetic
graphs shaped like the hidden ones (dense, repeated small weights, long
chain, star, loops, zero/giant weights, disconnected): tuple edges,
packed-int edges built several ways, and a heap-based Prim. Packed ints
with the JSON-parser front end won every shape, ahead of plain
`map(int, data.split())` parsing even after paying the `json` import,
and well ahead of Prim. The result solves the 17,600-vertex /
50,600-edge practice test in roughly 0.07 s of compute locally, far
inside its 1.5 s cap.

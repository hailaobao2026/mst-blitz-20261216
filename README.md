# Minimum Spanning Tree Blitz: Fastest Solver Wins

[![make.fun bounty](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/hailaobao2026/mst-blitz-20261216/rank.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/hailaobao2026/mst-blitz-20261216/reward.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

Entry for the [Minimum Spanning Tree Blitz](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa) bounty on make.fun: given one undirected weighted graph (up to 50,000 vertices and 100,000 edges, weights below 2^62), write the exact total weight of its minimum spanning tree, or `-1` when the graph is not connected. Fastest CPU time among exact solvers wins.

## Approach

`main.py` (Python 3.13, standard library only) reads the graph from the input directory (`MAKEFUN_INPUT_DIR`, falling back to `/input`) and writes the answer to the output directory (`MAKEFUN_OUTPUT_DIR`, falling back to `/output`).

It is Kruskal's algorithm tuned for CPython's constant factors:

- The whole input is parsed in C: `map(int, data.split())`, then the endpoint and weight columns are taken as strided slices (`nums[2::3]`, `nums[3::3]`, `nums[4::3]`).
- Edges are ordered by sorting their indices with `sorted(range(m), key=ws.__getitem__)`, so the sort compares plain integers in C without building a tuple per edge. This beat tuple edges and packed-integer keys on every benchmark shape tried (practice, dense, repeated weights, chain, star, disconnected).
- Union-find uses path halving and union by size, inlined in the scan loop, with a cheap same-parent check that skips edges already inside one tree. The scan stops as soon as `n - 1` tree edges are taken; if the edges run out first, the answer is `-1`.
- Weights and the total stay exact Python integers throughout, so answers past 2^63 print in full.

## Verification

- All 7 public examples (including the practice test) byte-identical to the reference outputs.
- 500 random small graphs (loops, parallel edges, zero weights, weights up to 2^62 - 1, disconnected cases) checked against an independent Prim implementation, 0 mismatches.

# Minimum Spanning Tree Blitz: Fastest Solver Wins

[![make.fun](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/kurohigesialankau-ctrl/makefun-mst-blitz/rank.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/kurohigesialankau-ctrl/makefun-mst-blitz/reward.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

Entry for the make.fun bounty **"Minimum Spanning Tree Blitz: Fastest Solver Wins"** — an exact MST solver in pure Python 3.13 standard library, built for speed.

## How it works

`main.py` reads the graph from the single file in `/input/<id>.in` and writes the answer to `/output/<id>.out`. It runs Kruskal's algorithm with three speed choices:

- **Packed edges** — each edge becomes one exact integer, `(w << 32) | (u << 16) | v`, so sorting is a single C-level sort of plain ints instead of tuple compares.
- **Union-find with path halving and union by size**, inlined in the scan loop (no per-edge function calls), stopping as soon as `n - 1` tree edges are taken.
- **Early exits** — a one-vertex graph answers `0` at once, and a graph with fewer than `n - 1` edges answers `-1` without sorting anything.

Exactness is kept throughout: weights up to 2^62 - 1 and totals past 2^63 use Python integers, never floats. Loops and repeated edges are handled (a loop can never join two components; every copy of a repeated edge is kept, so the lightest wins on its own merit), and a disconnected graph — including a vertex on no edge — answers `-1`.

## Measured

- All 7 public examples pass (including the practice test: 17,600 vertices / 50,600 edges in ~0.15 s end to end, cap 1.5 s).
- Synthetic worst case above the hidden limits (50,000 vertices / 150,000 edges, weights to 2^62): ~0.38 s wall including interpreter startup, inside the 1.05–1.28 s hidden caps.
- 300 random small graphs cross-checked against an independent naive Kruskal: 0 mismatches.

## Run it

```bash
python3 main.py
```

## Competition

[https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

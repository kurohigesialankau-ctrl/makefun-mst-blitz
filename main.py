"""Minimum Spanning Tree Blitz: exact MST total, or -1 if disconnected.

Reads the graph from the single file mounted at /input/<id>.in and writes
the answer to /output/<id>.out, as the make.fun program/v1 harness requires.

Input: first line `n m`; then `m` lines `u v w` (0-based vertices,
0 <= w < 2**62). Output: one line, the total weight of a minimum spanning
tree, or -1 when the graph is not connected. A one-vertex graph scores 0.

Method: Kruskal with union-find (path halving + union by size). Each edge
is packed into one exact integer, (w << 32) | (u << 16) | v, so the sort
is a single C-level sort of plain ints and the scan loop unpacks with
shifts instead of tuple compares. Packing is exact: n <= 50000 < 2**16
and w < 2**62, and Python integers never overflow or round, so totals
past 2**63 stay exact. Loops (u == v) can never join two components and
are skipped before any find; repeated edges are all kept, so the lightest
copy wins on its own merit.

Revision notes (v2 over v1): the two `find` calls per edge are inlined
into the scan loop (a Python-level call per edge was the main per-edge
overhead), `parent`/`size` are bound to locals, and loops are skipped
before the finds instead of paying for two finds that must agree.
"""

import os

INPUT_DIR = "/input"
OUTPUT_DIR = "/output"


def solve(data):
    nums = list(map(int, data.split()))
    n = nums[0]
    m = nums[1]
    if n <= 1:
        return 0
    if m < n - 1:
        # Fewer edges than a tree needs: disconnected, no sorting required.
        return -1
    # Pack (w, u, v) into one int, built by a comprehension over the same
    # iterator in triples; sort is then one C-level sort of plain ints.
    it = iter(nums)
    next(it)
    next(it)
    edges = [(w << 32) | (u << 16) | v for u, v, w in zip(it, it, it)]
    edges.sort()

    par = list(range(n))
    sz = [1] * n
    total = 0
    taken = 0
    need = n - 1
    for e in edges:
        w = e >> 32
        u = (e >> 16) & 0xFFFF
        v = e & 0xFFFF
        if u == v:
            continue
        # find(u) with path halving, inlined (no call overhead)
        while par[u] != u:
            par[u] = par[par[u]]
            u = par[u]
        while par[v] != v:
            par[v] = par[par[v]]
            v = par[v]
        if u != v:
            if sz[u] < sz[v]:
                u, v = v, u
            par[v] = u
            sz[u] += sz[v]
            total += w
            taken += 1
            if taken == need:
                break
    return total if taken == need else -1


def main():
    try:
        names = os.listdir(INPUT_DIR)
    except OSError:
        names = []
    if names:
        in_name = names[0]
        in_path = os.path.join(INPUT_DIR, in_name)
        with open(in_path, "rb") as f:
            data = f.read()
        out_name = in_name[:-3] + ".out" if in_name.endswith(".in") else in_name + ".out"
    else:
        # Local-development fallback only; grading always mounts /input.
        import sys
        data = sys.stdin.buffer.read()
        out_name = "answer.out"
    answer = solve(data)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(os.path.join(OUTPUT_DIR, out_name), "w") as f:
        f.write(str(answer))
        f.write("\n")


if __name__ == "__main__":
    main()

"""Minimum spanning tree weight, solved with Kruskal's algorithm.

The input file holds ``n m`` followed by ``m`` lines ``u v w``.  The answer
is the exact total weight of a minimum spanning tree, or ``-1`` when the
graph is disconnected (a single vertex answers ``0``).  Weights can reach
``2**62 - 1`` and the total can pass ``2**63``, so every value stays a
Python ``int`` end to end; no float ever touches a weight.

Speed notes (the ranking is CPU time once every test passes):

* Parsing is the biggest cost, so the separators (single spaces and line
  feeds, per the format) are rewritten as commas and the whole file is
  wrapped in brackets: the standard library's C JSON parser then reads
  every integer exactly, big weights included, faster than splitting and
  calling ``int`` hundreds of thousands of times.  A trailing comma left
  by the final line feed is dropped first, so a missing final newline is
  also handled.
* Each edge is packed into one int, ``(w << 32) | (u << 16) | v``.  Vertex
  ids are below 50000 < 65536, so the fields never overlap and sorting the
  packed ints sorts by weight first, exactly Kruskal's order, with the
  fastest comparison Python has.  Ties break on ``u`` then ``v``, which is
  harmless: any minimum tree has the same total weight.
* Union-find uses iterative path halving (no recursion, so a 50000-vertex
  chain is safe) and union by size, both inlined in the scan loop.
* The scan stops as soon as ``n - 1`` edges are taken, so dense graphs
  never pay to inspect their heavy tail.  Self-loops need no special case:
  both ends find the same root and the edge is skipped.
"""

import os
from json import loads


def solve(data):
    """Return the MST total weight for the graph encoded in ``data``."""
    text = data.replace(b" ", b",").replace(b"\n", b",")
    if text.endswith(b","):
        text = text[:-1]
    numbers = loads(b"[" + text + b"]")
    n, m = numbers[0], numbers[1]
    if m < n - 1:
        return -1
    if n == 1:
        return 0

    rest = iter(numbers)
    next(rest)
    next(rest)
    edges = [(w << 32) | (u << 16) | v for u, v, w in zip(rest, rest, rest)]
    edges.sort()

    parent = list(range(n))
    size = [1] * n
    total = 0
    taken = 0
    need = n - 1
    for key in edges:
        root_u = (key >> 16) & 65535
        root_v = key & 65535
        while parent[root_u] != root_u:
            parent[root_u] = parent[parent[root_u]]
            root_u = parent[root_u]
        while parent[root_v] != root_v:
            parent[root_v] = parent[parent[root_v]]
            root_v = parent[root_v]
        if root_u != root_v:
            if size[root_u] < size[root_v]:
                root_u, root_v = root_v, root_u
            parent[root_v] = root_u
            size[root_u] += size[root_v]
            total += key >> 32
            taken += 1
            if taken == need:
                break
    return total if taken == need else -1


def main():
    name = os.listdir("/input")[0]
    with open("/input/" + name, "rb") as handle:
        data = handle.read()
    answer = solve(data)
    out_name = name.removesuffix(".in") + ".out"
    with open("/output/" + out_name, "w") as handle:
        handle.write(str(answer) + "\n")


if __name__ == "__main__":
    main()

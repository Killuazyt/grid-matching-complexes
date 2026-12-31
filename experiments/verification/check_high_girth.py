"""Check the high-girth construction on explicit inputs, Python 3.9+.

The connectivity proof is mathematical. Verify the cycle, the structural
hypotheses on the prefix, the unused vertices and girth independently.
"""

from itertools import combinations
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from high_girth import check, host


def verify(j, r, g, N):
    graph = j.neighbors
    n = len(graph)
    check(
        n == N
        and len(j.colors) == n
        and n == j.original_order + 3 * j.shift + j.epsilon,
        "order",
    )
    check(len(j.cycle) == n and set(j.cycle) == set(range(n)), "cycle vertices")
    for i, x in enumerate(j.cycle):
        check(j.cycle[i - 1] in graph[x], "cycle gap")
    for x, a in enumerate(graph):
        check(
            len(a) == r
            and all(x in graph[y] and j.colors[x] != j.colors[y] for y in a),
            "degree",
            x,
        )
    # In a simple bipartite graph any cycle shorter than g has length
    # at most 2 floor((g-1)/2). Every rooted ball out to that depth
    # must have no collisions in the lists of new children.
    for root in range(n):
        level = {root}
        past = set()
        for depth in range((g - 1) // 2):
            layer = {y for x in level for y in graph[x] if y not in past}
            check(len(layer) == r * (r - 1) ** depth, "girth", root, depth)
            past.update(level)
            level = layer
    m = j.prefix
    check(sorted(x for t in j.paths for x in t) == list(range(m, n)), "path partition")
    check(sum(j.colors[:m]) * 2 == m, "prefix balance")
    for x in range(m):
        if max(graph[x]) < m:
            check(
                all(max(graph[y]) >= m for y in graph[x]), "adjacent saturated vertices"
            )
    loose = set()
    for u, v, w in j.paths:
        check(u in graph[v] and w in graph[v], "path edge")
        check(sum(y < m for y in graph[v]) == 1, "unique attachment")
        loose.add(w)
    check(all(min(graph[w]) >= m and loose.isdisjoint(graph[w]) for w in loose), "link")
    h = len(j.paths) // 2
    check(len(j.paths) == 2 * h and n == m + 6 * h, "deficits")
    print(
        "r",
        r,
        "g >=",
        g,
        "N",
        n,
        "epsilon",
        j.epsilon,
        "D",
        j.shift,
        "m",
        m,
        "h",
        h,
        "switches",
        j.matching_switches,
        "merges",
        j.cycle_switches,
        flush=True,
    )


def run():
    cases = [
        (4, list(combinations(range(4), 2)), 3, 6, 24000, 2),
        (7, [(x, y) for x in range(3) for y in range(3, 6)], 3, 7, 54000, -1),
        (5, list(combinations(range(5), 2)), 4, 6, 102006, 1),
        (6, list(combinations(range(6), 2)), 5, 6, 330000, 0),
    ]
    for n, edges, r, g, N, epsilon in cases:
        verify(host(n, edges, r, g, N, epsilon), r, g, N)


if __name__ == "__main__":
    run()

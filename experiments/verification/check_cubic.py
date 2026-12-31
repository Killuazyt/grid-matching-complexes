"""Exact homology of cubic four-row examples by integral unit cancellation.

Use Python 3.9+ from the repository root. Optionally supply the path to
the compiled planar_scan to repeat with a vertex-by-vertex sweep.
The labels are the original vertex numbers in column-major order from zero.
All homology keys are matching sizes. Uses only the Python standard library.
"""

from collections import Counter
from itertools import combinations
import sys

from check_planar import check_with_scan, graph6
from plane_faces import reduced, homology as morse_homology

from check_four_row_closures import Cell, attach, eliminate, homology, require


# (number of columns, images of the four rows, deletion word,
#  free reduced ranks, nonunit invariant factors)
CASES = [
    (12, (0, 3, 2, 1), "VVVVVHVHH", {16: 254, 17: 1640}, {16: (3,) * 6 + (27,)}),
    (12, (0, 2, 1, 3), "HVHVVVHH", {16: 363, 17: 2453}, {16: (3,) * 12 + (6, 24)}),
    (4, (0, 3, 2, 1), "VVH", {}, {5: (3,)}),
    (4, (3, 1, 2, 0), "HH", {6: 6}, {5: (6,)}),
    (9, (1, 2, 3, 0), "VVHVHVV", {12: 50, 13: 34}, {12: (3,) * 5 + (12,)}),
    (12, (0, 1, 3, 2), "HVHHVHH", {16: 247, 17: 2103}, {16: (3,) * 10 + (6, 36)}),
]


def graph(n, perm, word):
    removed = []
    for t in word:
        j = 4 * len(removed)
        require(t in "HV", "invalid letter")
        if t == "V":
            removed.append((j + 1, j + 2))
        else:
            removed.extend([(j + 1, j + 5), (j + 2, j + 6)])
    require(len(removed) == n, "wrong length")
    E = []
    for j in range(n):
        if j:
            E.extend((k - 4, k) for k in range(4 * j, 4 * j + 4))
        E.extend((k, k + 1) for k in range(4 * j, 4 * j + 3))
    E.extend((perm[i], 4 * (n - 1) + i) for i in range(4))
    require(len(E) == len(set(E)) == 7 * n, "simple initial graph")
    require(set(removed).issubset(E), "missing edge")
    E = [e for e in E if e not in removed]
    require(Counter(x for e in E for x in e) == {x: 3 for x in range(4 * n)}, "cubic")
    neigh = [set() for _ in range(4 * n)]
    for x, y in E:
        neigh[x].add(y)
        neigh[y].add(x)
    for pair in combinations(range(4 * n), 2):
        active = set(range(4 * n)).difference(pair)
        queue = [active.pop()]
        while queue:
            for y in neigh[queue.pop()].intersection(active):
                queue.append(y)
                active.remove(y)
        require(not active, "vertex cut", pair)
    c = {0: 0}
    queue = [0]
    for v in queue:
        for w in neigh[v]:
            if w not in c:
                c[w] = 1 - c[v]
                queue.append(w)
    require(len(c) == 4 * n, "disconnected")
    require(
        all(c[x] != c[y] for x, y in E)
        == all((i - perm[i] - n) % 2 == 0 for i in range(4)),
        "bipartite test",
    )
    return E


def integral(E):
    live = Counter(x for e in E for x in e)
    cells = [Cell(0, 0, {})]
    for u, v in E:
        attach(cells, (1 << u) | (1 << v), 0)
        live[u] -= 1
        live[v] -= 1
        cells = eliminate(
            cells, sum(1 << x for x, f in live.items() if f), ordered=True
        )
    return homology(cells)


def verify(program=None):
    expected = {}
    for n, perm, word, free, torsion in CASES:
        E = graph(n, perm, word)
        if all((i - perm[i] - n) % 2 == 0 for i in range(4)):
            colour = [(j + i) % 2 for j in range(n) for i in range(4)]
            require(all(colour[x] != colour[y] for x, y in E), "bipartition")
        expected[graph6(4 * n, E)] = free, torsion
        if n == 4:
            for order in (E, E[::-1]):
                _, ds = reduced(order)
                require(morse_homology(ds) == (free, torsion), "all faces", perm)
        observed = integral(E)
        require(observed == (free, torsion), "integral homology", n, perm, observed)
        print(n, perm, observed, flush=True)
    if program:
        for mode in ("greedy", "forward", "backward"):
            check_with_scan(program, mode, expected)
            print("Checked vertex order", mode, flush=True)


if __name__ == "__main__":
    verify(sys.argv[1] if len(sys.argv) > 1 else None)

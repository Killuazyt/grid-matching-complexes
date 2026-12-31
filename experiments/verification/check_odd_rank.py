"""Test the nonnegative first-allowed torsion formula against integral chains.

Each edge copy has its own position. Only the local term on ten vertices
needs integer linear algebra in the formula. The comparison computes on
the entire input independently of all choices of maximum matching.
"""

from collections import Counter
from csv import DictReader
from functools import lru_cache
from itertools import combinations
from pathlib import Path
from random import Random

from check_odd import components, square, vertices, matchings
from check_second_cores import J, edge_set, find_j
from pentagon import require
from plane_faces import homology, reduced

TABLE = Path(__file__).resolve().parents[1] / "certificates" / "second-cores.tsv"


def avoid(edges, occupied):
    return tuple(e for e in edges if occupied.isdisjoint(e))


def normalize(edges):
    lab = {v: i for i, v in enumerate(sorted(vertices(edges)))}
    return tuple(sorted((lab[x], lab[y]) for x, y in edges))


def direct(edges, k):
    _, d = reduced(edges)
    torsion = homology(d)[1].get(k + 1, ())
    require(all(a == 3 for a in torsion), "unexpected torsion", edges)
    return len(torsion)


@lru_cache(None)
def seven(edges):
    if len(vertices(edges)) != 7:
        return 0
    graph = [0] * 7
    for i, j in normalize(edges):
        graph[i] |= 1 << j
        graph[j] |= 1 << i
    return int(find_j(graph) is not None)


@lru_cache(None)
def local(edges, mu):
    n = len(vertices(edges))
    if (mu, n) == (3, 7):
        return seven(edges)
    if (mu, n) != (5, 10):
        return 0
    if len(matchings(edges)) != 6:
        return 0
    value = direct(edges, 2) - sum(seven(avoid(edges, set(e))) for e in edges)
    require(value >= 0, "negative contribution", value, edges)
    return value


def formula(edges, F, k):
    free = [i for i in range(len(edges)) if i not in F]
    total = 0
    for w in range(k):
        for W in combinations(free, w):
            taken = vertices(edges[i] for i in W)
            if len(taken) != 2 * w:
                continue
            parts = components(avoid(edges, taken))
            others = [c for c in parts if not square(c)]
            if len(others) != 1:
                continue
            squares = len(parts) - 1
            mu = 2 * (k - w - squares) + 1
            term = local(normalize(others[0]), mu)
            factors = sum(len(set(c)) == 6 for c in parts if square(c))
            total += term * 2**factors
    return total


def check(edges, hist, everywhere=False):
    levels = matchings(edges)
    m = len(levels) - 1
    if m < 3 or not m % 2:
        return
    k = m // 2
    a = direct(edges, k)
    choices = levels[-1]
    if not everywhere:
        choices = {choices[0], choices[-1]}
    for F in choices:
        b = formula(edges, F, k)
        require(a == b, "rank mismatch", a, b, edges, F)
    hist[m, a] += len(choices)


def main():
    hist = Counter()
    with TABLE.open(encoding="ascii") as f:
        ten = [
            tuple(edge_set(10, int(r["mask"])))
            for r in DictReader(f, delimiter="\t")
            if r["type"] == "ten"
        ]
    require(len(ten) == 227, "ten types")
    for graph in ten:
        check(graph, hist)
    base = tuple(edge_set(7, J))
    rng = Random(7713)
    # Squares with neither, one or both diagonals and extra parallel copies.
    for mask in range(4):
        for copies in range(3):
            square_edges = ((7, 8), (8, 9), (9, 10), (7, 10))
            if mask & 1:
                square_edges += ((7, 9),) * (1 + copies)
            if mask & 2:
                square_edges += ((8, 10),)
            tail = ((11, 12), (12, 13), (13, 14))
            check(base + square_edges, hist, True)
            check(base + square_edges + tail, hist)
    # Overlapping certificates and cases with multiple possible core edges.
    for t in range(2, 6):
        check(base + ((7, 8),) * t + ((7, 9), (8, 9), (6, 7)), hist, True)
    for i in range(40):
        block = ten[rng.randrange(len(ten))]
        paths = ((10, 11), (11, 12), (12, 13))
        if i % 3 == 0:
            paths += ((10, 13), (10, 12))
        extra = tuple((rng.randrange(10), 11) for _ in range(i % 4))
        check(block + paths + extra, hist)
    for leaves in range(2, 5):
        check(
            tuple(combinations(range(9), 2)) + tuple((8, 9 + i) for i in range(leaves)),
            hist,
        )
    check(base + ((7, 8), (7, 8), (8, 9), (8, 9), (7, 9), (7, 9)), hist)
    for n in (10, 12, 14):
        for i in range(20):
            pool = list(combinations(range(n), 2))
            sample = tuple(rng.sample(pool, n + 5))
            check(sample + tuple(rng.choices(sample, k=2)), hist)
    print(
        "Maximum matching tests by (matching number, torsion rank)",
        sorted(hist.items()),
    )
    print("Total", sum(hist.values()))


if __name__ == "__main__":
    main()

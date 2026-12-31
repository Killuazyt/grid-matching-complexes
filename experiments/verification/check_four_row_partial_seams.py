"""Exact top kernels for disjoint four-row strips and partial permutation seams.

Python 3.9+, standard library. Use after check_four_row_boundary.py
and check_four_row_seam.py. States refer to the integral pair certificate.
"""

from collections import Counter
from functools import lru_cache
from itertools import combinations, permutations

from check_four_row_boundary import Cell, Verification, losses, require
from check_four_row_even_second import check, copy, eliminate, exact_sizes


OUTER = (1, 4)
ROWS = (1, 2, 3, 4)
EXCEPTIONS = ((2, 4, 1, 3), (3, 1, 4, 2))
SINGLES = {1: OUTER, 3: OUTER, 4: (4,), 5: (1,), 6: (2,), 7: (3,)}


def representative(seam):
    """Independent row reflections, followed by possible exchange of factors."""
    choices = {
        tuple(sorted((5 - a if f else a, 5 - b if g else b) for a, b in seam))
        for f in (False, True)
        for g in (False, True)
    }
    return min(choices | {tuple(sorted((b, a) for a, b in t)) for t in choices})


def expected(seam, i, j):
    value = sum(a in SINGLES.get(i, ()) and b in SINGLES.get(j, ()) for a, b in seam)
    if i == j == 1 and value == 2:
        value -= 1
    if {i, j} == {1, 3} and tuple(b for a, b in seam) in EXCEPTIONS:
        value += 1
    return value


def loss(a, b, full, k):
    """Rank H_k(P) minus rank H_{k+1}(Q) for P proper and Q full."""
    # Form the direct sum of two length-three windows, with separate
    # boundaries. The first window is centered at k and the other at k+1.
    cells = []
    index = {}
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            which = int(x.used | y.used == full)
            size = x.size + y.size
            if abs(size - k - which) <= 1:
                index[i, j] = len(cells)
                cells.append(Cell(size, which, {}))
    for (i, j), r in index.items():
        x, y = a[i], b[j]
        d = cells[r].boundary
        for t, c in x.boundary.items():
            z = index.get((t, j))
            if z is not None and cells[z].used == cells[r].used:
                d[z] = c
        for t, c in y.boundary.items():
            z = index.get((i, t))
            if z is not None and cells[z].used == cells[r].used:
                d[z] = (-1) ** x.size * c
    check(cells)
    out = eliminate(cells, 1, ordered=True)
    require(not any(g.boundary for g in out), "residual differential")
    return sum(1 - 2 * g.used for g in out if g.size == k + g.used)


def verify():
    v = Verification()

    @lru_cache(None)
    def at(i):
        return losses(v.states[i])

    def terminal(i, h):
        counts = Counter()
        for (s, j), m in v.paths(i, h).items():
            k = (3 * h + (-1 if i == 0 else 1)) // 2 - s
            if at(j)[k]:
                counts[j, k] += m
        return counts

    base = [terminal(0, 2 * m + 1) for m in range(5)]
    discs = [terminal(10, h) + terminal(11, h) for h in (3, 5)]
    types = sorted(set().union(*base, *discs))
    require(len(types) == len({i for i, k in types}) == 26, "terminal types")
    for i, k in types:
        a = v.states[i]
        require(max(exact_sizes(copy(a))) == k, "terminal top", i)
        for row in ROWS:
            b = copy(a)
            for g in b:
                g.used |= 15 ^ (1 << (row - 1))
            require(losses(b)[k] == int(row in SINGLES.get(i, ())), "row", i, row)
        if i in SINGLES:
            seq = [1, 1, 2, 3, 5] if i == 1 else [0, 1, 1, 2, 3]
            require([t[i, k] for t in base] == seq, "Fibonacci values", i)
            require(not any(t[i, k] for t in discs), "disc term", i)

    # For state 3 the two outer rows give independent coordinates.
    a = v.states[3]
    for row, (p, q, r) in ((1, (10, 19, 22)), (4, (5, 15, 18))):
        require(
            all(a[i].size == 1 and not (a[i].used >> (row - 1)) & 1 for i in (p, q, r)),
            "cycle labels",
        )
        bd = Counter(a[p].boundary)
        bd.update(a[q].boundary)
        bd.subtract(a[r].boundary)
        require(not any(bd.values()), "cycle")
        require(not any(p in g.boundary for g in a), "cocycle")
    print("All terminal top sizes, single rows, multiplicities and coordinates checked.")

    @lru_cache(None)
    def selected(i, rows):
        a = copy(v.states[i])
        for g in a:
            g.used = sum(1 << j for j, r in enumerate(rows) if g.used >> (r - 1) & 1)
        return a

    for s, count in enumerate((3, 13, 16, 7), 1):
        tests = {
            representative(tuple(zip(u, w)))
            for u in combinations(ROWS, s)
            for w in permutations(ROWS, s)
        }
        require(len(tests) == count, "orbit count", s)
        for seam in sorted(tests):
            u, w = zip(*seam)
            for i, k in types:
                a = selected(i, u)
                for j, h in types:
                    b = selected(j, w)
                    c = loss(a, b, (1 << s) - 1, k + h)
                    require(c == expected(seam, i, j), "seam", seam, i, j, c)
        print(s, "edges,", len(tests), "orbits,", len(tests) * len(types) ** 2, "checks")


if __name__ == "__main__":
    verify()

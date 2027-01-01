#!/usr/bin/env python3
"""Integral maximal-facet rank at width 14, by unit elimination.
Uses no external packages or numerical rank routines.
"""

from collections import Counter, defaultdict
from functools import lru_cache

if not __debug__:
    raise SystemExit("Run without -O to enable the verification checks.")

N = 14
EDGES = range(5 * N - 3)
ALL = (1 << len(EDGES)) - 1


def size(m):
    return bin(m).count("1")


def bits(m):
    while m:
        b = m & -m
        yield b
        m -= b


def ends(i):
    # Each column contributes two vertical edges and then three outgoing
    # horizontals, except that the last column has only vertical edges.
    j, r = divmod(i, 5)
    if r < 2:
        return {3 * j + r, 3 * j + r + 1}
    return {3 * j + r - 2, 3 * j + r + 1}


CLOSED = {1 << i: sum(1 << j for j in EDGES if ends(i) & ends(j)) for i in EDGES}


@lru_cache(None)
def split(m):
    p = min(bits(m), key=lambda b: (size(CLOSED[b] & m), b))
    neighbors = sorted(
        bits(m & CLOSED[p] ^ p), key=lambda b: (size(CLOSED[b] & m), b), reverse=True
    )
    branches = []
    for f in neighbors:
        branches.append((f, m & ~CLOSED[f]))
        m ^= f
    return p, branches


def critical(m=ALL, a=0):
    if not m:
        yield a
    else:
        for f, z in split(m)[1]:
            yield from critical(z, a | f)


def mate(a):
    """Return the toggled bit, positive on upper members and negative on lower."""
    m = ALL
    while m:
        p, branches = split(m)
        if a & p:
            return p
        for f, z in branches:
            if a & f:
                m = z
                break
        else:
            return -p
    return 0


def extensions(a):
    free = ALL
    for b in bits(a):
        free &= ~CLOSED[b]
    return free


def sign(a, b):
    return (-1) ** size(a & (b - 1))


def projections(index):
    pool = {(): ()}

    def pack(row):
        v = tuple(sorted((i, q) for i, q in row.items() if q))
        return pool.setdefault(v, v)

    def coboundary(a, allowed, coef=1):
        row = Counter()
        for f in bits(allowed):
            v = project(a | f)
            if v:
                s = coef * sign(a, f)
                for i, c in v:
                    row[i] += s * c
        return pack(row)

    memo = {}

    def project(a):
        if a in memo:
            return memo[a]
        b = mate(a)
        if b < 0:
            return ()
        if not b:
            return ((index[a], 1),)
        c = a ^ b
        alternatives = extensions(c) ^ b
        if not alternatives:
            return ()
        memo[a] = coboundary(c, alternatives, -sign(c, b))
        return memo[a]

    return project, lambda a: coboundary(a, extensions(a))


def markers(j=0, p=0, r=0, k=N + 1, a=0):
    """Generate each maximal matching of 15 edges exactly once, column by column."""
    if j == N:
        if p == k == 0:
            yield a
        return
    if k < 0 or 2 * k > 3 * (N - j) - size(p):
        return
    for v in (0, 3, 6):
        if v & p:
            continue
        available = 7 ^ p ^ v
        for h in range(8 if j + 1 < N else 1):
            if h & ~available:
                continue
            free = available ^ h
            if free & r or free & (free >> 1):
                continue
            mask = (v // 3) | (h << 2)
            yield from markers(j + 1, h, free, k - size(mask), a | (mask << (5 * j)))


class UnitRows:
    def __init__(self):
        self.pivots = {}

    def add(self, row):
        y = Counter(dict(row))
        for k, r in self.pivots.items():
            c = y.get(k)
            if c:
                for i, v in r.items():
                    y[i] -= c * v
        y = {i: c for i, c in y.items() if c}
        if not y:
            return False
        k = next((i for i in y if abs(y[i]) == 1), None)
        assert k is not None, "non-unit pivot"
        self.pivots[k] = {i: y[k] * v for i, v in y.items()}
        return True


def check():
    basis = defaultdict(dict)
    for a in critical():
        assert mate(a) == 0
        level = basis[size(a)]
        assert a not in level
        level[a] = len(level)
    counts = {k: len(u) for k, u in basis.items()}
    assert counts == {14: 2613, 15: 1267}
    print("Critical cardinalities and counts", counts, flush=True)
    project, d = projections(basis[15])
    rows = UnitRows()
    for a in basis[14]:
        rows.add(d(a))
    cob = len(rows.pivots)
    assert cob == 841
    print("Coboundary rank", cob, flush=True)
    seen = set()
    for a in markers():
        assert size(a) == 15 and extensions(a) == 0 and a not in seen
        seen.add(a)
        rows.add(project(a))
    assert len(seen) == 16238 and len(rows.pivots) == 1215
    print("Number of maximal simplices of size 15", len(seen))
    print("Cohomology rank", counts[15] - cob)
    print("Maximal cochain rank in cohomology", len(rows.pivots) - cob)
    print("Free quotient rank", counts[15] - len(rows.pivots), flush=True)
    return basis[15], project, rows


if __name__ == "__main__":
    check()

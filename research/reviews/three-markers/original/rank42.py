#!/usr/bin/env python3
"""A self-contained upper and lower rank certificate for the short-cycle library."""

from collections import defaultdict
from itertools import combinations, product

V = set(range(36))


def cell(i):
    return divmod(i, 3)  # column then row, both from zero


def near(i, j):
    (a, b), (c, d) = cell(i), cell(j)
    return abs(a - c) + abs(b - d) == 1


adj = {i: {j for j in V if near(i, j)} for i in V}


def edge(i, j):
    assert near(i, j)
    return tuple(sorted((i, j)))


def block(p):
    return frozenset(edge(x, y) for x, y in zip(p, p[1:] + p[: int(len(p) == 8)]))


def vertices(edges):
    return frozenset(v for e in edges for v in e)


# All simple three-vertex paths and eight-cycles, identified by support.
pieces = set()
for v in V:
    for i, j in combinations(adj[v], 2):
        pieces.add(block([i, v, j]))


def walk(p):
    if len(p) == 8:
        if p[0] in adj[p[-1]]:
            pieces.add(block(p))
        return
    for w in adj[p[-1]]:
        if w > p[0] and w not in p:
            walk(p + [w])


for i in V:
    walk([i])

candidates = defaultdict(list)
for s in pieces:
    X = vertices(s)
    candidates[min(X)].append((s, X))


def covers(unused, k):
    if not unused:
        if not k:
            yield frozenset()
        return
    if k < 0 or 8 * k > len(unused):
        return
    for s, X in candidates[min(unused)]:
        if X <= unused:
            for other in covers(unused - X, k - int(len(s) == 8)):
                yield other | {s}


tilings = list(covers(V, 3))
assert len(set(tilings)) == len(tilings) == 50


def rank2(columns):
    pivots = {}
    for col in columns:
        while col:
            i = col.bit_length() - 1
            if i not in pivots:
                pivots[i] = col
                break
            col ^= pivots[i]
    return len(pivots)


# A size-13 marker maximal in the entire grid is maximal on every piece.
# These local restrictions have sizes 1 and 3 respectively.
def local_markers(s):
    for t in combinations(s, 3 if len(s) == 8 else 1):
        U = vertices(t)
        if len(U) == 2 * len(t) and all(x in U or y in U for x, y in s):
            free = vertices(s) - U
            ban = frozenset(w for v in free for w in adj[v])
            if not free & ban:
                yield frozenset(t), free, ban


marks = {s: list(local_markers(s)) for s in pieces}


def facets(parts, i=0, F=frozenset(), forbidden=frozenset()):
    if i == len(parts):
        yield F
        return
    for t, free, ban in marks[parts[i]]:
        if not free & forbidden:
            yield from facets(parts, i + 1, F | t, forbidden | ban)


matrix = defaultdict(int)
for i, t in enumerate(tilings):
    for a in facets(list(t)):
        matrix[a] |= 1 << i
assert len(matrix) == 2235 and rank2(matrix.values()) == 42

# Four disjoint groups each have a common join factor. Within each group
# the variable factors lie on the same 14-vertex subgrid (up to reflection).
prefix = ["b3 b2 c2 c1 b1 a1 a2 a3", "c3 c4 c5", "b4 b5 b6 b7 a7 a6 a5 a4", "c6 c7 c8"]


def point(s, h, v):
    col, row = int(s[1:]) - 1, "abc".index(s[0])
    return 3 * (11 - col if h else col) + (2 - row if v else row)


groups = []
for h, v in product(range(2), repeat=2):
    fixed = {block([point(s, h, v) for s in word.split()]) for word in prefix}
    group = {t for t in tilings if fixed <= t}
    assert len(group) == 8
    assert all(group.isdisjoint(g) for g in groups)
    groups.append(group)
    residual = V - vertices(set.union(*map(set, fixed)))
    assert len(residual) == 14
    if not h and not v:
        W = residual


# Small boundary-rank lower bounds over F2 also hold over Q.
def matchings(U, M=frozenset()):
    if not U:
        yield M
        return
    i = min(U)
    yield from matchings(U - {i}, M)
    for j in adj[i] & U:
        yield from matchings(U - {i, j}, M | {edge(i, j)})


basis = defaultdict(dict)
for m in matchings(W):
    b = basis[len(m)]
    b[m] = len(b)


def rank_boundary(k):
    return rank2(sum(1 << basis[k - 1][m - {e}] for e in m) for m in basis[k])


assert [len(basis[i]) for i in range(8)] == [1, 20, 149, 523, 901, 718, 219, 15]
assert rank_boundary(5) == 508 and rank_boundary(6) == 204
local_bound = 718 - 508 - 204
upper = 50 - sum(len(g) - local_bound for g in groups)
assert upper == 42
print("50 coverings, 2235 maximal markers, mod-two pairing rank 42.")
print("Four disjoint groups of eight factor through local H4 of rank at most 6.")
print("The sphere classes themselves have rational rank exactly 42.")

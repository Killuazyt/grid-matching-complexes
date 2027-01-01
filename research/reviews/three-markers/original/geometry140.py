#!/usr/bin/env python3
"""An integral unit-triangular family of 140 marked spheres at width 13.
All graph and marker data are derived here. No Morse routine or packages.
"""

from collections import defaultdict
from itertools import combinations

if not __debug__:
    raise SystemExit("Run without -O to enable the verification checks.")

N = 13
V = range(3 * N)
ALL = (1 << (3 * N)) - 1


def neighbors(i):
    return [
        v
        for v in (i - 3, i - 1, i + 1, i + 3)
        if v in V and (abs(v - i) == 3 or v // 3 == i // 3)
    ]


ADJ = [neighbors(i) for i in V]


def ebit(u, v):
    u, v = sorted((u, v))
    j, r = divmod(u, 3)
    assert v in ADJ[u]
    return 1 << (5 * j + r + (2 if v == u + 3 else 0))


def ends(i):
    j, r = divmod(i, 5)
    u = 3 * j + (r if r < 2 else r - 2)
    return u, u + (1 if r < 2 else 3)


def indices(mask):
    while mask:
        b = mask & -mask
        yield b.bit_length() - 1
        mask -= b


def occupied(edges):
    x = 0
    for i in indices(edges):
        u, v = ends(i)
        assert not x & ((1 << u) | (1 << v))
        x |= (1 << u) | (1 << v)
    return x


def forbidden(mask):
    y = 0
    for i in indices(mask):
        for v in ADJ[i]:
            y |= 1 << v
    return y


def check_marker(s, a):
    assert not a & ~s and bin(a).count("1") == 14
    free = ALL ^ occupied(a)
    assert not free & forbidden(free)


def pieces():
    out = [[] for v in V]

    def add(path):
        k = len(path)
        cells = sum(1 << i for i in path)
        edges = [ebit(i, j) for i, j in zip(path, path[1:] + path[: int(k != 3)])]
        choices = []
        for i, e in enumerate(edges):
            a = e if k == 3 else e + sum(edges[(i + r) % k] for r in range(2, k - 1, 3))
            free = cells ^ occupied(a)
            ban = forbidden(free)
            if not free & ban:
                choices.append((a, free, ban))
        out[min(path)].append((cells, sum(edges), choices, k))

    def walk(p):
        if len(p) in (8, 14) and p[0] in ADJ[p[-1]] and p[1] < p[-1]:
            add(p)
        if len(p) == 14:
            return
        for v in ADJ[p[-1]]:
            if v > p[0] and v not in p:
                walk(p + [v])

    for v in V:
        for i, j in combinations(ADJ[v], 2):
            add([i, v, j])
        walk([v])
    return out


def ordinary():
    blocks = pieces()

    def combine(plan, i=0, mark=0, ban=0):
        if i == len(plan):
            yield mark
            return
        for a, f, b in plan[i][2]:
            if not f & ban:
                yield from combine(plan, i + 1, mark | a, ban | b)

    def visit(left, small, long, plan):
        if not left:
            if not (small or long):
                s = sum(t[1] for t in plan)
                yield s, frozenset(combine(plan))
            return
        if bin(left).count("1") < 8 * small + 14 * long:
            return
        j = next(indices(left))
        for piece in blocks[j]:
            cells, _, _, k = piece
            if (
                cells & left != cells
                or (k == 8 and not small)
                or (k == 14 and not long)
            ):
                continue
            yield from visit(
                left - cells, small - (k == 8), long - (k == 14), plan + [piece]
            )

    one = list(visit(ALL, 3, 0, []))
    two = list(visit(ALL, 2, 1, []))
    assert (len(one), len(two)) == (204, 82)
    families = one + two
    assert len({s for s, U in families}) == 286
    for s, U in families:
        for a in U:
            check_marker(s, a)
    return families


def theta(skew=False, flip=False):
    # The three junction-to-junction paths have lengths 8,8,2.
    support = marker = 0
    used = set()

    def path(names, marks, cycle=False):
        nonlocal support, marker
        vertices = []
        for t in names.split():
            r = "abc".index(t[0])
            vertices.append(3 * (int(t[1:]) - 1) + (2 - r if flip else r))
        assert len(vertices) == len(set(vertices))
        used.update(vertices)
        edges = [
            ebit(x, y) for x, y in zip(vertices, vertices[1:] + vertices[: int(cycle)])
        ]
        assert not support & sum(edges)
        support |= sum(edges)
        marker |= sum(edges[i] for i in marks)

    path("a7 a6 a5 a4 b4 b5 b6 c6 c7", (2, 5, 7) if skew else (0, 3, 5))
    if skew:
        path("a7 a8 b8 b9 b10 c10 c9 c8 c7", (0, 2, 5))
    else:
        path("a7 a8 a9 a10 b10 b9 b8 c8 c7", (2, 5))
    path("a7 b7 c7", () if skew else (1,))
    assert len(used) == 17
    path("a1 b1 c1 c2 b2 b3 a3 a2", (0, 3, 5), True)
    path("c3 c4 c5", (1,))
    if skew:
        path("c11 b11 b12 a12 a13 b13 c13 c12", (0, 2, 5), True)
        path("a9 a10 a11", (0,))
    else:
        path("a11 b11 b12 c12 c13 b13 a13 a12", (0, 2, 5), True)
        path("c9 c10 c11", (0,))
    assert used == set(V)
    check_marker(support, marker)
    return support, marker


def triangular(families):
    # Binary elimination selects an independent candidate list only.
    # The subsequent directed support checks prove the integer statement.
    ordered = sorted(families, key=lambda t: (len(t[1]), t[0]))
    ids = {m: i for i, m in enumerate(sorted(set().union(*(U for s, U in ordered))))}
    pivots = {}
    columns = {}
    for s, U in ordered:
        v = sum(1 << ids[m] for m in U)
        while v:
            i = v.bit_length() - 1
            if i not in pivots:
                pivots[i] = v
                columns[s] = U
                break
            v ^= pivots[i]
    waves = []
    while columns:
        fresh = []
        for s, U in columns.items():
            private = [m for m in U if all(t == s or m & ~t for t in columns)]
            if private:
                fresh.append((s, min(private)))
        assert fresh
        waves.append(fresh)
        for s, m in fresh:
            del columns[s]
    return waves


def check():
    normal = ordinary()
    assert len(set().union(*(U for s, U in normal))) == 4298
    waves = triangular(normal)
    assert list(map(len, waves)) == [72, 28, 16, 8, 12]
    special = [theta(i, j) for i in (False, True) for j in (False, True)]
    for s, m in special:
        assert all(m & ~t for t, _ in normal)
        assert all(m & ~t for t, _ in special if t != s)
    pairs = special + sum(waves, [])
    assert len(pairs) == 140
    for (s, m), (t, _) in combinations(pairs, 2):
        assert m & ~t
    print("204 + 82 ordinary coverings. Triangular layers 72,28,16,8,12.")
    print("Four private theta markers. All 9730 directed exclusions verified.")
    return pairs


if __name__ == "__main__":
    check()

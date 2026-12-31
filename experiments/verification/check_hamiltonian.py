"""Elementary finite checks for the cyclically 4-edge-connected construction.

This supplements the short local calculations in the proof.
Run with Python 3.9 or later. No external modules are needed.
"""

from itertools import combinations

CHORDS = [
    (0, 7),
    (1, 22),
    (2, 17),
    (3, 14),
    (4, 13),
    (5, 12),
    (6, 11),
    (8, 25),
    (9, 24),
    (10, 15),
    (16, 19),
    (18, 21),
    (20, 23),
]
TILES = [
    (8, 7, 6),
    (5, 4, 3),
    (14, 13, 12),
    (11, 10, 15),
    (23, 24, 9),
    (1, 2, 17),
    (16, 19, 20),
    (18, 21, 22),
]
PATHS = [
    [*range(1, 5), *range(13, 25), *range(9, 13), 5, 6, 7, 8],
    [*range(1, 25)],
    [
        7,
        6,
        5,
        4,
        3,
        14,
        13,
        12,
        11,
        10,
        15,
        16,
        17,
        2,
        1,
        22,
        21,
        18,
        19,
        20,
        23,
        24,
        9,
        8,
    ],
    [
        7,
        8,
        9,
        10,
        15,
        14,
        13,
        12,
        11,
        6,
        5,
        4,
        3,
        2,
        1,
        22,
        21,
        18,
        17,
        16,
        19,
        20,
        23,
        24,
    ],
]


def check_piece():
    edges = {frozenset(e) for e in CHORDS}
    edges.update(frozenset([i, (i + 1) % 26]) for i in range(26))
    assert len(edges) == 39
    assert all((i - j) % 2 for i, j in edges)
    assert sorted(i for e in CHORDS for i in e) == list(range(26))
    interlace = {(a, c) for (a, b), (c, d) in combinations(CHORDS, 2) if a < c < b < d}
    expected = {tuple(sorted([i, j])) for i in [0, 8, 9] for j in range(1, 7)}
    expected.update((i, 10) for i in range(3, 7))
    expected.update({(2, 16), (16, 18), (18, 20), (1, 20)})
    assert interlace == expected
    assert sorted(x for row in TILES for x in row) == list(range(1, 25))
    for row in TILES + PATHS:
        assert all(frozenset([i, j]) in edges for i, j in zip(row, row[1:]))
    spare = {c for a, b, c in TILES}
    assert spare.isdisjoint({1, 7, 8, 24})
    assert all(not e <= spare for e in edges)
    assert all(sorted(row) == list(range(1, 25)) for row in PATHS)
    assert {(p[0], p[-1]) for p in PATHS} == {(i, j) for i in (1, 7) for j in (8, 24)}
    print("26-vertex piece checked")


def neighbours(v):
    x, y = v
    return {(x - 1, y), (x + 1, y), (x, y + (1 if (x + y) % 2 == 0 else -1))}


def station(arms):
    S = set()
    if "L" in arms:
        S.update((i, 0) for i in range(-19, 1))
    if "R" in arms:
        S.update((i, 0) for i in range(1, 21))
    if "U" in arms:
        S.add((0, 0))
        S.update((i, j) for i in (0, 1) for j in range(1, 20))
    if "D" in arms:
        S.add((1, 0))
        S.update((i, j) for i in (0, 1) for j in range(-19, 0))
    return S or {(0, 0)}


def divert(S, a):
    return (S - {(i, 0) for i in range(a + 1, a + 4)}) | {
        (i, 1) for i in range(a, a + 5)
    }


def boundary(S):
    return set().union(*(neighbours(v) for v in S)) - S


def check_local(S, x_min, x_max, leaves):
    B = boundary(S)

    def central(v):
        return x_min <= v[0] <= x_max and abs(v[1]) <= 9

    counts = {v: len(neighbours(v) & S) for v in B if central(v)}
    assert {v: d for v, d in counts.items() if d != 1} == {v: 2 for v in leaves}
    assert all(len(neighbours(v) & B) <= 2 for v in boundary(B) - S if central(v))
    assert all(len(neighbours(v) & B) <= 2 for v in B if central(v))


def check_wall():
    for k in range(4):
        for arms in combinations("LRUD", k):
            S = station(arms)
            leaves = set()
            if "R" in arms and "U" in arms:
                leaves.add((2, 1))
            if "L" in arms and "D" in arms:
                leaves.add((-1, -1))
            check_local(S, -8, 9, leaves)
    check_local(divert({(x, 0) for x in range(-18, 23)}, 0), -8, 12, set())
    S = divert(station("RU"), 12)
    B = boundary(S)
    for x in range(2, 11, 2):
        assert (x, 1) in B
        assert (neighbours((x, 1)) - S) == (
            {(3, 1)} if x == 2 else {(x - 1, 1), (x + 1, 1)}
        )
        assert (neighbours((x + 1, 1)) & B) == (
            {(x, 1)} if x == 10 else {(x, 1), (x + 2, 1)}
        )
    print("wall calculations checked")


if not __debug__:
    raise RuntimeError("checks require assertions enabled")


def pair(u, v):
    assert u != v
    return tuple(sorted([u, v]))


def inspect(E, cycle, n):
    # In a Hamiltonian graph any cut of size at most three must
    # separate one interval of the specified Hamilton cycle.
    adj = [set() for _ in range(n)]
    sub = [set() for _ in range(n)]
    for a, b in E:
        adj[a].add(b)
        adj[b].add(a)
    for a, b in cycle:
        sub[a].add(b)
        sub[b].add(a)
    for i in range(n):
        assert len(adj[i]) == 3 and len(sub[i]) == 2 and sub[i] <= adj[i]
    tour = [0, min(sub[0])]
    while len(tour) < n:
        (v,) = sub[tour[-1]] - {tour[-2]}
        tour.append(v)
    assert len(set(tour)) == n and tour[0] in sub[tour[-1]]
    parity = {v: i % 2 for i, v in enumerate(tour)}
    assert all(parity[a] != parity[b] for a, b in E)
    for i in range(n):
        used = set()
        cut = 0
        for k in range(n // 2):
            v = tour[(i + k) % n]
            cut += 3 - 2 * len(adj[v] & used)
            used.add(v)
            assert k == 0 or cut >= 4, (i, k, cut)
    return adj


def base(s, R):
    W = 6 * s
    n = W * R + 2 * s
    E, C = set(), set()

    def put(a, b, use):
        e = pair(a, b)
        assert e not in E
        E.add(e)
        if use:
            C.add(e)

    for j in range(R):
        for i in range(W):
            u = W * j + i
            put(u, W * j + (i + 1) % W, (i - j) % 6 not in (1, 3))
            if j + 1 < R and (i + j) % 2 == 0:
                put(u, u + W, (i - j - 1) % 6 in (1, 3))
    for k in range(s):
        for h in (1, 3, 5):
            put(W * R + k, 6 * k + h, h != 5)
            offset = 2 * (R % 2 == 0)
            i = (6 * k + h + R + offset) % W
            put(W * R + s + k, W * (R - 1) + i, (i - R) % 6 in (1, 3))
    return E, C, n


def splice(E, C, n, adj, e):
    u, v = e
    # Reuse u,v labels to keep a consecutive labelling.
    ids = [None, u, v] + list(range(n, n + 22))
    E1 = {g for g in E if not set(g) & set(e)}
    C1 = C & E1

    def connect(x, y):
        return pair(ids[x], ids[y])

    for x in range(1, 24):
        E1.add(connect(x, x + 1))
    for a, b in CHORDS:
        if a and b != 25:
            E1.add(connect(a, b))
    entering = []
    for x, y, ports in [(u, v, (1, 7)), (v, u, (8, 24))]:
        for w, p in zip(sorted(adj[x] - {y}), ports):
            ext = pair(w, ids[p])
            E1.add(ext)
            if pair(x, w) in C:
                C1.add(ext)
                entering.append(p)
    if e in C:
        path = next(P for P in PATHS if [P[0], P[-1]] == entering)
        C1.update(connect(x, y) for x, y in zip(path, path[1:]))
    else:
        C1.update(connect(x, x + 1) for x in range(1, 24) if x != 7)
    inspect(E1, C1, n + 22)


def check_caps():
    total = 0
    splices = 0
    for s in range(2, 7):
        for R in range(2, 12):
            E, C, n = base(s, R)
            adj = inspect(E, C, n)
            total += 1
            if s == 2 and R < 5:
                for e in E:
                    splice(E, C, n, adj, e)
                    splices += 1
    print(total, "capped walls and", splices, "edge replacements checked")


if __name__ == "__main__":
    check_piece()
    check_wall()
    check_caps()

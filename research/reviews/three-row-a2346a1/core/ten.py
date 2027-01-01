"""Independent small certificates for the threshold. Python 3.9+, no data files.

Run with python3 ten.py, without -O. The polynomial exponent is face size.
A choice of deletion is validated only by being a member of the current set.
The choices below were discovered by an independent binary-rank search.
No binary calculation and no state formulas are needed to verify them.
"""
from collections import Counter, defaultdict
from functools import lru_cache
from itertools import combinations, product
from math import prod

if not __debug__:
    raise RuntimeError("Run without -O")


def edges(n):
    """Column-major vertices. At each vertex list down, then right, if present."""
    for u in range(3*n):
        if u % 3 < 2:
            yield (u, u+1)
        if u+3 < 3*n:
            yield (u, u+3)


# For the nonempty edge index set S the hexadecimal key is sum(2**i for i in S).
# Edge indices start at zero. Values replace the deterministic choice in cells().
SPECIAL = {
    8: {0x1fffce0000: 19},
    9: {0x3fff9c00000: 24, 0x3ffffce0000: 19},
    10: {
        0x7fff38000000: 29, 0x7ffff9c00000: 24, 0x7fffffce0000: 22,
        0x7fffff8e0000: 27, 0x7ffff78e0000: 28, 0x7fffe78e0000: 40,
        0x7effe78e0000: 45, 0x5ce7678e0000: 19, 0x14ffe78e0000: 35,
        0x1485678e0000: 17, 0xafe78e0000: 34, 0x7ffffeb58000: 20,
        0x7ffffea58000: 25, 0x7ffffca58000: 28, 0x7fffeca58000: 40,
        0x7effeca58000: 45, 0x14ffeca58000: 35, 0x14856ca58000: 18,
        0xafeca58000: 34, 0x1eca58000: 15,
    },
}


def cells(n):
    E = list(map(frozenset, edges(n)))
    special = SPECIAL.get(n, {})
    used = set()
    choices = set()

    @lru_cache(None)
    def split(S):
        if not S:
            return Counter({0: 1})
        N = {i: frozenset(j for j in S if j != i and E[j] & E[i]) for i in S}
        x = min(S, key=lambda i: (len(N[i]), i))
        if not N[x]:
            return Counter()  # the matching complex is a cone
        key = sum(1 << i for i in S)
        if key in special:
            used.add(key)
            y = special[key]
        else:
            y = min(N[x], key=lambda i: (-len(N[i]), i))
        assert y in S
        choices.add(S)
        deletion = split(S - {y})
        link = split(frozenset(j for j in S if E[j].isdisjoint(E[y])))
        return deletion + Counter({k+1: v for k, v in link.items()})

    result = split(frozenset(range(len(E))))
    assert used == set(special)
    return result, len(choices)


def connected(V, adjacent):
    reached = {next(iter(V))}
    while True:
        new = {u for u in V if any(adjacent(u, v) for v in reached)} - reached
        if not new:
            return reached == set(V)
        reached |= new


def links():
    # Here only, digits use row-major numbering as in the three-column proof.
    seed = [47, 89, 12, 56]
    new = [14, 23, 25, 36, 45, 58, 69, 78]
    expected = [
        [89, 56], [47, 89, 56, 14], [47, 89, 14], [47, 89, 12, 14, 25],
        [89, 12, 23, 36], [47, 12, 14, 23, 36], [47, 12, 14, 23, 25, 45, 58],
        [12, 56, 14, 23, 25, 36, 45, 69],
    ]
    assert set(seed+new) == {10*(a+1)+(b+1) for a, b in edges(3)}
    def free(a, b):
        return set(str(a)).isdisjoint(str(b))
    assert all(free(a, b) for a, b in combinations(seed, 2))
    for x, wanted in zip(new, expected):
        actual = [e for e in seed if free(e, x)]
        assert actual == wanted and connected(actual, free)
        seed.append(x)


def faces(F):
    for i in range(len(F)):
        yield F[:i] + F[i+1:], (-1)**i


def antiprism():
    triangles = [tuple(sorted((i, (i+2) % 8, (i+5) % 8))) for i in range(8)]
    triangles += [(0, 2, 4), (0, 4, 6), (1, 3, 5), (1, 5, 7)]
    incidences = defaultdict(list)
    for T in triangles:
        assert all((a-b) % 8 not in (0, 1, 7) for a, b in combinations(T, 2))
        for e, sign in faces(T):
            incidences[e].append((T, sign))
    assert 8 - len(incidences) + len(triangles) == 2
    assert all(len(c) == 2 for c in incidences.values())
    for v in range(8):
        link = {frozenset(T)-{v} for T in triangles if v in T}
        vertices = set().union(*link)
        assert all(sum(a in e for e in link) == 2 for a in vertices)
        assert connected(vertices, lambda a, b: {a, b} in link)
    orientation = {(0, 2, 5): 1}
    while len(orientation) < len(triangles):
        size = len(orientation)
        for (a, i), (b, j) in incidences.values():
            if a in orientation:
                orientation[b] = -i*j*orientation[a]
            if b in orientation:
                orientation[a] = -i*j*orientation[b]
        assert len(orientation) > size
    for (a, i), (b, j) in incidences.values():
        assert orientation[a]*i + orientation[b]*j == 0
    return orientation


def marker(reflect):
    def vertex(t):
        r = "abc".index(t[0])
        return (2-r if reflect else r) + 3*(int(t[1:])-1)
    pieces = [
        "b3 b2 a2 a1 b1 c1 c2 c3", "b6 b5 b4 c4 c5 c6 c7 b7",
        "c9 c10 b10 a10 a9 b9 b8 c8", "a3 a4 a5", "a6 a7 a8",
    ]
    E = list(edges(10))
    assert sorted(vertex(t) for p in pieces for t in p.split()) == list(range(30))
    factors = []
    marked = []
    for p in pieces:
        V = [vertex(t) for t in p.split()]
        cycle = len(V) == 8
        L = [E.index(tuple(sorted(e))) for e in zip(V, V[1:]+V[:int(cycle)])]
        local = antiprism() if cycle else {(0,): -1, (1,): 1}
        factors.append([(tuple(L[i] for i in f), sign) for f, sign in local.items()])
        marked.extend(L[i] for i in ((0, 2, 5) if cycle else (1,)))
    marked = tuple(sorted(marked))
    uncovered = set(range(30))-set().union(*(E[i] for i in marked))
    assert uncovered == {vertex(t) for t in "b1 a3 c3 c5 a6 b7 c8 a9".split()}
    assert all(not set(e).issubset(uncovered) for e in E)
    assert uncovered & {0, 1, 2} == {1} and not uncovered & {27, 28, 29}
    chain, bd = {}, Counter()
    for term in product(*factors):
        word = sum((f for f, _ in term), ())
        assert len(word) == 11 and len(set().union(*(E[i] for i in word))) == 22
        sign = prod(a for _, a in term)*(-1)**sum(i > j for i, j in combinations(word, 2))
        f = tuple(sorted(word))
        assert f not in chain
        chain[f] = sign
        for g, s in faces(f):
            bd[g] += sign*s
    assert not any(bd.values()) and len(chain) == 6912
    # Normalize independently so the diagonal pairing is +1.
    return marked, {f: s*chain[marked] for f, s in chain.items()}


if __name__ == "__main__":
    links()
    print("All eight three-column links agree and are connected.")
    F, A = marker(False)
    G, B = marker(True)
    paired = [[C.get(f, 0) for C in (A, B)] for f in (F, G)]
    assert paired == [[1, 0], [0, 1]]
    print("Integral cycles of sizes", len(A), len(B), "pairing", paired)
    for n, low in enumerate((1, 2, 5, 9, 16, 31, 55, 94, 163, 273), start=1):
        series, steps = cells(n)
        assert dict(series) == ({10: 273, 11: 2} if n == 10 else {n: low})
        print("n=%2d   branches=%3d   CW cells by size" % (n, steps), dict(series))

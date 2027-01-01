"""Fresh finite checks from graph definitions.  Python 3.9+, standard library only."""

import itertools as it
import math
from collections import Counter, defaultdict, deque
from functools import lru_cache


def edges(n, row_major=False):
    v = (lambda c, r: n * r + c) if row_major else (lambda c, r: 3 * c + r)
    return tuple(
        sorted(
            (v(c, r), v(c + dc, r + dr))
            for c in range(n)
            for r in range(3)
            for dc, dr in [(0, 1), (1, 0)]
            if c + dc < n and r + dr < 3
        )
    )


def poly(*terms):
    out = [0] * max((len(t) for t in terms), default=0)
    for term in terms:
        for i, x in enumerate(term):
            out[i] += x
    while out and not out[-1]:
        out.pop()
    return tuple(out)


def mul(*terms):
    out = (1,)
    for t in terms:
        arr = [0] * (len(out) + len(t) - 1)
        for i, x in enumerate(out):
            for j, y in enumerate(t):
                arr[i + j] += x * y
        out = poly(arr)
    return out


def monomial(d, scale=1):
    return (0,) * d + (scale,)


def match_poly(n):
    # Branch at the lowest surviving vertex. There is no column state here.
    neighbors = [0] * (3 * n)
    for v, w in edges(n):
        neighbors[v] |= 1 << w
        neighbors[w] |= 1 << v

    @lru_cache(None)
    def Z(S):
        if not S:
            return (1,)
        first = S & -S
        rest = S ^ first
        acc = Z(rest)
        candidates = neighbors[first.bit_length() - 1] & rest
        while candidates:
            t = candidates & -candidates
            acc = poly(acc, (0,) + Z(rest ^ t))
            candidates ^= t
        return acc

    return Z((1 << (3 * n)) - 1)


def transfer():
    # Enumerate all disjoint-edge subsets in the 2-column interface.
    # Each pair of masks indexes an ordinary counting polynomial.
    possible = [3, 6, 9, 18, 36]
    d = defaultdict(Counter)
    for S in range(8):
        for k in range(4):
            for choice in it.combinations(possible, k):
                mask = S
                for edge in choice:
                    if mask & edge:
                        break
                    mask |= edge
                else:
                    d[(mask >> 3, S)][k] += 1
    return [
        [poly([d[(T, S)][k] for k in range(4)]) for S in range(8)] for T in range(8)
    ]


def signed(p):
    return sum(((-1) ** i) * x for i, x in enumerate(p))


def parity(a):
    return (-1) ** sum(x > y for i, x in enumerate(a) for y in a[i + 1 :])


def det_ix(B):
    n = len(B)
    return poly(
        *(
            mul((parity(p),), *((int(i == j), -B[i][j]) for i, j in enumerate(p)))
            for p in it.permutations(range(n))
        )
    )


def check_counts():
    T = transfer()
    orbits = [(0,), (1, 4), (2,), (3, 6), (5,), (7,)]
    B = [[-sum(signed(T[i[0]][s]) for s in j) for j in orbits] for i in orbits]
    assert B == [
        [1, 0, -1, -2, -1, -1],
        [0, 1, 1, 1, 0, 0],
        [1, 2, 0, 0, 1, 0],
        [-1, -1, 0, 0, 0, 0],
        [-1, 0, -1, 0, 0, 0],
        [1, 0, 0, 0, 0, 0],
    ]
    assert det_ix(B) == (1, -2, 0, -2, 4, 2, 1)
    assert det_ix([row[1:] for row in B[1:]]) == (1, -1, 0, -1, 1)
    v = [(1,)] + [()] * 7
    table = []
    for n in range(41):
        f = match_poly(n)
        assert f == v[0]
        a_n = (-1) ** n * signed(f)
        table.append(a_n)
        if n in (4, 10, 17):
            print("grid", n, "matchings", sum(f), "normalized Euler", a_n)
            assert sum(f) == {4: 823, 10: 47177097, 17: 16841658983944}[n]
        if n == 16:
            assert [signed(v[o[0]]) for o in orbits] == [
                1369,
                -5739,
                -5151,
                1932,
                1371,
                1605,
            ]
        v = [poly(*(mul(T[i][j], v[j]) for j in range(8))) for i in range(8)]
    assert table[:18] == [
        1,
        1,
        2,
        5,
        9,
        16,
        31,
        55,
        94,
        163,
        271,
        432,
        673,
        993,
        1346,
        1605,
        1369,
        -320,
    ]
    print(
        "vertex deletion and interface enumeration agree in every coefficient through 40"
    )
    return table


def check_small_topology():
    old = [47, 89, 12, 56]
    steps = [
        (14, [89, 56]),
        (23, [47, 89, 56, 14]),
        (25, [47, 89, 14]),
        (36, [47, 89, 12, 14, 25]),
        (45, [89, 12, 23, 36]),
        (58, [47, 12, 14, 23, 36]),
        (69, [47, 12, 14, 23, 25, 45, 58]),
        (78, [12, 56, 14, 23, 25, 36, 45, 69]),
    ]

    def ok(a, b):
        return not (set(str(a)) & set(str(b)))

    assert all(ok(a, b) for a, b in it.combinations(old, 2))
    for x, link in steps:
        assert [e for e in old if ok(x, e)] == link
        seen = {link[0]}
        for _ in link:
            seen |= {i for i in link if any(ok(i, j) for j in seen)}
        assert seen == set(link)
        old.append(x)
    assert sorted(old) == [10 * (a + 1) + b + 1 for a, b in edges(3, True)]
    assert match_poly(2) == (1, 7, 11, 3)
    print("M2 triangle count and M3 eight connected links checked")


def sphere():
    facets = [tuple(sorted((i, (i + 2) % 8, (i + 5) % 8))) for i in range(8)]
    facets += [(0, 2, 4), (0, 4, 6), (1, 3, 5), (1, 5, 7)]
    assert len(set(facets)) == len(facets)
    incidence = defaultdict(list)
    for t in facets:
        for i in range(3):
            e = t[:i] + t[i + 1 :]
            assert (e[0] - e[1]) % 8 not in (0, 1, 7)
            incidence[e].append((t, (-1) ** i))
    assert len(incidence) == 18 and all(len(j) == 2 for j in incidence.values())
    for vertex in range(8):
        link = [set(t) - {vertex} for t in facets if vertex in t]
        vtx = set.union(*link)
        assert all(sum(k in e for e in link) == 2 for k in vtx)
        seen = {min(vtx)}
        for _ in link:
            seen |= set.union(*(e for e in link if e & seen))
        assert seen == vtx
    orient = {(0, 2, 5): 1}
    for _ in facets:
        for (t, a), (u, b) in incidence.values():
            if t in orient:
                assert orient.setdefault(u, -a * b * orient[t]) == -a * b * orient[t]
            if u in orient:
                assert orient.setdefault(t, -a * b * orient[u]) == -a * b * orient[u]
    assert len(orient) == 12
    return orient


def vertex(token):
    return 3 * (int(token[1:]) - 1) + "abc".index(token[0])


def motif():
    blocks = [
        "b3 b2 a2 a1 b1 c1 c2 c3",
        "b6 b5 b4 c4 c5 c6 c7 b7",
        "c9 c10 b10 a10 a9 b9 b8 c8",
        "a3 a4 a5",
        "a6 a7 a8",
    ]
    blocks = [[vertex(v) for v in b.split()] for b in blocks]
    assert sorted(sum(blocks, [])) == list(range(30))
    G = edges(10)
    orientation = sphere()
    chains, markers = [], []
    for flip in (False, True):
        factors = []
        marker = []
        for block in blocks:
            b = [v + 2 - 2 * (v % 3) if flip else v for v in block]
            cyc = len(block) == 8
            pairs = zip(b, b[1:] + (b[:1] if cyc else []))
            indices = [G.index(tuple(sorted(e))) for e in pairs]
            fac = orientation if cyc else {(0,): -1, (1,): 1}
            factors.append([(tuple(indices[i] for i in t), s) for t, s in fac.items()])
            marker.extend(indices[i] for i in ((0, 2, 5) if cyc else (1,)))
        chain = {}
        boundary = Counter()
        for term in it.product(*factors):
            t = sum((face for face, sign in term), ())
            a = parity(t) * math.prod(sign for face, sign in term)
            t = tuple(sorted(t))
            assert len(set(sum((G[e] for e in t), ()))) == 22
            assert t not in chain
            chain[t] = a
            for k in range(11):
                boundary[t[:k] + t[k + 1 :]] += (-1) ** k * a
        assert len(chain) == 6912 and not any(boundary.values())
        marker = tuple(sorted(marker))
        unmatched = set(range(30)) - set(sum((G[e] for e in marker), ()))
        assert not any(set(e) <= unmatched for e in G)
        assert unmatched & {0, 1, 2} == {1} and not (unmatched & {27, 28, 29})
        if not flip:
            assert unmatched == {vertex(a) for a in "b1 a3 c3 c5 a6 b7 c8 a9".split()}
        chains.append(chain)
        markers.append(marker)
    pair = [[chain.get(m, 0) for chain in chains] for m in markers]
    assert abs(pair[0][0]) == abs(pair[1][1]) == 1 and pair[0][1] == pair[1][0] == 0
    print(
        "two signed chains of 6912 terms, zero boundary, maximal markers, pairing", pair
    )


def quotient(n, num, den):
    assert den[0] == 1
    out = []
    for i in range(n + 1):
        out.append(
            (num[i] if i < len(num) else 0)
            - sum(den[k] * out[i - k] for k in range(1, min(i + 1, len(den))))
        )
    return tuple(out)


def check_formulas(euler):
    I = (1,)
    U = (1, 1)
    L = (1, -1, 0, -1, 1)
    D = (1, -1, 0, -1)
    P = mul(L, (1, 0, 1), (1, -2, 1, 0, 3, -3, 1, 1, 2))
    Q = mul(L, L, L, D)
    R = mul(monomial(10, 2), (1, 1, 1, 4, 5, 3, 1))
    # independently clear denominators from the state recurrences
    sN = (0, 1, 1)
    cN = (0, 0, 1, 1)
    bN = poly(sN, (1, 0, 0, -1))
    assert P == mul(
        L,
        poly(
            mul(L, D, poly(L, mul((0, 1), bN))),
            mul((0, 0, 2), sN, poly(mul((1, 0, 1, 1), L), mul(monomial(4), bN))),
        ),
    )
    assert R == mul(monomial(7, 2), sN, cN, poly(L, mul((0, 2), sN)))
    assert mul(P, (1, -2, 0, -2, 4, 2, 1)) == mul(L, poly(Q, R))
    assert R == mul(monomial(10, 2), U, U, poly(L, mul((0, 0, 2), U)))
    assert P == mul(
        (1, 0, 1), L, poly(mul(L, D), mul(monomial(3, 2), U, L), mul(monomial(6, 2), U))
    )
    nmax = 70
    arr_b = [quotient(nmax, P, Q)]
    arr_d = [I + (0,) * nmax]
    for j in range(1, nmax // 10 + 1):
        arr_b.append(quotient(nmax, mul(arr_b[-1], R), Q))
        arr_d.append(quotient(nmax, mul(arr_d[-1], R), Q))
    assert euler == [
        sum((-1) ** j * a[n] for j, a in enumerate(arr_b)) for n in range(len(euler))
    ]
    for j, a in enumerate(
        [
            [5, 55, 163, 273, 444, 4191, 6352, 21394],
            [0, 0, 0, 2, 12, 2822, 6672, 68696],
            [0, 0, 0, 0, 0, 0, 0, 4],
        ]
    ):
        assert [arr_b[j][n] for n in (3, 7, 9, 10, 11, 16, 17, 20)] == a

    def H(a, k):
        return math.comb(a + k - 1, k) if a else int(k == 0)

    @lru_cache(None)
    def T(j, h, q, c, r):
        total = 0
        for i in range(j + 1):
            for k in range(1 + (r - 2 * i) // 4):
                for u in range(2 * j + i + h + 1):
                    for v in range(1 + (r - 2 * i - 4 * k - u) // 3):
                        w = r - 2 * i - 4 * k - u - 3 * v
                        m = 3 * j + q + c + i + k
                        total += (
                            2**i
                            * math.comb(j, i)
                            * H(j + c, k)
                            * math.comb(2 * j + i + h, u)
                            * H(m, v)
                            * H(m, w)
                        )
        return total

    for n in range(nmax + 1):
        for j in range(1 + nmax // 10):
            r = n - 10 * j
            assert arr_d[j][n] == (2**j) * T(j, 0, 0, 0, r)
            assert arr_b[j][n] == (2**j) * sum(
                T(j, 0, 1, 0, r - e)
                + 2 * T(j, 1, 1, 1, r - e - 3)
                + 2 * T(j, 1, 2, 1, r - e - 6)
                for e in [0, 2]
            )
    print(
        "polynomial identities, table, signed specialization through 40, both finite formulas through 70"
    )


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without optimization to enable checks")
    table = check_counts()
    check_small_topology()
    motif()
    check_formulas(table)

"""Check the selected-board criterion against independent field equations."""

from collections import Counter
from functools import lru_cache
from itertools import combinations, permutations
from random import Random

ROWS = range(3)
# Triple mask, centre row, leaf order, and the row at the y-leaf.
T = [
    (
        sum(1 << (3 * i + j) for i, j in enumerate(P)),
        P.index(2),
        int(P.index(0) > P.index(1)),
        P.index(1),
    )
    for P in permutations(ROWS)
]


def below(F, G):
    return F & ~G == 0


def orientation(F, r):
    if not F & (4 << (3 * r)):
        return -1
    return sum(1 << o for t, k, o, y in T if k == r and below(t, F))


status = [[orientation(F, r) for F in range(512)] for r in ROWS]
doubled = [sum(1 << r for r in ROWS if status[r][F] == 3) for F in range(512)]
info = [[(doubled[F], status[r][F]) for F in range(512)] for r in ROWS]


def consistency(prof, arrows, r, exponent3):
    # Nodes (object,other row) or just one node per object in exponent three.
    def count(i):
        D, o = prof[i]
        if o < 0:
            return ()
        if exponent3:
            return (-1,) if D == 0 else ()
        return tuple(p for p in ROWS if p != r and D & ~(1 << p) == 0)

    nodes = {(i, p): (i, p) for i in range(len(prof)) for p in count(i)}

    def find(v):
        while nodes[v] != v:
            nodes[v] = nodes[nodes[v]]
            v = nodes[v]
        return v

    def union(u, v):
        nodes[find(u)] = find(v)

    for i, j in arrows:
        U = count(i)
        if not U:
            continue
        for p in U:
            if (j, p) in nodes:
                union((i, p), (j, p))
        if len(U) == 2 and prof[j][0] == 1 << r:
            union((i, U[0]), (i, U[1]))
    colour = {}
    for v in nodes:
        t = prof[v[0]][1]
        if t in (1, 2):
            u = find(v)
            if colour.setdefault(u, t) != t:
                return False
    return True


def row(r, j, s):
    # Coefficient on joining edge in the deletion of the triple lift.
    a = [0] * (1 + s)
    a[j - 1], a[j] = [(-1, 1), (0, -1), (1, 0)][r]
    return tuple(a)


YROW = {(r, o): y for _, r, o, y in T}


@lru_cache(None)
def annihilators(D, s, p):
    # Left nullspace over F_p of all differences of two triple orientations.
    A = []
    for r in ROWS:
        if D >> r & 1:
            for j in range(1, s + 1):
                a = row(YROW[r, 0], j, s)
                b = row(YROW[r, 1], j, s)
                A.append([(v - w) % p for v, w in zip(a, b)])
    piv = {}
    for j in range(s + 1):
        h = next((i for i in range(len(piv), len(A)) if A[i][j]), None)
        if h is None:
            continue
        i = len(piv)
        A[h], A[i] = A[i], A[h]
        z = pow(A[i][j], -1, p)
        A[i] = [v * z % p for v in A[i]]
        for k, a in enumerate(A):
            if k != i and a[j]:
                A[k] = [(v - a[j] * w) % p for v, w in zip(a, A[i])]
        piv[j] = i
    return [
        tuple((-A[piv[k]][j]) % p if k in piv else int(k == j) for k in range(s + 1))
        for j in range(s + 1)
        if j not in piv
    ]


def equations(prof, arrows, r, s, p):
    # Lift each projected centre vector to the old (s+1)-space. The triple
    # equation is y_F + coefficient_of_y_leaf = 0 in the old quotient.
    # Include all s right sides in one elimination, one for each vertex.
    B = {}

    def compatible(d, b):
        while d:
            i = min(d)
            if i not in B:
                u = pow(d[i], -1, p)
                B[i] = (
                    {j: (u * v) % p for j, v in d.items()},
                    [(u * v) % p for v in b],
                )
                return True
            c, w = B[i]
            u = d[i]
            for j, v in c.items():
                x = (d.get(j, 0) - u * v) % p
                if x:
                    d[j] = x
                elif j in d:
                    del d[j]
            b = [(x - u * y) % p for x, y in zip(b, w)]
        return not any(b)

    for i, (D, o) in enumerate(prof):
        if o <= 0:
            continue
        for a in annihilators(D, s, p):
            for orient in range(2):
                if o >> orient & 1:
                    b = [
                        -sum(x * y for x, y in zip(a, row(YROW[r, orient], h, s))) % p
                        for h in range(1, s + 1)
                    ]
                    if not compatible({(i, k): v for k, v in enumerate(a) if v}, b):
                        return False
    for i, j in arrows:
        if prof[i][1] < 0:
            continue
        for a in annihilators(prof[j][0], s, p):
            d = {(i, h): v for h, v in enumerate(a) if v}
            d.update({(j, h): (-v) % p for h, v in enumerate(a) if v})
            if not compatible(d, [0] * s):
                return False
    return True


def test(prof, arrows, r, full=False):
    a = consistency(prof, arrows, r, False)
    b = consistency(prof, arrows, r, True)
    for p in (2, 3, 5):
        pred = b if p == 3 else a
        for s in (1, 2, 3, 4) if full else (1, 2):
            passed = equations(prof, arrows, r, s, p)
            # A positive prediction must work for every s. A negative one
            # must fail already for s=1. Larger s alone need not detect it.
            if pred or s == 1:
                assert passed == pred, (prof, arrows, r, p, s, pred, passed)
    assert not a or b
    return a, b


def links(fs):
    return [
        (i, j)
        for i in range(len(fs))
        for j in range(len(fs))
        if i != j and below(fs[i], fs[j])
    ]


def fork_test():
    # All rooted forks F < G,H, with incomparable G,H. The centre rows are
    # independent, so only distinct local profiles have to be solved.
    profiles = [set() for r in ROWS]
    count = 0
    for G, H in combinations(range(512), 2):
        z = G & H
        if z in (G, H):
            continue
        F = z
        while True:
            count += 1
            for r in ROWS:
                stat = info[r]
                if stat[F][1] >= 0:
                    profiles[r].add((stat[F], stat[G], stat[H]))
            if not F:
                break
            F = (F - 1) & z
    print("rooted forks", count)
    for r in ROWS:
        p = profiles[r]
        print(
            "row",
            1 << r,
            "profiles",
            len(p),
            "results",
            dict(Counter(test(t, [(0, 1), (0, 2)], r, True) for t in sorted(p))),
        )


def sample_test():
    rng = Random(324571)
    examples = [[32, 98, 161], [252, 253, 254], [255, 479, 511], [511], [0, 511]]
    for _ in range(280):
        start = rng.randrange(512)
        fs = {start}
        for _ in range(rng.randrange(2, 17)):
            x = rng.choice(sorted(fs))
            flip = 1 << rng.randrange(9)
            if rng.randrange(4) == 0:
                flip |= 1 << rng.randrange(9)
            fs.add(x ^ flip)
        examples.append(sorted(fs))
    results = Counter()
    for m, fs in enumerate(examples):
        arrows = links(fs)
        part = [test([info[r][F] for F in fs], arrows, r, m < 10) for r in ROWS]
        result = tuple(all(x[j] for x in part) for j in (0, 1))
        results[result] += 1
        if m < 5:
            print("family", fs, "retractions (3D != 0, 3D = 0)", result)
    print("sample results", dict(results))
    for m, r in enumerate(ROWS):
        # The induced family F<=B criterion follows by restricting to the
        # singletons and triples when a doubled row is present.
        assert all(
            (status[r][F] == 3) == all(below(t, F) for t, k, o, y in T if k == r)
            for F in range(512)
        )


def spatial_test():
    t = [sum(below(t, F) for t, k, o, y in T) for F in range(512)]
    d = [bin(m).count("1") for m in doubled]
    print("t counts", sorted(Counter(t).items()))
    print("d counts", sorted(Counter(d).items()))
    print("joint counts", sorted(Counter(zip(t, d)).items()))
    for values, threshold in [(t, 4), (t, 3), (d, 2)]:
        yes = [F for F in range(512) if values[F] >= threshold]
        bad = [
            (F, G, F | G) for F, G in combinations(yes, 2) if values[F & G] < threshold
        ]
        print(
            "torsion boards",
            len(yes),
            "bad pairs",
            len(bad),
            "smallest upper size",
            min(bin(H).count("1") for F, G, H in bad),
        )
        assert all(not below(F, G) and not below(G, F) for F, G, H in bad)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without optimization to enable checks")
    spatial_test()
    fork_test()
    sample_test()

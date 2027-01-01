"""Raw small graphs and a second independent integer calculation.

No terminal-state matrices are used to construct the chain complexes.
All chains are augmented, and the stored degree is simplicial dimension.
"""

from collections import Counter
from heapq import heappush, heappop
from itertools import combinations
from gate_check import smith


def bits(x):
    return bin(x).count("1")


def submask(s, t):
    return not s & ~t


def delete_cells(C, keep):
    return {
        j: (q, l, {i: c for i, c in bd.items() if i in keep})
        for j, (q, l, bd) in C.items()
        if j in keep
    }


def reduce_units(C, labels=True):
    """Cancel integral units with the same degree shift, preserving labels."""
    live = set(C)
    inv = {i: set() for i in C}
    d = {i: dict(a) for i, (_, _, a) in C.items()}
    stack = []

    def candidates(j):
        return [
            i
            for i, v in d[j].items()
            if abs(v) == 1 and (not labels or C[i][1] == C[j][1])
        ]

    def enqueue(j):
        rows = candidates(j)
        if rows:
            h = (len(d[j]) - 1) * (min(len(inv[i]) for i in rows) - 1)
            heappush(stack, (h, -C[j][0], j))

    for j, col in d.items():
        for i in col:
            inv[i].add(j)
            assert C[i][0] + 1 == C[j][0] and submask(C[i][1], C[j][1])
    for j in C:
        enqueue(j)
    while stack:
        cost, _, j = heappop(stack)
        if j not in live:
            continue
        rows = candidates(j)
        if not rows:
            continue
        i = min(rows, key=lambda r: len(inv[r]))
        if (len(d[j]) - 1) * (len(inv[i]) - 1) > cost + 3:
            enqueue(j)
            continue
        pivot = d[j][i]
        for k in list(inv[i]):
            if k == j:
                continue
            f = d[k][i] * pivot
            for r, m in d[j].items():
                v = d[k].get(r, 0) - f * m
                if v:
                    d[k][r] = v
                    inv[r].add(k)
                else:
                    d[k].pop(r, None)
                    inv[r].discard(k)
            enqueue(k)
        for r in d[j]:
            inv[r].discard(j)
        for r in d[i]:
            inv[r].discard(i)
        for k in inv[j]:
            d[k].pop(j)
        live.remove(i)
        live.remove(j)
    return {j: (C[j][0], C[j][1], d[j]) for j in live}


def homology(C):
    C = reduce_units(C, False)
    free = Counter(q for q, _, _ in C.values())
    torsion = Counter()
    for q in sorted(free):
        cols = [bd for a, _, bd in C.values() if a == q and bd]
        rows = sorted({i for bd in cols for i in bd})
        if cols:
            vals = smith(tuple(tuple(b.get(i, 0) for i in rows) for b in cols))
            free[q] -= len(vals)
            free[q - 1] -= len(vals)
            torsion.update((q - 1, x) for x in vals if x > 1)
    assert min(free.values(), default=0) >= 0
    return dict(sorted((+free).items())), dict(sorted(torsion.items()))


def matchings(edges):
    data = [((), 0, 0)]
    for e, (a, b, label) in enumerate(edges):
        mask = (1 << a) | (1 << b)
        data += [
            (T + (e,), used | mask, l | label) for T, used, l in data if not used & mask
        ]
    return data


def ext_edges():
    # x,y,z correspond to vertices 3,4,5. Edges a=zx, b=zy and c=xy.
    return [(i, 3 + j, 1 << (3 * i + j)) for i in range(3) for j in range(3)] + [
        (3, 4, 512),
        (3, 5, 1024),
        (4, 5, 2048),
    ]


def raw(n):
    edges = [(3 * j + i + 6, 3 * j + i + 7, 0) for j in range(n) for i in range(2)]
    edges += [(3 * j + i + 6, 3 * j + i + 9, 0) for j in range(n - 1) for i in range(3)]

    def corr(i):
        return i + 6 if i < 3 else i

    edges += [(corr(i), corr(j), l) for i, j, l in ext_edges()]
    M = matchings(edges)
    idx = {T: i for i, (T, _, _) in enumerate(M)}
    return {
        j: (len(T) - 1, l, {idx[T[:i] + T[i + 1 :]]: (-1) ** i for i in range(len(T))})
        for j, (T, _, l) in enumerate(M)
    }


def product(C, E):
    data = [
        (T, x, l)
        for T, blocked, l in E
        for x, (q, m, _) in C.items()
        if not blocked & m
    ]
    idx = {(T, x): i for i, (T, x, _) in enumerate(data)}
    ans = {}
    for j, (T, x, l) in enumerate(data):
        q, _, bd = C[x]
        diff = {idx[T[:i] + T[i + 1 :], x]: (-1) ** i for i in range(len(T))}
        diff.update({idx[T, y]: (-1) ** len(T) * a for y, a in bd.items()})
        ans[j] = (q + len(T), l, diff)
    return ans


def grow(n):
    C = {0: (-1, 7, {})}
    E = matchings([(i, i + 3, 1 << i) for i in range(3)] + [(3, 4, 3), (4, 5, 6)])
    for _ in range(n):
        C = reduce_units(product(C, E))
    E = matchings(ext_edges())
    return product(C, E)


def frozen(C, tail, visible=511):
    return reduce_units(
        {
            i: (q, l & visible, d)
            for i, (q, l, d) in C.items()
            if submask(l, tail | visible)
        }
    )


def counts(C):
    return Counter((q, l) for q, l, d in C.values())


def by_dimension(C):
    return dict(sorted(Counter(q for q, l, d in C.values()).items()))


def rook_hist(f):
    cells = [divmod(i, 3) for i in range(9) if f >> i & 1]
    r = [int((i, 2) in cells) for i in range(3)]
    N = [0, 0, 0]
    for (i, a), (j, b) in combinations(cells, 2):
        if i != j and a != b:
            N[3 - i - j] += 1
    t = sum(
        len(set(u)) == 3 and len(set(v)) == 3
        for P in combinations(cells, 3)
        for u, v in [zip(*P)]
    )
    return N, r, t


def prediction(n, f, K):
    k = n - 1
    l, p, b = int(k % 3 == 1), (2 * k + 1) // 3, (2 * k + 2) // 3 + 1
    (u, v, w), r, t = rook_hist(f)
    J, D, E = {1: (0, 0, 0), 2: (0, 0, 0), 3: (1, 0, 0), 4: (3, 1, 0), 5: (5, 3, 1)}[n]
    e = int(not K and k % 3 == 0 and r[1])
    kill = e * int(bool(f & (1 | 2 | 64 | 128)))
    rank = (1 + K) * b + (u + w - t) * (p + 1 - l) + v * (p + 1) - kill
    rank += J * (4 if K else 2 + r[0] + r[2]) + D * (u + 2 * v + w - 2 * t)
    rank += E * (4 if K else 2 + r[0] + 2 * r[1] + r[2])
    return ({n: rank, n - 1: e - kill} if e != kill else {n: rank}), {}


def small():
    for n in range(1, 6):
        R = raw(n)
        all_edges = reduce_units(R)
        assert counts(all_edges) == counts(reduce_units(grow(n)))
        print(
            "n", n, "raw cells", len(R), "all edges labelled", by_dimension(all_edges)
        )
        for K in (0, 1):
            T = 3072 + K * 512
            A = frozen(all_edges, T)
            assert counts(A) == counts(frozen(R, T))
            print(" ", ("P", "K")[K], "labelled cells", by_dimension(A))
            assert set(by_dimension(A)) == set(
                range(n - int(not K and n % 3 == 1), n + 2 + (n - 1) // 10)
            )
            assert all(A[i][1] != l for q, l, d in A.values() for i in d)
            for f in range(512):
                B = {i: (q, l, d) for i, (q, l, d) in A.items() if submask(l, f)}
                calc = homology(B)
                expected = prediction(n, f, K)
                assert calc == expected, (n, K, f, calc, expected)
        mixed = frozen(all_edges, 3072, 1023)
        print("  P to K labelled cells", by_dimension(mixed))


def large():
    for n in (6, 7, 8, 9, 10, 11):
        all_edges = reduce_units(grow(n))
        print("n", n, "all edges labelled", by_dimension(all_edges))
        for K in (0, 1):
            A = frozen(all_edges, 3072 + K * 512)
            print(" ", ("P", "K")[K], "labelled cells", by_dimension(A))
            assert set(by_dimension(A)) == set(
                range(n - int(not K and n % 3 == 1), n + 2 + (n - 1) // 10)
            )
            assert all(A[i][1] != l for q, l, d in A.values() for i in d)
            for f in (511, 510, 509, 507, 495, 479, 255):
                B = {i: (q, l, d) for i, (q, l, d) in A.items() if submask(l, f)}
                free, tor = homology(B)
                print("  ", f, free, tor)
                torsion = (
                    0
                    if n < 8 or (not K and f in (510, 509, 495))
                    else {8: 2, 9: 8, 10: 18, 11: 36}[n]
                )
                assert tor == ({(n, 3): torsion} if torsion else {})
                if f == 511 and n == 8:
                    assert free == ({8: 438, 9: 16} if K else {8: 484, 9: 10})


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without optimization to enable checks")
    small()
    large()
    print("all tests passed")

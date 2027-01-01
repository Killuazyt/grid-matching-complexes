"""Detect the two integral 3-torsion image classes in Corollary 7.3."""

from collections import Counter, defaultdict
from itertools import combinations

from complexes import check, column, hom, ins, prep, reduce


def comp(C):
    """Connected components of the integral incidence graph after labelled elimination."""
    ids = list(range(len(C)))

    def root(x):
        while ids[x] != x:
            ids[x] = ids[ids[x]]
            x = ids[x]
        return x

    for i, (q, m, d) in enumerate(C):
        for j in d:
            ids[root(j)] = root(i)
    members = defaultdict(list)
    for i in range(len(C)):
        members[root(i)].append(i)
    for block in members.values():
        ix = {j: i for (i, j) in enumerate(block)}
        yield [
            (C[j][0], C[j][1], {ix[t]: v for (t, v) in C[j][2].items()}) for j in block
        ]


def work_k7(D, board):
    """Lift mod-three cycles from the source and compare with target boundaries."""
    E = [8 << i | 8 << j for (i, j) in combinations(range(7), 2)]
    E += [8 << i | r for (i, m) in enumerate(board) for r in (1, 2, 4) if m & r]
    M = [((), 0)]
    for e in E:
        M += [(s + (e,), m | e) for (s, m) in M if not m & e]
    # Build just the incoming map to size 13. The exterior order comes first.
    rows = {}
    Y = []
    S = []
    for sigma, m in M:
        for i, (q, s, b) in enumerate(D):
            if m & s or q + len(sigma) != 14:
                continue
            c = {}
            for j in range(len(sigma)):
                r = (sigma[:j] + sigma[j + 1 :], i)
                c[rows.setdefault(r, len(rows))] = (-1) ** j
            for j, w in b.items():
                r = (sigma, j)
                c[rows.setdefault(r, len(rows))] = w * (-1) ** len(sigma)
            Y.append(c)
            if not m & 7:
                S.append(c)
    B = {}
    pivot = {}
    classes = []
    # Each source column relation over F_3 lifts to an integral chain
    # whose boundary is divisible by 3. Its quotient represents a class.
    for i, col in enumerate(S):
        x = {k: w % 3 for (k, w) in col.items() if w % 3}
        a = {i: 1}
        while x:
            k = min(x)
            w = x[k]
            if k not in B:
                B[k] = {j: v * w % 3 for (j, v) in x.items()}
                pivot[k] = {j: v * w % 3 for (j, v) in a.items() if v % 3}
                break
            for j, v in B[k].items():
                z = (x.get(j, 0) - w * v) % 3
                if z:
                    x[j] = z
                else:
                    x.pop(j, None)
            for j, v in pivot[k].items():
                a[j] = (a.get(j, 0) - w * v) % 3
        if not x:
            z = Counter()
            for j, v in a.items():
                for k, w in S[j].items():
                    z[k] += v * w
            assert all(not w % 3 for w in z.values())
            classes.append({k: w // 3 for (k, w) in z.items() if w})
    B = {}
    # The rank increase after appending the classes detects their images.
    weight = Counter(t for c in Y for t in c)

    def adder(col):
        """Insert one column over F_3 in a fixed order, sparse rows first."""
        x = {k: w % 3 for (k, w) in col.items() if w % 3}
        while x:
            k = min(x, key=lambda j: (weight[j], j))
            w = x[k]
            if k not in B:
                B[k] = {j: v * w % 3 for (j, v) in x.items()}
                return
            for j, v in B[k].items():
                z = (x.get(j, 0) - w * v) % 3
                if z:
                    x[j] = z
                else:
                    x.pop(j, None)

    for c in sorted(Y, key=len):
        adder(c)
    r = len(B)
    for c in classes:
        adder(c)
    print(
        board,
        "component",
        len(D),
        "exterior",
        len(M),
        "columns",
        len(Y),
        "active rows",
        len(rows),
        "rank mod 3",
        r,
        "increase",
        len(B) - r,
    )
    assert len(B) - r == 1


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without optimization to enable checks")
    C = [(0, 0, {})]
    for i, j in combinations(range(7), 2):
        C = ins(C, 8 << i | 8 << j)
    assert len(C) == 232
    C = reduce(prep(C, 0))
    check(C)
    assert Counter(q for (q, _, _) in C) == {2: 1, 3: 21}
    assert {abs(v) for (q, m, d) in C for v in d.values()} == {3}
    print("K7 residual: one row with nonzero entries of absolute value 3")
    C = [(0, 0, {})]
    for n in range(1, 11):
        C = column(C, n)
    active = [D for D in comp(C) if hom(D)[11]]
    assert len(active) == 2 and all(hom(D)[11] == 1 for D in active)
    for F in [
        (0,) * 7,
        (1, 0, 0, 0, 0, 0, 0),
        (1, 2, 4, 0, 0, 0, 0),
        (7, 0, 0, 0, 0, 0, 0),
        (7, 7, 0, 0, 0, 0, 0),
        (3, 5, 6, 3, 5, 7, 0),
        (7,) * 7,
    ]:
        for D in active:
            work_k7(D, F)

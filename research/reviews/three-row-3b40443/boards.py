"""Checks of §§8 and 10 for independent exterior vertices."""

from collections import Counter
from functools import lru_cache
from itertools import combinations, combinations_with_replacement

from complexes import column, hom, ins
from families import refl, state, step


def rooks(B):
    """Count placements by the subset of used rows."""
    X = Counter({0: 1})
    for col in B:
        Y = X.copy()
        for m, t in X.items():
            for r in (1, 2, 4):
                if r & col and (not m & r):
                    Y[m | r] += t
        X = Y
    return X


def phi(A, B):
    """Cycle rank of the graph of two-row rook placements."""
    return max(0, max(0, len(A) - 1) * max(0, len(B) - 1) - len(A & B))


@lru_cache(None)
def R2(B):
    """Top Betti number of the board using the row formula in §10."""
    if len(B) <= 4:
        return int(B == (7, 7, 7, 7))
    X = [{j for (j, c) in enumerate(B) if c & i} for i in (1, 2, 4)]
    t = next((i for (i, r) in enumerate((1, 2, 4)) if r in B), None)
    C = X.pop(t if t is not None else max(range(3), key=lambda i: len(X[i])))
    (A, B) = X
    return sum(phi(A - {j}, B - {j}) for j in C) - phi(A, B)


@lru_cache(None)
def metric(X, k, f, B):
    """Return the predicted state ranks and the rank of its grid image."""
    if f:
        B = tuple(sorted(refl(c) for c in B))
    R = rooks(B)
    S = 0
    F = []
    for i, c in enumerate(B):
        S |= c
        F.extend((j, i) for j in (1, 2, 4) if j & c)
    pairs = bool(R[3] + R[5] + R[6] + R[7])
    eps = int(k % 3 == 2)
    if X == "J":
        m = sum(1 for (i, j) in F if not i & k)
        return ([int(m == 0), max(m - 1, 0), 0, 0], int(m == 0))
    if X == "E":
        m = sum(1 for (i, j) in F if i != 4)
        return ([int(m == 0), max(m - 1, 0), 0, 0], int(m == 0))
    if X == "C":
        colors = [1 << (k + 1 + i) % 3 for i in range(k)] or [3]
        pts = [(j, r, c) for (j, u) in enumerate(colors) for (r, c) in F if not u & r]
        edges = [
            (x, y)
            for x, y in combinations(pts, 2)
            if (x[0] == y[0] and x[1] != y[1] and x[2] != y[2])
            or (x[0] + 1 == y[0] and x[1:] == y[1:])
        ]
        pieces = {x: i for (i, x) in enumerate(pts)}
        for x, y in edges:
            (a, b) = (pieces[x], pieces[y])
            if a != b:
                for j in pieces:
                    if pieces[j] == b:
                        pieces[j] = a
        c = len(set(pieces.values()))
        return ([0, c, len(edges) - len(pts) + c, 0], 0)
    C = state(X, k, 0)
    t = sum(
        (-1) ** (q + bin(m).count("1")) * count
        for q, s, d in C
        for m, count in R.items()
        if not m & s
    )
    b = (2 * k + 2) // 3 + 1
    p = (2 * k + 1) // 3
    l = int(k % 3 == 1)
    if X == "A":
        r = b if not pairs else 1 if S in (3, 6) else eps if S == 5 else 0
        iota = sum(
            1
            for row, c in F
            if row == 2 and not any(r1 != row and c != c1 for r1, c1 in F)
        )
        h1 = r + int(not k % 3) * iota
        h3 = (p + 1 - l) * R2(B)
    if X == "B":
        r = h1 = b if not F else eps * int(S == 2)
        h3 = sum(

                R2(tuple(sorted(B + (7 if i >= 1 or eps else 5,))))
                for i in range(l, p + 1)

        )
    if X == "D":
        r = h1 = 0
        h3 = R2(tuple(sorted(B + (4,))))
    if X == "G":
        r = h1 = int(S in (0, 2))
        h3 = R2(tuple(sorted(B + (3,))))
    return ([0, h1, t + h1 + h3, h3], r)


def boards(maxn):
    """Compare with direct target chains and the quotient by old matchings."""
    N = Counter({("J", 7, 0, 0): 1})
    C = [(0, 0, {})]
    for n in range(1, maxn + 1):
        M = Counter()
        for st, t in N.items():
            for y, r in step(*st):
                if r:
                    M[y] += r * t
        N = M.copy()
        C = column(C, n)
        old = hom(C)
        count = 0
        if n <= 8:
            BS = [
                z
                for v in range(5)
                for z in combinations_with_replacement(range(1, 8), v)
            ]
            assert len(BS) == 330
        else:
            BS = [
                (),
                (1,),
                (2,),
                (3,),
                (7,),
                (1, 4),
                (2, 4),
                (1, 2),
                (2, 2, 2, 2),
                (1, 1, 4, 4),
                (1, 2, 4),
                (3, 3, 6, 6),
                (5, 5, 5, 5),
                (1, 2, 4, 7),
                (7, 7, 7),
                (7, 7, 7, 7),
            ]
        for B in BS:
            pred = Counter()
            im = Counter()
            for (X, k, f, h), m in M.items():
                (vec, r) = metric(X, k, f, B)
                for q, v in enumerate(vec):
                    if v:
                        pred[q + h] += v * m
                if r:
                    im[h + int(X in "ABG")] += r * m
            T = C
            for i, c in enumerate(B):
                for row in (1, 2, 4):
                    if row & c:
                        T = ins(T, row | 8 << i)
            # Retaining only the grid bits excludes every nonempty exterior face.
            # The image recurrence is the exact sequence of this pair.
            h = hom(T, 127)
            rel = hom(T, 127, 7)
            actual = Counter()
            for i in range(n + 7):
                y = h[i] + old[i - 1] - rel[i] - actual[i - 1]
                if y:
                    actual[i] = y
            assert h == pred and im == actual, (n, B, h, pred, im, actual)
            count += 1
        print("boards", n, count, "all ranks including images agree", flush=True)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without optimization to enable checks")
    boards(12)

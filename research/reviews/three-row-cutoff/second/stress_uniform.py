"""Finite adversarial examples for the two bounds. No external libraries or data.

A homogeneous matrix is given by row/column shifts and polynomial entries (a,b)
representing a + b*Z on v=1. Thus (a,b) is a*v+b*u between shifts differing
by one, and the constant a between equal shifts.
"""

from random import Random
from functools import lru_cache
from itertools import combinations
from math import gcd, lcm, prod
from collections import namedtuple

P = namedtuple("P", "rows cols A")


def diag(A, n):
    """Euclidean diagonalization by invertible operations, retaining all column changes."""
    B = [r.copy() for r in A]
    V = [[int(i == j) for j in range(n)] for i in range(n)]
    m = len(B)
    k = 0
    while k < min(m, n):
        pick = min(
            ((abs(B[i][j]), i, j) for i in range(k, m) for j in range(k, n) if B[i][j]),
            default=None,
        )
        if not pick:
            break
        _, i, j = pick
        B[k], B[i] = B[i], B[k]
        for X in (B, V):
            for row in X:
                row[k], row[j] = row[j], row[k]
        while True:
            i = next((i for i in range(k + 1, m) if B[i][k]), None)
            if i is not None:
                a = B[i][k] // B[k][k]
                B[i] = [x - a * y for x, y in zip(B[i], B[k])]
                if B[i][k]:
                    B[k], B[i] = B[i], B[k]
                continue
            j = next((j for j in range(k + 1, n) if B[k][j]), None)
            if j is not None:
                a = B[k][j] // B[k][k]
                for X in (B, V):
                    for row in X:
                        row[j] -= a * row[k]
                if B[k][j]:
                    for X in (B, V):
                        for row in X:
                            row[j], row[k] = row[k], row[j]
                continue
            break
        k += 1
    assert all(i == j or not x for i, row in enumerate(B) for j, x in enumerate(row))
    return [abs(B[i][i]) for i in range(k)], V


def row_basis(A):
    B = [r.copy() for r in A]
    chosen = []
    active = list(range(len(A)))
    if B:
        for j in range(len(B[0])):
            i = next((i for i in active if B[i][j]), None)
            if i is None:
                continue
            chosen.append(i)
            active.remove(i)
            for t in active:
                a, b = B[i][j], B[t][j]
                if b:
                    B[t] = [a * x - b * y for x, y in zip(B[t], B[i])]
    return chosen


def mm(A, B):
    return [[sum(x * y for x, y in zip(r, t)) for t in zip(*B)] for r in A]


def absdet(B):
    n = len(B)
    assert all(len(r) == n for r in B)
    d, _ = diag(B, n)
    return prod(d) if len(d) == n else 0


def coords(shifts, m):
    return [(i, j) for i, a in enumerate(shifts) for j in range(m - a + 1)]


def matrix(S, m):
    rows = coords(S.rows, m)
    cols = coords(S.cols, m)
    B = [[S.A[i][j][r - s] if r - s in (0, 1) else 0 for j, s in cols] for i, r in rows]
    return B, cols


def low_chart(S, N):
    chosen = []
    factor = 1
    for m in range(N):
        B, cols = matrix(S, m)
        n = len(cols)
        h, V = diag(B, n)
        K = [row[len(h) :] for row in V]
        assert all(not any(r) for r in mm(B, K))
        select = [i for i, (_, t) in enumerate(cols) if t == 0]
        L = [K[i] for i in select]
        factors, U = diag(L, n - len(h))
        q = len(factors)
        L = [row[:q] for row in mm(L, U)]
        ix = row_basis(L)
        assert len(ix) == q
        e = absdet([L[i] for i in ix])
        assert e == prod(factors) or e % prod(factors) == 0
        factor *= e
        chosen.extend((cols[select[i]][0], N - 1 - m) for i in ix)
    Prows = [[int(j == i) for j in cols] for i in chosen]
    rix = row_basis(B)
    D = absdet([B[j] for j in rix] + Prows)
    assert D and D % (factor * prod(h)) == 0 and D <= (2 * N) ** (N * N)
    return D


def generic_minors(S, full=False):
    """Rank, content of one pivot minor, and gcd of contents of all maximal minors."""

    @lru_cache(None)
    def det(rows, cols):
        if not rows:
            return (1,)
        r = rows[-1]
        out = [0] * (len(rows) + 1)
        for j, c in enumerate(cols):
            a, b = S.A[r][c]
            if a or b:
                sign = (-1) ** (len(rows) - 1 + j)
                d = det(rows[:-1], cols[:j] + cols[j + 1 :])
                for i, x in enumerate(d):
                    out[i] += sign * a * x
                    out[i + 1] += sign * b * x
        return tuple(out)

    for k in reversed(range(min(len(S.rows), len(S.cols)) + 1)):
        first = allg = 0
        for rows in combinations(range(len(S.rows)), k):
            for cols in combinations(range(len(S.cols)), k):
                w = gcd(*det(rows, cols))
                if w:
                    first = first or w
                    allg = gcd(allg, w)
        if first:
            if full:
                assert k == len(S.rows)
            return len(S.rows) - k, first, allg


def vp(n, p):
    n = abs(n)
    assert n
    k = 0
    while n % p == 0:
        k += 1
        n //= p
    return k


def chart_test(S, N, maxm):
    D = low_chart(S, N)
    rank, h, g = generic_minors(S)
    assert h <= (2 * N) ** N and D * h <= (2 * N) ** (N * (N + 1))
    out = []
    for m in range(maxm + 1):
        B, cols = matrix(S, m)
        diagv, _ = diag(B, len(cols))
        exp = lcm(*diagv)
        assert D * h % exp == 0
        if m < N:
            assert D % exp == 0
        out.append((len(B) - len(diagv), prod(diagv), exp))
        if m:
            jump = out[m][0] - out[m - 1][0]
            assert jump <= rank and (m < N or jump == rank)
    return rank, g, out, D, h


def mixed(S, T, f, p, a, e):
    r, t = len(S.rows), len(T.rows)
    s, l = len(S.cols), len(T.cols)
    Z = (0, 0)
    rows = []
    for i in range(r):
        rows.append(
            S.A[i] + [Z] * l + [(int(i == j) * p**a, 0) for j in range(r)] + [Z] * t
        )
    for i in range(t):
        rows.append(
            [Z] * s
            + T.A[i]
            + [(-x, -y) for x, y in f[i]]
            + [(int(i == j) * p**e, 0) for j in range(t)]
        )
    return P(S.rows + T.rows, S.cols + T.cols + S.rows + T.rows, rows)


def finite_length(B, p, h):
    # W is killed by p^(h-1). Compute over the one-larger coefficient ring.
    # Use a least-valuation pivot to avoid any growth of integer coefficients.
    mod = p**h
    B = [[x % mod for x in r] for r in B]
    if not B:
        return 0
    m, n = len(B), len(B[0])
    total = 0
    for k in range(m):
        val, i, j = min(
            (vp(B[i][j], p), i, j) for i in range(k, m) for j in range(k, n) if B[i][j]
        )
        assert val < h
        B[k], B[i] = B[i], B[k]
        for row in B:
            row[k], row[j] = row[j], row[k]
        power = p**val
        inv = pow(B[k][k] // power, -1, mod)
        B[k] = [(x * inv) % mod for x in B[k]]
        assert B[k][k] == power
        for t in range(k + 1, m):
            if B[t][k]:
                x = B[t][k] // power
                B[t] = [(c - x * d) % mod for c, d in zip(B[t], B[k])]
                assert not B[t][k]
        # The other entries on the pivot row are divisible by the pivot.
        # They can be removed by column operations without affecting the lower block.
        assert all(x % power == 0 for x in B[k][k:])
        total += val
    return total


def test_case(name, S, T, f, N, p, a, e, bound):
    rS, gS, cS, DS, hS = chart_test(S, N, bound)
    rT, gT, cT, DT, hT = chart_test(T, N, bound)
    W = mixed(S, T, f, p, a, e)
    _, _, gw = generic_minors(W, True)
    ls = vp(gw, p)
    es = ls - a * rS - e * rT
    assert 0 <= es <= vp(gS, p) + vp(gT, p)
    lmb = []
    ell = []
    D = []
    for m in range(bound + 1):
        B, cols = matrix(W, m)
        length = finite_length(B, p, a + e + 1)
        lmb.append(length)
        miss = length - a * cS[m][0] - e * cT[m][0]
        assert 0 <= miss <= vp(cS[m][1], p) + vp(cT[m][1], p)
        ell.append(miss)
        if m:
            D.append(ls - length + lmb[-2])
            assert D[-1] >= 0 and (m == 1 or D[-1] <= D[-2])
            if m > W.rows.count(0):
                assert D[-1] == 0
            assert p ** max(0, m * es - miss) <= (2 * N) ** (2 * N * N)
        if m >= N:
            total = sum(D[N - 1 :])
            assert total == ell[N - 1] - (N - 1) * es - (miss - m * es)
            assert p**total <= (2 * N) ** (4 * N * N)
    return dict(
        name=name,
        N=N,
        star=ls,
        D=D,
        excess=ell,
        lam=lmb,
        late=sum(D[N - 1 :]),
        content=max(hS, hT),
        chart=max(DS, DT),
    )


def random_case(rng, N):
    r = rng.randrange(1, N + 1)
    c = rng.randrange(0, N + 1)
    a = [rng.randrange(2) for i in range(r)]
    b = [rng.randrange(2) for j in range(c)]

    def val(i, j):
        choose = lambda: rng.choice([-1, 0, 1])
        return (0, 0) if j < i else (choose(), choose() if j > i else 0)

    A = [[val(i, j) for j in b] for i in a]
    S = P(a, b, A)
    # Kill an arbitrary subset of the generators, then add more relations.
    # Scalar multiplication of the projection is a graded map. Free source
    # generators can have arbitrary additional compatible homogeneous images.
    kept = [i for i in range(r) if rng.random() < 0.8]
    extra = [rng.randrange(2) for j in range(rng.randrange(N - c + 1))]
    B = [A[i] + [val(a[i], j) for j in extra] for i in kept]
    T = P([a[i] for i in kept], b + extra, B)
    scale = rng.choice([0, 1, -1, 2, 6, 17, 3**10, 2**18])
    f = [[(scale * int(i == j), 0) for j in range(r)] for i in kept]
    for j in range(r):
        if all(x == (0, 0) for x in A[j]):
            for i, k in enumerate(kept):
                f[i][j] = tuple(13 * x for x in val(a[k], a[j]))
    return S, T, f


def example_hadamard(r):
    assert r >= 2 and not (r & (r - 1))
    H = [[(-1) ** bin(i & j).count("1") for j in range(r)] for i in range(r)]
    x = [r ** (r * i) for i in range(r)]
    t = [r**i for i in range(r + 1)]
    b = [sum(y * z for y, z in zip(row, t)) for row in H]
    assert [sum(y * z for y, z in zip(row, b)) for row in zip(*H)] == t[1:]
    assert all(x[i + 1] == r**r * x[i] for i in range(r - 1))
    assert r**r * x[0] == t[-1] and r**r * x[-1] == r ** (r * r)
    return 3 * r + 1, (r.bit_length() - 1) * r * r


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without optimization to enable checks")
    rng = Random(703118)
    one, minus, zero = (1, 0), (-1, 0), (0, 0)
    S = P([0, 0], [0, 0], [[one, one], [one, minus]])
    I = [[one, zero], [zero, one]]
    result = test_case("mixed identity on two-torsion", S, S, I, 2, 2, 1, 1, 8)
    assert result["lam"] == list(range(1, 10))
    print(result)
    # This full-row example fails exactly one step before the stronger generic bound.
    for r in range(1, 9):
        # u*x_1=0, v*x_i=u*x_(i+1), v*x_r=0
        F = P(
            [0] * r,
            [1] * (r + 1),
            [[(int(j == i + 1), -int(j == i)) for j in range(r + 1)] for i in range(r)],
        )
        W = mixed(F, P([], [], []), [], 2, 3, 1)
        lengths = [finite_length(matrix(W, m)[0], 2, 5) for m in range(r + 3)]
        assert lengths == [3 * max(r - m, 0) for m in range(r + 3)]
    print("sharp generic thresholds r=1..8 verified")
    tests = []
    for N in (1, 2, 3, 4):
        for j in range(40):
            S, T, f = random_case(rng, N)
            p = rng.choice([2, 2, 2, 3, 5])
            a, e = rng.choice([(1, 1), (1, 4), (4, 1), (5, 9), (13, 3)])
            tests.append(test_case(j, S, T, f, N, p, a, e, N + 5))
    print(len(tests), "random mixed examples")
    print(
        "positive defects",
        sum(bool(sum(t["D"])) for t in tests),
        "positive tail",
        sum(bool(t["late"]) for t in tests),
    )
    print(
        "largest content",
        max(t["content"] for t in tests),
        "largest chart minor",
        max(t["chart"] for t in tests),
    )
    print(
        "Hadamard size and base-two log of witnessed order",
        [example_hadamard(r) for r in [2, 4, 8, 16, 32]],
    )

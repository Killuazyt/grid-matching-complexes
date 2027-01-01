"""Independent finite checks of the mixed interpolation argument.
Generic p-adic lengths are obtained by fraction-free elimination over Z[Z],
choosing a pivot of minimal coefficient valuation at all steps. Integer blocks
are separately diagonalized over Z.
"""

from exact import *
from chart import mono, pmatrix, mul, add, shift, divexact
from math import log
import sys


def generic(P, p):
    A = pmatrix(P)
    last = mono()
    rank = 0
    for k in range(min(P.r, P.s)):
        choices = (
            (valu(gcd(*A[i][j].values()), p), i, j)
            for i in range(k, P.r)
            for j in range(k, P.s)
            if A[i][j]
        )
        z = min(choices, default=None)
        if z is None:
            break
        _, i, j = z
        A[k], A[i] = A[i], A[k]
        for row in A:
            row[j], row[k] = row[k], row[j]
        for i in range(k + 1, P.r):
            for j in range(k + 1, P.s):
                num = add(mul(A[k][k], A[i][j]), shift(mul(A[i][k], A[k][j]), 0, -1))
                A[i][j] = divexact(num, last)
        last = A[k][k]
        rank += 1
    return P.r - rank, valu(gcd(*last.values()), p)


def integral(P, m, p, finite=None):
    A, source, target = P.block(m)
    r = len(target)
    s = len(source)
    # For the unmixed pencils use a digit past the elementary
    # Leibniz bound for any nonzero maximal minor of this block.
    L = finite or int(min(r, s) * log(2 * P.n, p)) + 2
    mod = p**L
    A = [[x % mod for x in row] for row in A]
    total = 0
    rank = 0
    for k in range(min(r, s)):
        best = None
        for i in range(k, r):
            for j in range(k, s):
                x = A[i][j]
                if x:
                    v = valu(x, p)
                    if best is None or v < best[0]:
                        best = (v, i, j)
                        if v == 0:
                            break
            if best and best[0] == 0:
                break
        if best is None:
            break
        order, i, j = best
        power = p**order
        A[k], A[i] = A[i], A[k]
        if j != k:
            for row in A:
                row[j], row[k] = row[k], row[j]
        inv = pow(A[k][k] // power, -1, mod)
        cols = [j for j in range(k + 1, s) if A[k][j]]
        for i in range(k + 1, r):
            if not A[i][k]:
                continue
            coef = (A[i][k] // power) * inv % mod
            for j in cols:
                A[i][j] = (A[i][j] - coef * A[k][j]) % mod
        total += order
        rank += 1
    if finite:
        return 0, total + (r - rank) * L
    return r - rank, total


def mix(S, T, f, p, a, e):
    assert f.be == S.al and f.al == T.al
    M = []
    zero = (0, 0)
    for i, row in enumerate(S.a):
        M.append(
            row
            + [zero] * T.s
            + [(p**a if j == i else 0, 0) for j in range(S.r)]
            + [zero] * T.r
        )
    for i, row in enumerate(T.a):
        M.append(
            [zero] * S.s
            + row
            + [(-c, -d) for c, d in f.a[i]]
            + [(p**e if j == i else 0, 0) for j in range(T.r)]
        )
    return Pencil(S.al + T.al, S.be + T.be + S.al + T.al, M)


def ident(S, T, q=1):
    assert S.al == T.al
    return Pencil(
        T.al, S.al, [[(q * int(i == j), 0) for j in range(S.r)] for i in range(T.r)]
    )


def empty(S, T):
    return Pencil(T.al, S.al, [[(0, 0)] * S.r for _ in range(T.r)])


def samples(rng):
    Z = Pencil([], [], [])
    for S in edgecases():
        for p in (2, 3):
            yield S, Z, empty(S, Z), p, 3, 1
            yield S, S, ident(S, S), p, 2, 3
            yield S, S, ident(S, S, p), p, 5, 3
    # Nonzero homogeneous maps between pencils outside the diagonal case.
    for _ in range(155):
        S = sample(rng, rng.randint(1, 4))
        p = rng.choice([2, 2, 2, 3, 3, 5])
        q = rng.choice([-1, 1, 2, p**2])
        a = rng.randint(1, 6)
        e = rng.randint(1, 5)
        case = rng.randrange(4)
        if case == 0:
            T = sample(rng, rng.randint(1, 4))
            f = empty(S, T)
        elif case == 1:
            # Maps from a free module, with arbitrary homogeneous entries.
            T = sample(rng, rng.randint(1, 4))
            S = Pencil(S.al, [], [[] for _ in S.al])
            f = Pencil(
                T.al,
                S.al,
                [
                    [
                        (
                            rng.randint(-3, 3) if y >= x else 0,
                            rng.randint(-3, 3) if y > x else 0,
                        )
                        for y in S.al
                    ]
                    for x in T.al
                ],
            )
        elif case == 2:
            # A quotient map multiplied by q.
            T = Pencil(
                S.al,
                S.be + (1,),
                [
                    row
                    + [
                        (
                            rng.choice([-1, 0, 1]),
                            rng.choice([-1, 0, 1]) if not sh else 0,
                        )
                    ]
                    for row, sh in zip(S.a, S.al)
                ],
            )
            f = ident(S, T, q)
        else:
            # Reorder and sign-change the generators before multiplying by q.
            ids = list(range(S.r))
            rng.shuffle(ids)
            signs = [rng.choice([-1, 1]) for _ in ids]
            T = Pencil(
                [S.al[j] for j in ids],
                S.be,
                [[(c * x, d * x) for c, d in S.a[j]] for x, j in zip(signs, ids)],
            )
            f = Pencil(
                T.al,
                S.al,
                [
                    [(q * x * int(i == j), 0) for i in range(S.r)]
                    for x, j in zip(signs, ids)
                ],
            )
        yield S, T, f, p, a, e


def check(S, T, f, p, a, e):
    W = mix(S, T, f, p, a, e)
    N = max(S.n, T.n)
    d = N - 1
    rs, ts = generic(S, p)
    rt, tt = generic(T, p)
    rw, lam = generic(W, p)
    assert rw == 0
    star = lam - a * rs - e * rt
    assert 0 <= star <= ts + tt
    assert max(ts, tt) <= N * log(2 * N, p) + 1.0e-7
    ls = []
    es = []
    D = []
    prev = None
    for m in range(2 * N + 5):
        s, st = integral(S, m, p)
        t, tt0 = integral(T, m, p)
        w, l = integral(W, m, p, a + e)
        assert w == 0
        E = l - a * s - e * t
        assert 0 <= E <= st + tt0
        ls.append(l)
        es.append(E)
        assert 0 <= s - m * rs <= N and 0 <= t - m * rt <= N
        assert m * star - E <= (s - m * rs) * ts + (t - m * rt) * tt
        if m:
            assert s - prev[0] <= rs and t - prev[1] <= rt
            deficit = lam - ls[-1] + ls[-2]
            assert deficit >= 0 and (not D or D[-1] >= deficit)
            D.append(deficit)
            # New rank argument, tested in addition to the old estimate.
            if m > W.al.count(0) or m >= sum(W.be) - sum(W.al):
                assert deficit == 0
            if m <= 2 and N <= 3:
                assert l == sum(valu(x, p) for x in diag(W.block(m)[0])[0])
            if m >= N:
                assert s - prev[0] == rs and t - prev[1] == rt
                assert sum(D[d:]) == es[d] - d * star - (E - m * star)
                assert sum(D[d:]) <= 4 * N * N * log(2 * N, p) + 1.0e-7
        prev = (s, t)
    return D, es, star


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without optimization to enable checks")
    cases = list(samples(Random(28671)))
    nonzero = withE = after = 0
    records = 0
    largest = 0
    for index, data in enumerate(cases):
        if "--verbose" in sys.argv:
            print(index, data, flush=True)
        S, T, _, p, a, e = data
        D, ells, ell = check(*data)
        N = max(S.n, T.n)
        nonzero += any(D)
        withE += bool(ell or any(ells))
        after += any(D[N - 1 :])
        records += len(D)
        largest = max(largest, max(D))
    print(
        "mixed cases:",
        len(cases),
        "degrees compared:",
        records,
        "with nonzero D:",
        nonzero,
        "with nonzero E:",
        withE,
        "with D at/after N:",
        after,
        "largest D:",
        largest,
    )

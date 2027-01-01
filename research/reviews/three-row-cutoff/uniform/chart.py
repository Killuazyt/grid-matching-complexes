"""Direct implementation of the edition 17 chart construction.
Polynomials, including Laurent polynomials, are sparse exponent dictionaries.
No symbolic-algebra library is used.
"""

from exact import *
from math import factorial


def mono(x=1, d=0):
    return {d: x} if x else {}


def add(*args):
    a = {}
    for b in args:
        for k, x in b.items():
            a[k] = a.get(k, 0) + x
            if a[k] == 0:
                del a[k]
    return a


def shift(a, k=0, t=1):
    return {j + k: t * x for j, x in a.items()} if t else {}


def flip(a, d):
    return {d - j: x for j, x in a.items()}


def mul(a, b):
    return add(*(shift(a, k, t) for k, t in b.items()))


def multiply(a, b):
    return [
        [add(*(mul(x, y) for x, y in zip(row, col))) for col in zip(*b)] for row in a
    ]


def vec(a, p):
    return [add(*(mul(x, y) for x, y in zip(row, p))) for row in a]


def divmodp(a, b):
    assert b
    p = a.copy()
    q = {}
    while p and max(p) >= max(b):
        k = max(p) - max(b)
        c = Q(p[max(p)], b[max(b)])
        q[k] = c
        p = add(p, shift(b, k, -c))
    return q, p


def integral(a):
    assert all(x.denominator == 1 for x in a.values())
    return {k: int(x) for k, x in a.items()}


def divexact(a, b):
    q, r = divmodp(a, b)
    assert not r
    return integral(q)


def prim(poly):
    den = lcm(*(x.denominator for x in poly.values()))
    g = integral(shift(poly, 0, den))
    c = gcd(*g.values())
    if g[max(g)] < 0:
        c = -c
    return {k: x // c for k, x in g.items()}


def pgcd(a, b):
    while b:
        a, b = b, divmodp(a, b)[1]
        if b:
            b = prim(b)
    return prim(a)


def pdet(A):
    if not A:
        return mono()
    return add(
        *(
            mul(shift(q, 0, (-1) ** j), pdet([row[:j] + row[j + 1 :] for row in A[1:]]))
            for j, q in enumerate(A[0])
            if q
        )
    )


def pmatrix(P, reverse=False):
    A = [[add(mono(c), mono(d, 1)) for c, d in row] for row in P.a]
    if reverse:
        A = [[flip(z, b - a) for z, b in zip(row, P.be)] for row, a in zip(A, P.al)]
    return A


class Chart:
    def __init__(self, P, reverse=False):
        self.A = A = pmatrix(P, reverse)
        r, s, n = P.r, P.s, P.n
        for rho in range(min(r, s), 0, -1):
            minors = []
            for I in combinations(range(r), rho):
                for J in combinations(range(s), rho):
                    m = pdet(sub(A, I, J))
                    if m:
                        minors.append((I, J, m))
            if minors:
                break
        else:
            raise ValueError("zero rank")
        g = {}
        for _, _, m in minors:
            assert max(m) <= n and max(map(abs, m.values())) <= (2 * n) ** n
            g = pgcd(g, m)
        self.g = g
        # The cofactor construction in the text, including all high rows.
        cols = [
            (l, k, shift(m, k))
            for l, (_, _, m) in enumerate(minors)
            for k in range(n + 1)
        ]
        rows = [[z.get(i, 0) for _, _, z in cols] for i in range(max(g) + 1, 2 * n + 1)]
        chosen = [rows[i] for i in rowids(rows)]
        chosen.append([z.get(max(g), 0) for _, _, z in cols])
        js = rowids(list(zip(*chosen)))
        assert len(js) == len(chosen)
        square = sub(chosen, range(len(chosen)), js)
        determinant = det(square)
        coeff = [
            (-1) ** (len(js) - 1 + j)
            * det([row[:j] + row[j + 1 :] for row in square[:-1]])
            for j in range(len(js))
        ]
        R = add(*(shift(cols[j][2], 0, c) for j, c in zip(js, coeff)))
        assert R[max(g)] == determinant
        d = divexact(R, g)
        assert set(d) == {0}
        sign = 1 if d[0] > 0 else -1
        D = self.D = abs(d[0])
        assert 1 <= D <= factorial(2 * n + 1) * ((2 * n) ** n) ** (2 * n + 1)
        assert abs(determinant) == D * g[max(g)]
        # Assemble the adjugate generalized inverse.
        U = [[{} for _ in range(r)] for _ in range(s)]
        for j, c in zip(js, coeff):
            if not c:
                continue
            l, k, _ = cols[j]
            I, J, m = minors[l]
            for a, i in enumerate(I):
                for b, t in enumerate(J):
                    subdet = pdet(sub(A, I[:a] + I[a + 1 :], J[:b] + J[b + 1 :]))
                    U[t][i] = add(U[t][i], shift(subdet, k, c * sign * (-1) ** (a + b)))
        self.U = U
        UA = multiply(U, A)
        assert multiply(A, UA) == [[mul(shift(g, 0, D), z) for z in row] for row in A]
        V = [[divexact(z, g) for z in row] for row in UA]
        self.K = K = [
            [add(mono(D if i == j else 0), shift(z, 0, -1)) for j, z in enumerate(row)]
            for i, row in enumerate(V)
        ]
        assert all(not z for row in multiply(A, K) for z in row)
        self.k = max((max(z) for row in K for z in row if z), default=-1)
        assert self.k <= 2 * n

    def lift(self, y):
        L = [divexact(p, self.g) for p in vec(self.U, y)]
        assert vec(self.A, L) == [shift(z, 0, self.D) for z in y]
        return L


def checkglue(P, m, left, right):
    A = left.A
    D = left.D
    E = right.D
    assert m >= 2 * P.n
    B, source, target = P.block(m)
    ds, V = diag(B, len(source), True)
    count = negative = excess = 0
    for j, q in enumerate(ds):
        if q == 1:
            continue
        count += 1
        x = [{} for _ in range(P.s)]
        for row, (t, k) in zip(V, source):
            if row[j]:
                x[t][k] = Q(row[j], q)
        y = [integral(p) for p in vec(A, x)]
        assert all(not z or (min(z) >= 0 and max(z) <= m - a) for z, a in zip(y, P.al))
        x0 = left.lift(y)
        x1 = [
            flip(z, m - b)
            for z, b in zip(right.lift([flip(z, m - a) for z, a in zip(y, P.al)]), P.be)
        ]
        assert vec(A, x1) == [shift(z, 0, E) for z in y]
        assert all(not z or max(z) <= m - b for z, b in zip(x1, P.be))
        negative += any(z and min(z) < 0 for z in x1)
        excess += any(z and max(z) > m - b for z, b in zip(x0, P.be))
        w = [add(shift(z, 0, E), shift(t, 0, -D)) for z, t in zip(x0, x1)]
        wp = [{k: t for k, t in z.items() if k >= 0} for z in w]
        wm = [{k: t for k, t in z.items() if k < 0} for z in w]
        L = [
            add(shift(z, 0, D * E), shift(t, 0, -1))
            for z, t in zip(x0, vec(left.K, wp))
        ]
        R = [add(shift(z, 0, D * D), t) for z, t in zip(x1, vec(left.K, wm))]
        assert L == R
        assert all(not z or min(z) >= 0 and max(z) <= m - b for z, b in zip(L, P.be))
        assert vec(A, L) == [shift(z, 0, D * D * E) for z in y]
        assert D * D * E % q == 0
    return count, negative, excess


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without optimization to enable checks")
    rng = Random(18423)
    totals = [0] * 3
    nonsquare = 0
    active = 0
    values = 0
    diff = 0
    mixed = 0
    ex = list(edgecases()) + [sample(rng, rng.randrange(2, 6)) for _ in range(260)]
    import sys

    for sequence, P in enumerate(ex):
        if "--verbose" in sys.argv:
            print(sequence, P, flush=True)
        try:
            left = Chart(P)
        except ValueError:
            continue
        right = Chart(P, True)
        values += 1
        diff += left.D != right.D
        nonsquare += P.r != P.s
        mixed += len(set(P.al)) > 1 or len(set(P.be)) > 1
        for m in (2 * P.n, 2 * P.n + 1, 2 * P.n + 3):
            r = checkglue(P, m, left, right)
            totals = [a + b for a, b in zip(totals, r)]
            active += bool(r[0])
    print(
        "nonzero pencils:",
        values,
        "rectangular:",
        nonsquare,
        "mixed shifts:",
        mixed,
        "different chart integers:",
        diff,
    )
    print(
        "nontrivial torsion blocks:",
        active,
        "torsion generators:",
        totals[0],
        "negative infinity-chart tails:",
        totals[1],
        "overdegree polynomial lifts:",
        totals[2],
    )

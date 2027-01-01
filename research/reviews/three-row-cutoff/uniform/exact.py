"""Local exact arithmetic for the referee tests. Standard library only, Python >=3.9."""

from fractions import Fraction as Q
from math import gcd, lcm, prod
from itertools import combinations, permutations
from random import Random
from collections import namedtuple


def eye(n):
    return [[int(i == j) for j in range(n)] for i in range(n)]


def diag(A, n=None, right=False):
    """Unimodular row/column diagonalization, no ordered divisibility required.
    Return nonzero absolute pivots and optional right basis change V.
    The last columns of V are a genuine integral kernel basis.
    """
    a = [list(row) for row in A]
    r = len(a)
    if n is None:
        n = len(a[0]) if r else 0
    assert all(len(row) == n for row in a)
    v = eye(n) if right else []
    ds = []
    for k in range(min(r, n)):
        loc = next(
            ((i, j) for i in range(k, r) for j in range(k, n) if abs(a[i][j]) == 1),
            None,
        )
        if loc is None:
            loc = min(
                ((i, j) for i in range(k, r) for j in range(k, n) if a[i][j]),
                key=lambda t: abs(a[t[0]][t[1]]),
                default=None,
            )
        if loc is None:
            break
        i, j = loc
        if i != k:
            a[i], a[k] = a[k], a[i]
        if j != k:
            for row in a + v:
                row[j], row[k] = row[k], row[j]
        while True:
            for i in range(k + 1, r):
                if not a[i][k]:
                    continue
                q, rem = divmod(a[i][k], a[k][k])
                if q:
                    for j in range(k, n):
                        a[i][j] -= q * a[k][j]
                if rem:
                    a[i], a[k] = a[k], a[i]
                    break
            else:
                for j in range(k + 1, n):
                    if not a[k][j]:
                        continue
                    q, rem = divmod(a[k][j], a[k][k])
                    if q:
                        for row in a + v:
                            row[j] -= q * row[k]
                    if rem:
                        for row in a + v:
                            row[j], row[k] = row[k], row[j]
                        break
                else:
                    break
        ds.append(abs(a[k][k]))
    return ds, v


def det(a):
    """Bareiss determinant."""
    n = len(a)
    if not n:
        return 1
    assert all(len(row) == n for row in a)
    a = [list(row) for row in a]
    prev = 1
    sign = 1
    for k in range(n - 1):
        p = next((i for i in range(k, n) if a[i][k]), None)
        if p is None:
            return 0
        if p != k:
            a[k], a[p] = a[p], a[k]
            sign = -sign
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                a[i][j], rem = divmod(a[i][j] * a[k][k] - a[i][k] * a[k][j], prev)
                assert not rem
        prev = a[k][k]
    return sign * a[-1][-1]


def rowids(A):
    """Indices of independent rows, with integral fraction-free reduction."""
    pivots = {}
    result = []
    for i, line in enumerate(A):
        row = list(line)
        for k, r in pivots.items():
            if row[k]:
                row = [r[k] * x - row[k] * y for x, y in zip(row, r)]
                c = gcd(*row)
                if c > 1:
                    row = [x // c for x in row]
        j = next((j for j, x in enumerate(row) if x), None)
        if j is not None:
            pivots[j] = row
            result.append(i)
    return result


def sub(A, I, J):
    return [[A[i][j] for j in J] for i in I]


def valu(x, p):
    assert x
    e = 0
    while x % p == 0:
        e += 1
        x //= p
    return e


def coords(shifts, m):
    return [(j, k) for j, sh in enumerate(shifts) for k in range(m - sh + 1)]


class Pencil:
    """The i,j entry represents c*v^(beta-alpha) + d*u when linear, c otherwise."""

    def __init__(self, al, be, entries):
        self.al = tuple(al)
        self.be = tuple(be)
        self.a = entries
        self.r = len(al)
        self.s = len(be)
        self.n = max(self.r, self.s, 1)
        assert len(entries) == self.r
        for i, row in enumerate(entries):
            assert len(row) == self.s
            for j, (c, d) in enumerate(row):
                shift = be[j] - al[i]
                assert shift >= 0 or not c
                assert shift == 1 or not d

    def __repr__(self):
        return f"Pencil({self.al}, {self.be}, {self.a})"

    def block(self, m):
        source = coords(self.be, m)
        target = coords(self.al, m)
        M = [[0] * len(source) for _ in target]
        ids = {row: i for i, row in enumerate(target)}
        for j0, (j, k) in enumerate(source):
            for i, row in enumerate(self.a):
                c, d = row[j]
                if c:
                    M[ids[i, k]][j0] = c
                if d:
                    M[ids[i, k + 1]][j0] = d
        return M, source, target

    def at(self, z):
        return [[c + d * z for c, d in row] for row in self.a]


def sample(rng, n=None):
    n = rng.randrange(1, 6) if n is None else n
    r, s = (n, rng.randint(1, n)) if rng.randrange(2) else (rng.randint(1, n), n)
    al = [0] * r if rng.randrange(2) else [rng.randrange(2) for _ in range(r)]
    be = [1] * s if rng.randrange(2) else [rng.randrange(2) for _ in range(s)]
    choices = [-1, 1] if rng.randrange(3) == 0 else [-1, 0, 1]
    e = [
        [
            (rng.choice(choices) if b >= a else 0, rng.choice(choices) if b > a else 0)
            for b in be
        ]
        for a in al
    ]
    return Pencil(al, be, e)


def difference(P, z):
    """Discrete characteristic rank test. For a scalar integer z only."""
    A = P.at(z)
    return len(rowids(A))


def bigminor(P):
    """Pick a generically maximal minor by N+1 evaluations.
    Compute its content exactly via Leibniz expansion."""
    I = J = ()
    for z in range(P.n + 1):
        A = P.at(z)
        rows = rowids(A)
        if len(rows) > len(I):
            I = rows
            J = rowids(list(zip(*(A[i] for i in I))))
    if not I:
        return (), (), [1], 1
    poly = [0] * (len(I) + 1)
    for sigma in permutations(range(len(I))):
        sign = (-1) ** sum(x > y for j, x in enumerate(sigma) for y in sigma[j + 1 :])
        q = [sign]
        for i, j in enumerate(sigma):
            c, d = P.a[I[i]][J[j]]
            q = [c * x + d * y for x, y in zip(q + [0], [0] + q)]
        poly = [x + y for x, y in zip(poly, q)]
    h = gcd(*poly)
    assert h > 0
    return I, J, poly, h


def firstminor(P, d=None):
    """Lift the initial kernels and realize the claimed product as one minor."""
    if d is None:
        d = P.n - 1
    piv = []
    es = []
    lifts = []
    exps = []
    for m in range(d + 1):
        B, source, target = P.block(m)
        ds, V = diag(B, len(source), right=True)
        exps.append(lcm(*ds))
        kernel = [row[len(ds) :] for row in V]
        zero = [i for i, (j, k) in enumerate(source) if not k]
        L = [kernel[i] for i in zero]
        r = len(source) - len(ds)
        code, U = diag(L, r, right=True)
        # V_free times U gives lifts of an honest lattice basis of L.
        lifted = [
            [sum(row[t] * U[t][j] for t in range(r)) for j in range(len(code))]
            for row in kernel
        ]
        img = [lifted[i] for i in zero]
        I = rowids(img)
        assert len(I) == len(code)
        e = abs(det([img[i] for i in I]))
        es.append(e)
        assert e and e % prod(code) == 0
        piv.extend((source[zero[i]][0], d - m) for i in I)
        for col in zip(*lifted):
            lifts.append({(j, k + d - m): x for (j, k), x in zip(source, col) if x})
    rows = rowids(B)
    assert len(rows) == len(ds)
    idx = {v: i for i, v in enumerate(source)}
    assert len(set(piv)) == len(piv) == len(source) - len(rows)
    for z in lifts:
        assert all(sum(row[idx[key]] * v for key, v in z.items()) == 0 for row in B)
    assert abs(det([[v.get(key, 0) for v in lifts] for key in piv])) == prod(es)
    D = abs(det(sub(B, rows, [j for j, v in enumerate(source) if v not in piv])))
    index = prod(diag([B[i] for i in rows], len(source))[0])
    assert D > 0 and D == index * prod(es)
    assert index % prod(ds) == 0
    assert all(D % e == 0 for e in exps)
    assert D <= (2 * P.n) ** ((d + 1) * P.n)
    return D, es, exps


def edgecases():
    z = (0, 0)
    v = (1, 0)
    u = (0, 1)
    w = (1, 1)
    q = (1, -1)
    b = (-1, 0)
    yield Pencil([], [], [])
    yield Pencil([], [1], [])
    yield Pencil([0], [], [[]])
    yield Pencil([1], [0], [[z]])
    yield Pencil([0], [0], [[v]])
    yield Pencil([0], [1], [[u]])
    yield Pencil([0, 0], [0, 0, 1, 1], [[v, v, u, v], [v, b, z, z]])
    yield Pencil([0, 0], [1, 1], [[w, q], [q, w]])
    yield Pencil([0, 0], [1, 1, 1], [[w, q, z], [q, w, u]])
    yield Pencil([0, 0], [1, 1, 1], [[v, u, z], [z, v, u]])
    yield Pencil([0, 0, 1], [1, 1, 1], [[w, q, q], [q, w, q], [v, v, b]])
    yield Pencil([0, 0], [1, 1, 1, 1], [[w, q, u, v], [q, w, u, v]])


def hadamard(r):
    assert r >= 2 and r & (r - 1) == 0
    H = [[(-1) ** (bin(i & j).count("1")) for j in range(r)] for i in range(r)]
    M = [[(0, 0)] * (3 * r + 1) for _ in range(3 * r)]
    for i in range(r):
        M[2 * r + i][i] = (1, 0)
        M[r + i][r + i] = (1, 0)
        for j in range(r):
            M[r + j - 1 if j else 0][i] = (-H[i][j], 0)
            M[2 * r + j][r + i] = (-H[j][i], 0)
        M[i][2 * r + i] = (0, 1)
        if i + 1 < r:
            M[i + 1][2 * r + i] = (-1, 0)
    M[0][3 * r] = (0, 1)
    M[2 * r - 1][3 * r] = (-1, 0)
    return Pencil([0] * (3 * r), [0] * (2 * r) + [1] * (r + 1), M)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without optimization to enable checks")
    for P in edgecases():
        D, es, exp = firstminor(P)
        I, J, poly, h = bigminor(P)
        ext = [lcm(*diag(P.block(m)[0])[0]) for m in range(P.n, 2 * P.n + 2)]
        print("N", P.n, "D", D, "h", h, "pivots", es, "early", exp, "late", ext)
        assert all(D * h % e == 0 for e in ext)
    for r in (2, 4, 8):
        P = hadamard(r)
        M, src, tgt = P.block(r)
        e = lcm(*diag(M)[0])
        print("Hadamard", r, "exp", e, "predicted", r ** (r * r))
        assert e == r ** (r * r)

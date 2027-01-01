"""Test the common minor, integral decomposition, and generic unit-minor argument."""

from exact import *
from chart import pdet, pmatrix
from interpolate import generic
import sys


def canonical(ds):
    """Invariant factors of a direct sum of cyclic groups."""
    a = [x for x in ds if x > 1]
    for i in range(len(a)):
        for j in range(i + 1, len(a)):
            g = gcd(a[i], a[j])
            a[j] = a[i] * a[j] // g
            a[i] = g
    assert all(b % a0 == 0 for a0, b in zip(a, a[1:]))
    return [x for x in a if x != 1]


def profile(P, m):
    B, source, target = P.block(m)
    ds = diag(B, len(source))[0]
    return len(target) - len(ds), canonical(ds)


def check(P):
    r = P.r
    s = P.s
    n = P.n
    c = sum(P.be)
    d = max(1, c)
    I, J, poly, h = bigminor(P)
    rho = len(I)
    D, es, early = firstminor(P)
    D0, es0, early0 = firstminor(P, d)
    assert D * h <= (2 * n) ** (n * (n + 1)) and D0 <= (2 * n) ** (n * (n + 1))
    prev = None
    start = None
    step = None
    profiles = []
    for m in range(2 * n + 4):
        free, ds = profile(P, m)
        exp = lcm(*ds)
        assert D0 % exp == 0 and D * h % exp == 0
        profiles.append((free, ds))
        if m >= d:
            earlier, group = profiles[m - 1]
            assert free - earlier == r - rho
            if m > d:
                base, step = profiles[d - 1], profiles[d]
                assert canonical(ds + base[1]) == canonical(group + step[1])
            assert prod(ds) % prod(group) == 0
            assert h % (prod(ds) // prod(group)) == 0
    return (
        len(profiles),
        int(any(z[1] for z in profiles)),
        int(any(t > 1 for t in es)),
        int(any(t > 1 for t in es0)),
    )


def testunit(P, k, p):
    # Compute a basis of the integral kernel at degree k, evaluate each vector
    # with the indeterminate Z, and find its rank modulo p over F_p(Z).
    # A nonvanishing maximal minor certifies the direct summand.
    B, source, target = P.block(k)
    ds, V = diag(B, len(source), True)
    cols = len(source) - len(ds)
    s = P.s
    rho = len(bigminor(P)[0])
    r = s - rho
    if r == 0:
        return
    assert cols >= r
    A = [[{} for j in range(cols)] for i in range(s)]
    for row, (j, u) in zip(V, source):
        for t, c in enumerate(row[len(ds) :]):
            if c % p:
                A[j][t][u] = c % p
    # Fraction-free elimination over F_p(Z); scale by a nonzero polynomial.
    from chart import add, shift, mul

    for i in range(r):
        loc = next(
            ((j, t) for j in range(i, s) for t in range(i, cols) if A[j][t]), None
        )
        assert loc is not None
        j, t = loc
        A[i], A[j] = A[j], A[i]
        for row in A:
            row[t], row[i] = row[i], row[t]
        for j in range(i + 1, s):
            if not A[j][i]:
                continue
            for t in range(i + 1, cols):
                b = add(mul(A[i][i], A[j][t]), shift(mul(A[i][t], A[j][i]), 0, -1))
                A[j][t] = {q: x % p for q, x in b.items() if x % p}


def blocks():
    # Exhaust all 2 x 2 linear signed-unit pencils, avoiding permutation
    # orbits only in the general-purpose randomized suite below.
    from itertools import product

    for row in product(list(product((-1, 0, 1), repeat=2)), repeat=4):
        yield Pencil((0, 0), (1, 1), [list(row[:2]), list(row[2:])])


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without optimization to enable checks")
    rng = Random(44138)
    ex = list(edgecases()) + [sample(rng, rng.randint(1, 5)) for _ in range(560)]
    if "--exhaust" in sys.argv:
        ex.extend(blocks())
    counts = [0] * 4
    unit = 0
    for i, P in enumerate(ex):
        if "--verbose" in sys.argv:
            print(i, P, flush=True)
        counts = [a + b for a, b in zip(counts, check(P))]
        if i < 240:
            for p in (2, 3, 5):
                for k in (P.n, P.n + 1):
                    testunit(P, k, p)
                    unit += 1
    print(
        "pencils:",
        len(ex),
        "blocks:",
        counts[0],
        "with torsion:",
        counts[1],
        "nontrivial projection factors (N-1 / c):",
        counts[2],
        counts[3],
        "generic kernel checks:",
        unit,
    )

"""Independent finite checks of the integral-kernel argument.

Python 3.9+, no package dependencies. Matrices are tuples of rows.
A complex is (ranks, differentials). Use degree i at position i.
Every homology length of a group of pairs is obtained by enumeration.
"""

from itertools import product
from math import gcd

if not __debug__:
    raise RuntimeError("Run without optimization to enable checks")


def power_log(order, prime):
    exp = 0
    while order > 1:
        assert order % prime == 0
        order //= prime
        exp += 1
    return exp


def apply(matrix, vector, modulus):
    return tuple(
        sum(entry * value for entry, value in zip(row, vector)) % modulus
        for row in matrix
    )


def tuples(rank, modulus):
    return product(range(modulus), repeat=rank)


def homology(lengths, images):
    outgoing = images + [0]
    return tuple(v - outgoing[i] - outgoing[i + 1] for i, v in enumerate(lengths))


def reduced_lengths(complex_, exponent, p):
    ranks, diff = complex_
    mod = p**exponent
    im = [0] + [
        power_log(len({apply(diff[i], v, mod) for v in tuples(ranks[i], mod)}), p)
        for i in range(1, len(ranks))
    ]
    return homology([exponent * r for r in ranks], im)


def pairs_lengths(S, T, f, a, e, p):
    global elements
    rs, ds = S
    rt, dt = T
    m, n, l = p**a, p**e, p ** (a + e)
    chain, image = [], []
    for i in range(len(rs)):
        pairs, im = set(), set()
        for s in tuples(rs[i], m):
            base = apply(f[i], s, m)
            for t in tuples(rt[i], n):
                z = tuple(u + m * v for u, v in zip(base, t))
                pairs.add((s, z))
                if i > 0:
                    x, y = apply(ds[i], s, m), apply(dt[i], z, l)
                    assert apply(f[i - 1], x, m) == tuple(u % m for u in y)
                    im.add((x, y))
                    if i > 1:
                        assert not any(apply(ds[i - 1], x, m))
                        assert not any(apply(dt[i - 1], y, l))
        elements += len(pairs)
        chain.append(power_log(len(pairs), p))
        image.append(power_log(len(im), p))
        assert chain[-1] == a * rs[i] + e * rt[i]
    return homology(chain, image)


def recover(S, T, f, exps, a, e, p):
    y = pairs_lengths(S, T, f, a, e, p)
    s = reduced_lengths(S, a, p)
    t = reduced_lengths(T, e, p)
    j = 0
    answer = []
    for i, (x, u, v) in enumerate(zip(y, s, t)):
        j = u + v - x - j
        assert 0 <= j <= min(exps[i], a)
        answer.append(min(exps[i], a) - j)
    assert j == 0
    return tuple(answer)


def cases(p, g, h, k, unit):
    # A: multiplication by P = p^g, from degree one to zero.
    # C: multiplication by R = p^h, from degree two to one.
    # The off-diagonal map of B is (b, -b R/P).
    P, R, b = p**g, p**h, unit * p**k
    assert (b * R) % P == 0
    c = -(b * R // P)
    A = ((1, 1, 0), ((), ((P,),), ((),)))
    B = ((1, 2, 1), ((), ((P, b),), ((c,), (R,))))
    C = ((0, 1, 1), ((), (), ((R,),)))
    suspension = ((0, 1, 1), ((), (), ((-P,),)))
    incl = (((1,),), ((1,), (0,)), ((),))
    proj = ((), ((0, 1),), ((1,),))
    delta = ((), ((b,),), ((c,),))
    # The primitive generator of ker d1(B) is (-b, P) / gcd(P, b).
    # Its index under d2(B) gives the order of H1(B).
    d = power_log(gcd(P, b), p)
    r = h + d - g
    assert r >= 0
    yield A, B, incl, (g, 0, 0), (g - d, 0, 0)
    yield B, C, proj, (d, r, 0), (d, 0, 0)
    yield C, suspension, delta, (0, h, 0), (0, r, 0)


elements = 0
checks = 0
arrows = 0
for p, max_e in [(2, 4), (3, 3), (5, 2)]:
    for g, h in product(range(0, max_e + 1), repeat=2):
        e = max(g, h)
        if not e:
            continue
        for k in range(max(0, g - h), g + 1):
            for unit in [1, -1]:
                for S, T, f, src, expected in cases(p, g, h, k, unit):
                    arrows += 1
                    values = [(0, 0, 0)]
                    for a in range(1, e + 1):
                        got = recover(S, T, f, src, a, e, p)
                        assert got == tuple(min(a, exp) for exp in expected)
                        values.append(got)
                        checks += 1
                    values.append(values[-1])
                    for a in range(1, e + 1):
                        exact = [
                            2 * values[a][i] - values[a - 1][i] - values[a + 1][i]
                            for i in range(3)
                        ]
                        assert exact == [int(exp == a) for exp in expected]
print("Chain maps tested", arrows)
print("Pullbacks with the correct exponent", checks)
print("Individual pairs enumerated", elements)

# Negative control. The reduction of the integral kernel need not be the
# kernel of the map on coefficient homology.
A, B, incl, _, expected = next(cases(2, 3, 3, 1, 1))
assert expected[0] == 2
assert reduced_lengths(A, 1, 2)[0] == reduced_lengths(B, 1, 2)[0] == 1
assert incl[0] == ((1,),)
print(
    "Negative control passed. Mod-2 H0 map injective, integral kernel cyclic of order 4."
)

# Negative control. A target exponent smaller than the true exponent
# need not detect even the subgroup killed by p.
S = ((1, 1, 0), ((), ((4,),), ((),)))
f = (((1,),), ((1,),), ())
assert recover(S, S, f, (2, 0, 0), 1, 1, 2)[0] == 1
assert recover(S, S, f, (2, 0, 0), 1, 2, 2)[0] == 0
print(
    "Negative control passed. Taking e=1 instead of e=2 fails for the identity on Z/4."
)

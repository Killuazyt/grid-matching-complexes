"""Exact certificates for research/proofs/sign-runs.md. Standard library only."""

from fractions import Fraction as F
from math import gcd


def mv(v):
    """Column transfer on all eight masks. Keep both reflected entries."""
    return tuple(
        sum((-1) ** (1 + bin(t).count("1")) * v[s]
            * (1 - int((s | t) & 3 == 0) - int((s | t) & 6 == 0))
            for s in range(8) if not s & t)
        for t in range(8)
    )


def check_recurrence():
    # P, Q in ascending order. Annihilate the initial vector, hence its orbit.
    v = [(1,) + (0,) * 7]
    for _ in range(60):
        v.append(mv(v[-1]))
    assert all(sum(p * w[i] for p, w in zip(P, v)) == 0 for i in range(8))
    a = [w[0] for w in v]
    assert a[:6] == [1, 1, 2, 5, 9, 16]
    # Coefficients of the numerator at x=1/z, from the first six values.
    assert [sum(P[6-j] * a[i-j] for j in range(i+1))
            for i in range(6)] == Q[::-1]
    assert sum(P[i] * a[i-1] for i in range(1, 7)) == 0  # a[-1] extended
    assert [x % 18 for x in a[:6]] == [x % 18 for x in a[48:54]]
    assert [i for i in range(48) if a[i] % 18 == 0] == [11, 47]
    assert a[11] == 432
    assert [a[i+12]-a[i] for i in range(6)] == [672, 992, 1344, 1600, 1360, -336]
    assert [x > 0 for x in a[:39]] == [True]*17 + [False]*21 + [True]
    assert a[38] == 192567874
    r = [-1] + [0]*11 + [1]
    while len(r) > 6:
        top = r.pop()
        for j in range(6):
            r[-6+j] -= P[j] * top
    assert r == [4*x for x in (-19, -47, -99, -13, -7, 35)]


def derivative(f):
    return [j*f[j] for j in range(1, len(f))]


def bound(f):
    return sum(abs(t)*2**j for j, t in enumerate(f))


def norm(f, x, y):
    """Return |f(x+iy)|^2 without machine complex arithmetic."""
    a, b = 0, 0
    for c in reversed(f):
        a, b = a*x - b*y + c, a*y + b*x
    return a*a + b*b


def check_disks():
    centers = [(1767326, 269470), (-515014, 1111218), (-252311, 380688)]
    rad = F(1, 100000)
    assert bound(derivative(derivative(P))) == 832
    assert bound(derivative(Q)) == 117
    assert rad + 416*rad**2 < 3*rad
    points = [(F(u, 10**6), F(v*s, 10**6)) for u, v in centers for s in (1, -1)]
    for i, (x, y) in enumerate(points):
        assert x*x+y*y < (2-rad)**2
        assert all((x-u)**2+(y-v)**2 > 4*rad**2 for u, v in points[:i])
        assert norm(P, x, y) < rad**2
        lo, hi, q = [(14, 16, 7), (16, 18, 2), (3, 4, 0)][i//2]
        assert lo**2 < norm(derivative(P), x, y) < hi**2
        assert q**2 < norm(Q, x, y) < (q+1)**2
        if i < 2:
            assert x*x+y*y > (F("1.78")+rad)**2
            assert (q-117*rad)/(hi+832*rad) > F("0.4")
        else:
            assert x*x+y*y < (F("1.23")-rad)**2
            assert (q+1+117*rad)/(lo-832*rad) < F("0.4")
    assert 2*F(123, 178)**20 < F("0.003")
    x, y = points[0]
    a, b = (y-rad)/(x+rad), (y+rad)/(x-rad)
    t, u = F("0.15128"), F("0.15134")
    assert t < a-a**3/3 and b-b**3/3+b**5/5 < u
    pi_lo, pi_hi = F("3.1415"), F("3.1416")
    assert F("20.74") < pi_lo/u and pi_hi/t < F("20.79")
    eps = F("0.004")
    assert eps-eps**3/6 > F("0.003")
    assert 20*u < pi_lo-2*eps and pi_hi+2*eps < 21*t
    assert [(h, k) for k in range(1, 113) for h in range(1, 6)
            if 2074*h < 100*k < 2079*h] == [(4, 83)]
    assert sum(gcd(j, 83) == 1 for j in range(83)) == 82


P = [1, 2, 4, -2, 0, -2, 1]
Q = [0, 1, -1, 0, -1, 1]

if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Please enable Python assertions.")
    check_recurrence()
    check_disks()
    print("Signed transfer, residues, dyadic lift, six disks and angular bounds verified.")

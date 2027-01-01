#!/usr/bin/env python3
"""Alternative positive expansion using D = (1-x)-x^3.

Run without -O, from any directory. This implements the second formula
of ../../proofs/finite-multiplicities.md. The independent reviewer's
fourfold sum, transition paths and rational polynomials are in verify.py.
"""
import sys
from functools import lru_cache
from math import comb

import verify


def triples(eta):
    if eta == 0:
        return [(0, 0, 1)]
    factors = [(0, 2, 1), (4, 1, 3), (6, 0, 1), (7, 0, 1), (8, 0, 2)]
    return [(a + shift, e, w) for shift in (0, 2) for a, e, w in factors]


@lru_cache(None)
def tail(n, f, g, h):
    """Coefficient in ((1-x)^f (1-x^3)^g D^h)^(-1)."""
    assert f >= 0 and g > 0 and h > 0
    if n < 0:
        return 0
    ans = 0
    for u in range(n // 3 + 1):
        s = 0
        for v in range((n - 3*u) // 3 + 1):
            m = n - 3*u - 3*v
            s += comb(g + v - 1, v) * comb(f + h + u + m - 1, m)
        ans += comb(h + u - 1, u) * s
    return ans


@lru_cache(None)
def numerator(n, j, eta, p, e):
    """Include the (1+x)^(2j+p) factor in each term."""
    f = 2*j + p + 2*eta - e
    g = f + e
    h = j + eta
    return sum(comb(2*j + p, i) * tail(n - i, f, g, h)
               for i in range(min(2*j + p, n) + 1))


def finite(n, j, eta):
    if min(n, j) < 0:
        return 0
    if j + eta == 0:
        return int(n == 0)
    return sum(w * 2**(j+p) * comb(j, p)
               * numerator(n - 10*j - 2*p - a, j, eta, p, e)
               for a, e, w in triples(eta)
               for p in range(min(j, (n - 10*j - a) // 2) + 1))


def test(limit):
    if limit < 0:
        raise ValueError("Use a nonnegative length limit")
    for j, d, b in verify.rational(limit):
        for n in range(limit + 1):
            for eta, expected in enumerate((d, b)):
                x = finite(n, j, eta)
                y = verify.finite(n, j, eta)
                assert x == y == expected[n], (n, j, eta, x, y, expected[n])
        tail.cache_clear()
        numerator.cache_clear()
    print(f"Two positive sums and the printed polynomials agree through n={limit}.")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Checks must be enabled")
    test(int(sys.argv[1]) if len(sys.argv) > 1 else 120)

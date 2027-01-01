#!/usr/bin/env python3
"""Exact checks for the finite multiplicity sums. Python 3.8+, standard library.

Run 'python3 verify.py' or 'python3 verify.py 100' for a different cutoff.
The cutoff is a grid length. Both rank and return arrays include length zero.
"""
import sys
from collections import defaultdict
from functools import lru_cache
from math import comb


@lru_cache(None)
def rising(a, k):
    """The coefficient of z^k in (1-z)^(-a), including a=0."""
    assert min(a, k) >= 0
    return comb(a + k - 1, k) if a else int(k == 0)


@lru_cache(None)
def inner_sum(r, h, m):
    """The two innermost sums, with remaining length r."""
    total = 0
    for u in range(min(h, r) + 1):
        inner = sum(rising(m, v) * rising(m, r - u - 3*v)
                    for v in range((r - u)//3 + 1))
        total += comb(h, u) * inner
    return total


@lru_cache(None)
def kernel(r, j, h, q, c):
    """The fourfold sum T_{j;h,q,c}(r)."""
    total = 0
    for i in range(min(j, r//2) + 1):
        scale = comb(j, i) * 2**i
        for k in range((r - 2*i)//4 + 1):
            m = 3*j + q + c + i + k
            total += (scale * rising(j + c, k)
                      * inner_sum(r - 2*i - 4*k, 2*j + i + h, m))
    return total


def finite(n, j, epsilon):
    """Evaluate d (epsilon zero) or b (epsilon one) by the finite sum."""
    assert epsilon in (0, 1)
    if n < 0 or j < 0:
        return 0
    r = n - 10*j
    if epsilon == 0:
        return 2**j * kernel(r, j, 0, 0, 0)
    return 2**j * sum(kernel(r-e, j, 0, 1, 0)
                      + 2*kernel(r-e-3, j, 1, 1, 1)
                      + 2*kernel(r-e-6, j, 1, 2, 1)
                      for e in (0, 2))


def mul(*factors):
    """Product of polynomials in ascending coefficient order."""
    out = [1]
    for a in factors:
        tmp = [0]*(len(out) + len(a) - 1)
        for i, x in enumerate(out):
            for k, y in enumerate(a):
                tmp[i + k] += x*y
        out = tmp
    return out


# These polynomials use the original coefficients in the theorem.
L = [1, -1, 0, -1, 1]
P = mul(L, [1, 0, 1], [1, -2, 1, 0, 3, -3, 1, 1, 2])
Q = mul(L, L, L, [1, -1, 0, -1])
S = [1, 1, 1, 4, 5, 3, 1]  # R/(2 x^10)
R = [0]*10 + [2*x for x in S]


def divide(num, den, limit):
    assert den[0] == 1
    out = []
    for n in range(limit + 1):
        val = num[n] if n < len(num) else 0
        out.append(val - sum(den[k] * out[n-k]
                             for k in range(1, min(len(den), n+1))))
    return out


def rational(limit):
    """Direct expansion of R^j / Q^j and P R^j / Q^(j+1)."""
    num, den = [1], [1]
    for j in range(limit//10 + 2):
        d = divide(num, den, limit)
        den = mul(den, Q)
        b = divide(mul(num, P), den, limit)
        yield j, d, b
        num = mul(num, R)


def transitions(name, k):
    """Target, target index, shift, multiplicity. Mirrors are identified."""
    if name == 'J7':
        yield 'A', 0, 0, 1
    elif name in ('A', 'B'):
        yield name, k+1, 1, 1
        yield ('J3' if name == 'A' else 'C'), 0, 2, 2*((2*k + 2)//3)
    elif name == 'C':
        yield 'C', k+1, 1, 1
        yield 'J7', 0, 2, (2*k)//3
    elif name == 'J3':
        yield 'D', 0, 0, 1
        yield 'J3', 0, 1, 1
    elif name == 'D':
        yield 'E', 0, 2, 1
    elif name == 'E':
        yield 'G', 0, 0, 1
        yield 'J3', 0, 1, 1
    else:
        assert name == 'G'
        yield 'B', 0, 1, 1
        yield 'C', 0, 2, 1


def walks(limit):
    """Count paths using the displayed transitions, without P,Q,R."""
    current = {('J7', 0, 0, 0): 1}
    d, b = defaultdict(int), defaultdict(int)
    for n in range(limit + 1):
        nxt = defaultdict(int)
        for (name, k, shift, visits), count in current.items():
            if name == 'J7':
                d[n, visits] += count
            if name not in ('C', 'D'):
                degree = int(name in ('A', 'B', 'G'))
                rank = 1 + ((2*k + 2)//3 if name in ('A', 'B') else 0)
                j = shift + degree - n
                assert j == visits and 0 <= j <= n//10
                b[n, j] += count * rank
            for target, index, delta, weight in transitions(name, k):
                if weight:
                    key = (target, index, shift + delta, visits + int(target == 'J7'))
                    nxt[key] += weight * count
        current = nxt
    return d, b


def newton_rows(epsilon):
    """Expansion in binom(j,k) for excess length 0 through 9."""
    increment = divide(S, Q, 9)
    increment[0] -= 1
    init = divide(P, Q, 9) if epsilon else [1] + [0]*9
    columns = [init]
    for _ in range(9):
        columns.append(mul(columns[-1], increment)[:10])
    return [[columns[k][r] for k in range(r+1)] for r in range(10)]


def main(limit):
    if limit < 0:
        raise ValueError("The length cutoff must be nonnegative")
    direct = walks(limit)
    rows = [newton_rows(e) for e in (0, 1)]
    for j, d, b in rational(limit):
        for n in range(limit + 1):
            for e, formula in enumerate((d, b)):
                value = finite(n, j, e)
                assert value == formula[n] == direct[e][n, j], (e, n, j)
                assert (value > 0) == (n >= 10*j and (e == 1 or j >= 1 or n == 0)), (e, n, j)
                assert value % (2**j) == 0
                r = n - 10*j
                if 0 <= r < 10:
                    poly = sum(c * comb(j, k) for k, c in enumerate(rows[e][r]))
                    assert value == 2**j * poly, (e, n, j)
            if j >= 1 and n >= 10*j:
                assert (b[n] > d[n]) == (n > 10*j)
    for label, data in zip(('d', 'b'), rows):
        print(label + ' / 2^j, Newton coefficients in increasing order')
        for r, coeffs in enumerate(data):
            print(r, *coeffs)
    print("All exact checks passed for 0 <= n <= %d, 0 <= j <= %d."
          % (limit, limit//10 + 1))


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError("Run without -O to enable the checks")
    main(int(sys.argv[1]) if len(sys.argv) > 1 else 120)

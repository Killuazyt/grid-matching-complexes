"""Verify an integer residual rank and primitive image by exact arithmetic.

Python 3.9+. Input is the nonzero sparse columns left after a checked
triangular substitution. Each line begins with the original column
index, then pairs of row index and nonzero integer coefficient.
"""
from itertools import islice
from math import gcd
from pathlib import Path
import sys


def require(ok, tag):
    if not ok:
        raise ArithmeticError(tag)


def records(handle):
    previous = None
    for line in handle:
        data = list(map(int, line.split()))
        require(len(data) >= 3 and len(data) % 2 == 1, "record length")
        index = data[0]
        require(previous is None or index < previous, "column order")
        previous = index
        d = dict(zip(data[1::2], data[2::2]))
        require(len(d)*2+1 == len(data), "repeated row")
        require(all(v and abs(v) < 2**63 for v in d.values()), "coefficient bounds")
        yield d


def select(rows, p):
    """Choose an invertible minor, with nonzero leading minors modulo p."""
    pivots = []
    for i, source in enumerate(rows):
        v = [a % p for a in source]
        for _, j, w in pivots:
            a = v[j]
            if a:
                v = [(x-a*y) % p for x, y in zip(v, w)]
        j = next((j for j, x in enumerate(v) if x), None)
        if j is not None:
            a = pow(v[j], -1, p)
            pivots.append((i, j, [(x*a) % p for x in v]))
    return [v[0] for v in pivots], [v[1] for v in pivots]


def integer_solve(left, right):
    """Fraction-free elimination, yielding det(left) and det(left)*solution."""
    r = len(left)
    a = [v+w for v, w in zip(left, right)]
    prev = 1
    for k in range(r):
        q = a[k][k]
        require(q, "singular leading minor")
        for i in range(r):
            if i != k:
                t = a[i][k]
                work = [q*x-t*y for x, y in zip(a[i], a[k])]
                require(not any(x % prev for x in work), "inexact division")
                a[i] = [x // prev for x in work]
        prev = q
    require(all(a[i][j] == (prev if i == j else 0)
                for i in range(r) for j in range(r)), "incorrect diagonal")
    return prev, [v[r:] for v in a]


def check(path):
    with Path(path).open("rb") as handle:
        source = records(handle)
        first = list(islice(source, 200))
        names = sorted({i for col in first for i in col})
        pos = {x: i for i, x in enumerate(names)}

        def vector(col):
            v = [0]*len(names)
            for i, c in col.items():
                v[pos[i]] = c
            return v

        rows = [vector(z) for z in first]
        determinants = []
        for p in (2, 3, 5):
            i, j = select(rows, p)
            require(len(i) == 46, ("minor size", p, len(i)))
            left = [[rows[a][b] for b in j] for a in i]
            right = [rows[a] for a in i] if p == 2 else [[] for a in i]
            det, sol = integer_solve(left, right)
            determinants.append(abs(det))
            if p == 2:
                d, expr, piv = det, sol, j
        print("Minor determinants", determinants, flush=True)
        require(gcd(*determinants) == 1, "missing primitive lower bound")

        # Check every row of the transposed residual as an exact linear
        # combination of 46 fixed rows.  Scale the expressions together.
        g = gcd(d, *(c for v in expr for c in v))
        d //= g
        expr = [[c // g for c in v] for v in expr]
        bound = abs(d) + max(sum(map(abs, v)) for v in zip(*expr))
        width = ((2**63*bound).bit_length()+7)//8
        offset = 1 << (8*width-1)
        bias = int.from_bytes(offset.to_bytes(width, "little")*len(names), "little")

        def pack(v):
            # Exactly sum(v[i]*base**i), with base = 2**(8*width).
            return int.from_bytes(b"".join((a+offset).to_bytes(width, "little")
                                             for a in v), "little")-bias

        packed = [pack(v) for v in expr]

        def verify(v):
            # Each coefficient of the difference is smaller in absolute
            # value than the base.  A zero packed integer forces all
            # coefficients to vanish by successive reduction modulo base.
            require(d*pack(v) == sum(v[j]*a for j, a in zip(piv, packed)),
                    "unexpected residual rank")

        for v in rows:
            verify(v)
        count = len(rows)
        for col in source:
            verify(vector(col))
            count += 1
        require((len(names), count) == (460, 39664), "residual shape")
        print(f"Verified residual {len(names)} x {count}, rank 46 and primitive image.")


if __name__ == "__main__":
    check(sys.argv[1])

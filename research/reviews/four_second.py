"""Cross-check all near-top four-row series using union labels and cofactors.

This reuses the certified states and the signed residual transfer. It checks
every final matrix by a different gluing model and integer reduction.
The polynomial calculation uses direct cross multiplication in Z[x,y]/(y^4).
Run from the repository root with Python 3.9+ and assertions enabled.
"""

from collections import Counter, defaultdict
from functools import lru_cache
from itertools import product
from pathlib import Path
import sys

from four_pairs import rank

sys.path.insert(
    0, str(Path(__file__).resolve().parents[2] / "experiments" / "verification")
)
from check_four_row_odd_second import (  # noqa: E402
    Verification,
    Residuals,
    LENGTH,
    ROOTS,
    POTENTIAL,
    recurrence,
    check_series,
)

if not __debug__:
    raise RuntimeError("Run with assertions enabled")


def quotient(left, right, k):
    """Full-union formula, including every cell of the alternating tail."""
    A, B = left.cells, right.cells
    by = defaultdict(list)
    for j, y in enumerate(B):
        by[y.used, y.size].append(j)
    dims = Counter()
    for i, x in enumerate(A):
        dims[x.used, x.size] += 1
    total = 0
    for (m, p), a in dims.items():
        for (n, q), b in by.items():
            if m | n == 15 and p + q >= k:
                total += (-1) ** (p + q - k) * a * len(b)
    columns = []
    for i, x in enumerate(A):
        sign = (-1) ** x.size
        for (n, q), js in by.items():
            if x.used | n != 15 or x.size + q != k:
                continue
            for j in js:
                col = {(a, j): v for a, v in x.boundary.items() if A[a].used | n == 15}
                col.update(
                    {
                        (i, b): sign * w
                        for b, w in B[j].boundary.items()
                        if x.used | B[b].used == 15
                    }
                )
                if col:
                    columns.append(col)
    return total - rank(columns), len(columns)


class Compare(Residuals):
    tested = maximum = 0

    def output(self, left, right, twice):
        expected = super().output(left, right, twice)
        if not twice % 2:
            value, used = quotient(left, right, twice // 2)
            assert expected == value, (expected, value, twice)
            self.tested += 1
            self.maximum = max(self.maximum, used)
        return expected


# Sparse polynomials, with deficit first and gap length second.
def add(*items):
    acc = Counter()
    for a in items:
        acc.update(a)
    return {k: v for k, v in acc.items() if v}


def scale(coef, p):
    return {k: coef * v for k, v in p.items() if coef * v}


def multiply(*args):
    a = {(0, 0): 1}
    for b in args:
        out = Counter()
        for (u, r), x in a.items():
            for (v, s), z in b.items():
                if u + v < 4:
                    out[u + v, r + s] += x * z
        a = add(out)
    return a


def prescribed():
    # L[d] has denominator (1-z)^a (1+z)^b (1-z-z^2)^c with z=x^2.
    # fmt: off
    numerators=[
        (0,0,1,[1]),
        (1,1,2,[1,7,21,64,60,11,-2]),
        (3,2,3,[0,0,6,58,306,1380,3839,4259,-3772,-8986,
                -2017,2265,246,-282,80,26]),
        (5,3,4,[0,0,0,15,286,3180,18783,78932,228006,286136,-365644,
                -1306171,-427737,1361180,850292,-530050,-331574,163360,
                53070,-40390,-4653,4408,163,-120]),
    ]
    # fmt: on
    def den(a, b, c):
        factors = [[(1, -1)] * a, [(1, 1)] * b, [(1, -1, -1)] * c]
        return multiply(
            *(
                {(0, 2 * j): x for j, x in enumerate(row)}
                for part in factors
                for row in part
            )
        )

    terms = []
    for d, (a, b, c, seq) in enumerate(numerators):
        p = {(d, 2 * i + d % 2): v for i, v in enumerate(seq) if v}
        terms.append(multiply(p, den(5 - a, 3 - b, 4 - c)))
    return add(*terms), den(5, 3, 4)


def polynomials(v, rest):
    """Construct C' in physical sizes. Only h <= 28 is needed."""
    moves = {}
    A = defaultdict(Counter)
    for i in ROOTS:
        moves[i] = [(0, 0, i, 1)] + [
            (u, s, r, -c) for (u, s, r), c in v.returns[i].items()
        ]
        for u, s, r, c in moves[i]:
            d = 3 * u - 2 * s + POTENTIAL[i] - POTENTIAL[r]
            assert d >= 0
            if d < 4:
                A[i, r][d, u] += c
    F = Counter()
    C = defaultdict(Counter)
    for h in range(29):
        for i, j in product(ROOTS, repeat=2):
            for d in range(h % 2, 4, 2):
                k = (3 * h + POTENTIAL[i] + POTENTIAL[j] - d) // 2
                delta = sum(
                    a * b * F[r, t, h - u - w, k - s - l]
                    for u, s, r, a in moves[i]
                    for w, l, t, b in moves[j]
                    if u + w > 0
                )
                if h < LENGTH[i] + LENGTH[j]:
                    F[i, j, h, k] = v.grid(i, j, h).get(k, 0)
                    C[i, j][d, h] = F[i, j, h, k] + delta
                else:
                    C[i, j][d, h] = rest.forcing(i, j, h) if d == 3 else 0
                    F[i, j, h, k] = C[i, j][d, h] - delta
                assert F[i, j, h, k] >= 0
    periodic = {(0, 0): 1, (0, 4): -1}
    Cp = {
        ij: {e: x for e, x in multiply(row, periodic).items() if e[1] <= 28}
        for ij, row in C.items()
    }

    @lru_cache(None)
    def minor(rows, cols):
        if not rows:
            return {(0, 0): 1}
        return add(
            *(
                scale(
                    (-1) ** r,
                    multiply(A[rows[0], j], minor(rows[1:], cols[:r] + cols[r + 1 :])),
                )
                for r, j in enumerate(cols)
            )
        )

    det = minor(ROOTS, ROOTS)
    adj = {
        j: scale((-1) ** t, minor(ROOTS[:t] + ROOTS[t + 1 :], ROOTS[1:]))
        for t, j in enumerate(ROOTS)
    }
    num = add(
        *(multiply(adj[i], Cp[i, j], adj[j]) for i, j in product(ROOTS, repeat=2))
    )
    lhs, rhs = prescribed()
    assert multiply(num, rhs) == multiply(periodic, det, det, lhs)
    print("All four rational functions pass the joint cofactor identity.")


if __name__ == "__main__":
    v = Verification()
    v.verify_residuals()
    v.verify_bases()
    rest = Compare(v)
    check_series(recurrence(v, rest))
    assert rest.tested == 11262
    print(
        "Union quotient matrices", rest.tested, "maximum nonzero columns", rest.maximum
    )
    polynomials(v, rest)

"""Compare different constructions, including exact rational-function identities."""

from pathlib import Path
from itertools import product
import sys
from calculate import Q, R, mul, add, shift, calculate, numerator

reviews = (
    Path(__file__).resolve().parents[2] / "research" / "reviews" / "three-symmetry"
)
sys.path.insert(0, str(reviews))
from graded.seam_check import predicted
from fixed.check import predictions


def flip(a):
    return tuple((-1) ** i * v for i, v in enumerate(a))


def alternating():
    # SCOPE records of 11 October 2026, expressed in the reduced grading.
    den = (1, 2, 0, 2, 4, -2, 1)
    old = {
        ("C", 1): mul((1, 2, 1), (1, -1, 1)),
        ("C", 0): (0, 0, 1, 1, 2, -1, 1),
        ("H", 1): (-1, -1, 0, -3, 1),
        ("H", 0): (-1, 0, 1, -3, 0, -1),
    }
    ourden = flip(add(Q, R))
    for (g, eps), val in old.items():
        u, v = (numerator(g, eps, "trace", j) for j in range(2))
        num = shift(flip(add(u, shift(v, 0, -1))), 0, (-1) ** (eps + 1))
        # The formal width zero contributes -1, absent from the earlier even C series.
        if (g, eps) == ("C", 0):
            num = add(num, ourden)
        assert mul(num, den) == mul(val, ourden)
    print("All four reduced alternating series agree identically.")


def verify(limit):
    alternating()
    rows = predicted(limit)
    fixed = predictions(limit // 2)
    for n in range(1, limit + 1):
        actions = {}
        m, eps = divmod(n, 2)
        for g in "RCH":
            x = calculate(n, g, limit)
            actions[g] = x.action
            assert {q - n: (a.rank, a.trace, a.delta) for q, a in x.action.items()} == {
                e: (rank, *info[g]) for e, (rank, info) in rows[n].items()
            }
            if g in "CH":
                assert {q - 1: v for q, v in x.fixed.items()} == fixed[g, eps, m]
            elif n >= 2:
                assert x.fixed == ({} if n % 3 == 2 else {2 * (n // 3): 1})
            t = {}
            for q, a in x.action.items():
                # Each sign summand ends a torsion string one dimension later.
                t[q] = sum(
                    v.trivial
                    for i, v in x.action.items()
                    if i >= q + 2 and (i - q) % 2 == 0
                )
                t[q] += sum(
                    v.sign
                    for i, v in x.action.items()
                    if i >= q + 1 and (i - q) % 2 == 1
                )
            for q in range(n):
                t[q] = sum(
                    v for k, v in x.fixed.items() if k <= q - 2 and (q - k) % 2 == 0
                )
            if n >= 2:
                assert {q: h for q, (_, h) in x.quotient.items() if h} == {
                    q: v for q, v in t.items() if v
                }
            has_torsion = any(h for _, h in x.quotient.values())
            assert (
                has_torsion == {"R": n >= 7 and n % 3 != 2, "C": n >= 7, "H": n >= 5}[g]
            )
        for q, r in actions["R"].items():
            for u, v in product((1, -1), repeat=2):
                a = (
                    r.rank
                    + u * r.trace
                    + v * actions["C"][q].trace
                    + u * v * actions["H"][q].trace
                )
                assert a >= 0 and a % 4 == 0
            if n == 10 * (q - n) + 4 and q > n and (q - n) % 2 == 0:
                j = (q - n) // 2
                d = actions["C"][q]
                assert d.delta - abs(d.trace) == 2 ** (j + 1)
                assert d.delta == 2**j * (5 * j * (5 * j + 1) // 2 + 1)
    print("All degrees, all three actions and orbit thresholds agree through", limit)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Assertions must be enabled")
    verify(int(sys.argv[1]) if len(sys.argv) > 1 else 160)

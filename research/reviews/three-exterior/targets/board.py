#!/usr/bin/env python3
"""Optional graph-count formula in report.md against integral rook matrices."""
from check import BITS, boards, integral, literal
import sys


def cycles(A, B):
    a, b, t = len(A), len(B), len(A & B)
    return max(0, max(a-1, 0)*max(b-1, 0)-t)


def graph_formula(F):
    F = tuple(c for c in F if c)
    if len(F) <= 4:
        return int(F == (7, 7, 7, 7))
    rows = {r: {j for j, c in enumerate(F) if r & c} for r in BITS}
    R = next((c for c in F if c in BITS), max(BITS, key=lambda r: len(rows[r])))
    C = rows[R]
    A, B = [rows[r] for r in BITS if r != R]
    return sum(cycles(A-{c}, B-{c}) for c in C)-cycles(A, B)


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError("Run without optimization to enable checks")
    q = int(sys.argv[1]) if len(sys.argv) > 1 else 9
    count = 0
    for f in boards(q):
        b2 = integral(literal(0, f))[0].get(3, 0)
        pred = graph_formula(f)
        assert b2 == pred, (f, b2, pred)
        count += 1
    print('Graph-count formula <=%d columns, %d boards' % (q, count))

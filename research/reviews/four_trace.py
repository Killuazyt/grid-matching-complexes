"""Independent short checks of the trace and boundary inputs.

Use python3 -B research/reviews/four_trace.py . from the repository root.
The test works directly on labelled chains with the reversed edge order.
It does not read the state file, transfer paths or return matrices.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(sys.argv[1]) / "experiments" / "scripts"))
from edge_cones import Cell, attach, check, contract


def check_equal(actual, predicted):
    if actual != predicted:
        raise ArithmeticError(actual, predicted)


def duplicate(A):
    return [Cell(g.size, g.used, g.boundary.copy()) for g in A]


def transfer(A):
    A = duplicate(A)
    keep = 255
    for b in (8, 4, 2, 1):
        attach(A, 17 * b, 0)
        keep ^= b
        A = contract(A, keep)
    for g in A:
        g.used >>= 4
    for edge in (12, 6, 3):
        attach(A, edge, 0)
        A = contract(A, 15)
    check(A)
    return A


def tower(A, n):
    X = [A]
    for i in range(n):
        X.append(transfer(X[-1]))
    return X


def pair(A, B, k):
    indices = {}
    C = []
    for i, g in enumerate(A):
        for j, f in enumerate(B):
            if g.used | f.used == 15:
                indices[i, j] = len(C)
                C.append(Cell(g.size + f.size, 0, {}))
    for (i, j), u in indices.items():
        for b, a in A[i].boundary.items():
            if (b, j) in indices:
                C[u].boundary[indices[b, j]] = a
        for b, a in B[j].boundary.items():
            if (i, b) in indices:
                C[u].boundary[indices[i, b]] = a * (-1) ** A[i].size
    check(C)
    C = contract(C, 0)
    if any(g.boundary for g in C):
        raise ArithmeticError("pair residual")
    return sum(g.size == k for g in C)


def kernel(A, k):
    for g in A:
        g.used = int(g.used == 15)
    C = contract(A, 1)
    if any(g.used == C[j].used for g in C for j in g.boundary):
        raise ArithmeticError("coarse residual")
    # A source of a surviving differential has full label, its target is proper.
    # Record the number of such sources in size k+1 that are eliminated.
    lower = sum(not g.used and g.size == k for g in C)
    upper = sum(g.used and g.size == k + 1 for g in C)
    before = [g for g in C if g.used == 1 and g.size == k + 1]
    pivots = sum(bool(g.boundary) for g in before)
    if pivots > upper:
        raise ArithmeticError("source count")
    # Regrade two adjacent levels alone, then cancel units.
    ids = {i: 0 for i, g in enumerate(C) if g.size - g.used == k}
    ids = {j: i for i, j in enumerate(ids)}
    D = [Cell(C[i].size, 0, {ids[t]: v for t, v in C[i].boundary.items()}) for i in ids]
    D = contract(D, 0)
    if any(g.boundary for g in D):
        raise ArithmeticError("boundary residual")
    loss = sum(g.size == k for g in D)
    check_equal(lower - loss, upper - sum(g.size == k + 1 for g in D))
    return loss


def main():
    D = [tower([Cell(0, m, {}), Cell(1, 15, {0: 1})], 5) for m in (12, 3)]
    E = [
        tower([Cell(0, a, {}), Cell(0, b, {}), Cell(1, 15, {0: -1, 1: 1})], 5)
        for a, b in ((7, 11), (13, 14))
    ]
    for i in range(2):
        for j in range(2):
            values = [pair(D[i][h], E[j][h], 3 * h + 1) for h in range(6)]
            check_equal(values, [0, 3, 1, 6, 2, 9] if i == j else [2, 1, 5, 2, 8, 3])
            print("Pair", i, j, values, flush=True)
    for A in D:
        values = [kernel(duplicate(A[h]), (3 * h + 1) // 2) for h in (3, 5)]
        check_equal(values, [4, 2])
        print("Disc", values, flush=True)
    J = tower([Cell(0, 15, {})], 9)
    values = [kernel(duplicate(J[h]), 3 * h // 2) for h in (1, 3, 5, 7, 9)]
    check_equal(values, [1, 9, 35, 99, 186])
    print("Strip", values)


if __name__ == "__main__":
    main()

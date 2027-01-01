#!/usr/bin/env python3
"""Exact transfers for maximal matchings on the three-row grid.
The second transfer forbids one redundant local pattern and its reflection.
No packages beyond the Python standard library are needed.
"""

from collections import Counter, defaultdict
from itertools import product

if not __debug__:
    raise SystemExit("Run without -O to enable the verification checks.")

# Each row is (state, potential, zero-cost targets, one-cost targets).
# Repeated target letters denote parallel arcs in the reflection quotient.
TABLE = """
A 000 0 CCFFLNNPQ -
B 001 0 CFFNPQ    -
C 010 0 CFGNPQ    -
D 020 0 CCFFLNNQ  -
E 050 0 GGPQ      -
F 100 1 HKM       A
G 104 1 HM        A
H 120 1 KM        A
I 140 1 HM        B
J 200 1 EII       O
K 210 1 I         O
L 250 0 O         -
M 300 2 -         CF
N 340 1 F         -
O 500 1 DJ        -
P 520 1 J         -
Q 700 2 -         A
"""
EXPECTED = [s.split() for s in TABLE.strip().splitlines()]


def reflect(m):
    return (m & 2) | ((m & 1) << 2) | (m >> 2)


def fold(s):
    return min(s, tuple(map(reflect, s)))


def potential(s):
    p, r, _ = s
    if not p or (p, r) == (2, 5):
        return 0
    return 2 if p == 7 or (p in (3, 6) and not r) else 1


def transitions(s, reduce):
    p, r, flag = s
    for vertical in (0, 3, 6):
        if vertical & p:
            continue
        available = 7 ^ p ^ vertical
        for h in range(8):
            if h & ~available:
                continue
            free = available ^ h
            if free & (free >> 1) or free & (r | flag):
                continue
            guard = 0
            if reduce and not free:
                if vertical == 3 and r & 1:
                    guard = 1
                if vertical == 6 and r & 4:
                    guard = 4
            t = fold((h, free, guard))
            cost = bin(h).count("1") + int(bool(vertical)) - 1
            cost += potential(s) - potential(t)
            assert cost in (0, 1)
            yield t, cost


def transfer(reduce=True):
    S = {(0, 0, 0)}
    while True:
        Z = S | {t for s in S for t, w in transitions(s, reduce)}
        if S == Z:
            break
        S = Z
    labels = {tuple(map(int, t)): i for i, t, _, _, _ in EXPECTED}
    assert S <= labels.keys()
    rows = {}
    for s in sorted(S):
        arcs = list(transitions(s, reduce))
        targets = [
            "".join(sorted(labels[t] for t, w in arcs if w == j)) or "-" for j in (0, 1)
        ]
        rows[labels[s]] = [labels[s], "".join(map(str, s)), str(potential(s)), *targets]
    if reduce:
        assert list(rows.values()) == EXPECTED
    else:
        assert set(rows) == set(labels.values()) - {"B", "G"}
    return rows


def counts(rows, N):
    # The terms are keyed by (width, cardinality minus width).
    dp = {("A", 0): 1}
    result = Counter()
    for n in range(N + 1):
        next_dp = Counter()
        for (s, j), a in dp.items():
            if rows[s][1][0] == "0":
                result[n, j] += a
            for w, targets in enumerate(rows[s][3:]):
                for t in targets.strip("-"):
                    next_dp[t, j + w] += a
        dp = next_dp
    return result


def determinant(matrix):
    # Subset expansion by rows. A term is indexed by the pair of
    # exponents of x (width) and z (excess).
    partial = {0: {(0, 0): 1}}
    for row in matrix:
        nxt = defaultdict(Counter)
        for mask, poly in partial.items():
            for (j, d, e), coef in row.items():
                if mask & (1 << j):
                    continue
                result = nxt[mask | (1 << j)]
                sign = (-1) ** bin(mask >> j).count("1")
                for (x, y), c in poly.items():
                    result[x + d, y + e] += c * coef * sign
        partial = nxt
    return {k: v for k, v in next(iter(partial.values())).items() if v}


def rational(rows):
    labels = list(rows)
    matrix = []
    for i, (_, state, phi, zero, one) in enumerate(rows.values()):
        terms = Counter({(i, 0, 0): 1})
        for w, targets in enumerate((zero, one)):
            for t in targets.strip("-"):
                terms[labels.index(t), 1, w] -= 1
        matrix.append(terms)
    denominator = determinant(matrix)
    for row, (_, state, _, _, _) in zip(matrix, rows.values()):
        for term in list(row):
            if term[0] == 0:
                del row[term]
        if state[0] == "0":
            row[0, 0, 0] = 1
    return determinant(matrix), denominator


def independent_counts(N):
    # Directly enumerate matchings on small boards by the first untreated
    # vertex. No transfer or reflection quotient is used here.
    result = [Counter(), Counter()]
    for n in range(N + 1):
        vertices = set(product(range(3), range(n)))

        def visit(todo, unmatched, vertical, chosen):
            if not todo:
                result[0][n, chosen - n] += 1
                for r, j in vertical:
                    if {(r, j - 1), (r, j + 1)} <= unmatched and (
                        2 - r,
                        j,
                    ) not in unmatched:
                        return
                result[1][n, chosen - n] += 1
                return
            r, j = min(todo)
            neighbors = {(r - 1, j), (r + 1, j), (r, j - 1), (r, j + 1)}
            left = todo - {(r, j)}
            if neighbors.isdisjoint(unmatched):
                visit(left, unmatched | {(r, j)}, vertical, chosen)
            for s, k in left & neighbors:
                extra = {((r if r != 1 else s), j)} if k == j else set()
                visit(left - {(s, k)}, unmatched, vertical | extra, chosen + 1)

        visit(vertices, set(), set(), 0)
    return result


def check():
    direct = independent_counts(6)
    for reduced in (False, True):
        rows = transfer(reduced)
        assert counts(rows, 6) == direct[int(reduced)]
        numerator, denominator = rational(rows)
        n0 = [numerator.get((i, 0), 0) for i in range(18)]
        d0 = [denominator.get((i, 0), 0) for i in range(18)]
        assert n0 == [1, 1, 0, -1, 0, -1, -1, 0, 1, 1, -1] + [0] * 7
        assert d0 == [1, -1, 0, -3, 3, 0, 3, -3, 0, -1, 1] + [0] * 7
        d1 = sum(c for (i, j), c in denominator.items() if j == 1)
        assert d1 == (-16 if reduced else -36)
        a = counts(rows, 24)
        for n in range(25):
            for j in range(13):
                assert sum(
                    c * a[n - i, j - k] for (i, k), c in denominator.items()
                ) == numerator.get((n, j), 0)
        print(
            "Reduced" if reduced else "All",
            len(rows),
            "states, D1(1) =",
            d1,
            "and 12-column count at excess 1 =",
            a[12, 1],
        )


if __name__ == "__main__":
    check()

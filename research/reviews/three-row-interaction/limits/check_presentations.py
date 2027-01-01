"""Finite integer-linear-algebra tests of the affine lemma and common-minor proof."""

from fractions import Fraction
from math import prod
from random import Random


def smith(A, width):
    # Integer rows and columns. Record right transformation for integral kernels.
    A = [list(row) for row in A]
    rows = len(A)
    V = [[int(i == j) for j in range(width)] for i in range(width)]

    def swapcol(i, j):
        for matrix in (A, V):
            for row in matrix:
                row[i], row[j] = row[j], row[i]

    diag = []
    for k in range(min(rows, width)):
        small = min(
            (
                (abs(x), i, j)
                for i, row in enumerate(A)
                if i >= k
                for j, x in enumerate(row)
                if j >= k and x
            ),
            default=None,
        )
        if small is None:
            break
        _, i, j = small
        A[i], A[k] = A[k], A[i]
        swapcol(j, k)
        while True:
            p = A[k][k]
            i = next((i for i in range(k + 1, rows) if A[i][k]), None)
            if i is not None:
                q = A[i][k] // p
                A[i] = [x - q * y for x, y in zip(A[i], A[k])]
                if A[i][k]:
                    A[i], A[k] = A[k], A[i]
                continue
            j = next((j for j in range(k + 1, width) if A[k][j]), None)
            if j is not None:
                q = A[k][j] // p
                for matrix in (A, V):
                    for row in matrix:
                        row[j] -= q * row[k]
                if A[k][j]:
                    swapcol(j, k)
                continue
            i = next(
                (i for i in range(k + 1, rows) if any(x % p for x in A[i][k + 1 :])),
                None,
            )
            if i is None:
                break
            A[k] = [x + y for x, y in zip(A[k], A[i])]
        diag.append(abs(A[k][k]))
    assert all(b % a == 0 for a, b in zip(diag, diag[1:]))
    assert all(not x for i, row in enumerate(A) for j, x in enumerate(row) if i != j)
    return diag, V


def row_indices(A):
    echelon = {}
    selected = []
    for i, row in enumerate(A):
        row = list(map(Fraction, row))
        for j, pivot in echelon.items():
            if row[j]:
                row = [x - row[j] * y for x, y in zip(row, pivot)]
        j = next((j for j, x in enumerate(row) if x), None)
        if j is not None:
            echelon[j] = [x / row[j] for x in row]
            selected.append(i)
    return selected


def determinant(A):
    A = [list(row) for row in A]
    n = len(A)
    if not n:
        return 1
    prev = 1
    for k in range(n - 1):
        i = next((i for i in range(k, n) if A[i][k]), None)
        if i is None:
            return 0
        A[k], A[i] = A[i], A[k]
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                x = A[i][j] * A[k][k] - A[i][k] * A[k][j]
                assert x % prev == 0
                A[i][j] = x // prev
        prev = A[k][k]
    return abs(A[-1][-1])


def multiply(A, B):
    cols = list(zip(*B))
    return [[sum(x * y for x, y in zip(row, col)) for col in cols] for row in A]


def coordinates(degrees, m):
    return [(j, a) for j, d in enumerate(degrees) for a in range(m + 1 - d)]


def strand(alpha, beta, columns, m):
    F = coordinates(beta, m)
    G = coordinates(alpha, m)
    row_index = {key: i for i, key in enumerate(G)}
    A = [[0] * len(F) for _ in G]
    for J, (j, a) in enumerate(F):
        for i, b, c in columns[j]:
            A[row_index[(i, a + b)]][J] += c
    return A, F


def invariants(diag, rank):
    primary = []
    for p in (2, 3, 5, 7, 11):
        for a in (1, 2, 3, 6, 14):
            q = p**a
            from math import gcd

            def logp(x):
                l = 0
                while x > 1:
                    x //= p
                    l += 1
                return l

            primary.append(rank * a + sum(logp(gcd(q, d)) for d in diag))
    return [rank] + primary


def torsion_sum(xs, ys):
    data = [x for x in xs + ys if x > 1]
    A = [[x * int(i == j) for j in range(len(data))] for i, x in enumerate(data)]
    diag = smith(A, len(data))[0]
    return [x for x in diag if x > 1]


def check_one(alpha, beta, columns):
    N = max(len(alpha), len(beta), 1)
    B = max([1] + [sum(abs(c) for i, j, c in col) for col in columns])
    selected = []
    lifts = []
    factors = []
    profiles = []
    diagonals = []
    for m in range(N + 4):
        A, F = strand(alpha, beta, columns, m)
        diag, V = smith(A, len(F))
        rank = len(diag)
        profiles.append(invariants(diag, len(A) - rank))
        diagonals.append(diag)
        if m > N:
            continue
        k = len(F) - rank
        K = [row[rank:] for row in V]
        assert not any(any(row) for row in multiply(A, K))
        zero = [i for i, (j, a) in enumerate(F) if a == 0]
        L = [K[i] for i in zero]
        D0, W = smith(L, k)
        count = len(D0)
        KV = multiply(K, W)
        lifted = [row[:count] for row in KV]
        M = [lifted[i] for i in zero]
        chosen = row_indices(M)
        assert len(chosen) == count
        em = determinant([M[i] for i in chosen])
        assert em and em % prod(D0) == 0
        factors.append(em)
        selected.extend((F[zero[j]][0], N - m) for j in chosen)
        for col in zip(*lifted):
            lifts.append({(j, a + N - m): x for (j, a), x in zip(F, col)})
        if m == N:
            rows = row_indices(A)
            assert len(rows) == rank and len(selected) == k and len(set(selected)) == k
            assert len(lifts) == k
            assert determinant(
                [[lift.get(key, 0) for lift in lifts] for key in selected]
            ) == prod(factors)
            D = determinant(
                [[A[i][j] for j, f in enumerate(F) if f not in selected] for i in rows]
            )
            assert D > 0 and D % (prod(factors) * prod(diag)) == 0
            assert D <= B ** (N * (N + 1))
    for diag in diagonals:
        if diag:
            assert D % diag[-1] == 0
    start = min(alpha.count(0), max(0, sum(beta) - 1))
    for i in range(start + 2, len(profiles)):
        assert all(a - 2 * b + c == 0 for a, b, c in zip(*profiles[i - 2 : i + 1]))
    for i in range(N + 1, len(diagonals)):
        assert torsion_sum(diagonals[i], diagonals[i - 2]) == torsion_sum(
            diagonals[i - 1], diagonals[i - 1]
        )
    return (max(factors) > 1, prod(diagonals[N]) > 1, D > 1)


def sharp(b):
    alpha = [0] * b
    beta = [0] * b + [1] * (b + 1)
    cols = [[(i, 0, 2)] for i in range(b)] + [[(0, 1, 1)], [(b - 1, 0, 1)]]
    for i in range(1, b):
        cols.append([(i, 1, 1), (i - 1, 0, -1)])
    for m in range(b + 3):
        A, F = strand(alpha, beta, cols, m)
        diag, _ = smith(A, len(F))
        assert len(diag) == len(A) and prod(diag) == 2 ** max(0, b - m)


def lower_bound(r):
    alpha = [0] * (3 * r)
    beta = [0] * (2 * r) + [1] * (r + 1)
    cols = []

    def H(i, j):
        return (-1) ** bin(i & j).count("1")

    def t(i):
        return r + i - 1 if i else 0

    for i in range(r):
        cols.append([(2 * r + i, 0, 1)] + [(t(j), 0, -H(i, j)) for j in range(r)])
    for i in range(r):
        cols.append([(t(i + 1), 0, 1)] + [(2 * r + j, 0, -H(j, i)) for j in range(r)])
    for i in range(r - 1):
        cols.append([(i, 1, 1), (i + 1, 0, -1)])
    cols.extend([[(r - 1, 1, 1)], [(0, 1, 1), (t(r), 0, -1)]])
    A, F = strand(alpha, beta, cols, r)
    diag, _ = smith(A, len(F))
    assert len(diag) == len(A) and [d for d in diag if d > 1] == [r ** (r * r)]
    print("Power-of-two example at r =", r, "has invariant factor", diag[-1])


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without optimization to enable checks")
    random = Random(8075)
    results = []
    samples = [
        ([0], [0, 0], [[(0, 0, 2)], [(0, 0, 3)]]),
        ([0, 1], [0, 1], [[(0, 0, 3)], [(1, 0, 4)]]),
        ([], [], []),
    ]
    for n in range(400):
        alpha = [random.randrange(2) for _ in range(random.randrange(5))]
        beta = [random.randrange(2) for _ in range(random.randrange(5))]
        cols = []
        for degree in beta:
            col = []
            for i, d in enumerate(alpha):
                for power in range(1 + degree - d):
                    z = random.choice([-4, -2, -1, 0, 0, 0, 1, 2, 3])
                    if z:
                        col.append((i, power, z))
            cols.append(col)
        samples.append((alpha, beta, cols))
    for data in samples:
        results.append(check_one(*data))
    print("Affine/minor tests passed:", len(results), "presentations.")
    print(
        "With nontrivial projection factor, terminal torsion, nontrivial minor:",
        [sum(xs) for xs in zip(*results)],
    )
    for b in range(1, 10):
        sharp(b)
    print("Affine sharpness passed for b = 1 through 9.")
    for r in (2, 4):
        lower_bound(r)

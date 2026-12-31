"""Independent integer checks of the two counting arguments.
Compute the window sum directly by disjoint start sets in low
lengths and by a defect-truncated recurrence near maximum excess.
"""

from functools import cache


def mult(*factors):
    z = [1]
    for a in factors:
        y = [0] * (len(z) + len(a) - 1)
        for i, s in enumerate(z):
            for j, t in enumerate(a):
                y[i + j] += s * t
        z = y
    return z


L = mult([1, -1], [1, 0, 0, -1])
P = mult(L, [1, 0, 1], [1, -2, 1, 0, 3, -3, 1, 1, 2])
Q = mult(L, L, L, [1, -1, 0, -1])
R = [2, 2, 2, 8, 10, 6, 2]


def divide(x, n):
    z = []
    for i in range(n + 1):
        z.append(
            (x[i] if i < len(x) else 0)
            - sum(a * z[i - k] for k, a in enumerate(Q) if 0 < k <= i)
        )
    return z


def run(size, excess):
    b, t = divide(P, size), divide(R, size)

    def conv(A, d):
        return sum(A[d - i] * t[i] for i in range(d + 1))

    H = [b]
    powers = [[1] + [0] * size]
    for j in range(1, excess + 1):
        H.append([conv(H[-1], d) for d in range(size + 1)])
        powers.append([conv(powers[-1], d) for d in range(size + 1)])
    S = [[0] * (size + 1) for _ in range(excess + 1)]
    tests = 0
    for j in range(2, excess + 1):
        for d in range(size + 1):
            x = 4 * (1 + (10 * (j - 2) + d) // 3) * H[j - 2][d]
            for a in range(j - 3):
                for e in range((1 - 10 * a) % 3, d + 1, 3):
                    x -= 4 * H[a][e] * S[j - a - 2][d - e]
            assert x >= 0, (j, d, x)
            S[j][d] = x
            if j >= 2 * d + 15:
                assert j * x == (10 * j + d) * powers[j][d], (j, d, x)
                tests += 1
    print("defect", size, "excess", excess, "range tests", tests)
    return H, S


def direct(n, H):
    def gap(k):
        return [H[j][k - 10 * j] for j in range(k // 10 + 1)]

    values = [0] * (n // 10 + 1)

    def place(first, stop, poly, r):
        terms = mult(poly, gap(n - stop + first))
        for i, v in enumerate(terms):
            values[i + 2 * r] += v
        for h in range(stop + (-stop) % 3, n - 19, 3):
            place(first, h + 20, mult(poly, gap(h - stop), [-4]), r + 1)

    for s in range(0, n - 19, 3):
        place(s, s + 20, [4], 1)
    return values


H, S = run(100, 10)
for n in range(3, 101):
    assert direct(n, H) == [S[j][n - 10 * j] for j in range(n // 10 + 1)], n
print("explicit disjoint-window sums agree for lengths 3 through 100")
H, S = run(15, 100)
print("coefficients at the first threshold", S[33][0], S[37][1], S[41][2])

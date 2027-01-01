"""First-vertex matching recursion and exact series checks for §§1, 2 and 5."""

from functools import lru_cache
from math import comb


def plus(a, b):
    result = [0] * max(len(a), len(b))
    for i, x in enumerate(a):
        result[i] += x
    for i, x in enumerate(b):
        result[i] += x
    while len(result) > 1 and result[-1] == 0:
        result.pop()
    return result


def mul(*args):
    if not args:
        return [1]
    a, *rest = args
    b = mul(*rest)
    result = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            result[i + j] += x * y
    while len(result) > 1 and result[-1] == 0:
        result.pop()
    return result


def shift(n, a):
    return n * [0] + a


def div(a, b, n):
    """Formal division truncated at degree n, with b(0)=1."""
    assert b[0] == 1
    result = []
    for i in range(n + 1):
        numerator = a[i] if i < len(a) else 0
        result.append(
            numerator - sum(x * result[i - j] for j, x in enumerate(b) if 0 < j <= i)
        )
    return result


L = mul([1, -1], [1, 0, 0, -1])
D = [1, -1, 0, -1]
U = [1, 1]
S = [0, 1, 1]
P = mul(L, [1, 0, 1], [1, -2, 1, 0, 3, -3, 1, 1, 2])
Q = mul(L, L, L, D)
R = shift(10, [2, 2, 2, 8, 10, 6, 2])


def match(n):
    """Return the polynomial of all matchings on the original grid."""

    @lru_cache(None)
    def count(mask):
        if not mask:
            return [1]
        bit = mask & -mask
        i = bit.bit_length() - 1
        mask -= bit
        answer = count(mask)
        # Vertices run down columns. Only down and right can still be present.
        for other in ([bit * 2] if i % 3 < 2 else []) + [bit * 8]:
            if mask & other:
                answer = plus(answer, shift(1, count(mask - other)))
        return answer

    return count((1 << (3 * n)) - 1)


def classify(mask):
    return {4: 1, 6: 3}.get(mask, mask)


def transfer():
    reps = [0, 1, 2, 3, 5, 7]
    matrix = []
    for t in reps:
        row = []
        for r in reps:
            row.append(
                sum(
                    (-1) ** (1 + bin(t).count("1"))
                    * (1 - ((s | t) & 3 == 0) - ((s | t) & 6 == 0))
                    for s in range(8)
                    if not s & t and classify(s) == r
                )
            )
        matrix.append(row)
    return matrix


def H(a, k):
    return int(k == 0) if a == 0 else comb(a + k - 1, k)


@lru_cache(None)
def T(j, h, q, c, r):
    """Evaluate the binomial sum of Corollary 5.2 literally."""
    return sum(
        2**i * comb(j, i) * H(j + c, k) * comb(2 * j + i + h, u) * H(m, v) * H(m, w)
        for i in range(j + 1)
        for k in range((r - 2 * i) // 4 + 1)
        for m in (3 * j + q + c + i + k,)
        for u in range(2 * j + i + h + 1)
        for v in range((r - 2 * i - 4 * k - u) // 3 + 1)
        for w in (r - 2 * i - 4 * k - u - 3 * v,)
    )


def main():
    assert mul(P, [1, -2, 0, -2, 4, 2, 1]) == mul(L, plus(Q, R))
    assert mul([2], U, U, plus(L, shift(2, mul([2], U)))) == R[10:]
    assert P == mul(
        L,
        [1, 0, 1],
        plus(mul(L, D), plus(shift(3, mul([2], U, L)), shift(6, mul([2], U)))),
    )
    assert R == shift(7, mul([2], S, shift(1, S), plus(L, shift(1, mul([2], S)))))
    signed = div(P, plus(Q, R), 50)
    matrix = transfer()
    assert matrix == [
        [1, 0, -1, -2, -1, -1],
        [0, 1, 1, 1, 0, 0],
        [1, 2, 0, 0, 1, 0],
        [-1, -1, 0, 0, 0, 0],
        [-1, 0, -1, 0, 0, 0],
        [1, 0, 0, 0, 0, 0],
    ]
    vector = [1, 0, 0, 0, 0, 0]
    for n in range(51):
        m = match(n)
        assert (
            signed[n] == vector[0] == sum((-1) ** (i + n) * t for i, t in enumerate(m))
        )
        if n <= 17 or n == 20:
            print("n, signed, total", n, signed[n], sum(m))
        if n == 16:
            assert vector == [1369, -5739, -5151, 1932, 1371, 1605]
        vector = [sum(x * y for x, y in zip(row, vector)) for row in matrix]
    assert min(signed[:17]) > 0 and signed[17] == -320
    B = div(P, Q, 80)
    C = div(R, Q, 80)
    M = [1] + [0] * 80
    for j in range(9):
        if j <= 2:
            print(
                "j",
                j,
                "sample multiplicities",
                [B[n] for n in (3, 7, 9, 10, 11, 12, 16, 17, 20)],
            )
        for n in range(81):
            r = n - 10 * j
            assert B[n] == 2**j * sum(
                T(j, 0, 1, 0, r - e)
                + 2 * T(j, 1, 1, 1, r - e - 3)
                + 2 * T(j, 1, 2, 1, r - e - 6)
                for e in (0, 2)
            )
            assert M[n] == 2**j * T(j, 0, 0, 0, r)
        B = mul(B, C)[:81]
        M = mul(M, C)[:81]
        B += [0] * (81 - len(B))
        M += [0] * (81 - len(M))
    print("Signed counts through 50 and both binomial formulas through 80 agree.")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without optimization to enable checks")
    main()

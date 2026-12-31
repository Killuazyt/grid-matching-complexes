"""Minimum maximal matchings of small boxes. Python 3.9+, standard library.

A negative length denotes a cycle. The search does not use the proposed
bound. Each partial matching records the vertices still available and
which of them must be covered because of earlier uncovered neighbours.
"""

from collections import Counter
from functools import lru_cache
from itertools import combinations_with_replacement
from math import prod


def neighbours(sides):
    n = prod(map(abs, sides))
    adj = [0] * n
    step = 1
    for side in sides:
        m = abs(side)
        for i in range(n):
            digit = (i // step) % m
            if digit + 1 == m and side > 0:
                continue
            j = i + step if digit + 1 < m else i - (m - 1) * step
            adj[i] |= 1 << j
            adj[j] |= 1 << i
        step *= m
    return adj


def minimum(sides):
    adj = neighbours(sides)
    n = len(adj)

    @lru_cache(None)
    def solve(available, forced):
        if not available:
            return 0
        first = available & -available
        rest = available ^ first
        options = rest & adj[first.bit_length() - 1]
        best = n + 1
        if not forced & first:
            best = solve(rest, forced | options)
        while options:
            mate = options & -options
            options ^= mate
            pending = rest ^ mate
            best = min(best, 1 + solve(pending, forced & pending))
        return best

    result = solve((1 << n) - 1, 0)
    solve.cache_clear()
    return result


def test(sides):
    n = prod(map(abs, sides))
    s = minimum(sides)
    cycles = [abs(x) for x in sides if x < 0]
    if len(sides) == 1 and not cycles:
        ok = s == (n + 1) // 3
    else:
        ok = n <= 3 * s <= 3 * (n // 2)
        if n % 3 == 0:
            if any(c % 3 == 0 for c in cycles) or all(c % 2 == 0 for c in cycles):
                ok &= n == 3 * s
            elif len(cycles) == 1:
                ok &= n < 3 * s
    if not ok:
        raise ArithmeticError((sides, n, s))
    return 3 * s - n


def main():
    counts = Counter()
    for dim in range(1, 5):
        for lengths in combinations_with_replacement(range(2, 13), dim):
            if prod(lengths) > 34:
                continue
            for bits in range(1 << dim):
                sides = tuple(-x if bits >> i & 1 else x for i, x in enumerate(lengths))
                if -2 in sides:
                    continue
                if any(
                    sides[i] > 0 and sides[i] == -sides[i + 1] for i in range(dim - 1)
                ):
                    continue
                counts[dim, test(sides)] += 1
    print("Products tested", sum(counts.values()))
    print("Counts by dimension and excess 3s - n", dict(sorted(counts.items())))
    for n in range(3, 18):
        print("P3 x C" + str(n), minimum((3, -n)))


if __name__ == "__main__":
    main()

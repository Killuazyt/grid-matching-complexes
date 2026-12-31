"""Finite check of the signed-character estimate with an independent optimizer.

Generate all nonempty partitions of all sizes at most N having the JS
congruences and a first-block content of zero modulo p. No primality is
assumed for this combinatorial check. Test all possible prefix cuts and
the optimum number of singleton positives in the prefix, with a suffix
dynamic program for strips. No branch from the proof's case split is used.
"""

from bisect import insort
from collections import Counter


def shapes(r):
    p = 2 * r - 1
    N = r * r + 2 * r - 1

    def step(a, b, left, rows):
        yield rows
        for x in range(1, min(a - 1, left) + 1):
            c = (x - a - b) % p
            if c and x * c <= left:
                yield from step(x, c, left - x * c, rows + (x,) * c)

    for x in range(1, N + 1):
        c = x % p
        if c and x * c <= N:
            yield from step(x, c, N - x * c, (x,) * c)


def test(r):
    p = 2 * r - 1
    la = (2 * r,) + (r + 1,) * (r - 1)
    mu = (2 * r + 1,) * 2 + (r + 1,) * (r - 3)
    found = set()
    totals = Counter()
    for rows in shapes(r):
        w = rows[0]
        h = [0] * (w + 1)
        for width in rows:
            h[width] += 1
        for j in range(w - 1, 0, -1):
            h[j] += h[j + 1]
        dp = [10**6] * w + [0]
        for j in range(w, 0, -1):
            if h[j] < p:
                dp[j - 1] = h[j] + min(dp[j : j + p - h[j]])
        # In a prefix column, each complete negative group saves p-1
        # singletons, and another negative group can save a remainder.
        # Choose the largest r savings among all columns of that prefix.
        minpos = dp[0]
        wins = []
        box = 0
        for j in range(1, w + 1):
            box += h[j]
            full, rem = divmod(h[j], p - 1)
            wins.extend([p - 1] * full)
            if rem:
                insort(wins, rem)
            if len(wins) > r:
                del wins[:-r]
            if h[j] < p:
                minpos = min(minpos, box - sum(wins) + dp[j])
        if minpos > r:
            assert rows in (la, mu), (r, rows, minpos)
            found.add(rows)
        totals["wide" if w > p else "narrow"] += 1
    assert found == {la, mu}
    print(r, p, totals["narrow"], totals["wide"])
    return sum(totals.values())


if __name__ == "__main__":
    print("r p narrow wide")
    print("total", sum(test(r) for r in range(4, 25)))

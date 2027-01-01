"""A short independent CW cell-count certificate for the first ten grids.

Use column-major vertex numbers and lexicographic pairs for edges.
For pivot e, delete its intersecting edges one at a time. Once all
have been deleted, e makes the remaining complex a cone. The terms
below are precisely the links taken at the successive deletions.
The minimum chooses a whole valid recurrence, never single entries.
"""
from functools import lru_cache
from itertools import permutations


@lru_cache(None)
def cells(S):
    if not S:
        return (1,)
    neighbors = {e: {f for f in S if f != e and set(f).intersection(e)} for e in S}
    if any(not t for t in neighbors.values()):
        return ()
    candidates = []
    for e in (min(S), max(S)):
        for order in permutations(sorted(neighbors[e])):
            coeff = []
            remaining = S
            for f in order:
                remaining = remaining - {f}
                link = cells(remaining - neighbors[f])
                if link:
                    coeff += [0] * max(0, 1 + len(link) - len(coeff))
                    for j, a in enumerate(link, 1):
                        coeff[j] += a
            candidates.append(tuple(coeff))
    return min(candidates, key=lambda p: (sum(p), p))


def grid(n):
    return frozenset((i,j) for i in range(3*n) for j in (i+1,i+3)
                     if j < 3*n and (j == i+3 or i % 3 != 2))


if __name__ == "__main__":
    expected = (1, 2, 5, 9, 16, 31, 55, 94, 163, 273)
    for n in range(1, 11):
        p = cells(grid(n))
        assert p == (0,)*n + (expected[n-1],) + ((2,) if n == 10 else ())
        print(n, {j:a for j,a in enumerate(p) if a})
    print(cells.cache_info())

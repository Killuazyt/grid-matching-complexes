"""Direct integral check of the near-complete formula through order seven.

Python 3.9+, standard library. A byte for each subset stores the
relative matching status. This calculation has no vertex-cover terms.
"""

from collections import Counter, defaultdict
from functools import lru_cache
from itertools import combinations
from math import factorial

from check_quartic21 import small_smith
from pentagon import require
from plane_faces import boundary


def morse(n, edges, d, bound=None):
    """Degree-truncated edge sets, optionally removing the top face size."""
    m = len(edges)
    upper, free, forbidden = 250, 251, 252
    require(m < upper, "too many bits")
    status = bytearray([forbidden]) * (1 << m)
    deg = [0] * n

    def visit(first, mask, size):
        status[mask] = free
        if bound is not None and size + 1 >= bound:
            return
        for j in range(first, m):
            a, b = edges[j]
            if deg[a] < d and deg[b] < d:
                deg[a] += 1
                deg[b] += 1
                visit(j + 1, mask | (1 << j), size + 1)
                deg[a] -= 1
                deg[b] -= 1

    visit(0, 0, 0)
    count = status.count(free)
    for j in range(m):
        bit = 1 << j
        for start in range(0, len(status), 2 * bit):
            for a in range(start, start + bit):
                if status[a] == free and status[a + bit] == free:
                    status[a] = j
                    status[a + bit] = upper

    @lru_cache(None)
    def project(face):
        flags = status[face]
        if flags == free:
            return {face: 1}
        if flags == upper:
            return {}
        require(flags < m, "invalid facet")
        return simplify(face | (1 << flags), face)

    def simplify(face, skip=None):
        answer = Counter()
        multiplier = 1
        for term, sign in boundary(face):
            if term == skip:
                multiplier = -sign
            else:
                for a, b in project(term).items():
                    answer[a] += sign * b
        return {a: b * multiplier for a, b in answer.items() if b}

    ds = defaultdict(list)
    for face, flag in enumerate(status):
        if flag == free:
            ds[bin(face).count("1")].append(simplify(face))
    project.cache_clear()
    ranks = Counter({k: len(v) for k, v in ds.items()})
    torsion = {}
    for k, v in ds.items():
        factors = small_smith(v)
        ranks[k] -= len(factors)
        ranks[k - 1] -= len(factors)
        if any(t > 1 for t in factors):
            torsion[k - 1] = tuple(t for t in factors if t > 1)
    require(min(ranks.values(), default=0) >= 0, "negative ranks")
    return count, dict(+ranks), torsion


def complete(m):
    return list(combinations(range(m), 2))


def u(m, j):
    return factorial(m) // (2**j * factorial(j) * factorial(m - 2 * j))


def formula(n, ell):
    a = n * (n - 1) // 2 - ell - n
    m = n - 2 * ell
    r = m // 2
    if m < 2:
        return {a + 1: ell - (m == 0)}, {}
    _, ranks, torsion = morse(m, complete(m), 1, r if m % 2 else None)
    # Cohomology in size c takes the torsion of homology in size c-1.
    fitted = Counter({a - k: v for k, v in ranks.items()})
    shifted = {a - k - 1: v for k, v in torsion.items()}
    for j in range(r + m % 2):
        fitted[a + 2 - m + j] += ell * u(m, j)
    if not m % 2:
        fitted[a + 1 - r] += ell * u(m, r)
    return dict(+fitted), shifted


def main():
    count = 0
    for n in range(4, 8):
        edges = complete(n)
        for ell in range(1 + n // 2):
            faces, ranks, tors = morse(n, edges, n - 3)
            require(
                (ranks, tors) == formula(n, ell), n, ell, ranks, tors, formula(n, ell)
            )
            print(n, ell, faces, ranks, tors, flush=True)
            count += 1
            if 2 * ell + 1 < n:
                edges.remove((2 * ell, 2 * ell + 1))
    for d in range(7, 5000):
        if d == 8:
            continue
        m = 10 if d % 2 else 13
        n = d + 3
        require(n >= m and (n - m) % 2 == 0, "matching")
        p = n * (n - 1) // 2 - (n - m) // 2 - n - (m - 1) // 3 - 1
        require(p == d * (d + 2) // 2, "size")
        if d >= (15 if d % 2 else 18):
            max_t = d - (7 if d % 2 else 10)
            require(max_t * (max_t - 2) // 2 >= d - 1, "coverage")
    print(
        count, "complete face calculations agree, threshold arithmetic through d=4999."
    )


if __name__ == "__main__":
    main()

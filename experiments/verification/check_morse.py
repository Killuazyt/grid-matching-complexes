"""Independent finite verification by an acyclic matching on actual grid faces.

This program does not use the strip complex, its pivot code, or its data.
All computations are over Z. Each reduced boundary here is a two-term map.
"""
from collections import Counter
from functools import lru_cache
from itertools import combinations
import sys

size = getattr(int, "bit_count", lambda n: bin(n).count("1"))


def demand(condition, detail):
    if not condition:
        raise ArithmeticError(detail)


def bits(mask):
    while mask:
        b = mask & -mask
        yield b
        mask ^= b


def grid(n, extended):
    edges = []
    for i, j in combinations(range(3*n), 2):
        distance = abs(i//3 - j//3) + abs(i % 3 - j % 3)
        if distance == 1:
            edges.append((i, j))
    leaves = [(3*n-3+i, 3*n+i) for i in (1, 0, 2)] if extended else []
    edges = sorted(edges + leaves)
    conflicts = {}
    for i, e in enumerate(edges):
        conflicts[1 << i] = sum(1 << j for j, f in enumerate(edges)
                                if e != f and set(e).intersection(f))
    return conflicts, [1 << edges.index(e) for e in leaves]


def add_multiple(target, vector, multiple):
    """Add multiple * vector (an iterable of pairs) to a sparse column."""
    for row, a in vector:
        x = target.get(row, 0) + multiple*a
        if x:
            target[row] = x
        else:
            target.pop(row, None)


def integral_unit_rank(columns):
    """Clear a pivot row by column operations. Stop unless the final map is zero."""
    rank = 0
    while any(columns):
        pivot = next(((j, i, a) for j, col in enumerate(columns)
                      for i, a in col.items() if abs(a) == 1), None)
        demand(pivot is not None, "unresolved nonunit block")
        j, i, a = pivot
        pivot_column = columns.pop(j)
        for col in columns:
            if i in col:
                add_multiple(col, pivot_column.items(), -a*col[i])
        rank += 1
    return rank


def verify(n, kind):
    """kind M = ordinary, E = with leaves, R = chains of the pair (E,M)."""
    demand(kind in ("M", "E", "R"), kind)
    adj, stubs = grid(n, kind != "M")
    full = (1 << len(adj))-1
    # For relative chains, partition by first included leaf in the fixed order.
    if kind == "R":
        start = []
        mask = full
        for w in stubs:
            mask ^= w
            start.append((w, mask & ~adj[w]))
    else:
        start = [(0, full)]

    @lru_cache(None)
    def branch(mask):
        # Ties are broken by increasing edge index.
        v = min(bits(mask), key=lambda b: size(adj[b] & mask))
        order = sorted(bits(adj[v] & mask), key=lambda b: -size(adj[b] & mask))
        return v, order

    @lru_cache(None)
    def critical(mask):
        if not mask:
            return (0,)
        result = []
        for w in branch(mask)[1]:
            mask ^= w
            result.extend(w | face for face in critical(mask & ~adj[w]))
        return tuple(result)

    faces = [w | f for w, mask in start for f in critical(mask)]
    demand(len(set(faces)) == len(faces), "duplicate critical face")
    counts = Counter(map(size, faces))
    demand(0 < len(counts) <= 2 and max(counts)-min(counts) <= 1, counts)

    def status(face):
        # Return -1 for zero in the quotient or a matched upper face,
        # 0 for a critical face, and the added edge for a matched lower face.
        for forced, mask in start:
            if forced == 0 or forced & face:
                break
        else:
            return -1
        while mask:
            v, order = branch(mask)
            if face & v:
                return -1
            for w in order:
                mask ^= w
                if w & face:
                    mask &= ~adj[w]
                    break
            else:
                return v
        return 0

    for f in faces:
        demand(status(f) == 0, "face classification disagrees")
        demand(all(not adj[e] & f for e in bits(f)), "not a matching")
        demand(kind != "R" or any(b & f for b in stubs), "relative support")

    def boundary(face, omit=0):
        result = {}
        sign = 1
        for w in bits(face):
            if w != omit:
                add_multiple(result, project(face ^ w), sign)
            sign = -sign
        return result

    @lru_cache(maxsize=200000)
    def project(face):
        v = status(face)
        if v == -1:
            return ()
        if v == 0:
            return ((face, 1),)
        incidence = (-1)**size(face & (v-1))
        return tuple((i, -incidence*a) for i, a in boundary(face | v, v).items())

    d = min(counts)
    lower = {f for f in faces if size(f) == d}
    cols = [boundary(f) for f in faces if size(f) == d+1]
    demand(all(set(col) <= lower for col in cols), "unrecognized target")
    entries = sum(map(len, cols))
    rank = integral_unit_rank(cols)
    project.cache_clear()
    critical.cache_clear()
    branch.cache_clear()
    result = {k-1: value-rank for k, value in counts.items() if value != rank}
    print(f"{kind}{n:02}   {counts[d]:4}  {counts[d+1]:4}   {entries:4}   "
          f"{rank:4}   {dict(sorted(result.items()))}")
    return result


if __name__ == "__main__":
    if len(sys.argv) != 1:
        raise SystemExit("usage: python3 check_morse.py")
    print("case   low  high    nnz   rank   homology (dimension: free rank)")
    for n, b in enumerate([1, 2, 5, 9, 16, 31, 55, 94, 163], 1):
        demand(verify(n, "M") == {n-1: b}, n)
    demand(verify(10, "M") == {9: 273, 10: 2}, "ordinary")
    demand(verify(10, "E") == {10: 320}, "extended")
    demand(verify(10, "R") == {10: 591}, "relative")

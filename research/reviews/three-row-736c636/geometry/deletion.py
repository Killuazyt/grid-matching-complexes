#!/usr/bin/env python3
"""Find and replay finite CW cell counts on the open 3 by n grid, n <= 10.

Run with Python 3.9 or later. The search uses a signed count for pruning.
Replay uses only the returned choices, the actual edges, and two base cases.
No input files, project code, or third-party packages are used.
"""

from collections import Counter
from functools import lru_cache
from itertools import combinations


def require(condition, message):
    if not condition:
        raise ValueError(message)


def adjacent_pairs(n):
    # The search uses column-major numbering. A vertex is (column, row).
    for col in range(n):
        for row in range(3):
            v = col, row
            if row < 2:
                yield frozenset((v, (col, row + 1)))
            if col < n - 1:
                yield frozenset((v, (col + 1, row)))


def bits(mask):
    while mask:
        i = mask & -mask
        yield i
        mask -= i


def search(n, budget):
    """Return a rooted tree encoded by an index and a table of shared nodes."""
    edges = tuple(adjacent_pairs(n))
    closed = {1 << i: sum(1 << j for j, f in enumerate(edges) if e & f)
              for i, e in enumerate(edges)}
    nodes = [None, None]  # 0 denotes a cone, 1 the complex with just the empty face.

    @lru_cache(None)
    def signed(s):
        if not s:
            return 1
        i = s & -s
        return signed(s - i) - signed(s & ~closed[i])

    def cone(s):
        return any(s & closed[i] == i for i in bits(s))

    @lru_cache(None)
    def visit(s, k, b):
        # Seek U = a*z^k + b*z^(k+1). Evaluation at -1 determines a.
        a = (-1 if k % 2 else 1) * signed(s) + b
        if a < 0:
            return None
        if not s:
            return 1 if (k, b) in ((0, 0), (-1, 1)) else None
        if cone(s):
            return 0 if b == 0 else None
        if k < 0 and (a or b):
            return None
        ids = list(bits(s))
        candidates = []
        for i in set(ids[:4] + ids[-4:]):
            deletion = s - i
            link = s & ~closed[i]
            candidates.append((int(not cone(deletion)) + int(not cone(link)),
                               i, deletion, link))
        for _, i, deletion, link in sorted(candidates):
            # The two subproblems use k and k-1. Distribute b between them.
            left = (-1 if k % 2 else 1) * signed(deletion)
            right = a - b - left
            for share in range(max(0, -left), b + min(0, right) + 1):
                t = visit(link, k - 1, b - share)
                if t is None:
                    continue
                d = visit(deletion, k, share)
                if d is not None:
                    nodes.append((edges[i.bit_length() - 1], d, t))
                    return len(nodes) - 1
        return None

    root = visit((1 << len(edges)) - 1, n, budget)
    require(root is not None, 'Search did not find a witness')
    return root, nodes


def replay(n, root, nodes):
    # Recreate the grid by Manhattan distance and use actual sets of edges.
    vertices = [(c, r) for r in range(3) for c in range(n)]
    grid = frozenset(frozenset((u, v)) for u, v in combinations(vertices, 2)
                     if abs(u[0] - v[0]) + abs(u[1] - v[1]) == 1)
    require(len(grid) == 5 * n - 3, 'Grid has the wrong size')
    used = set()

    def count(s, node):
        if node == 1:
            require(not s, 'An empty leaf retains edges')
            return Counter({0: 1})
        if node == 0:
            require(any(all(e.isdisjoint(f) for f in s if f != e) for e in s),
                    'An alleged cone lacks a disjoint edge')
            return Counter()
        used.add(node)
        edge, d, t = nodes[node]
        require(edge in s and d < node and t < node, 'Invalid deletion node')
        total = count(s - {edge}, d)
        link = count(frozenset(f for f in s if f.isdisjoint(edge)), t)
        for degree, multiplicity in link.items():
            total[degree + 1] += multiplicity
        return total

    result = count(grid, root)
    return dict(sorted(result.items())), len(used)


if __name__ == '__main__':
    expected = (1, 2, 5, 9, 16, 31, 55, 94, 163, 273)
    for length, coefficient in enumerate(expected, 1):
        extra = 2 if length == 10 else 0
        polynomial, distinct = replay(length, *search(length, extra))
        target = {length: coefficient}
        if extra:
            target[length + 1] = extra
        require(polynomial == target, 'Unexpected CW model')
        print(f'n={length:2d}  internal nodes={distinct:3d}  U={polynomial}')

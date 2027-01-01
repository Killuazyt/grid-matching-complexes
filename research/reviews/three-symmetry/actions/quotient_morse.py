"""Direct integral quotient tests in lengths with multiple homology degrees.

Only the final comparison uses trace, defect and path formulas.
All actual matrices use stellar subdivision and a matching on orbit cells.
Run python3 quotient_morse.py. Optional arguments select lengths.
"""

import heapq
import sys
from collections import Counter, defaultdict
from functools import lru_cache

from quotient import add, bitcount, compare, direct_sum_cyclic, indices
from verify import fixed_counts, paths, predict


def orbit_graph(n, g):
    edges = [
        (x, y)
        for x in range(3 * n)
        for y in (x + 3, x + 1)
        if y < 3 * n and (y == x + 3 or x % 3 < 2)
    ]

    def vertex(u):
        x, y = divmod(u, 3)
        return 3 * (x if g == "R" else n - 1 - x) + (y if g == "C" else 2 - y)

    def act(edge):
        return tuple(sorted(map(vertex, edge)))

    free, fixed = [], []
    for e in edges:
        h = act(e)
        if h == e:
            fixed.append(e)
        elif h > e:
            free.extend([e, h])
    count = len(free)
    original = free + fixed
    assert sorted(original) == sorted(edges)
    # Carriers are subsets of original matching-complex vertices.
    carrier = [{i} for i in range(len(edges))]
    for i in range(0, count, 2):
        if set(free[i]).isdisjoint(free[i + 1]):
            carrier.append({i, i + 1})
    mask = []
    for c in carrier:
        mask.append(sum(1 << x for x in set().union(*(set(original[j]) for j in c))))
    conflicts = []
    for i, c in enumerate(carrier):
        val = 0
        for j, b in enumerate(carrier):
            if i == j or c < b or b < c:
                continue
            if mask[i] & mask[j] or (i < count and (i ^ 1) == j):
                val |= 1 << j
        conflicts.append(val)
    return tuple(conflicts), count


def matrices(n, g):
    bad, count = orbit_graph(n, g)
    all_bits = (1 << len(bad)) - 1
    free = (1 << count) - 1
    low = free // 3
    high = low << 1
    fixed = all_bits ^ free
    conflict = {1 << i: v for i, v in enumerate(bad)}

    def first(x):
        return x & -x

    def canonical(f):
        if first(f & free) & high:
            return (f & fixed) | ((f & low) << 1) | ((f & high) >> 1)
        return f

    def layer(f):
        a = first(f & free)
        if a:
            assert a & low
            return a, all_bits & ~((2 * a - 1) | conflict[a])
        return 0, fixed

    @lru_cache(None)
    def branch(a):
        p = min(indices(a), key=lambda i: bitcount(a & conflict[i]))
        nb = a & conflict[p]
        left = a
        children = []
        for h in indices(nb):
            left ^= h
            children.append((h, left & ~conflict[h]))
        return p, nb, tuple(children)

    critical = defaultdict(list)

    def collect(forced, a):
        if not a:
            critical[bitcount(forced)].append(forced)
            return
        for h, b in branch(a)[2]:
            collect(forced | h, b)

    for h in indices(low):
        collect(*layer(h))
    collect(*layer(0))

    empty = {}

    @lru_cache(None)
    def project(face):
        forced, a = layer(face)
        while a:
            p, nb, children = branch(a)
            hit = face & nb
            if not hit:
                if face & p:
                    return empty
                # The matched coface is face | p. Removing a non-forced
                # old vertex other than p leaves another upper face.
                lifted = face | p
                eps = -((-1) ** bitcount(face & (p - 1)))
                out = {}
                for x in indices(forced):
                    y = canonical(lifted ^ x)
                    add(out, project(y), eps * (-1) ** bitcount(lifted & (x - 1)))
                return out or empty
            x = first(hit)
            forced |= x
            a = next(b for h, b in children if h == x)
        assert forced == face
        return {face: 1}

    d, calls = {}, 0
    for q, cells in list(critical.items()):
        for f in cells:
            col = {}
            for k, x in enumerate(indices(f)):
                add(col, project(canonical(f ^ x)), (-1) ** k)
            d[f] = col
        calls += project.cache_info().misses
        project.cache_clear()
    branch.cache_clear()
    for f, col in d.items():
        dd = {}
        for x, c in col.items():
            assert x in d and bitcount(x) + 1 == bitcount(f)
            assert f & free or not x & free
            add(dd, d[x], c)
        assert not dd
    return critical, d, free, calls


def sparse_integral(cols):
    """Unimodular row and column elimination, preferring sparse units."""
    v = list(cols)
    incoming = defaultdict(set)
    for i, col in enumerate(v):
        for j in col:
            incoming[j].add(i)
    heap = []

    def cost(i, j):
        return (len(v[i]) - 1) * (len(incoming[j]) - 1)

    def queue(i):
        for j, a in v[i].items():
            if abs(a) == 1:
                heapq.heappush(heap, (cost(i, j), i, j))

    for i in range(len(v)):
        queue(i)
    units = 0
    while heap:
        old, i, j = heapq.heappop(heap)
        if abs(v[i].get(j, 0)) != 1:
            continue
        if cost(i, j) > old * 2 + 4:
            heapq.heappush(heap, (cost(i, j), i, j))
            continue
        for k in v[i]:
            incoming[k].remove(i)
        for t in sorted(incoming[j]):
            for k in v[t]:
                incoming[k].remove(t)
            add(v[t], v[i], -v[t][j] * v[i][j])
            for k in v[t]:
                incoming[k].add(t)
            queue(t)
        v[i] = {}
        units += 1
    rank, factors = direct_sum_cyclic(col for col in v if col)
    return rank + units, factors


def reduce(groups, d):
    ranks = Counter()
    torsion = defaultdict(tuple)
    for q, group in groups.items():
        if q:
            ranks[q], torsion[q - 1] = sparse_integral(d[f].copy() for f in group)
    return {
        q: (len(v) - ranks[q] - ranks[q + 1], Counter(torsion[q]))
        for q, v in groups.items()
        if len(v) - ranks[q] - ranks[q + 1] or torsion[q]
    }


def compute(n, g):
    groups, d, free, calls = matrices(n, g)
    fg = {q: [f for f in v if not f & free] for q, v in groups.items()}
    fixed = reduce(fg, d)
    assert all(not t for h, t in fixed.values())
    return len(d), calls, {q: h for q, (h, t) in fixed.items()}, reduce(groups, d)


def check(lengths):
    sys.setrecursionlimit(10000)
    history = paths(max(lengths))
    for n in lengths:
        rank, data = predict(n, history)
        for g in "RCH":
            c, k, f, actual = compute(n, g)
            action = {q: (h, *data[g][q]) for q, h in rank.items()}
            assert f == fixed_counts(n, g, history)
            compare(n, action, f, actual)
            print(
                n,
                g,
                "critical",
                c,
                "visits",
                k,
                "fixed",
                dict(sorted(f.items())),
                "quotient",
                {q: (h, t[2]) for q, (h, t) in sorted(actual.items())},
                flush=True,
            )


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without optimization to enable checks")
    check(list(map(int, sys.argv[1:])) or range(2, 11))

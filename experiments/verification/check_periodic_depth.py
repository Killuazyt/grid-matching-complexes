"""Independent geometry test for mixed blocks with periodic boundaries."""

from collections import Counter
from itertools import product
from random import Random

from check_rectangle_depth import choices, pair


def verify_graph(m, n, wrap_y, wrap_x, rng, stats):
    assert m % 3 and n % 3
    assert (not wrap_y or m >= 4) and (not wrap_x or n >= 4)
    a, s = divmod(m, 3)
    b, r = divmod(n, 3)
    points = set(product(range(m), range(n)))
    full = set(product(range(a), range(b)))
    bottom = {(a, j) for j in range(b)}
    right = {(i, b) for i in range(a)}
    edges = set()
    first = []
    for i, j in sorted(points):
        if j + 1 < n or wrap_x:
            e = ((i, j), (i, (j + 1) % n))
            edges.add(e)
            if i < 3 * a and i % 3 == 1 and (j % 3 == 2 or j + 1 == n):
                first.append(e)
        if i + 1 < m or wrap_y:
            e = ((i, j), ((i + 1) % m, j))
            edges.add(e)
            if j < 3 * b and j % 3 == 1 and (i % 3 == 2 or i + 1 == m):
                first.append(e)

    def block(z):
        return z[0] // 3, z[1] // 3

    for yes in choices(first, rng):
        stats["first"] += 1
        taken = {p for e in yes for p in e}
        # For each side midpoint, store the point across that interface.
        opposite = {u: v for e in yes for u, v in (e, e[::-1])}

        def targets(z, axis, types):
            out = {}
            for h in (-1, 1):
                pt = [3 * z[0] + 1, 3 * z[1] + 1]
                pt[axis] += h
                t = opposite.get(tuple(pt))
                if t is not None and block(t) in types:
                    out[h] = t
            return out

        h = bottom.copy()
        loops = 0
        while True:
            u = {z for z in full if targets(z, 0, h)}
            v = (full - u) | right
            new = bottom | {z for z in u if not targets(z, 1, v)}
            assert h <= new
            loops += 1
            if new == h:
                break
            h = new
        stats["max passes"] = max(stats["max passes"], loops)

        pure, groups = {}, []
        for i, j in h:
            for y in range(3 * i, min(m, 3 * i + 3)):
                pure[y, 3 * j + 1] = tuple((y, 3 * j + k) for k in range(3))
        for i, j in v:
            for x in range(3 * j, min(n, 3 * j + 3)):
                pure[3 * i + 1, x] = tuple((3 * i + k, x) for k in range(3))
        if r == 2:
            for y in range(3 * a, m):
                groups.append(((y, n - 2), (y, n - 1)))
        else:
            groups.append(tuple((y, n - 1) for y in range(3 * a, m)))

        for z in full - h - v:
            vertical, horizontal = targets(z, 0, h), targets(z, 1, v)
            assert vertical and horizontal
            stats[len(vertical), len(horizontal)] += 1
            y, x = 3 * z[0] + 1, 3 * z[1] + 1
            for center in (*vertical.values(), *horizontal.values()):
                assert center in taken
                pure.pop(center)
            for i, j in product((-1, 1), repeat=2):
                ends = []
                if i in vertical:
                    ends.append((vertical[i][0], x + j))
                if j in horizontal:
                    ends.append((y + i, horizontal[j][1]))
                if ends:
                    group = (ends[0], (y + i, x + j), *ends[1:])
                    assert taken.isdisjoint(group)
                    groups.append(group)
            rows = [y + k for k in (-1, 0, 1) if k not in vertical]
            cols = [x + k for k in (-1, 0, 1) if k not in horizontal]
            if len(cols) == 2:
                for i in rows:
                    groups.append(tuple((i, j) for j in cols))
            else:
                groups.append(tuple((i, x) for i in rows))

        pair(groups, pure, yes)
        assert taken.isdisjoint(pure)
        second = sorted(
            (p, q) for p, q in edges.difference(first) if p in pure and q in pure
        )
        live_edges = edges.difference(first, second)
        for more in choices(second, rng):
            stats["second"] += 1
            deleted = taken | {z for e in more for z in e}
            triples = pure.copy()
            partition = groups.copy()
            pair(partition, triples, more)
            partition += list(triples.values())
            assert len(partition) <= (m * n + 2) // 3
            neigh = {z: set() for z in points - deleted}
            for u, w in live_edges:
                if u in neigh and w in neigh:
                    neigh[u].add(w)
                    neigh[w].add(u)
            cover = []
            for piece in partition:
                assert set(piece) <= points
                active = [z for z in piece if z not in deleted]
                cover.extend(active)
                for p, q in zip(active, active[1:]):
                    assert q in neigh[p]
                if len(active) == 3:
                    p, q, t = active
                    assert neigh[q] == {p, t} and t not in neigh[p]
            assert set(cover) == set(neigh) and len(cover) == len(neigh)


def main():
    if not __debug__:
        raise RuntimeError("enable assertions")
    stats = Counter()
    sizes = (1, 2, 4, 5, 7)
    for m, n in product(sizes, repeat=2):
        for v, h in ((True, True), (True, False), (False, True)):
            if (v and m < 4) or (h and n < 4):
                continue
            verify_graph(m, n, v, h, None, stats)
    print("All small branches", stats)
    rng = Random(123)
    sizes = [n for n in range(4, 36) if n % 3]
    for _ in range(800):
        m, n = rng.choices(sizes, k=2)
        verify_graph(m, n, True, True, rng, stats)
    print("Including 800 larger tori", stats)
    assert all(stats[i, j] for i, j in product((1, 2), repeat=2))


if __name__ == "__main__":
    main()

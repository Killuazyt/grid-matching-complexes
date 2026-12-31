"""Check the two rounds of questions in research/proofs/rectangle-depth.md.

Every matching subset of each round is tried through 8 by 8, inclusive.
The test constructs the surviving graph explicitly. The proof is uniform
in both lengths and does not need this enumeration.
"""

from collections import Counter
from itertools import product
from random import Random


def rectangle(m, n):
    points = set(product(range(m), range(n)))
    edges = set()
    for a, b in points:
        for q in [(a + 1, b), (a, b + 1)]:
            if q in points:
                edges.add(((a, b), q))
    return points, edges


def questions(m, n):
    """Middle edge of every common boundary of length three."""
    vertical = [
        ((r - 1, c), (r, c)) for r in range(3, m, 3) for c in range(1, n - 1, 3)
    ]
    horizontal = [
        ((r, c - 1), (r, c)) for c in range(3, n, 3) for r in range(1, m - 1, 3)
    ]
    return vertical + horizontal


def choices(edges, random):
    if random is not None:
        order = list(edges)
        random.shuffle(order)
        used, yes = set(), set()
        for x, y in order:
            if x not in used and y not in used and random.randrange(4):
                used.update((x, y))
                yes.add((x, y))
        yield yes
        return

    def solve(i, used):
        if i == len(edges):
            yield set()
            return
        x, y = edges[i]
        yield from solve(i + 1, used)
        if x not in used and y not in used:
            for yes in solve(i + 1, used | {x, y}):
                yield yes | {(x, y)}

    yield from solve(0, set())


def layout(m, n, gone, stats):
    """Return initial pure triples plus completed turns and corner groups."""
    a, b = m // 3, n // 3
    pure = {}
    groups = []
    mixed = []
    below_h = set(range(b)) if m % 3 else set()
    for r in range(3 * a, m):
        for j in range(b):
            c = 3 * j
            pure[r, c + 1] = ((r, c), (r, c + 1), (r, c + 2))
        if n % 3:
            groups.append(tuple((r, c) for c in range(3 * b, n)))
    if m % 3 == 2 and n % 3 == 1:
        u, v = groups
        groups = [u + v]
    for i in reversed(range(a)):
        r = 3 * i
        vertical = {
            j for j in range(b) if (r + 2, 3 * j + 1) not in gone or j not in below_h
        }
        if n % 3:
            vertical.add(b)
        below_h = set()
        for j in range(b + bool(n % 3)):
            c = 3 * j
            if j in vertical:
                for y in range(c, min(c + 3, n)):
                    pure[r + 1, y] = ((r, y), (r + 1, y), (r + 2, y))
                continue
            turns = [
                side
                for side in (-1, 1)
                if j + side in vertical and (r + 1, c + 1 + side) in gone
            ]
            if turns:
                mixed.append((r, c, turns))
            else:
                below_h.add(j)
                for x in range(r, r + 3):
                    pure[x, c + 1] = ((x, c), (x, c + 1), (x, c + 2))

    positions = {(r, c) for r, c, _ in mixed}
    for r, c, turns in mixed:
        stats[tuple(turns)] += 1
        if (r, c + 3) in positions and (r + 1, c + 2) in gone:
            stats["mixed pair"] += 1
        lower = pure.pop((r + 3, c + 1))
        assert lower[1] in gone
        for sign in turns:
            y = c + 1 + sign
            one = pure.pop((r + 1, y + sign))
            assert one[1] in gone and (r + 3, y) in lower
            # Actual P3, with its middle at the inner corner.
            groups.append((one[2], (r + 2, y), (r + 3, y)))
            groups.append((one[0], (r, y)))
        if len(turns) == 2:
            groups.append(((r, c + 1), (r + 1, c + 1)))
        else:
            y = c + 1 - turns[0]
            if (r, c + 1) in gone and (r + 1, y) in gone:
                stats["both optional vertices missing"] += 1
            groups.append(((r + 2, y), (r + 3, y)))
            for x in (r, r + 1):
                groups.append(((x, c + 1), (x, y)))
    return pure, groups


def pair(groups, pure, fixed):
    """Pair the two ends of parallel triples with matched centres."""
    for x, y in fixed:
        if x not in pure and y not in pure:
            continue
        a, u, b = pure.pop(x)
        d, v, e = pure.pop(y)
        assert u == x and v == y
        groups.extend(((a, d), (b, e)))


def test(m, n, random, stats):
    points, edges = rectangle(m, n)
    first = questions(m, n)
    assert set(first) <= edges
    assert len(set(x for e in first for x in e)) == 2 * len(first)
    for fixed in choices(first, random):
        stats["first"] += 1
        gone = {x for e in fixed for x in e}
        pure, groups = layout(m, n, gone, stats)
        pair(groups, pure, fixed)
        assert pure.keys().isdisjoint(gone)
        second = sorted(
            (x, y) for x, y in edges.difference(first) if x in pure and y in pure
        )
        remaining = edges.difference(first, second)
        for extra in choices(second, random):
            stats["second"] += 1
            removed = gone | {x for e in extra for x in e}
            triples, final = pure.copy(), groups.copy()
            pair(final, triples, extra)
            final += list(triples.values())
            assert len(final) <= (m * n + 2) // 3
            live = points - removed
            adj = {x: set() for x in live}
            for x, y in remaining:
                if x in live and y in live:
                    adj[x].add(y)
                    adj[y].add(x)
            seen = set()
            for group in final:
                assert len(set(group)) == len(group) and set(group) <= points
                block = [x for x in group if x not in removed]
                assert seen.isdisjoint(block)
                seen.update(block)
                for u, v in zip(block, block[1:]):
                    assert v in adj[u]
                if len(block) == 3:
                    a, z, b = block
                    assert adj[z] == {a, b} and b not in adj[a]
            assert seen == live


def main():
    if not __debug__:
        raise RuntimeError("run without -O so that the graph tests are active")
    stats = Counter()
    for m, n in product(range(1, 9), repeat=2):
        test(m, n, None, stats)
    assert stats[-1, 1] and stats[-1,] and stats[1,]
    print("All 64 rectangles through 8 by 8:", stats)
    random = Random(125)
    stats = Counter()
    for _ in range(500):
        test(random.randrange(9, 44), random.randrange(9, 44), random, stats)
    assert stats["mixed pair"] > 0 and stats["both optional vertices missing"] > 0
    print("500 reproducible larger branches:", stats)


if __name__ == "__main__":
    main()

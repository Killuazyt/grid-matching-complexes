"""Test the odd path-and-square criterion against full matching matrices.

Python 3.9+, standard library. A graph is a tuple of endpoint pairs.
The graph algorithm and matrix algorithm share only the input edge list.
"""

from collections import Counter
from itertools import combinations
from random import Random

from check_first_homotopy import representatives
from check_line_graphs import extend, boundary
from pentagon import require


def vertices(edges):
    return frozenset(x for e in edges for x in e)


def components(edges):
    remaining = set(vertices(edges))
    parts = []
    while remaining:
        new = {remaining.pop()}
        known = set()
        while new:
            known |= new
            new = {y for e in edges if known.intersection(e) for y in e} - known
            remaining -= new
        parts.append(tuple(e for e in edges if known.intersection(e)))
    return parts


def square(edges):
    if len(vertices(edges)) != 4:
        return False
    # On four vertices two perfect matchings with distinct endpoint
    # pairs in the simple graph are precisely a four-cycle.
    return sum(not set(e) & set(f) for e, f in combinations(set(edges), 2)) >= 2


def paths(edges, lengths):
    graph = {v: set() for v in vertices(edges)}
    for i, j in edges:
        graph[i].add(j)
        graph[j].add(i)

    def walk(left, lengths, last=-1):
        if not lengths:
            return True
        if sum(lengths) > len(left):
            return False
        candidates = left if last == -1 else left & graph[last]
        for v in candidates:
            if lengths[0] == 1:
                if walk(left - {v}, lengths[1:]):
                    return True
            elif walk(left - {v}, (lengths[0] - 1,) + lengths[1:], v):
                return True
        return False

    return walk(set(graph), lengths)


def terminal(edges, p):
    parts = components(edges)
    bad = [c for c in parts if not square(c)]
    if len(bad) != 1:
        return False
    D = bad[0]
    b = p - len(parts) + 1
    n = len(vertices(D))
    if b == 2 and n in (6, 7) and (paths(D, (6,)) or paths(D, (3, 4))):
        return True
    if b == 3 and n == 10 and paths(D, (6, 4)):
        return True
    for e in D:
        tail = tuple(x for x in D if not set(x) & set(e))
        if len(D) - len(tail) < 2:
            continue
        extra = components(tail)
        if len(extra) == b - 1 and all(square(c) for c in extra):
            return True
    return False


def short_terminal(edges, p):
    """The two alternatives in the line graph manuscript, including split D."""
    for e in edges:
        tail = tuple(f for f in edges if set(e).isdisjoint(f))
        if len(tail) + 2 <= len(edges):
            extra = components(tail)
            if len(extra) == p - 1 and all(square(c) for c in extra):
                return True
    parts = components(edges)
    for t in (1, 2):
        n = p - 1 - t
        if n < 0 or len(parts) - n not in (1, 2):
            continue
        for outside in combinations(range(len(parts)), n):
            if not all(square(parts[i]) for i in outside):
                continue
            D = tuple(e for i, C in enumerate(parts) if i not in outside for e in C)
            if len(vertices(D)) == 3 * t + 4 and paths(D, (3 * t, 4)):
                return True
    return False


def certificate(edges, F, test=terminal):
    k = (len(F) - 1) // 2
    for w in range(k + 1):
        for W in combinations([i for i in range(len(edges)) if i not in F], w):
            used = vertices(edges[i] for i in W)
            if len(used) != 2 * w:
                continue
            R = tuple(e for e in edges if used.isdisjoint(e))
            if test(R, k + 1 - w):
                return W
    return None


def matchings(edges):
    levels = [[()]]
    while levels[-1]:
        ms = []
        for sigma in levels[-1]:
            occupied = vertices(edges[i] for i in sigma)
            for j in range(sigma[-1] + 1 if sigma else 0, len(edges)):
                if occupied.isdisjoint(edges[j]):
                    ms.append(sigma + (j,))
        levels.append(ms)
    return levels[:-1]


def direct(levels, k):
    down = {}
    up = {}
    for c in levels[k + 1]:
        extend(down, boundary(c), 3)
    if k + 2 < len(levels):
        for c in levels[k + 2]:
            extend(up, boundary(c), 3)
    return len(levels[k + 1]) - len(down) - len(up)


def audit(edges, scores, all_bases=True):
    levels = matchings(edges)
    mu = len(levels) - 1
    if mu % 2 == 0:
        return
    k = mu // 2
    value = direct(levels, k)
    require(value >= 0, "rank")
    bases = levels[-1]
    if not all_bases:
        bases = bases[:1] + bases[1:][-1:]
    for F in bases:
        for test in (terminal, short_terminal):
            result = certificate(edges, F, test)
            require(
                (result is not None) == (value > 0),
                "mismatch",
                test.__name__,
                edges,
                F,
                value,
                result,
            )
    scores[mu, bool(value)] += len(bases)


def main():
    scores = Counter()
    for _, E in representatives():
        audit(tuple(E), scores)
    print(
        "seven vertices, (matching number, nonzero) and maximum matching tests",
        sorted(scores.items()),
    )
    scores.clear()
    rng = Random(95132)
    for n, trials in [(9, 80), (10, 90), (11, 25), (12, 30), (14, 15)]:
        for j in range(trials):
            E = list(combinations(range(n), 2))
            rng.shuffle(E)
            E = E[: n + rng.randrange(7)]
            if j % 3 == 0:
                E.extend(rng.choices(E, k=2))
            audit(tuple(E), scores, False)
    for n in (3, 5):
        audit(tuple((x, n + y) for x in range(n) for y in range(n)), scores, False)
    audit(
        tuple((i, i + 1) for i in range(0, 14, 2))
        + tuple((i, i + 1) for i in range(1, 13, 2)),
        scores,
        False,
    )
    print("additional tests", sorted(scores.items()))


if __name__ == "__main__":
    main()

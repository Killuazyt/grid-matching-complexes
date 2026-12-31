"""Relative elementary collapses in the seven-vertex case.

Run with Python 3.9 or later. Only standard-library modules are used.
The four host graphs are the non-bipyramid templates in Xu, Lemma 4.1.
"""

from collections import Counter
from itertools import combinations, permutations


def edge(i, j):
    return tuple(sorted((i, j)))


def hosts():
    stacked = {(0, 1), (2, 3), (2, 4), (4, 5)}
    stacked.update((a, b) for a in (0, 1) for b in range(2, 6))
    octahedron = set(combinations(range(6), 2)) - {(0, 1), (2, 3), (4, 5)}
    for name, graph, face in [
        ("S013", stacked, (0, 1, 3)),
        ("S023", stacked, (0, 2, 3)),
        ("S024", stacked, (0, 2, 4)),
        ("O024", octahedron, (0, 2, 4)),
    ]:
        yield name, graph | {(i, 6) for i in face}


def patterns():
    cycle = [(i, (i + 1) % 6) for i in range(6)]
    two_parts = [(0, 1), (1, 2), (2, 0), (3, 4), (4, 5)]
    for pattern in [cycle, two_parts]:
        yield {
            frozenset(edge(p[i], p[j]) for i, j in pattern)
            for p in permutations(range(7))
        }


def triangles(graph):
    return {
        frozenset(f)
        for f in combinations(sorted(graph), 3)
        if len({v for e in f for v in e}) == 6
    }


def check_relative(faces, chosen):
    outside = {t for t in faces if not t <= chosen}
    rounds = 0
    while outside:
        degrees = Counter(t - {x} for t in outside for x in t)
        removable = {
            t
            for t in outside
            if any(degrees[t - {x}] == 1 and not (t - {x} <= chosen) for x in t)
        }
        if not removable:
            raise AssertionError((chosen, outside))
        outside -= removable
        rounds += 1
    return rounds


def main():
    cycle, two_parts = patterns()
    print("host triangles C6 rounds C3+P3 rounds")
    for name, graph in hosts():
        faces = triangles(graph)
        data = []
        for candidates in [cycle, two_parts]:
            depths = [check_relative(faces, j) for j in candidates if j <= graph]
            data.extend((len(depths), max(depths)))
        print(name, len(faces), *data)


if __name__ == "__main__":
    main()

"""Check the integer identity dX = 15 Gamma in the labelled matching complex.

No orbit boundary matrix, division or modular arithmetic is used here.
See research/proofs/complete-fourteen.md for the group and orientations.
"""

import csv
from collections import defaultdict
from itertools import product
from pathlib import Path

TABLE = Path(__file__).resolve().parents[1] / "results" / "k14-filling.csv"


def read_table():
    with TABLE.open(encoding="ascii", newline="") as stream:
        data = csv.reader(stream)
        assert next(data) == ["coefficient", "orbit_size"] + [
            x + str(i) for i in range(1, 7) for x in ("a", "b")
        ]
        for row in data:
            weight, size, *points = map(int, row)
            assert weight and len(points) == 12
            pairs = list(zip(points[::2], points[1::2]))
            assert all(0 <= u < v < 14 for u, v in pairs)
            yield bytes(edge(u, v) for u, v in pairs), weight, size


def edge(i, j):
    return min(i, j) * 14 + max(i, j)


def standard(raw):
    # Inserting at the left, across the already sorted suffix.
    result = []
    parity = 1
    for x in reversed(raw):
        i = 0
        while i < len(result) and result[i] < x:
            i += 1
        if i % 2:
            parity = -parity
        result.insert(i, x)
    return bytes(result), parity


def generators():
    # Pentagon rotation. Then reflect the pentagon, reverse one of
    # the triples, or exchange the first two triples. Only the rotation
    # acts on Gamma by the positive sign.
    def labels(p):
        return bytes(edge(p[i], p[j]) for i in range(14) for j in range(14))

    yield labels([1, 2, 3, 4, 0] + list(range(5, 14))), 1
    for swaps in (
        [(1, 4), (2, 3)],
        [(5, 7)],
        [(8, 10)],
        [(11, 13)],
        [(5, 8), (6, 9), (7, 10)],
    ):
        p = list(range(14))
        for i, j in swaps:
            p[i], p[j] = p[j], p[i]
        yield labels(p), -1


def orbit(start, transformations):
    assert len(start) == 6 and bytes(sorted(start)) == start
    pairs = [divmod(x, 14) for x in start]
    assert all(i < j < 14 for i, j in pairs)
    assert len(set().union(*map(set, pairs))) == 12
    part = {start: 1}
    queue = [start]
    for face in queue:
        for p, char in transformations:
            new, s = standard([p[x] for x in face])
            weight = part[face] * s * char
            if new in part:
                assert part[new] == weight
            else:
                part[new] = weight
                queue.append(new)
    return part


def generator():
    polygon = [edge(x, (x + 1) % 5) for x in range(5)]
    for i in range(5):
        for a, b, c in product((0, 1), repeat=3):
            ordered = [
                polygon[i],
                polygon[(i + 2) % 5],
                edge(5 + a, 6 + a),
                edge(8 + b, 9 + b),
                edge(11 + c, 12 + c),
            ]
            face, orientation = standard(ordered)
            yield face, orientation * (-1) ** (a + b + c)


def run(table):
    transforms = list(generators())
    claimed = dict(generator())
    assert len(claimed) == 40
    boundary = defaultdict(int)
    used = set()
    count = 0
    for face, weight, size in table:
        assert type(weight) is int
        images = orbit(face, transforms)
        assert len(images) == size
        assert used.isdisjoint(images)
        used.update(images)
        count += 1
        for f, sign in images.items():
            value = sign * weight
            for i in range(6):
                boundary[f[:i] + f[i + 1 :]] += value
                value = -value
    answer = {f: c for f, c in boundary.items() if c}
    assert answer == {f: 15 * c for f, c in claimed.items()}
    assert (count, len(used), len(boundary)) == (1967, 288400, 559760)
    print("nonzero orbits", count, "expanded 6-matchings", len(used))
    print("encountered 5-matchings", len(boundary), "nonzero", len(answer))
    print("integral boundary is 15 times the specified cycle")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O")
    run(read_table())

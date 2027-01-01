#!/usr/bin/env python3
"""Check the finite and repeated letters of an elementary grid-sphere library."""

from collections import Counter
from itertools import combinations, product

if not __debug__:
    raise SystemExit("Run without -O to enable the verification checks.")

SHAPES = {
    "L": "b3 b2 a2 a1 b1 c1 c2 c3",
    "R": "c2 c3 b3 a3 a2 b2 b1 c1",
    "Q": "b1 b2 b3 b4 c4 c3 c2 c1",
    "A": "a1 a2 a3",
    "B": "b1 b2 b3",
    "X": "a1 a2 b2",
    "Y": "b1 c1 c2",
    "I": "a1 b1 c1",
    "Z": "a1 b1 b2 b3 c3 c4 b4 b5 b6 a6 a5 a4 a3 a2",
}


LIBRARY = [
    [
        "L1.147 A3.1 Q4.147 A6.1 Q8.035 A9.1",
        "I1.1 l2.025 a4.1 q5.147 a7.1 r9.025",
        "l1.147 a3.1 q4.257 a6.1 y8.1 Q9.035 A10.1",
        "q1.257 a1.0 x4.0 A5.0 Q6.147 A8.0 R10.035",
        "q1.025 a1.1 a4.1 q5.147 a7.1 q9.035 a10.1",
        "I1.1 l2.025 a4.1 q5.147 a7.1 q9.035 a10.1",
        "I1.0 q2.257 a2.0 a5.0 q6.136 a8.0 r10.035",
        "I1.1 I2.0 l3.035 a5.0 q6.136 a8.0 r10.035",
        "Z4.1469C l1.146 r10.025 a3.0 a8.1",
    ],
    [
        "L1.035 A3.0 Q4.147 A6.0 R8.035",
        "L1.147 A3.1 Q4.257 A6.1 Y8.1 r9.025",
        "q1.257 a1.0 a4.0 q5.147 a7.0 r9.035",
        "l1.147 x3.1 A4.1 Q5.147 A7.1 Q9.035 A10.1",
        "l1.147 a3.1 q4.136 a6.1 y8.1 Y9.0 r10.035",
        "q1.025 a1.1 a4.1 q5.257 a7.1 y9.1 R10.025",
        "y1.0 x1.1 l3.025 a5.1 q6.147 a8.1 r10.025",
        "I1.0 l2.035 x4.0 A5.0 Q6.147 A8.0 R10.035",
        "I1.1 l2.025 a4.1 q5.257 a7.1 y9.1 R10.025",
    ],
    [
        "l1.035 x3.0 A4.0 Q5.147 A7.0 R9.035",
        "l1.147 x3.1 X4.1 a5.1 q6.147 a8.1 r10.025",
        "l1.147 x3.1 A4.1 Q5.257 A7.1 Y9.1 r10.025",
    ],
]

# A tuple means fixed prefix, q copies of the middle part shifted by
# 0,3,...,3(q-1) columns, then the suffix shifted by 3q columns.
FAMILIES = [
    ("L1.035", "A3.0 B4.1 a4.0", "A3.0 Q4.147 A6.0 R8.035"),
    ("q1.257", "A5.0 B5.1 a1.0", "a1.0 a4.0 q5.147 a7.0 r9.035"),
    ("l1.035 x3.0", "A4.0 B5.0 a5.1", "A4.0 Q5.147 A7.0 R9.035"),
    ("q1.257 a1.0 x4.0", "A5.0 B6.0 a6.1", "A5.0 Q6.147 A8.0 R10.035"),
]
WIDTH = (10, 11, 11, 12)


def vertex(name):
    return ("abc".index(name[0]), int(name[1:]))


def edge(v, w):
    assert abs(v[0] - w[0]) + abs(v[1] - w[1]) == 1
    return frozenset((v, w))


def first_column(e):
    return min(j for r, j in e)


def translate(spec, d):
    for tok in spec.split():
        t, indices = tok.split(".")
        yield t[0] + str(int(t[1:]) + d) + "." + indices


def repeated(family, q):
    left, middle, right = FAMILIES[family]
    yield from left.split()
    for k in range(q):
        yield from translate(middle, 3 * k)
    yield from translate(right, 3 * q)


def read(tokens, flip, ordinary=True):
    support = set()
    covered = set()
    marked = set()
    for piece in tokens:
        t, d = piece.split(".")
        shape = t[0].swapcase() if flip else t[0]
        p = []
        for name in SHAPES[shape.upper()].split():
            r, j = vertex(name)
            p.append((r if shape.isupper() else 2 - r, j + int(t[1:]) - 1))
        assert len(set(p)) == len(p) and covered.isdisjoint(p)
        covered.update(p)
        pairs = zip(p, p[1:] + p[: int(len(p) > 3)])
        edges = [edge(v, w) for v, w in pairs]
        length = len(edges)
        labels = tuple(int(x, 16) for x in d)
        if length == 2:
            assert labels in [(0,), (1,)]
        else:
            assert length in (8, 14)
            gaps = [2] + [3] * ((length - 2) // 3)
            cyclic = sorted(labels)
            actual = [j - i for i, j in zip(cyclic, cyclic[1:] + [cyclic[0] + length])]
            assert sorted(actual) == gaps
        support.update(edges)
        marked.update(edges[i] for i in labels)
    width = max(j for r, j in covered)
    assert covered == set(product(range(3), range(1, width + 1)))
    assert len(marked) == width + 1
    used = set().union(*marked)
    assert len(used) == 2 * len(marked)
    free = covered - used
    assert all(abs(r - s) + abs(j - k) > 1 for (r, j), (s, k) in combinations(free, 2))
    left = {r for r, j in free if j == 1}
    right = {r for r, j in free if j == width}
    if ordinary:
        assert left <= {0, 2} and right <= {1}
    return width, support, marked, free, not left


def path_support(paths):
    result = set()
    for names in paths:
        p = list(map(vertex, names.split()))
        result.update(edge(v, w) for v, w in zip(p, p[1:]))
    return result


G = path_support(["a1 a2 a3", "b1 b2 b3", "c1 c2 c3"])
E = path_support(["b1 a1 a2", "c1 c2 c3", "b2 b3 a3"])


def excludes(marked, width, support):
    # This includes marked edges crossing the final seam of the other block.
    return any(first_column(e) <= width for e in marked - support)


def small_opponents(tile):
    _, _, marked, _, special = tile
    assert excludes(marked, 3, G)
    assert excludes(marked, 3, E)
    cuts = {first_column(e) for e in marked if len({r for r, j in e}) == 1}
    assert cuts.intersection(range(2, 7))
    if special:
        assert 1 in cuts


def word(tile):
    # The encoded symbols use outgoing horizontal edges and vertical edges.
    n, S, F, U, _ = tile

    def edgeset(T, k):
        return frozenset(
            frozenset((r, j - k) for r, j in e) for e in T if first_column(e) == k
        )

    return [
        (edgeset(S, k), edgeset(F, k), frozenset(r for r, j in U if j == k))
        for k in range(1, n + 1)
    ]


def check():
    levels = [
        [read(s.split(), flip) for s in level for flip in (False, True)]
        for level in LIBRARY
    ]
    assert list(map(len, levels)) == [18, 18, 6]
    finite = sum(levels, [])
    assert Counter(t[0] for t in finite) == {10: 2, 11: 10, 12: 30}
    assert Counter(t[0] for t in finite if t[-1]) == {10: 2, 11: 4, 12: 2}
    families = []
    for i in range(4):
        group = []
        for q in range(1, 8):
            for flip in (False, True):
                t = read(repeated(i, q), flip)
                assert t[0] == WIDTH[i] + 3 * q and t[-1]
                group.append(t)
        # At q>=2 the word is a five-symbol head, q-2 repeats of a
        # three-symbol block, and a fixed tail. See proof.md for why.
        for flip in (0, 1):
            sample = [word(t) for t in group[flip::2]]
            head = sample[1][:5]
            body = sample[2][5:8]
            tail = sample[1][5:]
            for q in range(2, 8):
                assert sample[q - 1] == head + body * (q - 2) + tail
        families.append(group)
    # Preserve the order of the table rows, each immediately followed by its
    # reflection. Insert family 3 after the fourth pair, then 0,1,2 at the end.
    order = finite[:8] + families[3] + finite[8:] + sum(families[:3], [])
    for t in order:
        small_opponents(t)
    for t, u in combinations(order, 2):
        assert excludes(t[2], u[0], u[1]), (order.index(t), order.index(u))
    print(
        "Verified 42 finite letters, 8 repeated types and",
        len(order) * (len(order) - 1) // 2,
        "directed exclusions.",
    )
    print("Widths 10,11,12 have counts 2,10,30 and special counts 2,4,2.")


if __name__ == "__main__":
    check()

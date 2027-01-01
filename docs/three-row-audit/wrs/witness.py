"""Check the local overlap with He, Thm 1, and two simultaneous extensions.

Use a,b,c from row zero and local columns 1,...,12. At the perimeter of
the upper rectangle go clockwise starting from the upper left corner.
The orientation of the two-sphere is derived from the boundary, so one
can compare the printed coefficients with (1) on p. 2 of WRS-P005521-v1.
"""

from collections import defaultdict
from itertools import combinations
from math import prod


def cycle():
    sides = {tuple(sorted((i, (i + 2) % 8, (i + 5) % 8))) for i in range(8)}
    disks = {(0, 2, 4), (0, 4, 6), (1, 3, 5), (1, 5, 7)}
    triangles = sides | disks
    around = defaultdict(list)
    for t in triangles:
        assert all((a - b) % 8 not in (1, 7) for a, b in combinations(t, 2))
        for i in range(3):
            around[t[:i] + t[i + 1 :]].append((t, (-1) ** i))
    assert len(triangles) == 12 and len(around) == 18
    sign = {(0, 2, 4): 1}
    for _ in triangles:
        for (a, i), (b, j) in around.values():
            if a in sign:
                sign.setdefault(b, -i * j * sign[a])
            if b in sign:
                sign.setdefault(a, -i * j * sign[b])
    assert len(sign) == len(triangles)
    for terms in around.values():
        assert sum(sign[t] * c for t, c in terms) == 0
    return sign


def perimeter(k):
    v = [(0, i) for i in range(k, k + 4)] + [(1, i) for i in reversed(range(k, k + 4))]
    return [frozenset((v[i - 1], v[i % 8])) for i in range(1, 9)]


def tile(s, triples, right, flip):
    def edge(e):
        return frozenset((2 - r if flip else r, c) for r, c in e)

    marked, support = set(), set()
    coeff = prod(s[t] for t in triples)
    for i, t in enumerate(triples):
        edges = list(map(edge, perimeter(4 * i + 1)))
        support.update(edges)
        marked.update(edges[j] for j in t)
    for k in (1, 4, 7, 10):
        paths = [edge(((2, j), (2, j + 1))) for j in (k, k + 1)]
        support.update(paths)
        marked.add(paths[int(right)])
        coeff *= 1 if right else -1
    all_vertices = {(r, c) for r in range(3) for c in range(1, 13)}
    used = set().union(*marked)
    assert len(used) == 26 == 2 * len(marked)
    assert marked <= support and used <= all_vertices
    unused = all_vertices - used
    for (r, c), (a, b) in combinations(unused, 2):
        assert abs(r - a) + abs(c - b) > 1
    free = tuple(tuple(sorted(c for r, c in unused if r == a)) for a in range(3))
    return support, marked, free, coeff


def main():
    s = cycle()
    print("Induced orientation from 024, ordered by increasing triple")
    for t in sorted(s):
        print("".join(map(str, t)), s[t])
    original = ((1, 4, 7), (0, 2, 5), (1, 4, 6))
    variant = ((2, 5, 7), (1, 3, 6), (1, 3, 6))
    _, _, free, coeff = tile(s, original, True, False)
    assert coeff == 1 and free == ((4, 9, 12), (2, 5, 8), (1, 4, 7, 10))
    assert all({1, 12} - set(row) for row in free)
    print("He, free columns with 1-based numbering", free, "orientation", coeff)
    a, b = [tile(s, variant, False, flip) for flip in (False, True)]
    assert a[2] == ((2, 5, 9), (4, 7, 11), (3, 6, 9, 12)) and b[2] == a[2][::-1]
    ab = frozenset(((0, 1), (1, 1)))
    assert ab in a[1] and ab not in b[0]
    for _, marked, free, coeff in [a, b]:
        assert 1 not in set().union(*free)
        assert 12 not in free[1] and sum(12 in row for row in free) == 1
        for c in (1, 10):
            assert any({x for _, x in e} == {c, c + 1} for e in marked)
        print("New marking, free columns", free, "orientation", coeff)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without optimization to enable checks")
    main()

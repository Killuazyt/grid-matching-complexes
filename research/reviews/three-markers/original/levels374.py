#!/usr/bin/env python3
"""Cumulative ranks of two-term cocycles with a full horizontal triple.
Use the same rank data as extension374.py. This optional script takes longer.
"""

from collections import Counter
from rank374 import markers, extensions, check
from extension374 import twoterms


def local(n, k):
    for a in markers(j=14 - n, k=k):
        yield a >> (5 * (14 - n))


def candidates(i):
    # At seam i the three horizontals occupy two whole columns.
    # Each side is internally maximal and has size at least its width.
    # The sides have total width 12 and total size 13.
    for extra in (0, 1):
        right = list(local(13 - i, 14 - i - extra))
        for left in local(i - 1, i - 1 + extra):
            for r in right:
                T = left | (28 << (5 * (i - 1))) | (r << (5 * (i + 1)))
                for e in (4 << (5 * (i - 1)), 8 << (5 * (i - 1))):
                    a, b = T ^ e, T ^ (2 * e)
                    if extensions(a) == e and extensions(b) == 2 * e:
                        yield b, a


def levels(basis, project, rows):
    assert len(rows.pivots) == 1215

    def add(a, b):
        v = Counter(dict(project(a)))
        v.update(dict(project(b)))
        return rows.add(v.items())

    for s, num, rank in [(1, 11260, 38), (2, 7656, 46), (3, 5336, 46), (4, 3672, 52)]:
        seeds = set()
        for a, b in twoterms():
            i = ((a ^ b).bit_length() - 1) // 5 + 1
            if min(i, 14 - i) == s:
                seeds.add((a, b))
                assert add(a, b)
        assert len(rows.pivots) == 1215 + rank
        data = {p for i in (s, 14 - s) for p in candidates(i)}
        assert len(data) == num and seeds <= data
        for a, b in sorted(data):
            assert not add(a, b)
        print(
            "Seam distance",
            s,
            "count",
            num,
            "cumulative quotient rank",
            rank,
            flush=True,
        )
    assert len(rows.pivots) == len(basis) == 1267


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without optimization to enable checks")
    levels(*check())

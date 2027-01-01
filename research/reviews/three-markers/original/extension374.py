#!/usr/bin/env python3
"""Complement the 374 maximal cochains by 52 two-term cocycles."""

from collections import Counter
from rank374 import check, bits, size, extensions, ALL, CLOSED

# Each character gives the mask of one column in ordinary base 32,
# using column order from left to right, least bit X and highest bit C.
# The next fields give the seam, the first of the two adjacent rows,
# and the number of images to take under the grid reflections.
SEEDS = """
26G8428K0212S0 13 B 4
H8428K021212S0 13 B 4
K80H84GC0212S0 13 B 4
H48G18K08K02S0 13 B 4
K80H48G18K02S0 13 B 4
268G18K08K02S0 13 B 4
H8428K08K012S0 13 B 4
68G18K08K012S0 13 B 4
68G428K08K02S0 13 B 4
H8428K08K01S01 12 A 4
1S0168G18K08K0  2 A 4
121S012CG84G11  4 A 4
168G48GC0212S0 13 B 2
121S06G84G18K0  4 A 2
"""


def reflect(a, left_right, top_bottom):
    out = 0
    for bit in bits(a):
        j, r = divmod(bit.bit_length() - 1, 5)
        if left_right:
            j = 13 - j - int(r >= 2)
        if top_bottom:
            r = 1 - r if r < 2 else 6 - r
        out |= 1 << (5 * j + r)
    return out


def twoterms():
    for line in SEEDS.strip().splitlines():
        word, i, r, count = line.split()
        assert len(word) == 14 and r in "AB" and count in ("2", "4")
        T = sum(int(s, 32) << (5 * j) for j, s in enumerate(word))
        e = 1 << (5 * (int(i) - 1) + 2 + int(r == "B"))
        assert T & e and T & (2 * e)
        a, b = T ^ e, T ^ (2 * e)
        group = []
        for h in range(int(count) // 2):
            for v in range(2):
                x, y = sorted((reflect(a, h, v), reflect(b, h, v)))
                group.append((x, y))
        for x, y in sorted(group):
            F = x | y
            assert size(F) == 16 and not F & ~ALL
            assert all(F & CLOSED[d] == d for d in bits(F))
            assert extensions(x) == F ^ x and extensions(y) == F ^ y
            assert (F ^ x) == 2 * (F ^ y)
            yield x, y


def verify():
    terms = list(twoterms())
    assert len(set(terms)) == len(terms) == 52
    basis, project, rows = check()
    for x, y in terms:
        row = Counter(dict(project(x)))
        row.update(dict(project(y)))
        assert rows.add(row.items())
    assert len(rows.pivots) == len(basis) == 1267
    print("Two-term cocycles giving complementary unit pivots", len(terms))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without optimization to enable checks")
    verify()

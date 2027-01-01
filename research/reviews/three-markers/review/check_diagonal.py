#!/usr/bin/env python3
"""Port, crossing, fourth-diagonal and invisible-class checks."""

from check_words import *
from check_morse import Elimination, sign, bits
from math import comb
import ast
from itertools import permutations
from functools import reduce


def convert(m):
    out = 0
    for a in bits(m):
        x, r = divmod(a.bit_length() - 1, 5)
        out |= 1 << (5 * x + (r + 3) % 5)
    return out


def mirror(t):
    def rev(v):
        m = 0
        for a in bits(v):
            x, r = divmod(a.bit_length() - 1, 5)
            m |= 1 << (5 * (t.n - 1 - x - int(r < 3)) + r)
        return m

    return Tile(t.n, rev(t.support), rev(t.marks), colfree(t.n, rev(t.marks)))


def concat(*parts):
    return reduce(glue, parts, unit)


def triangle(rows):
    n = rows[0].n
    use = [0] * (5 * n)
    mask = 0
    for t in reversed(rows):
        assert t.n == n
        assert t.free == colfree(t.n, t.marks)
        assert not t.marks & ~t.support
        hit = mask
        for a in bits(t.marks):
            hit &= use[a.bit_length() - 1]
            if not hit:
                break
        assert not hit
        flag = mask + 1
        mask |= flag
        for a in bits(t.support):
            use[a.bit_length() - 1] |= flag
    stats["diagonal triangular pairs"] += len(rows) * (len(rows) - 1) // 2


def ports():
    rows = (ROOT / "letters.txt").read_text().splitlines()
    assert len(rows) == 21
    families = defaultdict(list)
    original = defaultdict(list)
    for i, (line, expected) in enumerate(zip(rows, chain(*library))):
        index, word, marks = (s.strip() for s in line.split("|"))
        assert int(index) == i and word == expected
        assert len(marks.split(",")) == len(word.split())
        for f in (False, True):
            parts = list(parse(word, f))
            alt = []
            for (vertices, indices), replacement in zip(parts, marks.split(",")):
                new = tuple(int(k, 16) for k in replacement)
                alt.append((vertices, new))
                if len(vertices) == 14:
                    print("14-cycle mark change", indices, "to", new)
            primary = make(parts, 1)
            t = make(alt, 1)
            assert t.support == primary.support
            assert right(t) in ((0, 2) if t.n == 12 else (0,))
            assert all(digit(t.marks, k - 1) & 7 for k in range(10, t.n))
            families[t.n].append(t)
            original[t.n].append(primary)
            stats["local port tests"] += 1
    for n, out in families.items():
        assert len(out) == {10: 2, 11: 10, 12: 30}[n]
        triangle(out)
        triangle(list(map(mirror, out)))
    first = make(parse("L1.025 A3.1 Q4.136 A6.1 R8.025"), 1)
    assert first == families[10][0]
    for t in families[10]:
        assert t.support == mirror(t).support and left(t) == 2 and right(t) == 0
        for s in families[10]:
            assert t.marks & ~(s.support << 15) & ~cutmask(3)
    assert set(t.support for t in original[10]) == set(t.support for t in families[10])
    return families, original


def alpha():
    C = Elimination(3)
    # Index order at each column X,Y,A,B,C.
    I = [(5 * j, 5 * j + 1) for j in range(3)]

    def D(j):
        return [(5 * j, 5 * j + 2), (5 * j + 6, 5 * j + 4)]

    z = Counter()
    for factors in (I, D(0) + [I[2]], [I[0]] + D(1)):
        for sel in product([0, 1], repeat=3):
            ordered = [factors[k][sel[k]] for k in range(3)]
            m = cells(ordered)
            C.extensions(m)
            inv = sum(a > b for a, b in combinations(ordered, 2))
            z[m] += (-1) ** (sum(sel) + inv)
    z = {m: q for m, q in z.items() if q}
    d = Counter()
    for m, q in z.items():
        assert C.extensions(m)
        for e in bits(m):
            d[m - e] += q * sign(m, e)
    assert not any(d.values())
    eta = [cells([2, 4, 10]), cells([3, 4, 10])]
    out = Counter()
    for m in eta:
        assert pop(C.extensions(m)) == 1
        for f in bits(C.extensions(m)):
            out[m | f] += sign(m, f)
    assert len(out) == 1 and not any(out.values())
    assert sum(z.get(m, 0) for m in eta) == 1
    print("alpha support", len(z), "all extendible. eta coboundary", out, "pairing +1.")
    return z, eta


def check_finite_rows(maxk=3):
    F, old = ports()
    z, eta = alpha()
    u10 = old[10]
    v10 = list(map(mirror, u10))
    assert all(left(t) == 0 and right(t) == 2 for t in u10)
    L1, L2 = F[11], F[12]
    R1, R2 = map(lambda a: list(map(mirror, a)), (L1, L2))
    for k in range(maxk + 1):
        rows = []
        for first, middle, last in ((L2, u10, R1), (L1, v10, R2)):
            for leftmost in first:
                for mid in product(middle, repeat=k):
                    for rightmost in last:
                        rows.append(concat(leftmost, *mid, rightmost))
        # At width 10k+1 use one width-11 factor, or a last U1.
        inside = []
        for pos in range(k):
            for mid in product(*(old[11] if i == pos else u10 for i in range(k))):
                inside.append((tuple([1] * pos + [0]), mid))
        for mid in product(u10, repeat=k):
            inside.append((tuple([1] * k + [2]), mid + (run(1, False),)))
        # Use the actual large-letter order at the first differing factor.
        all_rows = [
            make(parse(word, f), 1)
            for layer in library
            for word in layer
            for f in [False, True]
        ]

        def order(entry):
            return tuple(all_rows.index(t) if t in all_rows else 999 for t in entry[1])

        mids = [concat(*v) for key, v in sorted(inside, key=order)]
        triangle(mids)
        assert len(mids) == (5 * k + 1) * 2**k
        for a, m, b in product(L1, mids, R1):
            rows.append(concat(a, m, b))
        assert len(rows) == (700 + 500 * k) * 2**k
        for x in rows:
            assert x.n == 23 + 10 * k and pop(x.marks) == 25 + 11 * k
            assert digit(x.marks, 9) & 7 and digit(x.marks, x.n - 11) & 7
        triangle(rows)
        print("k", k, "full fourth-diagonal test count", len(rows))

    # All product tests with alpha positioned inside the ten-column words.
    for j in range(1, 6):
        products = []
        for a in range(j + 1):
            for choice in product(range(2), repeat=j):
                first = concat(*(F[10][x] for x in choice[:a]))
                last = concat(*(mirror(F[10][x]) for x in choice[a:]))
                # alpha is not a maximal tile, so assemble support and tests only.
                tests = [
                    first.marks
                    | (convert(m) << (5 * first.n))
                    | (last.marks << (5 * (first.n + 3)))
                    for m in eta
                ]
                support = (
                    first.support
                    | (cutmask(3) << (5 * first.n))
                    | (last.support << (5 * (first.n + 3)))
                )
                products.append((tests, support))
        for i, (tests, t) in enumerate(products):
            for k, (q, s) in enumerate(products):
                if i != k:
                    assert all(m & ~s for m in tests)
                    stats["alpha off-diagonal tests"] += 1
    for j in range(2, 1000):

        def B(h):
            return (5 + 67 * h + 175 * comb(h, 2) + 125 * comb(h, 3)) * 2**h

        assert B(j) - 4 * B(j - 1) + 4 * B(j - 2) == (700 + 500 * (j - 2)) * 2 ** (
            j - 2
        )


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without optimization to enable checks")
    check_finite_rows()
    print(stats)

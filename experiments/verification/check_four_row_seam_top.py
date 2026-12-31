"""Top sphere summands for all four-row permutation seams.

Python 3.9+, standard library. Use after the labelled-pair, boundary
and uniform checks. The two terminal labels are kept independent.
"""

from collections import Counter
from functools import lru_cache
from itertools import permutations
from math import prod

from check_four_row_boundary import keep, losses
from check_four_row_closures import divisors, homology, strip
from check_four_row_cyclic_bottom import transfer
from check_four_row_even_second import (
    Cell,
    Verification,
    check,
    copy,
    eliminate,
    require,
)
from check_four_row_support import UPPER, WORDS, replace
from check_four_row_uniform import half, matrix_rank, two_columns

J = 0
C = 2
DISCS = (10, 11)
PERMUTATIONS = tuple(permutations(range(4)))


def relabel(m, sigma):
    return sum(1 << sigma[i] for i in range(4) if m & (1 << i))


def flip(m):
    return int(f"{m:04b}"[::-1], 2)


def short_cases():
    for word in WORDS:
        for i in range(4):
            require(
                UPPER[replace(word, i, "D")] <= UPPER[word], "deletion weight", word, i
            )
        if "P" not in word:
            require(UPPER[word] == -min(word.count("D"), 3), "deletion formula", word)
    a = two_columns()
    for n in range(3, 10):
        a = transfer(a)
        if n % 2 == 0:
            continue
        k = 3 * n // 2
        for sigma in PERMUTATIONS:

            def union(m, sigma=sigma):
                left, right = divmod(m, 16)
                return left | relabel(right, sigma)

            # In three columns also check all intermediate graphs.
            if n == 3:
                for mask in range(16):
                    b = keep(a, lambda m, mask=mask: union(m) & mask == mask)
                    ranks, torsion = homology(eliminate(b, 0))
                    require(
                        set(ranks) == {4} and not torsion,
                        "three-column support",
                        sigma,
                        mask,
                    )
            ids = {
                i: j
                for j, i in enumerate(
                    i
                    for i, g in enumerate(a)
                    if k - 1 <= g.size <= k + 1 and union(g.used) != 15
                )
            }
            part = [
                Cell(
                    a[i].size,
                    0,
                    {ids[t]: v for t, v in a[i].boundary.items() if t in ids},
                )
                for i in ids
            ]
            check(part)
            reduced = eliminate(part, 0, ordered=True)
            h = 5 if n == 5 and sigma == PERMUTATIONS[0] else 0
            require(
                sum(g.size == k for g in reduced) == h, "short proper group", n, sigma
            )
            if h:
                require(not any(g.boundary for g in reduced), "short residual")
                q, r = strip(n, False, True)
                require(q[k + 1] == h and not r, "short quotient")
        print("All 24 proper subcomplexes checked in length", n, flush=True)


def add(a, b, m):
    for i, x in b.items():
        y = a.get(i, 0) + m * x
        if y:
            a[i] = y
        else:
            a.pop(i, None)


def projection(a, k, mask=0):
    """Images in degree k of the quotient by the chosen unit pairs."""
    cols = {}
    alive = set(range(len(a)))

    def take(i, j, sign, col, incident):
        alive.remove(i)
        alive.remove(j)
        if a[j].size == k:
            cols[j] = {}
        if a[i].size == k:
            cols[i] = {t: -v * sign for t, v in col.items()}

    b = eliminate(copy(a), mask, on_signed_pivot=take, ordered=True)
    ids = sorted(alive)
    require(len(ids) == len(b), "wrong count")
    require(
        all(y.used != b[i].used for y in b for i in y.boundary),
        "unreduced internal differential",
    )
    basis = {i: {j: 1} for j, i in enumerate(ids) if a[i].size == k}
    for i, d in reversed(list(cols.items())):
        out = {}
        for j, m in d.items():
            add(out, basis[j], m)
        basis[i] = out
    return [basis.get(i, {}) for i in range(len(a))], b


def coordinates(a, p, b, q):
    """Coordinates in H(O) of the reduced defective generators.

    The bit 16 marks the input of the cone in a. Use only its output here.
    The lists p and q are the chosen homology coordinate maps.
    """
    cells = []
    maps = {}
    ids = [{} for x in a]
    for i, x in enumerate(a):
        if x.used & 16:
            continue
        for j, y in enumerate(b):
            if x.used | y.used != 15:
                s = len(cells)
                ids[i][j] = s
                cells.append(Cell(x.size + y.size, 0, {}))
                if p[i] and q[j]:
                    maps[s] = {
                        (t, u): c * d for t, c in p[i].items() for u, d in q[j].items()
                    }
    for i, x in enumerate(a):
        sign = (-1) ** x.size
        for j, t in ids[i].items():
            d = cells[t].boundary
            d.update({ids[u][j]: m for u, m in x.boundary.items()})
            d.update({ids[i][u]: sign * m for u, m in b[j].boundary.items()})
    del ids
    check(cells)

    def take(i, j, sign, col, incident):
        source = maps.pop(j, None)
        maps.pop(i, None)
        if source:
            for t in incident:
                if t != j:
                    add(maps.setdefault(t, {}), source, -cells[t].boundary[i] * sign)

    # Even with nonzero residual differential use all surviving generators.
    # Annihilating these coordinates makes the restricted cocycle zero on
    # the reduced model, hence a coboundary on the original subcomplex.
    eliminate(cells, 0, on_signed_pivot=take, ordered=True)
    out = []
    for col in maps.values():
        sub = {}
        for (i, t), u in col.items():
            sub.setdefault(t, {})[i] = u
        out.extend(sub.values())
    return out


def spaces(v, h, i, which, expected):
    """Project comparison columns modulo the saturated defective span."""
    a = half(v.states[i], h)
    k = 3 * h // 2 - (i != J)
    p, u = projection(a, k, 16)
    f = [x.boundary for x in u if x.size == k + 1 and x.used == 16]
    require(matrix_rank(f) == expected, "comparison rank", h, i)
    counts = Counter()
    for sigma in PERMUTATIONS:
        w = []
        for j, d in sorted(which):
            b = copy(v.states[j])
            for g in b:
                g.used = relabel(g.used, sigma)
            q, _ = projection(b, d)
            w.extend(coordinates(a, p, b, q))
        before = divisors(w)
        after = divisors(w + f)
        require(
            len(after) == len(before) + expected and prod(before) == prod(after),
            "comparison in quotient",
            h,
            i,
            sigma,
            before,
            after,
        )
        counts[len(before), prod(before)] += 1
    print(
        "Comparison",
        h,
        i,
        len(which),
        expected,
        dict(sorted(counts.items())),
        flush=True,
    )


def row_test(v, i):
    """Require a given row on the output side of a disc comparison."""
    a = half(v.states[i], 8)
    _, unrestricted = projection(a, 11, 16)
    full = matrix_rank(
        [x.boundary for x in unrestricted if x.size == 12 and x.used == 16]
    )
    require(full == 19, "unrestricted disc rank", i, full)
    for bit in (1, 2, 4, 8):
        ids = {
            j: t
            for t, j in enumerate(j for j, x in enumerate(a) if x.used & (16 | bit))
        }
        b = [
            Cell(
                a[j].size,
                a[j].used & 16,
                {ids[t]: d for t, d in a[j].boundary.items() if t in ids},
            )
            for j in ids
        ]
        check(b)
        c = eliminate(b, 16, ordered=True)
        require(all(y.used != c[t].used for y in c for t in y.boundary), "disc output")
        rank = matrix_rank([x.boundary for x in c if x.size == 12 and x.used == 16])
        require(rank == 19, "disc rank", i, bit, rank)


def verify():
    v = Verification()

    @lru_cache(None)
    def loss(j):
        return losses(v.states[j])

    def terminal(starts, h, k):
        out = Counter()
        for (t, i), r in starts.items():
            for (s, j), m in v.paths(i, h).items():
                b = k - s - t
                if loss(j)[b]:
                    out[j, b] += r * m
        return out

    def one(i):
        return Counter({(0, i): 1})

    def advance(parts):
        out = Counter()
        for (t, i), r in parts.items():
            for (s, j), m in v.paths(i, 2).items():
                out[s + t, j] += r * m
        return out

    def subtract(a, b):
        require(all(a[k] >= v for k, v in b.items()), "missing branches")
        return a - b

    def roots(a, k):
        return (a[k, J], a[k - 1, 10], a[k - 1, 11])

    require(v.paths(J, 2) == {(3, J): 1, (1, C): 1}, "two-column split")
    require(v.paths(J, 4)[6, J] == 2, "four-column split")
    first = Counter({(9, J): 3, (8, 10): 9, (8, 11): 9})
    c2 = Counter({(7, C): 2})
    residual = subtract(v.paths(J, 6), first + c2)
    require(roots(v.paths(J, 6), 9) == (3, 9, 9), "six roots")
    require(roots(advance(first), 12) == (3, 0, 0), "old branches")
    require(roots(advance(c2), 12) == (2, 10, 10), "C branches")
    require(roots(advance(residual), 12) == (0, 9, 9), "remaining branches")
    require(roots(v.paths(J, 8), 12) == (5, 19, 19), "all eight roots")
    star = subtract(v.paths(C, 2), Counter({(5, J): 1, (4, 10): 5, (4, 11): 5}))
    require(roots(advance(star), 8) == (0, 4, 4), "late disc starts")
    small = terminal(star, 3, 9)
    require(
        small
        == Counter(
            {
                (24, 1): 4,
                (25, 1): 4,
                (50, 2): 1,
                (58, 2): 1,
                (61, 2): 1,
                (67, 2): 1,
                (68, 2): 1,
            }
        ),
        "short C remainder",
        small,
    )
    require(
        sum(m * loss(j)[b] for (j, b), m in small.items()) == 15, "short remainder rank"
    )

    discs = set()
    for i in DISCS:
        for h, bit in ((3, 4), (5, 8)):
            if i == 11:
                bit = flip(bit)
            z = terminal(one(i), h, (3 * h + 1) // 2)
            discs.update(z)
            for j, d in z:
                b = copy(v.states[j])
                for x in b:
                    x.used |= bit
                require(not losses(b)[d], "other three rows", i, h, j, d)
        row_test(v, i)
    ordinary = set(discs)
    for h in (1, 3, 5, 7, 9):
        ordinary.update(terminal(one(J), h, 3 * h // 2))
    require((len(discs), len(ordinary)) == (10, 26), "numbers of types")
    print("All branch counts and eight single-row disc comparisons passed.", flush=True)
    spaces(v, 4, J, discs | set(small), 2)
    spaces(v, 6, J, ordinary, 3)
    for i in DISCS:
        spaces(v, 6, i, discs, 9)


if __name__ == "__main__":
    verify()
    short_cases()

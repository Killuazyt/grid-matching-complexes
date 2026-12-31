"""Geometric return paths on a four-row grid. Python 3.9+, standard library.

The four columns of TABLE are targets J,D,E and the allowed final J.
Entries within a column are x-polynomials by increasing deficit. A monomial
is stored as (length, multiplicity). The coefficient of the empty path is
omitted throughout.
"""

from collections import Counter
from fractions import Fraction
from functools import lru_cache

from check_four_row_even_second import (
    D_EXCEPTION,
    DISCS,
    POTENTIAL,
    ROOTS,
    WIDTH,
    Cell,
    Verification,
    copy,
    exact_sizes,
    require,
    transfer,
)
from check_four_row_pairs import direct_sum
from check_four_row_support import LOWER

# fmt: off
TABLE=(
    (
        (((2,1),(4,1)),((5,10),(7,32),(9,13)),((8,27),(10,159))),
        (((4,10),(6,8)),((7,14),(9,156)),((10,24),)),
        (((6,4),(8,10)),((9,4),),()),
        (((2,1),(4,1)),((5,6),(7,25),(9,13)),((8,15),(10,159))),
    ),
    (
        ((),((3,5),(5,5),(7,1)),((6,3),)),
        (((4,1),),((5,7),),()),
        (((4,3),(6,1)),(),()),
        ((),((3,2),(5,4),(7,1)),((6,3),)),
    ),
    (
        ((),(),((4,3),)),
        ((),((1,1),(3,2)),()),
        (((2,1),),(),()),
        ((),(),((4,3),)),
    ),
)
# fmt: on


def kind(i):
    return 0 if i == 0 else 1 if i in DISCS else 2


def quotient(cells, mask):
    """Keep labels containing mask. For a disc, exclude the full label."""
    keep = [
        i
        for i, g in enumerate(cells)
        if g.used & mask == mask and (mask == 15 or g.used < 15)
    ]
    idx = {i: j for j, i in enumerate(keep)}
    return exact_sizes(
        [
            Cell(
                cells[i].size,
                0,
                {idx[j]: a for j, a in cells[i].boundary.items() if j in idx},
            )
            for i in keep
        ]
    )


def verify():
    v = Verification()
    performed = set()
    exceptional = Counter()

    @lru_cache(None)
    def full(i, h):
        for s, j in v.paths(i, h):
            for g in v.states[j]:
                v.cell_test(i, h, j, s, g)
        performed.add((i, h))

    def partial(i):
        # The selected J and D cells are the only first returns on this step.
        blocks = v.transitions[i]
        stops = Counter()
        for s, j in blocks:
            if j == 1 or j in ROOTS:
                stops[s, j] += 1
                for g in v.states[j]:
                    v.cell_test(i, 1, j, s, g)
        m = 8 if i == 31 else 22
        require(stops == {(3, 0): m, (2, 10): 2, (2, 11): 2}, "partial stops", i, stops)
        cells = direct_sum(v.states, blocks)
        expected = {3: 16, 4: 4} if i == 31 else {3: 28, 4: 44}
        require(quotient(cells, 15) == expected, "sphere quotient", i)
        for mask in [3, 12]:
            expected = {2: 2, 3: (17 if i == 31 else 113)}
            require(quotient(cells, mask) == expected, "disc quotient", i, mask)

    for i in ROOTS:
        # Keep the true stop length as well as the charged length.
        active = Counter({(0, i): 1})
        actual = Counter()
        for h in range(1, WIDTH[i] + 1):
            nxt = Counter()
            for (s, j), m in active.items():
                if j in (31, 97):
                    exceptional[i, h, j, s] += m
                    partial(j)
                    if j == 31:
                        full(31, 2)
                        # Reassemble T J and T D for the earlier stops.
                        for b in (0, 10, 11):
                            full(b, 1)
                else:
                    full(j, 1)
                for t, b in v.transitions[j]:
                    if b in ROOTS or (b == 1 and h >= 2):
                        actual[h, s + t, b] += m
                    else:
                        nxt[s + t, b] += m
            active = nxt
        baseline, rest = v.branches(i, WIDTH[i])
        require(rest == active, "residual agreement", i)
        v.returns[i] = baseline.copy()
        if i in DISCS:
            j = D_EXCEPTION[i]
            require(rest[8, j] == 1, "extra disc path", i)
            v.add_disc_return(i)
            cells = transfer(copy(v.states[j]))
            require(quotient(cells, 15) == {3: 14}, "extra sphere quotient", i)
            require(exact_sizes(cells) == {2: 5, 3: 1}, "extra sphere source", i)
            actual[7, 11, 0] += 1
        charged = Counter()
        cols = [Counter() for _ in range(4)]
        for (h, s, b), m in actual.items():
            j = 0 if b == 1 else b
            u = h - (b == 1)
            d = POTENTIAL[i] - POTENTIAL[j] + 3 * u - 2 * s
            require(u > 0 and 0 <= d <= 2, "weight", i, h, s, b)
            charged[u, s, j] += m
            cols[kind(j)][u, d] += m
            if b == 0:
                cols[3][u, d] += m
        require(charged == v.returns[i], "return agreement", i)
        for j, entry in enumerate(TABLE[kind(i)]):
            expected = {(u, d): m for d, line in enumerate(entry) for u, m in line}
            require(cols[j] == expected, "folded series", i, j, cols[j])
    require(
        exceptional == {(0, 7, 31, 7): 1, (0, 10, 97, 11): 1},
        "exceptional steps",
        exceptional,
    )
    for h in range(5):
        bound = max(
            v for word, v in LOWER.items() if "P" not in word and word.count("D") == h
        )
        require(bound == [1, 2, 4, 5, 5][h], "deletion index", h)
    print(
        "Verified geometric expansions",
        len(performed),
        "and all exceptional projections.",
    )
    print("Both signs agree on all twelve table entries.")


def paths(nmax):
    """Yield (length, deficit, number of guaranteed suspensions)."""
    F = [[Counter() for _ in range(nmax + 1)] for _ in TABLE]
    for n in range(1, nmax + 1):
        for i, row in enumerate(TABLE):
            for j, entry in enumerate(row):
                for d, terms in enumerate(entry):
                    for u, m in terms:
                        if j == 3:
                            if u == n:
                                F[i][n][d] += m
                        elif u < n:
                            for e, v in F[j][n - u].items():
                                F[i][n][d + e] += v * m
        for d, m in sorted(F[0][n].items()):
            yield n, d, m


def schur(x):
    """At y=1 evaluate the scalar first-return function and row sums."""

    def value(entry):
        return sum(m * x**u for terms in entry for u, m in terms)

    (a, b, c), (d, e, f), (g, h, k) = [[value(t) for t in row[:3]] for row in TABLE]
    require(max(e + f, h + k) < 1, "auxiliary convergence")
    return a + (b * ((1 - k) * d + f * g) + c * (h * d + (1 - e) * g)) / (
        (1 - e) * (1 - k) - f * h
    )


def check_growth():
    schur(Fraction(44, 100))
    lo, hi = Fraction(4376372, 10000000), Fraction(4376373, 10000000)
    require(schur(lo) < 1 < schur(hi), "growth interval")
    for n, d, m in paths(200):
        require(m > 0 and (3 * n - d) % 2 == 0, "parity", n, d, m)
        require((4 * n + 1) // 3 <= (3 * n - d) // 2 <= 3 * n // 2, "support", n, d, m)
    sample = [(n, d, m) for n, d, m in paths(12)]
    print("Guaranteed multiplicities through twelve", sample)
    print("The positive root lies between", lo, "and", hi)


if __name__ == "__main__":
    verify()
    check_growth()

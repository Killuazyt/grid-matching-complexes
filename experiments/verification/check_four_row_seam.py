"""Coefficients for the loss of homology on closing a strip.

Uses the integral pair certificate. Python 3.9+, standard library.
Run after the exact top-loss check. Indices i are certificate state numbers.
"""

from collections import Counter
from functools import lru_cache
from itertools import combinations_with_replacement

from check_four_row_boundary import Cell, Verification, losses, require
from check_four_row_even_second import exact_sizes
from check_four_row_pairs import copy
from check_four_row_scaling import r, sqrt5


def product(a, b):
    out = []
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            d = {p * len(b) + j: c for p, c in x.boundary.items()}
            d.update(
                {i * len(b) + p: (-1) ** x.size * c for p, c in y.boundary.items()}
            )
            out.append(Cell(x.size + y.size, x.used | y.used, d))
    return out


def verify():
    v = Verification()

    @lru_cache(None)
    def at(i):
        return losses(v.states[i])

    @lru_cache(None)
    def terminals(i, h):
        counts = Counter()
        for (s, j), m in v.paths(i, h).items():
            k = (3 * h + (-1 if i == 0 else 1)) // 2 - s
            if at(j)[k]:
                require(max(exact_sizes(copy(v.states[j]))) == k, "top size", j)
                counts[j, k] += m
        return counts

    base = [terminals(0, 2 * m + 1) for m in range(5)]
    disc = [terminals(10, h) + terminals(11, h) for h in (3, 5)]
    require(
        {i for i, _ in disc[0]} == {19, 62, 63, 21, 64, 65}
        and {i for i, _ in disc[1]} == {24, 110, 25, 112},
        "disc kernels",
    )
    types = sorted(set().union(*base, *disc))
    require(len(types) == len(set(i for i, k in types)) == 26, "terminal types", types)
    require(
        {i for i, k in types}
        == {
            1,
            3,
            4,
            5,
            6,
            7,
            17,
            18,
            19,
            21,
            23,
            24,
            25,
            27,
            28,
            50,
            58,
            61,
            62,
            63,
            64,
            65,
            67,
            68,
            110,
            112,
        },
        "indices",
    )
    # w = value of (1-z-z^2)*X(z) at z=r, including the periodic tail.
    w = {}
    for t in types:
        c, d = disc[0][t], disc[1][t]
        w[t] = (
            (r**5 + r**6) * base[4][t]
            + r**5 * base[3][t]
            + (r**5 * (5 * c + 4 * d) + r**6 * (4 * c + 5 * d)) / (1 - r * r)
        )
    require(
        all(w[i, k] == (r**0 if i == 1 else r) for i, k in types if i <= 7),
        "short weights",
    )

    # Entries in the basis 1,r for each nonempty row mask.
    targets = [
        (0, 0),
        (1, 2),
        (0, 1),
        (6, 4),
        (0, 1),
        (11, 4),
        (5, 0),
        (16, 5),
        (1, 2),
        (10, 6),
        (11, 4),
        (22, 12),
        (6, 4),
        (22, 12),
        (16, 5),
        (31, 29),
    ]
    for mask, (a, b) in enumerate(targets):
        total = 0
        for i, k in types:
            part = copy(v.states[i])
            for g in part:
                g.used |= 15 ^ mask
            total += w[i, k] * losses(part)[k]
        require(total == a + b * r, "mask", mask, total)
    print("26 terminal types and 16 one-sided weights verified.")
    expected = {
        (1, 1): 1,
        (1, 3): 2,
        (1, 4): 1,
        (1, 5): 1,
        (3, 3): 2,
        (3, 4): 1,
        (3, 5): 1,
        (4, 4): 1,
        (5, 5): 1,
        (6, 6): 1,
        (7, 7): 1,
    }
    value = 0
    count = 0
    for (i, k), (j, l) in combinations_with_replacement(types, 2):
        c = losses(product(v.states[i], v.states[j]))[k + l]
        require(c == expected.get((i, j), 0), "pair loss", i, j, c)
        value += c * w[i, k] * w[j, l] * (1 if i == j else 2)
        count += 1
    require(value == 12 - sqrt5, "seam coefficient", value)
    print(count, "unordered integral pair checks. Seam coefficient", value)


if __name__ == "__main__":
    verify()

"""Four-row sharp boundary kernels in the two top parities.

Run with Python 3.9+ and the standard library. Use the sum of two
adjacent kernels in the long exact sequence of the label quotient.
"""

from collections import Counter
from functools import lru_cache
from check_four_row_even_second import Cell, Verification, exact_sizes, require
from check_four_row_top_spheres import paths
from check_four_row_returns import TABLE


def keep(cells, test):
    chosen = [i for i, g in enumerate(cells) if test(g.used)]
    pos = {j: i for i, j in enumerate(chosen)}
    return [
        Cell(
            cells[i].size,
            0,
            {pos[j]: t for j, t in cells[i].boundary.items() if j in pos},
        )
        for i in chosen
    ]


def losses(cells):
    h, p, q = [
        exact_sizes(keep(cells, test))
        for test in (lambda m: True, lambda m: m != 15, lambda m: m == 15)
    ]
    result = Counter()
    for k in range(max(h.keys() | p.keys() | q.keys(), default=0) + 2):
        result[k] = h.get(k, 0) - q.get(k, 0) + p.get(k - 1, 0) - result[k - 1]
        require(0 <= result[k] <= h.get(k, 0), "invalid kernel", k)
    return result


def small():
    v = Verification()

    @lru_cache(None)
    def at(i):
        return losses(v.states[i])

    def count(i, h, k):
        return sum(m * at(j)[k - s] for (s, j), m in v.paths(i, h).items())

    for h, expected in zip((1, 3, 5, 7, 9), (1, 9, 35, 99, 186)):
        require(count(0, h, 3 * h // 2) == expected, "J loss", h)

    for i in (10, 11):
        for h, expected in ((3, 4), (5, 2)):
            require(count(i, h, (3 * h + 1) // 2) == expected, "disc loss", i, h)
        require(v.paths(i, 4)[6, i] >= 1, "disc return", i)
        for h, s, m in ((4, 5, 5), (6, 8, 4)):
            good = sum(
                1
                for b, p in paths(v.transitions, 0, h)
                if b == s
                and p[-1] == i
                and 0 not in p[1:5]
                and (h == 4 or p[4] not in (10, 11))
            )
            require(good == m, "start", i, h)
    print("Two signs, nine small kernels and all return multiplicities verified.")


def identities():
    # y-degree one. Use polynomials in z, after removing the odd power
    # of the length variable. J-to-D terms have even length and cost zero.
    def poly(data):
        return [
            sum(c for h, c in data if h // 2 == j)
            for j in range(1 + max(h // 2 for h, c in data))
        ]

    def add(*args):
        out = [0] * max(map(len, args))
        for a in args:
            for i, c in enumerate(a):
                out[i] += c
        while out and not out[-1]:
            out.pop()
        return out

    def prod(*args):
        out = [1]
        for a in args:
            out = add(*([0] * i + [c * b for b in a] for i, c in enumerate(out)))
        return out

    q = [1, -1, -1]
    s = [1, 0, -1]
    u = [0, 1, 1]

    def num(j):
        return add(
            prod(s, poly(TABLE[0][j][1])),
            prod(poly(TABLE[0][1][0]), poly(TABLE[1][j][1])),
        )

    require(
        TABLE[0][1][0] == ((4, 10), (6, 8)) and TABLE[1][1][0] == ((4, 1),),
        "disc polynomials",
    )
    rank = [1, 7, 21, 64, 60, 11, -2]
    b = [1, 8, 24, 47, 27, 1]
    require(
        add(prod(q, num(3)), prod(u, num(0)), prod(q, b)) == rank,
        "full rational identity",
    )
    require(
        add(prod(s, [1, 8, 25, 55]), [0, 0, 0, 0, 52, 56]) == b, "tail at odd lengths"
    )
    print("Exact odd defect polynomial and periodic tail verified.")


if __name__ == "__main__":
    small()
    identities()

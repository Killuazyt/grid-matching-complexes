"""Independent small checks for the uniform and denominator audits.

Pass the four-row project root as the only argument. Python 3.9+.
"""

from pathlib import Path
from functools import lru_cache
from sys import argv, path

path.insert(0, str(Path(argv[1]).resolve() / "experiments" / "verification"))
from check_four_row_even_second import Verification, require


def periods():
    # Count a pure path in the residue graph before the first forced rule.
    for name, edges, offsets in [
        ("J", (2, 4), (0, 2)),
        ("D", (4,), (3,)),
        ("E", (2,), (2,)),
    ]:

        @lru_cache(None)
        def longest(b):
            if b in offsets:
                return 0
            return max(h + longest((b - h) % 61) for h in edges)

        span = max(longest(b) for b in range(61))
        require(span <= 244, "phase coverage", name)
        print(name, "maximum length to first matching phase", span)


def check_returns():
    v = Verification()
    for h, s, i, mult in [
        (2, 3, 0, 1),
        (4, 6, 0, 1),
        (4, 5, 10, 5),
        (4, 5, 11, 5),
        (6, 8, 34, 2),
        (6, 8, 35, 2),
    ]:
        require(v.branches(0, h)[0][h, s, i] == mult, "short genuine return", h, s, i)
    require(v.branches(0, 10)[0][5, 7, 0] == 10, "cost-two return")
    print("Seven short returns passed.")
    for h in range(8):
        v.grid(0, 0, h)  # Rejects nonunit residuals.
    print("Eight lengths of ordinary integral homology passed.")


def quotient_product(a, b):
    work = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            work[i + j] += x * y
    while len(work) > 2:
        z = work.pop()
        work[-2] += z
        work[-1] -= z
    return work + [0] * (2 - len(work))


def quotient_power(a, d):
    out = [1]
    for _ in range(d):
        out = quotient_product(out, a)
    return out


def poles():
    rows = [
        [1, 7, 21, 64, 60, 11, -2],
        [
            0,
            0,
            6,
            58,
            306,
            1380,
            3839,
            4259,
            -3772,
            -8986,
            -2017,
            2265,
            246,
            -282,
            80,
            26,
        ],
        [
            0,
            0,
            0,
            15,
            286,
            3180,
            18783,
            78932,
            228006,
            286136,
            -365644,
            -1306171,
            -427737,
            1361180,
            850292,
            -530050,
            -331574,
            163360,
            53070,
            -40390,
            -4653,
            4408,
            163,
            -120,
        ],
    ]
    for d, p in enumerate(rows, 1):
        got = quotient_product(p, [1])
        expected = quotient_product(
            quotient_power(rows[0], d),
            quotient_product(
                quotient_power([1, -1], d - 1), quotient_power([0, 1], d // 2)
            ),
        )
        require(got == expected and any(got), "Fibonacci relation", d)
        print("Deficit", d, "numerator modulo Q", got)


if __name__ == "__main__":
    periods()
    check_returns()
    poles()

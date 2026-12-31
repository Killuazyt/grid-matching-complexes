"""Certify the finite data for the exact denominator at every deficit.

Run with Python 3.9+ and the standard library after checking the uniform
and even second-highest arguments. See research/proofs/four-row-denominator.md.
"""

from collections import Counter
from itertools import combinations_with_replacement

from check_four_row_even_second import (
    D_EXCEPTION,
    LENGTH,
    ROOTS,
    WIDTH,
    Verification,
    require,
)

# Twice the weights used in this proof.
TWICE = {0: 0, 10: 3, 11: 3, 34: 2, 35: 2}


def expected(i, j, h):
    if i == j == 0 and h % 2 == 0:
        a, b = 1, 1
        for _ in range(h // 2):
            a, b = b, a + b
        return a
    if i in (10, 11) and j in (10, 11):
        return int(i != j and h % 4 == 3)
    if i in (34, 35) and j in (34, 35):
        return int(h % 4 == 2 * int(i != j))
    return 0


def check_zero_layer():
    v = Verification()
    pure = Counter()
    for i in ROOTS:
        v.returns[i] = v.branches(i, WIDTH[i])[0].copy()
        if i in D_EXCEPTION:
            v.add_disc_return(i)
        for (h, s, j), mult in v.returns[i].items():
            w = TWICE[i] - TWICE[j] + 6 * h - 4 * s
            require(w >= 0, "negative return", i, h, s, j)
            if not w:
                pure[i, h, j] += mult
    require(
        pure
        == Counter(
            [(0, 2, 0), (0, 4, 0), (10, 4, 10), (11, 4, 11), (34, 2, 35), (35, 2, 34)]
        ),
        "zero returns",
        pure,
    )
    count = 0
    for i, j in combinations_with_replacement(ROOTS, 2):
        for h in range(LENGTH[i] + LENGTH[j]):
            row = v.grid(i, j, h)
            t = TWICE[i] + TWICE[j] + 6 * h
            require(all(4 * k <= t for k in row), "negative weight", i, j, h)
            got = row.get(t // 4, 0) if t % 4 == 0 else 0
            require(got == expected(i, j, h), "zero pair", i, j, h, got)
            count += 1
    require(count == 192, "initial cases", count)
    print("Verified", count, "initial pairs and all zero-return edges.")


def check_residues():
    # Numerators of the known fixed-deficit series in the half-length
    # variable. Include all initial powers of z, even for odd length.
    # fmt: off
    numerators = (
        [1, 7, 21, 64, 60, 11, -2],
        [0, 0, 6, 58, 306, 1380, 3839, 4259, -3772, -8986, -2017,
         2265, 246, -282, 80, 26],
        [0, 0, 0, 15, 286, 3180, 18783, 78932, 228006, 286136, -365644,
         -1306171, -427737, 1361180, 850292, -530050, -331574, 163360,
         53070, -40390, -4653, 4408, 163, -120],
    )
    # fmt: on
    for d, row in enumerate(numerators, 1):
        a = 81 * 8 ** (d - 1)
        b = (-1) ** ((d + 1) // 2) * 4 ** (d - 1)
        require(sum(row) == a * 2**d * (-1) ** (d + 1), "residue at 1", d)
        require(
            sum(v * (-1) ** i for i, v in enumerate(row)) == b * 2 ** (2 * d - 1),
            "residue at -1",
            d,
        )
        # Remainder modulo 1-z-z^2.
        rem = row.copy()
        while len(rem) > 2:
            u = rem.pop()
            rem[-2] += u
            rem[-1] -= u
        require(any(rem), "missing Fibonacci factor", d)
        print("Deficit", d, "leading limits at 1 and -1", (a, b))


if __name__ == "__main__":
    check_zero_layer()
    check_residues()

"""Recheck product tests with transposed tensor order and demonstrate order sensitivity."""

from pathlib import Path
import sys

sys.path.insert(
    0, str(Path(__file__).resolve().parents[2] / "experiments" / "verification")
)
from check_four_row_even_second import (
    Verification,
    ROOTS,
    WIDTH,
    POTENTIAL,
    D_EXCEPTION,
    copy,
    extend,
    seam,
    Cell,
    require,
)
from four_row_product import check_product


def reverse(a):
    return [
        Cell(g.size, g.used, {len(a) - 1 - i: x for i, x in g.boundary.items()})
        for g in reversed(a)
    ]


cases = [(97, j, 1) for j in (97, 125, 129, 131, 132, 133, 135, 139, 140)] + [
    (139, 140, 1),
    (97, -134, 2),
    (97, -136, 2),
    (-134, 125, 2),
    (-136, 129, 2),
]


def main():
    v = Verification()
    v.verify_residuals()
    c = {97: -8}
    for i in ROOTS:
        for s, j in v.branches(i, WIDTH[i])[1]:
            off = 2 * s - 3 * WIDTH[i] - POTENTIAL[i]
            if j in D_EXCEPTION.values():
                j = -j
                off -= 3
            require(c.setdefault(j, off) == off, "offset")

    def data(i, n, hor):
        parts = (
            sorted(set((s, j) for s, j in v.transitions[97] if j not in ROOTS))
            if i == 97
            else [(0, i)]
        )
        out = []
        for s, j in parts:
            a = copy(v.states[j] if j >= 0 else v.extra[-j])
            for _ in range(n):
                a = extend(a)
            if hor:
                a = seam(a)
            for x in a:
                x.size += s
            out.append(a)
        return out

    total = 0
    for i, j, g in cases:
        k = (3 * g - 3 - c[i] - c[j]) // 2
        a, b = data(i, 1, True), data(j, g - 1, False)
        peak, count = check_product(b, a, k)
        total += count
        print(i, j, g, "peak", peak, "sums", count)
        if i == j == 97:
            # A deliberately unsuccessful choice. The extra reversal changes
            # pivot choices and therefore the supports of lifted representatives.
            try:
                check_product([reverse(y) for y in b], [reverse(x) for x in a], k)
            except ArithmeticError as error:
                if error.args != (("mixed path",),):
                    raise
                print(
                    "Both within-block orders reversed, as expected a mixed path occurs."
                )
            else:
                raise AssertionError("expected a path in this ordering")
    require(total == 1705, "transposed sums", total)
    print("All transposed products passed.", total, "sums.")


if __name__ == "__main__":
    main()

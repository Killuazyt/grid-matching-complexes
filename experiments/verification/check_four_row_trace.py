"""Additional integer inputs to the four-row cyclic trace theorem.

Run under Python 3.9+ after the uniform and denominator certificates.
"""

from check_four_row_denominator import (
    D_EXCEPTION,
    ROOTS,
    TWICE,
    WIDTH,
    Verification,
    require,
)


def multiply(a, b):
    out = [0] * (len(a) + len(b) - 1)
    for i, c in enumerate(a):
        for j, d in enumerate(b):
            out[i + j] += c * d
    return out


def verify():
    v = Verification()
    for i in ROOTS:
        v.returns[i] = v.branches(i, WIDTH[i])[0].copy()
        if i in D_EXCEPTION:
            v.add_disc_return(i)
        for h, s, j in v.returns[i]:
            if TWICE[i] - TWICE[j] + 6 * h - 4 * s != 1:
                continue
            if i in (10, 11) and j in (34, 35):
                require(h <= 6, "long DE step", i, h, j)
            if i in (34, 35) and j in (10, 11):
                require(h <= 3, "long ED step", i, h, j)

    def short(a, b):
        return [v.grid(a, b, 2 * m).get(3 * m + 1, 0) for m in range(6)]

    first, second = short(10, 34), short(10, 35)
    require(first == short(11, 35) == [0, 3, 1, 6, 2, 9], "same-sign pairs")
    require(second == short(11, 34) == [2, 1, 5, 2, 8, 3], "opposite-sign pairs")
    for sign in (1, -1):
        g = [a + sign * b for a, b in zip(first, second)]
        h = multiply([1, 0, -1], multiply([1, -sign], g))[:6]
        require(
            h == ([2, 2, 0, 0, 0, 0] if sign == 1 else [-2, 0, 0, 0, 0, 0]),
            "polynomial",
            sign,
            h,
        )
        print("DE sign", sign, "initial coefficients", g, "numerator", h)
    print("All 24 short pair and length checks passed.")


if __name__ == "__main__":
    verify()

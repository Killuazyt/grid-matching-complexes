"""Twisted length nine by a single cut and a second check with two cuts.

Use Python 3.9+ from the repository root. No external dependencies.
"""

from check_four_row_closures import (
    Cell,
    attach,
    check,
    eliminate,
    homology,
    require,
    strip,
)


def block(n):
    """Open strip, with the first column in the low four label bits."""
    a = [Cell(0, 0, {})]
    for j in range(n):
        if j:
            mask = 15 | (255 << (4 * j - 4))
            for b in (1, 2, 4, 8):
                old = b << (4 * j - 4)
                attach(a, 17 * old, 0)
                if j > 1:
                    mask -= old
                a = eliminate(a, mask)
        for b in (3, 6, 12):
            attach(a, b << (4 * j), 0)
            a = eliminate(a, 15 | (15 << (4 * j)))
    return a


def double_cut():
    left, right = block(2), block(7)
    # Low bits test the reversed closure, high bits the straight cut.
    for y in right:
        y.used = int(f"{y.used >> 24:04b}"[::-1], 2) | ((y.used & 15) << 4)
    cells = []
    ids = [{} for x in left]
    for i, x in enumerate(left):
        for j, y in enumerate(right):
            if x.used | y.used == 255:
                ids[i][j] = len(cells)
                # Keep an auxiliary filtration by right degree during
                # the first cancellation pass. The incidence bound makes
                # the first 16 bits sufficient even for a perfect matching.
                cells.append(Cell(x.size + y.size, (1 << y.size) - 1, {}))
    for i, x in enumerate(left):
        sign = (-1) ** x.size
        for j, index in ids[i].items():
            d = cells[index].boundary
            d.update({ids[t][j]: v for t, v in x.boundary.items() if j in ids[t]})
            d.update(
                {
                    ids[i][t]: sign * v
                    for t, v in right[j].boundary.items()
                    if t in ids[i]
                }
            )
    del ids
    check(cells)
    size = len(cells), sum(len(x.boundary) for x in cells)
    print("Double cut, cells and incidences", size, flush=True)
    return homology(eliminate(eliminate(cells, 65535), 0))


if __name__ == "__main__":
    expected = ({12: 3, 13: 3764}, {12: (3,) * 27 + (9, 9)})
    require(double_cut() == expected, "double cut")
    print("Double cut verified", expected, flush=True)
    require(strip(9, True, True) == expected, "single cut")
    print("Single cut verified", expected, flush=True)

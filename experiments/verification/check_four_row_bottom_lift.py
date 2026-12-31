"""Check simultaneous dimensions for lifting the four-row lower transfer.

Run from the repository root with Python 3.9+ and the standard library.
See research/proofs/four-row-bottom-lift.md for the lifting argument.
"""

from check_four_row_bottom import (
    BITS,
    LOWER,
    SIZE,
    contract,
    dual,
    fiber,
    horizontal,
    ranks,
    restore,
    state_graph,
    transfer,
)


def dimensions(target, key):
    """Measure all sixteen stages of one transition before dualizing back."""
    end = ranks(contract(restore(key), 0), 0)
    cells = dual(horizontal(horizontal(transfer(restore(key)))), 4)
    masks = []
    for mask in range(16):
        word = "".join("D" if b & mask else "R" for b in BITS)
        # The cells of label mask dualize to the cells in the quotient
        # for the complementary label. Use every cell, even a noncycle.
        sizes = [g.size for g in cells if g.used == mask]
        selected = [d for d in sizes if LOWER[word] - 3 * (SIZE[mask] - d) < target - 4]
        masks.append(
            ([3 * j - target for j in sizes], [3 * d - target for d in selected])
        )
        cells = fiber(cells, mask, target - 4)
    return [i + 1 for i in end], masks


def verify():
    states, outputs, edges = state_graph()
    data = [dimensions(t, key) for t, key in states]
    current = frozenset([0])
    seen = {}
    counts = [0, 0]
    n = 0
    while (n % 3, current) not in seen:
        seen[n % 3, current] = n
        if n > 200:
            raise ArithmeticError("expected periodicity not reached")
        for i in current:
            t, _ = states[i]
            if (t - (1 - 4 * n)) % 3:
                raise ArithmeticError(("nonintegral shift", n, i))
            if n % 3 == 1 and any(3 * k + t for k in data[i][0]):
                raise ArithmeticError(("other terminal homology", n, i))
        for mask in range(16):
            tops = [d for i in current for d in data[i][1][mask][1]]
            if tops:
                cells = [j for i in current for j in data[i][1][mask][0]]
                width = max(cells) - min(tops)
                if width not in (0, 3):
                    raise ArithmeticError(("quotient dimension", n, mask, width))
                counts[width // 3] += 1
        current = frozenset(j for i in current for j in edges[i])
        n += 1
    first = seen[n % 3, current]
    if (n, first, counts) != (28, 22, [35, 182]):
        raise ArithmeticError(("unexpected repeat or dimensions", n, first, counts))
    print(f"OK. {len(outputs)} states, first repeated set at {n}, previously {first}.")
    print("Simultaneous nonempty stages, widths 0 and 1", counts)


if __name__ == "__main__":
    verify()

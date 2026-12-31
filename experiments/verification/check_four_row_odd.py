"""Integral top ranks for odd four-row strips by removing both end patterns.

Run with Python 3.9+ from the repository root. Only standard library modules.
See research/proofs/four-row-odd.md for the truncation and output formulas.
"""

from collections import Counter
from functools import lru_cache

from check_four_row_bottom import (
    BITS,
    SIZE,
    Cell,
    apply,
    attach,
    check,
    contract,
    cube_fiber,
    ranks,
    restore,
    transfer,
)
from check_four_row_support import SPLITS, WORDS, column, replace, require, support
from check_four_row_top import pairings, terminal
from four_row_chains import homology
from strip_components import parts


# fmt: off
BOUND = dict(zip(WORDS, [
    -1, -2,  0, -2, -2, -1,  0, -1,  0,
    -2, -3, -1, -3, -3, -2, -1, -2, -1,
     0, -1,  0, -1, -2, -1,  0, -1,  1,
    -2, -2, -1, -3, -3, -2, -1, -2, -1,
    -2, -3, -2, -3, -4, -3, -2, -3, -1,
    -1, -2, -1, -2, -3, -2, -1, -2,  0,
     0, -1,  0, -1, -2, -1,  0, -1,  1,
    -1, -2, -1, -2, -3, -1, -1, -2,  0,
     0, -1,  1, -1, -1,  0,  1,  0,  1,
]))
# fmt: on
ORDINARY = lru_cache(None)(terminal)
MASK_WORD = ["".join("R" if mask & b else "D" for b in BITS) for mask in range(16)]


@lru_cache(None)
def accepts(left, other, right, free, budget):
    if not free:
        return all(
            2 * q - 3 + BOUND[right] <= budget for q in support(column(left, other))
        )
    for i in free:
        rest = tuple(j for j in free if j != i)
        for split in SPLITS:
            if all(
                accepts(
                    left,
                    replace(other, i, a),
                    replace(right, i, b),
                    rest,
                    budget - 2 * h,
                )
                for a, b, h in split
            ):
                return True
    return False


def check_bound():
    for word in WORDS:
        # Direct sum splitting at the far end of a five-column strip.
        result = Counter(ORDINARY(5, word))
        for n, shift in [(3, 3), (1, 6)]:
            for q, b in ORDINARY(n, word).items():
                result[q + shift] -= b
        require(all(b >= 0 for b in result.values()), "negative rank", word)
        require(all(2 * q - 15 <= BOUND[word] for q in +result), "base", word)
        free = tuple(i for i in range(4) if word[i] != "D")
        require(accepts(word, "RRRR", "RRRR", free, BOUND[word]), "step", word)

    # With four columns left, only deletion words occur. A deletion kills
    # the four-column summand, since the pattern covers the whole first column.
    for word in MASK_WORD:
        result = Counter(ORDINARY(4, word))
        for q, b in ORDINARY(2, word).items():
            result[q + 3] -= b
        if word == "RRRR":
            result[6] -= 1
        require(all(b >= 0 for b in result.values()), "negative base", word)
        require(all(2 * q - 12 <= BOUND[word] for q in +result), "short base", word)


def left_remainder():
    """Construct Y_4 by retaining an extra bit for each tracked edge."""
    a = ("M1", "L2", "N2")
    b = ("A1", "C1", "B2", "D2", "L4", "N4")
    flags = {name: 1 << (8 + j) for j, name in enumerate(b + a)}
    keep = 255 | sum(flags.values())
    cells = [Cell(0, 15, {})]
    for n in range(1, 5):
        for bit, row in zip(BITS, "ABCD"):
            attach(cells, bit | (bit << 4), flags.get(row + str(n - 1), 0))
            cells = contract(cells, keep ^ (2 * bit - 1))
        for g in cells:
            require(not g.used & 15, "old bit")
            g.used = ((g.used & 255) >> 4) | (g.used & ~255)
        for edge, name in zip((3, 6, 12), "LMN"):
            attach(cells, edge, flags.get(name + str(n), 0))
        if n in (2, 4):
            mask = sum(flags[name] for name in (a if n == 2 else b))
            ok = [i for i, g in enumerate(cells) if g.used & mask != mask]
            index = {j: i for i, j in enumerate(ok)}
            cells = [
                Cell(
                    cells[j].size,
                    cells[j].used & ~mask,
                    {index[i]: v for i, v in cells[j].boundary.items()},
                )
                for j in ok
            ]
            check(cells)
        cells = contract(cells, keep)
    require(all(g.used < 16 for g in cells), "tracked edge left")
    return cells


def trim(cells, target, remaining=None):
    """Upper truncation. For a fixed ordinary horizon use its exact support."""
    for mask, word in enumerate(MASK_WORD):
        if remaining is None:
            scores = [BOUND[word]]
        else:
            scores = [2 * q - 3 * remaining for q in ORDINARY(remaining, word)]
        selected = [
            j
            for j, g in enumerate(cells)
            if g.used == mask
            and all(v + 2 * (4 - SIZE[mask] + g.size) < target for v in scores)
        ]
        cells = cube_fiber(cells, mask, selected)
    return cells


def output(key, target):
    if target % 2:
        return 0
    terms = []
    for m in (0, 2, 4):
        cells = restore(key)
        t = target
        for r in reversed(range(1, m + 1)):
            cells = transfer(trim(cells, t, r))
            t += 3
        h = ranks(contract(cells, 0), 0)
        terms.append(sum(b for k, b in h.items() if 2 * (k + 1) == t))
    value = terms[2] - terms[1] - terms[0]
    require(value >= 0, "negative output", terms)
    return value


def automaton():
    states, lookup, outputs, edges = [], {}, [], []

    def split(cells, t):
        cells = trim(cells, t)
        result = Counter()
        for component in parts(cells):
            shift = min(cells[i].size for i in component)
            index = {j: i for i, j in enumerate(component)}
            key = tuple(
                (
                    cells[j].size - shift,
                    cells[j].used,
                    tuple(sorted((index[i], a) for i, a in cells[j].boundary.items())),
                )
                for j in component
            )
            state = t - 2 * shift, key
            if state not in lookup:
                lookup[state] = len(states)
                states.append(state)
            result[lookup[state]] += 1
        return result

    start = split(left_remainder(), -1 + 3 * 4)
    for target, key in states:
        require(len(states) < 200, "closure failed")
        outputs.append(output(key, target))
        edges.append(split(transfer(restore(key)), target + 3))
    return start, outputs, edges, max(len(key) for _, key in states)


def check_series():
    pairings()
    check_bound()
    initial = [h[3 * (n // 2)] for n, h in homology(9) if n % 2]
    require(initial == [1, 9, 41, 160, 424], "initial values", initial)
    vector, outputs, edges, largest = automaton()
    count = len(outputs)
    print(f"OK. {count} states, maximum {largest} cells per state.")
    powers = [outputs]
    for _ in range(6):
        powers.append(apply(edges, powers[-1]))
    seq = [sum(v * c[i] for i, v in vector.items()) for c in powers]
    require(seq == [0, 82, 0, 82, 0, 80, 0], "double remainders", seq)
    # A^2 (A^4-I)c vanishes as a whole column.
    delta = [x4 - x0 for x4, x0 in zip(powers[4], powers[0])]
    counts = []
    for j in range(3):
        counts.append(sum(bool(x) for x in delta))
        if j < 2:
            delta = apply(edges, delta)
    require(not any(delta), "matrix identity")
    print("Nonzero counts for A^j (A^4-I)c", counts)


if __name__ == "__main__":
    check_series()

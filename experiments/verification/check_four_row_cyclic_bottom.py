"""Integral bottom groups for all four-row permutation seams for n = 1 mod 3.

Use Python 3.9+ and the standard library. For the proof and chain conventions
see research/proofs/four-row-cyclic-bottom.md.
"""

import json
from collections import Counter
from functools import lru_cache
from itertools import combinations, permutations
from math import gcd
from pathlib import Path

from check_four_row_lower import change_basis
from check_four_row_pairs import (
    Cell,
    attach,
    check,
    copy,
    eliminate,
    require,
    sparse,
    verify_map,
)
from check_four_row_support import SPLITS, WORDS, column, replace, support
from check_four_row_uniform import two_columns

CERT = (
    Path(__file__).resolve().parents[1] / "certificates" / "four-row-cyclic-bottom.json"
)
BITS = (1, 2, 4, 8)
SIZE = tuple(f"{i:b}".count("1") for i in range(256))
IDENTITY = (0, 1, 2, 3)
PERMUTATIONS = tuple(permutations(IDENTITY))
BOUNDARY = tuple("".join("R" if b & m else "D" for b in BITS) for m in range(16))
RULES = SPLITS + [(("P", "D", 0), ("R", "P", 0))]
MARK = 36
AUX = 34


def reduce_labelled(A, mask):
    """Expose further units when possible. Keep any isolated nonunit."""
    for _ in range(500):
        A = eliminate(A, mask, ordered=True)
        inc = [
            (abs(x), x, g.used, i, j)
            for j, g in enumerate(A)
            for i, x in g.boundary.items()
            if g.used == A[i].used
        ]
        if not inc:
            return A
        _, x, L, i, j = min(inc)
        for _, y, M, k, t in inc:
            if M != L or (k, t) == (i, j):
                continue
            if k == i:
                change_basis(A, t, j, -((y + x // 2) // x))
                break
            if t == j:
                change_basis(A, i, k, (y + x // 2) // x)
                break
        else:
            return A
    raise ArithmeticError("non-convergence")


def test_bound(w, fixed, table):
    """Allow one more column on the left of a fixed right boundary."""

    @lru_cache(None)
    def fits(other, right, remaining, budget):
        if not remaining:
            return all(
                4 - 3 * k + table[right] <= budget for k in support(column(w, other))
            )
        for i in remaining:
            rest = tuple(j for j in remaining if j != i)
            for rule in RULES:
                if all(
                    fits(
                        replace(other, i, a), replace(right, i, b), rest, budget + 3 * s
                    )
                    for a, b, s in rule
                ):
                    return True
        return False

    require(
        all(4 - 3 * k <= table[w] for k in support(column(w, fixed))), "base", w, fixed
    )
    active = tuple(i for i, c in enumerate(w) if c != "D")
    answer = fits("RRRR", "RRRR", active, table[w])
    fits.cache_clear()
    return answer


def bounds(rows):
    """Check all one-column bases and all induction steps, allowing reversal."""
    require(len(rows) == 16 and all(len(row) == 81 for row in rows), "table sizes")
    require(all(type(x) is int for row in rows for x in row), "integer table")
    tables = [dict(zip(WORDS, row)) for row in rows]
    for m, D in enumerate(BOUNDARY):
        for w in WORDS:
            ok = test_bound(w, D, tables[m])
            if not ok and w in BOUNDARY:
                i = BOUNDARY.index(w)
                ok = tables[i][D] <= tables[m][w] and test_bound(D, w, tables[i])
            require(ok, "induction", m, w)

    def value(a, b):
        x = tables[b][BOUNDARY[a]] - 3 * (8 - SIZE[a] - SIZE[b])
        return max(x, -3 * (4 - SIZE[a])) if a == b else x

    result = []
    for m in range(256):
        a, b = 15 - (m & 15), 15 - (m >> 4)
        result.append(max(value(a, j) for j in range(16) if SIZE[j] == SIZE[b]))
    return result


def dual(cells, shift=0):
    output = [Cell(shift - g.size, 255 - g.used, {}) for g in cells]
    for j, g in enumerate(cells):
        for i, x in g.boundary.items():
            output[i].boundary[j] = x
    check(output)
    return output


def horizontal(cells, offset=0):
    """Use one end of a pair, preserving all four bits at the other end."""
    keep = 4095
    for u in BITS:
        b = u << offset
        attach(cells, b + (u << 8), 0)
        keep ^= b
        cells = reduce_labelled(cells, keep)
    for g in cells:
        require(not g.used & (15 << offset), "old bit")
        g.used = ((g.used >> 8) << offset) | (g.used & 255)
    return cells


def transfer(cells):
    cells = horizontal(cells)
    for e in (3, 6, 12):
        attach(cells, e, 0)
        cells = reduce_labelled(cells, 255)
    return cells


def fiber(cells, selected):
    """Simultaneous fiber of maps to cubes for one cardinality of labels."""
    output = copy(cells)
    index = {}
    origin = {}
    images = [{} for _ in cells]
    for j in selected:
        m = cells[j].used
        for u in range(256):
            if u & m:
                continue
            d = {}
            remaining = u
            while remaining:
                bit = remaining & -remaining
                remaining -= bit
                d[index[j, u - bit]] = -1 if SIZE[u & (bit - 1)] % 2 == 0 else 1
            index[j, u] = len(output)
            origin[len(output)] = j, u
            output.append(Cell(cells[j].size + SIZE[u] - 1, m | u, d))
        images[j][index[j, 0]] = 1

    cardinality = SIZE[cells[selected[0]].used]
    for j in sorted(range(len(cells)), key=lambda j: cells[j].size):
        g = cells[j]
        if SIZE[g.used] <= cardinality:
            continue
        image = images[j]
        for i, x in g.boundary.items():
            for k, v in images[i].items():
                root, u = origin[k]
                diff = g.used & ~cells[root].used
                bit = diff & -diff
                if bit & u:
                    continue
                s = index[root, u + bit]
                sign = -1 if SIZE[u & (bit - 1)] % 2 else 1
                image[s] = image.get(s, 0) + x * v * sign
        images[j] = {i: x for i, x in image.items() if x}
    for j, d in enumerate(images):
        output[j].boundary.update(d)
    check(output)
    return reduce_labelled(output, 255)


def truncate(cells, t, values, observe=None):
    batch = {} if observe is not None else None
    for r in range(9):
        selected = [
            j
            for j, g in enumerate(cells)
            if SIZE[g.used] == r and values[g.used] + 3 * g.size < t
        ]
        if observe is not None:
            chosen = set(selected)
            for j, g in enumerate(cells):
                if SIZE[g.used] == r:
                    batch.setdefault(g.used, set()).add((t - 3 * g.size, j in chosen))
        if selected:
            cells = fiber(cells, selected)
    if observe is not None:
        observe.append(batch)
    return cells


def advance(cells, t, values, steps, observe=None):
    """The right-hand column operation conjugated by the dual representation."""
    for _ in range(steps):
        raw = transfer(horizontal(dual(cells)))
        cells = dual(horizontal(horizontal(raw)), 4)
        t -= 4
        cells = truncate(cells, t, values, observe)
    return cells, t


def initial(values, observe=None):
    cells = two_columns()
    for side in (4, 0):
        cells = horizontal(horizontal(cells, side), side)
    z = truncate(dual(cells, 8), -7, values, observe)
    return advance(z, -7, values, 5, observe)


def terminal(cells, t, index=None):
    """Check the original four-column strip or a translated terminal state."""
    require(t % 3 == 0, "target residue")
    for sigma in PERMUTATIONS:
        # The physical seam joins right row i to left row sigma(i).
        # Convert each left mask to a mask in right-end coordinates.
        translate = [
            sum((1 << i) for i in IDENTITY if (1 << sigma[i]) & m) for m in range(16)
        ]
        ids = {}
        for j, g in enumerate(cells):
            left, right = divmod(g.used, 16)
            if translate[left] | right == 15:
                ids[j] = len(ids)
        part = [
            Cell(
                cells[j].size,
                0,
                {ids[k]: x for k, x in cells[j].boundary.items() if k in ids},
            )
            for j in ids
        ]
        check(part)
        part = eliminate(part, 0, ordered=True)
        size = -t // 3
        require(all(g.size >= size for g in part), "lower vanishing")
        bottom = [j for j, g in enumerate(part) if g.size == size]
        columns = [
            tuple(g.boundary.get(j, 0) for j in bottom)
            for g in part
            if g.size == size + 1
        ]
        ordinary = sigma == IDENTITY
        exchanges = {sigma[1], sigma[2]} == {0, 3}
        if index is None:
            # In length four there are also two exceptional double transpositions.
            special = sigma in ((1, 0, 3, 2), (2, 3, 0, 1))
            free = 2 if ordinary or special else int(exchanges)
            torsion = not (ordinary or special)
        elif index == MARK:
            free = 2 if ordinary else 0
            torsion = not ordinary
        else:
            free = int(index == AUX and exchanges)
            torsion = False
        require(len(bottom) == free + int(torsion), "bottom generators", sigma, index)
        divisor = gcd(*(x for col in columns for x in col))
        require(divisor == (3 if torsion else 0), "first divisor", sigma, index)
        if len(bottom) == 2:
            require(
                all(a * d == b * c for (a, b), (c, d) in combinations(columns, 2)),
                "two-row rank",
                sigma,
                index,
            )


def models(raw):
    states = []
    for key in raw["states"]:
        cells = []
        for d, m, entries in key:
            require(
                type(d) is int and d >= 0 and type(m) is int and 0 <= m < 256,
                "invalid basis",
            )
            cells.append(Cell(d, m, sparse(entries, len(key))))
        check(cells)
        states.append(cells)
    weights = raw["weights"]
    require(len(states) == len(weights) == len(raw["steps"]) == 53, "state count")
    require(all(type(t) is int for t in weights), "target types")
    require(len(states[AUX]) == 16 and weights[AUX] == 0, "secondary summand")
    require(len(states[MARK]) == 340 and weights[MARK] == 0, "periodic summand")
    return states, weights


def compare(cells, t, states, weights, record):
    """Verify the signed translations and both integral labelled chain maps."""
    links, cols, rows = record
    target = []
    for r, j in links:
        require(type(r) is int and type(j) is int and 0 <= j < len(states), "block")
        require(weights[j] == t - 3 * r, "dual target")
        offset = len(target)
        for g in states[j]:
            target.append(
                Cell(r + g.size, g.used, {k + offset: x for k, x in g.boundary.items()})
            )
    check(target)
    n = len(cells)
    require(len(target) == len(cols) == len(rows) == n, "basis sizes")
    forward = [sparse(col, n) for col in cols]
    inverse = [{} for _ in cells]
    for j, row in enumerate(rows):
        for k, v in sparse(row, n).items():
            inverse[k][j] = v
    verify_map(cells, target, inverse, forward)
    verify_map(target, cells, forward, inverse)
    return Counter(j for _, j in links)


def verify():
    raw = json.loads(CERT.read_text(encoding="utf-8"))
    values = bounds(raw["bounds"])
    states, weights = models(raw)
    terminal(transfer(transfer(two_columns())), -15)
    cells, t = initial(values)
    require(t == -27 and len(cells) == 777, "initial truncation")
    root = compare(cells, t, states, weights, raw["root"])
    require(root[MARK] == root[AUX] == 1, "initial multiplicity")
    for i, (z, t, step) in enumerate(zip(states, weights, raw["steps"])):
        terminal(horizontal(horizontal(dual(z)), 4), t, i)
        a, b = advance(z, t, values, 3)
        dest = compare(a, b, states, weights, step)
        require(dest[AUX] == int(i == AUX), "auxiliary multiplicity", i)
        if i == MARK:
            require(dest == Counter({MARK: 1}), "period three")
        else:
            require(not dest[MARK], "no other entry")
    print("OK. All 24 permutations, 53 states, two persistent summands.")
    print("State 36 returns after three columns. State 34 contributes for four seams.")


if __name__ == "__main__":
    verify()

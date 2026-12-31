"""Finite integral transfer for the lowest size when n is 1 modulo 3.

The proof of the truncation rule is in research/proofs/four-row-bottom.md.
This checker uses Python 3.9+ and only standard library modules.
"""

from collections import Counter
from pathlib import Path
import sys

from check_four_row_support import LOWER

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from edge_cones import Cell, attach, check, contract, ranks  # noqa: E402
from strip_components import parts, restore  # noqa: E402

BITS = (1, 2, 4, 8)
SIZE = [bin(i).count("1") for i in range(16)]


def horizontal(cells):
    """Apply H. Forget each old endpoint immediately after using it."""
    for b in BITS:
        attach(cells, b | (b << 4), 0)
        cells = contract(cells, 255 ^ (2 * b - 1))
    for g in cells:
        if g.used & 15:
            raise ArithmeticError("old bit retained")
        g.used >>= 4
    return cells


def transfer(cells):
    cells = horizontal(cells)
    for e in (3, 6, 12):
        attach(cells, e, 0)
        cells = contract(cells, 15)
    return cells


def dual(cells, shift=0):
    """Transpose the differential and complement every label."""
    out = [Cell(shift - g.size, 15 - g.used, {}) for g in cells]
    for j, g in enumerate(cells):
        for i, a in g.boundary.items():
            out[i].boundary[j] = a
    check(out)
    return out


def fiber(cells, mask, target):
    """Map chosen coordinates to Koszul cubes and take the mapping fiber."""
    # For a selected degree d, the dual term after H acts on later
    # columns by deleting the rows in mask and shifting by |mask|-d.
    word = "".join("D" if b & mask else "R" for b in BITS)
    selected = [
        j
        for j, g in enumerate(cells)
        if g.used == mask and LOWER[word] - 3 * (SIZE[mask] - g.size) < target
    ]
    return cube_fiber(cells, mask, selected)


def cube_fiber(cells, mask, selected):
    """Build and verify a labelled mapping fiber for a given list of coordinates."""
    if not selected:
        return cells

    # A cube with bottom degree d occurs in the fiber shifted down once.
    # Its internal differential is the negative of alternating deletion.
    out = [Cell(g.size, g.used, g.boundary.copy()) for g in cells]
    index, cube = {}, {}
    for j in selected:
        for u in range(16):
            if u & mask:
                continue
            d = {}
            for b in BITS:
                if b & u:
                    d[index[j, u - b]] = -((-1) ** SIZE[u & (b - 1)])
            index[j, u] = len(out)
            cube[len(out)] = (j, u)
            out.append(Cell(cells[j].size + SIZE[u] - 1, mask | u, d))

    # Construct the off-diagonal block f. At a label strictly above mask,
    # fill f(dx) by inserting the least extra bit as first exterior factor.
    images = [{} for _ in cells]
    for j in selected:
        images[j][index[j, 0]] = 1
    for j in sorted(range(len(cells)), key=lambda t: cells[t].size):
        g = cells[j]
        if g.used & mask != mask or g.used == mask:
            continue
        b = next(b for b in BITS if b & g.used and not b & mask)
        image = images[j]
        for i, a in g.boundary.items():
            for t, c in images[i].items():
                root, u = cube[t]
                if not b & u:
                    s = index[root, u + b]
                    image[s] = image.get(s, 0) + a * c * (-1) ** SIZE[u & (b - 1)]
        images[j] = {i: a for i, a in image.items() if a}
    for j, image in enumerate(images):
        out[j].boundary.update(image)
    # The square-zero test includes f d = d f and checks all labels.
    check(out)
    return contract(out, 15)


def trim(cells, target):
    """The intermediate object is D(H^2 X)[4]. Return H of its dual."""
    cells = dual(horizontal(horizontal(cells)), 4)
    for mask in range(16):
        cells = fiber(cells, mask, target)
    return horizontal(dual(cells))


def split(cells, target):
    """Separate actual disconnected differential blocks. No isomorphism search."""
    for component in parts(cells):
        shift = min(cells[j].size for j in component)
        idx = {j: r for r, j in enumerate(component)}
        key = tuple(
            (
                cells[j].size - shift,
                cells[j].used,
                tuple(sorted((idx[i], a) for i, a in cells[j].boundary.items())),
            )
            for j in component
        )
        yield target + 3 * shift, key


def state_graph():
    start = (1, ((0, 15, ()),))
    states = [start]
    lookup = {start: 0}
    outputs, edges = [], []
    for target, key in states:
        if len(states) > 200:
            raise ArithmeticError("expected finite closure not reached")
        # ranks() rejects a nonzero terminal differential.
        h = ranks(contract(restore(key), 0), 0)
        outputs.append(sum(b for i, b in h.items() if -3 * (i + 1) == target))
        new = trim(transfer(restore(key)), target - 4)
        transitions = Counter()
        for state in split(new, target - 4):
            if state not in lookup:
                lookup[state] = len(states)
                states.append(state)
            transitions[lookup[state]] += 1
        edges.append(transitions)
    return states, outputs, edges


def automaton():
    states, outputs, edges = state_graph()
    return outputs, edges, max(len(key) for _, key in states)


def apply(edges, column):
    return [sum(v * column[j] for j, v in row.items()) for row in edges]


def check_series():
    outputs, edges, largest = automaton()
    count = len(outputs)
    if len(edges) != count:
        raise ArithmeticError("unprocessed states")
    powers = [outputs]
    for _ in range(14):
        powers.append(apply(edges, powers[-1]))
    if [c[0] for c in powers] != [0, 1, 0, 0, 6, 0, 0, 15, 0, 0, 27, 0, 0, 43, 0]:
        raise ArithmeticError("initial values")
    # A^5 (A^3-I)^3 c vanishes as a whole column.
    delta = [
        x9 - 3 * x6 + 3 * x3 - x0
        for x9, x6, x3, x0 in zip(powers[9], powers[6], powers[3], powers[0])
    ]
    counts = []
    for j in range(6):
        counts.append(sum(bool(x) for x in delta))
        if j < 5:
            delta = apply(edges, delta)
    if any(delta):
        raise ArithmeticError("matrix identity")
    print(f"OK. {count} states, maximum {largest} cells per state.")
    print("Nonzero counts for A^j (A^3-I)^3 c", counts)


if __name__ == "__main__":
    check_series()

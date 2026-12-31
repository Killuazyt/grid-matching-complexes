"""Certify the finite inputs for rationality at every fixed four-row deficit.

See research/proofs/four-row-uniform.md. Run with Python 3.9+ and the
standard library. All matrix ranks in this script use integral units.
"""

from collections import Counter, defaultdict
from functools import lru_cache

from check_four_row_bottom import (
    BITS,
    SIZE,
    cube_fiber,
    restore,
    split,
)
from check_four_row_even_second import (
    BOUND,
    D_EXCEPTION,
    ROOTS,
    WIDTH,
    Cell,
    Verification,
    attach,
    copy,
    eliminate,
    extend,
    require,
)
from check_four_row_odd import MASK_WORD
from check_four_row_odd_second_spheres import matrix_rank
from check_four_row_pairs import check, product


def two_columns():
    """Keep both outer labels, with the first column in the high nibble."""
    a = [Cell(0, 0, {})]
    for edge in (48, 96, 192, 17, 34, 68, 136, 3, 6, 12):
        attach(a, edge, 0)
    return eliminate(a, 255)


def endpoint(a, x):
    """Cone on the comparison from incoming maps to dual outgoing maps."""
    rev = [{} for g in x]
    for j, g in enumerate(x):
        for i, v in g.boundary.items():
            require(x[i].used != g.used, "minimal endpoint")
            rev[i][j] = v
    require(x[0].size == 0, "marker degree")
    index, out = {}, []
    for b in (0, 1):
        for j, z in enumerate(x):
            for i, g in enumerate(a):
                m = g.used >> 4
                # b=1 is the suspended source, b=0 the target.
                if (b and m & ~z.used) or (not b and z.used & ~m):
                    continue
                index[b, j, i] = len(out)
                out.append(Cell(g.size - z.size + b, (g.used & 15) + 16 * b, {}))

    for (b, j, i), t in index.items():
        d = out[t].boundary
        for r, v in rev[j].items():
            if (b, r, i) in index:
                d[index[b, r, i]] = (-1) ** b * v
        for r, v in a[i].boundary.items():
            if (b, j, r) in index:
                d[index[b, j, r]] = (-1) ** (x[j].size + b) * v
        if b and j == 0 and (0, j, i) in index:
            d[index[0, j, i]] = 1
    check(out)
    return eliminate(out, 31)


def horizontal(cells):
    """The four horizontal edges. Preserve bit 16."""
    cells = copy(cells)
    keep = 511
    for b in BITS:
        attach(cells, b * 33, 0)
        keep ^= b
        cells = eliminate(cells, keep)
    for g in cells:
        require(not g.used & 15, "old column still labelled")
        g.used = (g.used >> 5) | (g.used & 16)
    return cells


def half(x, length):
    out = endpoint(two_columns(), x)
    for _ in range(2, length):
        out = horizontal(out)
        for e in (3, 6, 12):
            attach(out, e, 0)
            out = eliminate(out, 31)
    return out


def pair(a, b):
    """Disjoint physical labels. Retain the two comparison bits."""
    index, out = {}, []
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            if x.used & y.used & 15:
                continue
            index[i, j] = len(out)
            mask = (x.used >> 4) * 2 + (y.used >> 4)
            out.append(Cell(x.size + y.size, mask, {}))
    for (i, j), t in index.items():
        d = out[t].boundary
        for r, v in a[i].boundary.items():
            d[index[r, j]] = v
        for r, v in b[j].boundary.items():
            d[index[i, r]] = (-1) ** a[i].size * v
    check(out)
    del index
    count = len(out)
    return count, eliminate(out, 3)


def comparison(cells):
    """After diagonal reduction, compose the drops 3 to 2 and 2 to 0."""
    matrices = defaultdict(list)
    for g in cells:
        for i in g.boundary:
            require(g.used != cells[i].used, "unreduced corner")
        if g.used != 3:
            continue
        col = Counter()
        for i, a in g.boundary.items():
            if cells[i].used == 2:
                for j, b in cells[i].boundary.items():
                    col[j] += a * b
        matrices[g.size - 2].append({i: a for i, a in col.items() if a})
    return {k: w for k, cols in matrices.items() if (w := matrix_rank(cols))}


def check_blocks(v):
    peak = 0
    for m, i, j, k, n in (
        (8, 0, 0, 12, 5),
        (10, 0, 0, 15, 8),
        (9, 10, 11, 12, 1),
        (10, 34, 35, 14, 1),
    ):
        a = horizontal(half(v.states[i], m // 2))
        b = half(v.states[j], m - m // 2)
        size, c = pair(a, b)
        peak = max(peak, size)
        result = comparison(c)
        require(result == {k: n}, "comparison", m, i, j, result)
        print("Block", m, "endpoints", (i, j), "size and rank", result)
    require(v.paths(0, 2) == {(3, 0): 1, (1, 2): 1}, "two columns")
    require(v.paths(2, 2)[5, 0] == 1, "further full sphere")
    c = v.states[2]
    require(len(c) == 18, "auxiliary model")
    require([g.size for g in c if g.used == 15] == [3], "full generator")
    require(any(g.used == 15 and g.boundary for g in c), "noncycle")
    require(
        not any(a.size + 1 == b.size and not b.used & ~a.used for a in c for b in c),
        "raise by one",
    )
    require(v.grid(0, 0, 2) == {3: 1}, "sphere passage")
    require(v.pairs.pair(2, 2).get(3) == 1, "two auxiliary ends")
    for i in (10, 11):
        require(v.grid(i, 21 - i, 3).get(6) == 1, "disc passage")
    for i in (34, 35):
        require(v.grid(i, 69 - i, 2).get(4) == 1, "two-point passage")
    print("Peak unreduced comparison pair", peak)


WEIGHT = {0: -1, 10: 1, 11: 1, 34: 0, 35: 0}

# Seven explicit retractions. Each row gives the total number of cells,
# the root, then inclusions and retractions as (row, column, coefficient).
# Each use is checked on the actual chain complex including both labels
# and sizes. The size of a complex alone never authorizes a split.
# fmt: off
SPLITS = (
    (19, 0,
     [(12, 0, 1), (14, 0, -1), (15, 0, -1), (17, 0, 1), (18, 0, 1)],
     [(0, 18, 1)]),
    (43, 11,
     [(7, 0, 1), (9, 0, 1), (30, 0, -1), (31, 0, 1), (39, 1, -1), (40, 1, 1), (41, 1, -1)],
     [(0, 7, 1), (1, 39, -1)]),
    (43, 10,
     [(26, 0, 1), (27, 0, 1), (33, 1, 1), (37, 0, 1), (40, 1, -1)],
     [(0, 27, 1), (1, 33, 1)]),
    (10, 10,
     [(1, 0, 1), (4, 1, 1), (8, 0, -1), (9, 1, 1)],
     [(0, 8, -1), (1, 9, 1)]),
    (57, 10,
     [(32, 0, 1), (33, 0, 1), (34, 0, 1), (43, 1, 1), (49, 0, -1), (53, 1, 1)],
     [(0, 34, 1), (1, 43, 1)]),
    (71, 0,
     [(18, 0, 1), (24, 0, -1), (27, 0, 1), (28, 0, -1), (37, 0, -1), (39, 0, 1), (40, 0, 1), (62, 0, 1), (63, 0, -1), (64, 0, -1)],
     [(0, 39, 1)]),
    (15, 35,
     [(5, 0, 1), (6, 1, 1), (7, 2, -1), (12, 0, 1), (13, 1, 1), (14, 2, 1)],
     [(0, 5, 1), (1, 6, 1), (2, 7, -1)]),
)
# fmt: on


def chain_map(source, target, triples):
    columns = [{} for g in source]
    for i, j, a in triples:
        if source[j].size != target[i].size or target[i].used & ~source[j].used:
            return None
        columns[j][i] = a
    d = [g.boundary for g in target]
    for j, g in enumerate(source):
        if product(columns, g.boundary) != product(d, columns[j]):
            return None
    return columns


def separate(cells, t, used):
    for serial, (n, j, a, b) in enumerate(SPLITS):
        if n != len(cells) or (t - WEIGHT[j]) % 2:
            continue
        shift = (t - WEIGHT[j]) // 2
        x = copy(used.states[j])
        for g in x:
            g.size += shift
        u = chain_map(x, cells, a)
        w = chain_map(cells, x, b)
        if u is None or w is None:
            continue
        for i, c in enumerate(u):
            require(product(w, c) == {i: 1}, "retraction", serial)
        used.templates[serial] += 1
        cone = copy(cells)
        for i, g in enumerate(x):
            d = {n + r: -v for r, v in g.boundary.items()}
            d.update(u[i])
            cone.append(Cell(g.size + 1, g.used, d))
        check(cone)
        return j, eliminate(cone, 15)
    return None, cells


def cube(m):
    out = [Cell(0, m, {})]
    for b in BITS:
        if not m & b:
            attach(out, b, 0)
    return out


def value(m):
    return BOUND[MASK_WORD[m]] + 2 * (4 - SIZE[m])


def trim(cells, t):
    removed = Counter()
    for m in range(16):
        selected = []
        for i, g in enumerate(cells):
            if g.used == m:
                loss = t - value(m) - 2 * g.size
                if loss > 0:
                    removed[m, loss] += 1
                    selected.append(i)
        cells = cube_fiber(cells, m, selected)
    return cells, removed


def pieces(cells, t):
    for r, key in split(cells, 0):
        yield t - 2 * (r // 3), key


def graph(v):
    states, index, rows = [], {}, []
    v.templates = Counter()

    def number(key):
        if key not in index:
            index[key] = len(states)
            states.append(key)
        return index[key]

    roots = {i: number((None, i)) for i in ROOTS}
    cubes = {m: number(next(pieces(cube(m), value(m)))) for m in range(16)}

    def expand(row, cells, h, t, mult):
        cells, removed = trim(cells, t)
        for (m, loss), n in removed.items():
            row[h, loss, cubes[m]] += mult * n
        for q, key in pieces(cells, t):
            j, rest = separate(restore(key), q, v)
            if j is not None:
                row[h, 0, roots[j]] += mult
            for state in pieces(rest, q):
                row[h, 0, number(state)] += mult

    for i, (t, key) in enumerate(states):
        require(i < 400, "state bound")
        row = Counter()
        if t is None:
            j = key
            for (h, s, u), a in v.returns[j].items():
                loss = WEIGHT[j] + 3 * h - 2 * s - WEIGHT[u]
                row[h, loss, roots[u]] += a
            for (s, u), a in v.branches(j, WIDTH[j])[1].items():
                h = WIDTH[j]
                cells = v.states[u]
                if u in D_EXCEPTION.values():
                    h += 1
                    cells = v.extra[u]
                expand(row, copy(cells), h, WEIGHT[j] + 3 * h - 2 * s, a)
        else:
            expand(row, extend(restore(key)), 1, t + 3, 1)
        for h, loss, u in row:
            require(1 <= h <= 10 and loss >= 0, "edge weight", i, u)
        rows.append(row)
    require(set(v.templates) == set(range(len(SPLITS))), "unused retraction")
    return states, rows


def verify_graph(v):
    states, rows = graph(v)
    peak = max(len(key) for t, key in states if t is not None)
    require((len(rows), peak) == (298, 1161), "closure", len(rows), peak)

    # With the root states numbered in ROOTS order, merge the last two
    # for a direct acyclicity check after deleting the six displayed edges.
    def region(i):
        return 3 if i == 4 else i

    adj = defaultdict(set)
    internal = Counter()
    for i, row in enumerate(rows):
        for (h, loss, j), mult in row.items():
            if loss:
                continue
            if region(i) == region(j):
                internal[i, h, j] += mult
            else:
                adj[region(i)].add((h, region(j)))
    expected = {(0, 2, 0), (0, 4, 0), (1, 4, 1), (2, 4, 2), (3, 2, 4), (4, 2, 3)}
    require(internal == Counter(expected), "internal edges", internal)

    @lru_cache(None)
    def longest(i):
        return max([0] + [h + longest(j) for h, j in adj[i]])

    span = max(longest(region(i)) for i in range(len(rows)))
    require(span == 43, "acyclic span", span)
    print("Graph", len(rows), "states, largest", peak, "cells, acyclic span", span)


def main():
    v = Verification()
    for i in ROOTS:
        v.returns[i] = v.branches(i, WIDTH[i])[0].copy()
        if i in D_EXCEPTION:
            v.add_disc_return(i)
    # The six pure transitions must already be genuine stops, so they can
    # be taken even with only four ordinary columns before a marked block.
    for i, j, h, s in (
        (0, 0, 2, 3),
        (0, 0, 4, 6),
        (10, 10, 4, 6),
        (11, 11, 4, 6),
        (34, 35, 2, 3),
        (35, 34, 2, 3),
    ):
        require(v.returns[i][h, s, j] == 1, "return multiplicity")
        require(v.branches(i, h)[0][h, s, j] == 1, "genuine stop")
    verify_graph(v)
    check_blocks(v)
    print("All fixed-deficit certificate checks passed.")


if __name__ == "__main__":
    main()

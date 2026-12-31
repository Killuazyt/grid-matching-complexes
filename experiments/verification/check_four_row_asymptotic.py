"""Check the transfer graphs for all fixed four-row homology deficits.

All graph classification and polynomial tests are exact. Python 3.9+,
standard library. Use after the two second highest verifiers.
"""

from collections import Counter
from itertools import permutations

from check_four_row_bottom import BITS, SIZE, Cell, attach, cube_fiber, restore, split
from check_four_row_even_second import (
    D_EXCEPTION,
    ROOTS,
    WIDTH,
    Verification,
    copy,
    extend,
    require,
)
from check_four_row_odd import BOUND, MASK_WORD


def cube(mask):
    cells = [Cell(0, mask, {})]
    for b in BITS:
        if not b & mask:
            attach(cells, b, 0)
    return cells


def potential(m):
    return BOUND[MASK_WORD[m]] + 2 * (4 - SIZE[m])


def truncate(cells, t, losses):
    """Each selected coordinate produces an upper bound term and a fiber."""
    for m in range(16):
        p = potential(m)
        selected = [
            i for i, g in enumerate(cells) if g.used == m and p + 2 * g.size < t
        ]
        for i in selected:
            loss = t - p - 2 * cells[i].size
            require(loss > 0, "loss", loss)
            losses[loss] += 1
        # Includes the integral signed chain-map test.
        cells = cube_fiber(cells, m, selected)
    return cells


def components(rows):
    """Mutual reachability classes, computed by boolean row unions."""
    n = len(rows)
    reach = [(1 << i) | sum(1 << j for j in row) for i, row in enumerate(rows)]
    for k in range(n):
        for i in range(n):
            if reach[i] >> k & 1:
                reach[i] |= reach[k]
    used = set()
    for i in range(n):
        if i in used:
            continue
        comp = [j for j in range(n) if (reach[i] >> j) & (reach[j] >> i) & 1]
        used.update(comp)
        yield comp


def classify(rows):
    counts = Counter()
    for comp in components(rows):
        if len(comp) == 1 and not rows[comp[0]][comp[0]]:
            counts["acyclic states"] += 1
            continue
        edges = [
            (i, j)
            for i in comp
            for j, m in rows[i].items()
            if j in comp
            for _ in range(m)
        ]
        if len(edges) == len(comp):
            # A strongly connected multigraph with this few edges is a cycle.
            counts["cycle " + str(len(comp))] += 1
        else:
            require(len(comp) == 4 and len(edges) == 5, "unexpected component", comp)
            require(
                any(
                    set(edges) == {(a, b), (b, a), (b, c), (c, d), (d, a)}
                    for a, b, c, d in permutations(comp)
                ),
                "return lengths",
                comp,
                edges,
            )
            counts["two and four"] += 1
    return dict(counts)


def closure(initial, trim_first):
    states = []
    locations = {}
    losses = Counter()

    def collect(cells, t, trim=True):
        if trim:
            cells = truncate(cells, t, losses)
        row = Counter()
        for shift3, key in split(cells, 0):
            require(shift3 % 3 == 0, "shift")
            item = (t - 2 * (shift3 // 3), key)
            if item not in locations:
                locations[item] = len(states)
                states.append(item)
            row[locations[item]] += 1
        return row

    for cells, t in initial:
        collect(cells, t, trim_first)
    rows = []
    for t, key in states:
        require(len(states) < 500, "transfer did not close")
        rows.append(collect(extend(restore(key)), t + 3))
    require(
        len(rows) == len(states) and all(m > 0 for row in rows for m in row.values()),
        "invalid graph",
    )
    peak = max(len(key) for t, key in states)
    counts = classify(rows)
    print(
        "States",
        len(states),
        "largest",
        peak,
        "edge multiplicity",
        sum(map(sum_counts, rows)),
    )
    print("Components", counts, "lost cubes by cost", dict(losses))
    return len(states), peak, counts


def sum_counts(row):
    return sum(row.values())


def verify_graphs():
    v = Verification()
    v.verify_residuals()
    initial = {}
    for i in ROOTS:
        for s, j in v.branches(i, WIDTH[i])[1]:
            offset = 2 * s - 3 * WIDTH[i] - (2 if i else 0)
            if j in D_EXCEPTION.values():
                j = -j
                offset -= 3
            cell = v.states[j] if j >= 0 else v.extra[-j]
            target = -2 - offset
            require(initial.setdefault(j, (cell, target))[1] == target, "offset")
    require(len(initial) == 72, "residual inputs")
    first = closure([(copy(c), t) for c, t in initial.values()], True)
    require(
        first == (331, 1070, {"acyclic states": 319, "cycle 4": 3}),
        "residual components",
    )
    second = closure([(cube(m), potential(m)) for m in range(16)], False)
    require(
        second
        == (
            265,
            1161,
            {"acyclic states": 233, "cycle 4": 4, "cycle 12": 1, "two and four": 1},
        ),
        "cube components",
    )


# Elementary integer polynomial arithmetic. Coefficients in increasing order.
def multiply(*factors):
    out = [1]
    for a in factors:
        w = [0] * (len(out) + len(a) - 1)
        for i, u in enumerate(out):
            for j, v in enumerate(a):
                w[i + j] += u * v
        out = w
    return out


def total(*polys):
    out = [0] * max(map(len, polys))
    for p in polys:
        for i, x in enumerate(p):
            out[i] += x
    return out


def divisible(p, q):
    """Monic up to sign, without floating point roots."""
    r = p.copy()
    require(abs(q[-1]) == 1, "leading coefficient")
    for i in range(len(p) - len(q), -1, -1):
        m = r[i + len(q) - 1] * q[-1]
        for j, a in enumerate(q):
            r[i + j] -= m * a
    require(not any(r), "polynomial remainder", r)


def verify_expansion():
    # A_d has denominator (1-z)^(2d-1) (1+z)^d, d=1,2,3.
    # fmt: off
    a1=[1,7,21,64,60,11,-2]
    a2=[0,6,58,306,1380,3839,4259,-3772,-8986,-2017,2265,246,-282,80,26]
    a3=[0,0,15,286,3180,18783,78932,228006,286136,-365644,
        -1306171,-427737,1361180,850292,-530050,-331574,163360,
        53070,-40390,-4653,4408,163,-120]
    # fmt: on
    minus, plus, Q = [1, -1], [1, 1], [1, -1, -1]
    # Numerator of W over 1-z^2 from the first-return table.
    w = total(
        multiply([0, 0, 10, 32, 13], minus, plus),
        multiply([0, 0, 0, 2], [5, 4], [5, 5, 1]),
    )
    require(
        not any(total(a1, multiply([-1], w), multiply([-1], Q, plus, [1, 7, 13, -3]))),
        "quotient of A1 minus W",
    )
    divisible(total(a2, multiply([-1], a1, a1, minus)), Q)
    # Compare the independently established third series with the expansion.
    divisible(
        total(a3, multiply([-2], a1, a2, minus), multiply(a1, a1, a1, minus, minus)),
        multiply(Q, Q),
    )
    # gamma=20+11 sqrt(5)=31+22 r at r^2=1-r.
    divisible(total(a1, multiply([-31, -22], minus, plus, [1, 0, 1])), Q)
    print("Polynomial divisibilities and the leading constant verified.")


if __name__ == "__main__":
    verify_graphs()
    verify_expansion()

"""Check the small direct summands and realization hypotheses at the odd top."""

from collections import Counter

from check_four_row_pairs import (
    Cell,
    check,
    copy,
    eliminate,
    glue,
    ranks,
    require,
    seam,
    transfer,
    verify_certificate,
)

# The two signs have distinguished low labels, and a top cell of label 15.
DISKS = {10: 12, 11: 3}


def degree_ranks(cells, allowed=15):
    indices = [j for j, g in enumerate(cells) if g.used & allowed == g.used]
    index = {j: i for i, j in enumerate(indices)}
    part = [
        Cell(cells[j].size, 0, {index[i]: a for i, a in cells[j].boundary.items()})
        for j in indices
    ]
    check(part)
    return {k + 1: v for k, v in ranks(eliminate(part, 0), 0).items()}


def extend(cells, length):
    cells = copy(cells)
    for _ in range(length):
        cells = transfer(cells)
    return cells


def paths(transitions, start, length):
    """All state sequences, keeping repeated copies separately."""
    result = [(0, (start,))]
    for _ in range(length):
        result = [(s + t, p + (j,)) for s, p in result for t, j in transitions[p[-1]]]
    return result


def check_geometry():
    states, transitions = verify_certificate()
    for i, low in DISKS.items():
        x, y = states[i]
        require((x.size, x.used, x.boundary) == (0, low, {}), "low generator", i)
        require(
            (y.size, y.used) == (1, 15) and y.boundary in ({0: 1}, {0: -1}),
            "upper generator",
            i,
        )

    for length, shift in [(2, 3), (4, 6)]:
        first = Counter(
            (s, p[-1])
            for s, p in paths(transitions, 0, length)
            if p[-1] == 0 and 0 not in p[1:-1]
        )
        require(first == {(shift, 0): 1}, "first return", length)

    for length, shift, multiplicity in [(4, 5, 5), (6, 8, 4)]:
        blocks = paths(transitions, 0, length)
        active = Counter(
            (s, p[-1])
            for s, p in blocks
            if p[-1] in DISKS and 0 not in p[1:5] and (length == 4 or p[4] not in DISKS)
        )
        require(
            active == {(shift, j): multiplicity for j in DISKS},
            "disk starts",
            length,
            active,
        )
        target = extend(states[0], length)
        expected = {5: 6, 6: 2} if length == 4 else {8: 82, 9: 3}
        require(degree_ranks(target) == expected, "starting target", length)
        for low in DISKS.values():
            local = degree_ranks(target, low)
            expected = {5: 6} if length == 4 else {7: 3, 8: 11}
            require(local == expected, "starting sublevel", length, low)
            print("Start", length, shift, multiplicity, low, local)

    for i, low in DISKS.items():
        path = (10, 24, 41, 19, 10) if i == 10 else (11, 25, 43, 21, 11)
        require(paths(transitions, i, 4).count((6, path)) == 1, "loop", i)
        loop = extend(states[i], 4)
        require(degree_ranks(loop) == {6: 18}, "loop target", i)
        require(degree_ranks(loop, low) == {5: 2, 6: 1}, "loop sublevel", i)
        middle = glue(seam(extend(states[i], 3)), states[21 - i])
        require(degree_ranks(middle) == {5: 2, 6: 1}, "middle", i)
    print("OK. Both return maps, all disk starts, both disk loops and middle pairings.")


if __name__ == "__main__":
    check_geometry()

"""Verify two-sided integral transfer certificates for grid matching complexes.

The JSON records explicit unimodular basis changes through ten columns.
All identities are checked before using any summands. Only Python 3.9+
standard library modules are needed.
"""

from argparse import ArgumentParser
from collections import Counter
import csv
import json
from pathlib import Path
import sys

from check_four_row_bottom import BITS, Cell, attach, check, ranks, transfer
from check_four_row_support import require
from check_four_row_table import signed_step
from four_row_chains import eliminate

ROOT = Path(__file__).resolve().parents[1]
CERT = ROOT / "certificates" / "four-row-pairs.json"


def sparse(entries, limit):
    """Decode a flattened list of pairs [index, coefficient, ...]."""
    require(len(entries) % 2 == 0, "odd list")
    result = {}
    for i, value in zip(entries[::2], entries[1::2]):
        require(
            type(i) is int and 0 <= i < limit and i not in result, "invalid position"
        )
        require(type(value) is int and value != 0, "invalid coefficient")
        result[i] = value
    return result


def copy(cells):
    return [Cell(g.size, g.used, g.boundary.copy()) for g in cells]


def direct_sum(states, blocks):
    target = []
    for r, index in blocks:
        require(
            type(r) is int
            and r >= 0
            and type(index) is int
            and 0 <= index < len(states),
            "invalid translation or block",
        )
        offset = len(target)
        for g in states[index]:
            target.append(
                Cell(g.size + r, g.used, {offset + j: v for j, v in g.boundary.items()})
            )
    check(target)
    return target


def product(matrix, column):
    result = {}
    for j, a in column.items():
        for i, b in matrix[j].items():
            result[i] = result.get(i, 0) + a * b
    return {i: x for i, x in result.items() if x}


def verify_map(source, target, matrix, inverse):
    boundary = [g.boundary for g in target]
    for i, g in enumerate(source):
        col = matrix[i]
        for j in col:
            h = target[j]
            require(
                h.size == g.size and h.used & g.used == h.used,
                "grading or label violation",
                i,
                j,
            )
        require(product(inverse, col) == {i: 1}, "inverse", i)
        require(
            product(boundary, col) == product(matrix, g.boundary), "chain identity", i
        )


def verify_certificate():
    raw = json.loads(CERT.read_text(encoding="utf-8"))
    states = []
    for key in raw["states"]:
        cells = []
        for d, mask, entries in key:
            require(
                type(d) is int and d >= 0 and type(mask) is int and 0 <= mask < 16,
                "invalid basis",
            )
            cells.append(Cell(d, mask, sparse(entries, len(key))))
        check(cells)
        states.append(cells)
    require(raw["states"][0] == [[0, 15, []]], "initial object")
    transitions = {}
    for name, (blocks, columns, rows) in raw["transitions"].items():
        i = int(name)
        require(0 <= i < len(states) and i not in transitions, "transition index")
        a = transfer(copy(states[i]))
        b = direct_sum(states, blocks)
        n = len(a)
        require(n == len(b) == len(columns) == len(rows), "sizes", i)
        forward = [sparse(col, n) for col in columns]
        reverse = [{} for _ in range(n)]
        for j, row in enumerate(rows):
            for k, v in sparse(row, n).items():
                reverse[k][j] = v
        verify_map(b, a, forward, reverse)
        verify_map(a, b, reverse, forward)
        transitions[i] = [tuple(block) for block in blocks]
    require(
        len(states) == 145 and len(transitions) == 121, "unexpected certificate size"
    )
    return states, transitions


def halves(transitions, limit):
    result = [Counter({(0, 0): 1})]
    for _ in range(limit):
        new = Counter()
        for (r, i), count in result[-1].items():
            for s, j in transitions[i]:
                new[r + s, j] += count
        result.append(new)
    return result


def seam(cells):
    """Install the four edges of the join, retaining their fresh endpoint labels."""
    cells = copy(cells)
    for b in BITS:
        attach(cells, b | (b << 4), 0)
        cells = eliminate(cells, 255 ^ (2 * b - 1))
    for g in cells:
        require(not g.used & 15, "old bit")
        g.used >>= 4
    return cells


def glue(left, right):
    """Tensor the labelled bases with the disjointness condition at the seam."""
    lookup, cells = {}, []
    for i, x in enumerate(left):
        for j, y in enumerate(right):
            if not x.used & y.used:
                lookup[i, j] = len(cells)
                cells.append(Cell(x.size + y.size, 0, {}))
    for (i, j), k in lookup.items():
        x, y = left[i], right[j]
        sign = -1 if x.size % 2 else 1
        cells[k].boundary = {lookup[t, j]: a for t, a in x.boundary.items()}
        cells[k].boundary.update(
            {lookup[i, t]: sign * a for t, a in y.boundary.items()}
        )
    check(cells)
    return cells


class Pairings:
    def __init__(self, states):
        self.states = states
        self.seams = {}
        self.computed = {}
        self.peak = 0

    def calculate(self, i, j):
        if i not in self.seams:
            self.seams[i] = seam(self.states[i])
        cells = glue(self.seams[i], self.states[j])
        self.peak = max(self.peak, len(cells))
        return eliminate(cells, 0)

    def pair(self, i, j):
        i, j = sorted((i, j))
        if (i, j) not in self.computed:
            reduced = self.calculate(i, j)
            if any(g.boundary for g in reduced):
                # The symmetric construction can give a different pivot order.
                reduced = self.calculate(j, i)
            self.computed[i, j] = ranks(reduced, 0)
        return self.computed[i, j]

    def combine(self, left, right):
        result = Counter()
        for (r, i), a in left.items():
            for (s, j), b in right.items():
                for degree, rank in self.pair(i, j).items():
                    result[degree + r + s] += a * b * rank
        return dict(sorted(result.items()))


def run(limit, pairs_only=False):
    states, transitions = verify_certificate()
    print(
        f"Checked {len(transitions)} transitions on {len(states)} states.",
        file=sys.stderr,
    )
    blocks = halves(transitions, (limit + 1) // 2)
    pairing = Pairings(states)
    writer = csv.writer(sys.stdout, lineterminator="\n")
    if not pairs_only:
        writer.writerow(["n", "dimension", "rank"])
    signed = [1] + [0] * 15
    for n in range(1, limit + 1):
        result = pairing.combine(blocks[n // 2], blocks[(n + 1) // 2])
        signed = signed_step(signed)
        require(
            signed[0] == sum((-1) ** (i + 1) * v for i, v in result.items()),
            "signed count",
            n,
            result,
        )
        require(
            set(result) == set(range((4 * n + 1) // 3 - 1, 3 * n // 2)), "support", n
        )
        if not pairs_only:
            writer.writerows((n, i, b) for i, b in result.items())
        sys.stdout.flush()
    if pairs_only:
        for (i, j), row in sorted(pairing.computed.items()):
            writer.writerow(
                [i, j, json.dumps(sorted(row.items()), separators=(",", ":"))]
            )
    if limit == 20:
        require(
            len(pairing.computed) == 10585 and pairing.peak == 54704, "pair statistics"
        )
    print(
        f"OK. {len(pairing.computed)} pairs, maximum {pairing.peak} generators.",
        file=sys.stderr,
    )


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--through", type=int, default=20, choices=range(1, 21))
    parser.add_argument(
        "--pairs",
        action="store_true",
        help="output the individual state pairs instead of grid ranks",
    )
    args = parser.parse_args()
    run(args.through, args.pairs)

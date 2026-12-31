"""Independent four-row seam calculation using the union quotient.

The input consists of the states in the verified basis file. This script
uses no other code in this repository. Optional --pairs writes the ranks
of all state pairs as CSV to standard output. Python 3.9+.
"""

import argparse
import csv
import json
import sys
from collections import Counter, defaultdict
from itertools import combinations_with_replacement
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2] / "experiments"


def euclidean_unit(columns):
    """On nonzero columns without units, create a unit by basis changes."""
    while True:
        a, i, j = min(
            (abs(c), i, j) for j, col in enumerate(columns) for i, c in col.items()
        )
        if a == 1:
            return
        w = columns[j]
        b = w[i]
        # A Euclidean step on rows. Apply the row operation to every column.
        k = next((k for k, c in w.items() if c % b), None)
        if k is not None:
            q = w[k] // b
            for col in columns:
                z = col.get(k, 0) - q * col.get(i, 0)
                if z:
                    col[k] = z
                else:
                    col.pop(k, None)
            continue
        v = next((v for v in columns if v.get(i, 0) % b), None)
        if v is not None:
            q = v[i] // b
            for r, c in w.items():
                z = v.get(r, 0) - q * c
                if z:
                    v[r] = z
                else:
                    v.pop(r, None)
            continue
        # All entries in this row and column are multiples of b.
        # Add a row with a nonmultiple into the pivot row. First clear
        # that row's entry in w so the pivot remains b.
        k = next((r for v in columns for r, c in v.items() if c % b), None)
        if k is None:
            raise ArithmeticError(("nontrivial divisor", a))
        q = w.get(k, 0) // b
        for col in columns:
            z = col.get(k, 0) - q * col.get(i, 0)
            if z:
                col[k] = z
            else:
                col.pop(k, None)
            u = col.get(i, 0) + z
            if u:
                col[i] = u
            else:
                col.pop(i, None)


def rank(columns):
    """Certify a primitive image by projecting off batches of unit pivots."""
    count = 0
    while columns:
        # Choose a diagonal submatrix with +/-1 entries. No pivot column
        # may meet another's pivot row, so these eliminations commute.
        freq = Counter(i for v in columns for i in v)
        excluded = set()
        selected = {}
        others = []
        columns.sort(key=len)
        for v in columns:
            if selected.keys().isdisjoint(v):
                hit = min(
                    (i for i, a in v.items() if abs(a) == 1 and i not in excluded),
                    key=freq.get,
                    default=None,
                )
                if hit is not None:
                    selected[hit] = v
                    excluded.update(v)
                    continue
            others.append(v)
        if not selected:
            euclidean_unit(columns)
            continue
        count += len(selected)
        columns = []
        for v in others:
            for i in tuple(v):
                if i not in selected:
                    continue
                w = selected[i]
                q = v[i] * w[i]
                for j, b in w.items():
                    c = v.get(j, 0) - q * b
                    if c:
                        v[j] = c
                    else:
                        v.pop(j, None)
            if v:
                columns.append(v)
    return count


def join(A, B):
    # Take the tensor product, then kill all label unions below 1111.
    # Use the original tensor indices to avoid any basis renumbering.
    bars = defaultdict(list)
    sizes = Counter()
    for i, (k, m, dx) in enumerate(A):
        sign = (-1) ** k
        for j, (l, n, dy) in enumerate(B):
            if m | n != 15:
                continue
            sizes[k + l] += 1
            w = {(r, j): a for r, a in dx if A[r][1] | n == 15}
            w.update({(i, r): sign * b for r, b in dy if m | B[r][1] == 15})
            if w:
                bars[k + l].append(w)
    count = sum(sizes.values())
    for d, mat in bars.items():
        r = rank(mat)
        sizes[d] -= r
        sizes[d - 1] -= r
    if any(b < 0 for b in sizes.values()):
        raise ArithmeticError("negative rank")
    return {k - 1: b for k, b in sizes.items() if b}, count


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--pairs", action="store_true")
    options = parser.parse_args()
    raw = json.loads((ROOT / "certificates" / "four-row-pairs.json").read_text())
    states = [
        [(d, m, tuple(zip(xs[::2], xs[1::2]))) for d, m, xs in C] for C in raw["states"]
    ]
    pairs = {}
    output = csv.writer(sys.stdout, lineterminator="\n")
    peak = total = 0
    for i, j in combinations_with_replacement(range(len(states)), 2):
        try:
            p, n = join(states[i], states[j])
        except ArithmeticError as err:
            print(i, j, err, file=sys.stderr)
            raise
        peak = max(peak, n)
        total += n
        pairs[i, j] = p
        if options.pairs:
            output.writerow(
                [i, j, json.dumps(sorted(p.items()), separators=(",", ":"))]
            )
    halves = [Counter({(0, 0): 1})]
    for _ in range(10):
        row = Counter()
        for (i, s), count in halves[-1].items():
            for t, j in raw["transitions"][str(i)][0]:
                row[j, s + t] += count
        halves.append(row)
    ranks = []
    for n in range(1, 21):
        groups = Counter()
        for (i, s), a in halves[(n + 1) // 2].items():
            for (j, t), b in halves[n // 2].items():
                for d, c in pairs[min(i, j), max(i, j)].items():
                    groups[d + s + t] += a * b * c
        ranks.extend((n, k, v) for k, v in sorted(groups.items()))
    with (ROOT / "results" / "four-row-pair-ranks.csv").open() as f:
        rows = csv.reader(f)
        next(rows)
        if ranks != [tuple(map(int, r)) for r in rows]:
            raise ArithmeticError("rank table")
    print("OK.", len(pairs), "pairs. Total size", total, "peak", peak, file=sys.stderr)


if __name__ == "__main__":
    main()

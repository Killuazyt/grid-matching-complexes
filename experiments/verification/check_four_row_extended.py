"""Compute the integral four-row ranks through 25 by exact half-strip pairings.

The C++17 helper reads both the raw blocks and their horizontal expansions.
No rank data are used to select pivots or supply uncomputed rows.
"""

import argparse
import csv
import io
from collections import Counter
from pathlib import Path
import subprocess
import sys

from check_four_row_bottom import restore, split
from check_four_row_even_second import extend
from check_four_row_pairs import ROOT, halves, require, seam, verify_certificate
from check_four_row_table import signed_step


def extensions():
    """Apply the certified changes when available and otherwise just split components."""
    states, transitions = verify_certificate()
    blocks = halves(transitions, 10)
    seen = {}
    for h in range(11, 14):
        out = Counter()
        for (s, i), count in blocks[-1].items():
            if i not in transitions:
                parts = []
                for shift3, key in split(extend(states[i]), 0):
                    require(shift3 >= 0 and shift3 % 3 == 0, "translation")
                    if key not in seen:
                        seen[key] = len(states)
                        states.append(restore(key))
                    parts.append((shift3 // 3, seen[key]))
                transitions[i] = parts
            for t, j in transitions[i]:
                out[s + t, j] += count
        blocks.append(out)
        print("Half length", h, "shifted types", len(out), file=sys.stderr)
    return states, transitions, blocks


def matrices(states, blocks, use_union):
    """Prepare finite integer input in a fixed format. Each list starts with its size."""
    buf = io.StringIO()
    print(len(states), int(use_union), file=buf)
    counts = {}
    for i, cells in enumerate(states):
        for t, part in enumerate((cells, seam(cells))):
            counts[i, t] = Counter(g.used for g in part)
            print(len(part), file=buf)
            for g in part:
                flat = [v for pair in g.boundary.items() for v in pair]
                print(g.size, g.used, len(g.boundary), *flat, file=buf)

    pairs = set()
    for n in range(1, 26):
        left, right = blocks[n // 2], blocks[(n + 1) // 2]
        pairs.update((min(i, j), max(i, j)) for s, i in left for t, j in right)
    require(len(pairs) == 25816, "number of pairs")

    def cost(i, j):
        return sum(
            u * v
            for r, u in counts[i, 1].items()
            for s, v in counts[j, 0].items()
            if not r & s
        )

    jobs = []
    for i, j in sorted(pairs):
        if cost(j, i) < cost(i, j):
            i, j = j, i
        jobs.append((cost(i, j), i, j))
    jobs.sort(key=lambda rec: -rec[0])
    print(len(jobs), file=buf)
    for size, i, j in jobs:
        print(i, j, file=buf)
    print(
        "Disjoint-label sizes",
        sum(x[0] for x in jobs),
        "maximum",
        max(x[0] for x in jobs),
        file=sys.stderr,
    )
    return jobs, buf.getvalue()


def compute(executable, states, blocks, use_union=False):
    jobs, raw = matrices(states, blocks, use_union)
    result = subprocess.run(
        [str(Path(executable).resolve())],
        input=raw,
        text=True,
        stdout=subprocess.PIPE,
        check=True,
    )
    rows = result.stdout.splitlines()
    require(len(rows) == len(jobs), "incomplete pair data")
    table = {}
    for row, (_, i, j) in zip(rows, jobs):
        a, b, *p = map(int, row.split())
        require((a, b) == (i, j) and len(p) % 2 == 0, "wrong pair", row)
        t = dict(zip(p[::2], p[1::2]))
        require(
            2 * len(t) == len(p) and all(k >= 0 and v > 0 for k, v in t.items()),
            "wrong rank encoding",
            row,
        )
        table[min(i, j), max(i, j)] = t
    return table


def grid(table, blocks):
    signed = [1] + [0] * 15
    rows = {}
    for n in range(1, 26):
        left, right = blocks[n // 2], blocks[(n + 1) // 2]
        row = Counter()
        for (s, i), a in left.items():
            for (t, j), b in right.items():
                for k, v in table[min(i, j), max(i, j)].items():
                    row[s + t + k - 1] += v * a * b
        signed = signed_step(signed)
        require(
            signed[0] == sum((-1) ** (k + 1) * v for k, v in row.items()),
            "signed count",
            n,
        )
        require(set(row) == set(range((4 * n + 1) // 3 - 1, 3 * n // 2)), "support", n)
        if n % 3 == 1 and n >= 7:
            q = n // 3
            require(row[4 * q] == 2 * q * q + 2 * q + 3, "bottom rank", n)
        rows[n] = dict(sorted(row.items()))

    old = {n: {} for n in range(1, 21)}
    with (ROOT / "results" / "four-row-pair-ranks.csv").open() as f:
        for line in csv.DictReader(f):
            old[int(line["n"])][int(line["dimension"])] = int(line["rank"])
    require(all(old[n] == rows[n] for n in old), "old table mismatch")
    return rows


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("executable", help="compiled four_row_batch.cpp")
    parser.add_argument(
        "--compare",
        action="store_true",
        help="also rebuild every pair on the full-union quotient",
    )
    args = parser.parse_args()
    states, _, blocks = extensions()
    table = compute(args.executable, states, blocks)
    if args.compare:
        second = compute(args.executable, states, blocks, True)
        require(table == second, "seam methods disagree")
        print(
            "Two seam presentations agree on all", len(table), "pairs.", file=sys.stderr
        )
    rows = grid(table, blocks)
    writer = csv.writer(sys.stdout, lineterminator="\n")
    writer.writerow(["n", "dimension", "rank"])
    for n, row in rows.items():
        writer.writerows((n, d, r) for d, r in row.items())


if __name__ == "__main__":
    main()

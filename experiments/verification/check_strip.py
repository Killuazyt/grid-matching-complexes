"""Finite input for the ten-column propagation theorem, by labelled chains."""
import argparse
import csv
import io
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from strip_chains import extend, initial, require  # noqa: E402
from transfer import rows  # noqa: E402

EXPECTED = [(1, 0), (2, 0), (5, 0), (9, 0), (16, 0), (31, 0),
            (55, 0), (94, 0), (163, 0), (273, 2), (444, 12), (717, 44)]


def extension_test(c):
    # Retain membership in the ordinary subcomplex, forgetting which stubs occur.
    pair = c.coarsen(bool)
    pivots = pair.reduce()
    require(pair.graded_ranks(False) == {10: 273, 11: 2}, "ordinary subcomplex")
    require(pair.graded_ranks(True) == {11: 591}, "relative homology")
    full = pair.coarsen(lambda _: 0)
    final = full.reduce()
    require(full.graded_ranks(0) == {11: 320}, "extended complex")
    print(f"Pair pivots = {pivots}, final pivots = {final}")
    print("E_10: H_10 = Z^320, (E_10,M_10): H_10 = Z^591")


def run():
    data = io.StringIO()
    writer = csv.writer(data, lineterminator="\n")
    writer.writerow(["n", "before", "pivots", "after", "beta_n_minus_1", "beta_n"])
    c = initial()
    euler = [r[1] for r in rows(len(EXPECTED))]
    for n, (low, high) in enumerate(EXPECTED, 1):
        c = extend(c)
        before = len(c.live)
        pivots = c.reduce()
        require(before == len(c.live)+2*pivots, "pivot accounting")
        ranks = c.graded_ranks(0)
        require(ranks == ({n: low, n+1: high} if high else {n: low}), (n, ranks))
        require(low-high == euler[n], "Euler audit")
        writer.writerow([n, before, pivots, len(c.live), low, high])
        if n == 10:
            extension_test(c)
    return data.getvalue()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true", help="regenerate the reference CSV")
    args = parser.parse_args()
    path = ROOT / "results" / "chain-ranks.csv"
    text = run()
    if args.write:
        path.write_text(text, encoding="utf-8")
    require(path.read_text(encoding="utf-8") == text, "reference table differs")
    print(text, end="")

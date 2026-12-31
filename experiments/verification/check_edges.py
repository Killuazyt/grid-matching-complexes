"""Independent integral computations in two edge orders."""
import argparse
import csv
from itertools import combinations
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from edge_cones import compute, IncompleteReduction, strip  # noqa: E402

# Successive ranks starting at reduced dimension n-1. No other degrees survive.
EXPECTED = (
    (1,), (2,), (5,), (9,), (16,), (31,), (55,), (94,), (163,),
    (273, 2), (444, 12), (717, 44), (1137, 144), (1772, 426),
    (2739, 1134), (4191, 2822), (6352, 6672), (9573, 15046),
    (14347, 32660), (21394, 68696, 4), (31797, 140446, 44),
    (47119, 280060, 268),
)


def demand(value, detail):
    if not value:
        raise ArithmeticError(detail)


def smoke_tests():
    # Empty graph, a simplex with all edges marked, and a triangle with one mark.
    demand(compute([]).total == {-1: 1}, "empty matching")
    e = [(0, 1), (2, 3)]
    demand(compute(e, e)[:3] == ({-1: 1}, {0: 1}, {}), "multiple marked edges")
    triangle = [("a", 2), (2, "c"), ("c", "a")]
    pair = compute(triangle, [(2, "a")])
    demand(pair[:3] == ({0: 1}, {0: 1}, {0: 2}), "marked triangle")
    for args in [([(0, 0)],), ([(0, 1), (1, 0)],), (e, [(8, 9)])]:
        try:
            compute(*args)
        except ValueError:
            continue
        raise ArithmeticError("invalid input accepted")
    # This graph leaves a nonzero boundary. The verifier must refuse to report ranks.
    try:
        compute(combinations(range(7), 2))
    except IncompleteReduction:
        return
    raise ArithmeticError("expected a residual differential on the complete graph K7")


def expected(n):
    return {n-1+k: b for k, b in enumerate(EXPECTED[n-1])}


def verify(lengths):
    smoke_tests()
    writer = csv.writer(sys.stdout, lineterminator="\n")
    writer.writerow(["n", "sweep", "beta_n_minus_1", "beta_n", "beta_n_plus_1",
                     "relative_beta_10", "extended_beta_10", "peak_cells"])
    for n in lengths:
        p = expected(n)
        groups = (p, {10: 591}, {10: 320}) if n == 10 else (p, {}, p)
        for reverse in (True, False):
            result = strip(n, range(3) if n == 10 else (), reverse)
            demand(result[:3] == groups, (n, reverse, result))
            writer.writerow([n, "R-L" if reverse else "L-R",
                             *(result.ordinary.get(n-1+j, 0) for j in range(3)),
                             result.relative.get(10) if n == 10 else None,
                             result.total.get(10) if n == 10 else None,
                             result.peak_cells])
            sys.stdout.flush()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    selection = parser.add_mutually_exclusive_group()
    selection.add_argument("--through", type=int, default=12, help="last length, default 12")
    selection.add_argument("--only", type=int, help="verify a single length")
    args = parser.parse_args()
    last = args.only if args.only is not None else args.through
    if not 1 <= last <= len(EXPECTED):
        parser.error(f"choose a length from 1 to {len(EXPECTED)}")
    verify([last] if args.only is not None else range(1, last+1))

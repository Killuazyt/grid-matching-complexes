"""Reconstruct four-row ranks and test against signed matching counts."""
import argparse
import csv
from itertools import product
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from four_row_chains import homology  # noqa: E402


def signed_step(current):
    """Independently sum (-1)^size over matchings, with crossing masks."""
    verticals = [(0, 1), (3, -1), (6, -1), (12, -1), (15, 1)]
    following = [0]*16
    for incoming, outgoing in product(range(16), repeat=2):
        if incoming & outgoing:
            continue
        for mask, sign in verticals:
            if mask & (incoming | outgoing):
                continue
            weight = current[incoming]*sign*(-1)**bin(outgoing).count("1")
            following[outgoing] += weight
    return following


def check(limit):
    writer = csv.writer(sys.stdout, lineterminator="\n")
    writer.writerow(["n", "dimension", "rank"])
    signed = [1]+[0]*15
    previous, fib = 0, 1
    for n, row in homology(limit):
        signed = signed_step(signed)
        if signed[0] != sum((-1)**(i+1)*b for i, b in row.items()):
            raise ArithmeticError(("signed count", n, row))
        if set(row) != set(range((4*n+1)//3-1, 3*n//2)):
            raise ArithmeticError(("support", n, row))
        if n % 2 == 0:
            previous, fib = fib, previous+fib
            if row[3*n//2-1] != fib:
                raise ArithmeticError(("even top", n, row))
        writer.writerows((n, i, b) for i, b in row.items())
        sys.stdout.flush()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--through", type=int, default=10)
    args = parser.parse_args()
    if args.through < 1:
        parser.error("positive last length required")
    check(args.through)

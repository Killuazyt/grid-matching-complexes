"""Reconstruct the integral Betti table by exact direct-sum compression."""
import argparse
import csv
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from strip_components import homology  # noqa: E402
from check_edges import demand, expected, EXPECTED  # noqa: E402


def verify(limit):
    writer = csv.writer(sys.stdout, lineterminator="\n")
    writer.writerow(["n", "dimension", "rank"])
    # Signed recurrence from the six-state Euler transfer (including n=0).
    signed = [1, 1, 2, 5, 9, 16]
    for n, h in homology(limit):
        if n <= len(EXPECTED):
            demand(h == expected(n), ("ordinary edge calculation", n, h))
        if n >= 6:
            signed.append(2*signed[-1] + 2*signed[-3] - 4*signed[-4]
                          - 2*signed[-5] - signed[-6])
        alternating = sum(b if (i-n+1) % 2 == 0 else -b for i, b in h.items())
        demand(alternating == signed[n], ("signed count", n, h))
        demand(set(h) == set(range(n-1, n+n//10)), ("support", n, h))
        if n % 10 == 0:
            demand(h[n-1+n//10] == 2**(n//10), ("top rank", n, h))
        writer.writerows((n, i, b) for i, b in h.items())
        sys.stdout.flush()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--through", type=int, default=100, help="last length, default 100")
    args = parser.parse_args()
    if args.through < 1:
        parser.error("positive length required")
    verify(args.through)

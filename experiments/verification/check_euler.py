"""Run from any directory with Python 3.9 or newer. Only the standard library is used."""
import csv
from pathlib import Path
import sys

from deletion import polynomial, reduced_chi

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from transfer import coefficient_rows, rows  # noqa: E402


def check_equal(x, y, where):
    if x != y:
        raise AssertionError((where, x, y))


def check():
    table = list(rows(40))
    with (ROOT / "results" / "transfer.csv").open() as f:
        recorded = list(csv.reader(f))
        check_equal([tuple(map(int, r)) for r in recorded[1:]], table, "transfer.csv")
    check_equal([r[1] for r in table[:10]], [1, 1, 2, 5, 9, 16, 31, 55, 94, 163],
                "small lengths")
    enumerators = list(coefficient_rows(40))
    check_equal(len(enumerators), len(table), "length range")
    for n, a, *_ in table:
        coeffs = polynomial(n)
        check_equal(coeffs, enumerators[n], ("all matching counts by size", n))
        check_equal((-1)**(n-1) * reduced_chi(coeffs) if n else 1, a, n)
        check_equal(len(coeffs)-1, 3*n//2, ("maximum matching", n))
        if n:
            check_equal(coeffs[1], 5*n-3, ("edges", n))
    check_equal(next(r[0] for r in table if r[1] < 0), 17, "first sign obstruction")
    p = polynomial(17)
    with (ROOT / "results" / "coefficients-17.csv").open() as f:
        recorded = list(csv.reader(f))
        check_equal([tuple(map(int, r)) for r in recorded[1:]], list(enumerate(p)),
                    "coefficients-17.csv")
    check_equal((sum(p), reduced_chi(p)), (16841658983944, -320), "n=17")
    print("OK. All coefficients and signed counts for 0..40 agree, including the stored data.")
    print("n=17: 16841658983944 faces including empty, reduced chi = -320")


if __name__ == "__main__":
    check()

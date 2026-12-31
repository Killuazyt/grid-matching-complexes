"""Eight-state enumeration and signed counts for the three-row matching complex."""
import argparse
import csv
from collections import Counter
import sys


def entry(outgoing, incoming):
    if incoming & outgoing:
        return 0
    used = incoming | outgoing
    vertical = sum(1 for pair in (0b011, 0b110) if not used & pair)
    return (-1) ** (1 + bin(outgoing).count("1")) * (1 - vertical)


def rows(limit):
    matrix = [[entry(t, s) for s in range(8)] for t in range(8)]
    v = [1] + [0] * 7
    for n in range(limit + 1):
        if v[1] != v[4] or v[3] != v[6]:
            raise ArithmeticError("reflection symmetry lost")
        yield (n, *v)
        v = [sum(a*b for a, b in zip(row, v)) for row in matrix]


def coefficient_rows(limit):
    """Enumerate by size without substituting signs or merging the vertical choices."""
    partial = {(0, 0): 1}
    for n in range(limit+1):
        yield tuple(partial.get((0, k), 0) for k in range(3*n//2+1))
        if n == limit:
            break
        following = Counter()
        for (incoming, size), multiplicity in partial.items():
            for outgoing in range(8):
                for vertical in (0, 3, 6):
                    if incoming & outgoing or (incoming | outgoing) & vertical:
                        continue
                    extra = bin(outgoing).count("1") + int(vertical != 0)
                    following[outgoing, size+extra] += multiplicity
        partial = following


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("limit", type=int, nargs="?", default=40)
    args = parser.parse_args()
    if args.limit < 0:
        parser.error("length must be nonnegative")
    writer = csv.writer(sys.stdout, lineterminator="\n")
    writer.writerow(["n", "a_n", "1", "2", "12", "3", "13", "23", "123"])
    writer.writerows(rows(args.limit))

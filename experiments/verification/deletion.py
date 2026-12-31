"""Independent coefficients of the matching enumerator by graph vertex deletion."""
import argparse
import csv
from functools import lru_cache
import sys


def polynomial(n):
    """A vertex is (column,row). Construct the graph by Manhattan distance."""
    vertices = frozenset((j, i) for j in range(n) for i in range(3))

    @lru_cache(None)
    def count(remaining):
        if not remaining:
            return (1,)
        v = min(remaining)
        smaller = remaining - {v}
        coeffs = list(count(smaller))
        for w in sorted(smaller):
            if abs(w[0]-v[0]) + abs(w[1]-v[1]) == 1:
                for k, number in enumerate(count(smaller - {w}), 1):
                    if k == len(coeffs):
                        coeffs.append(0)
                    coeffs[k] += number
        return tuple(coeffs)

    result = count(vertices)
    count.cache_clear()
    return result


def reduced_chi(coeffs):
    return sum(coeffs[1::2]) - sum(coeffs[::2])


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("n", type=int, nargs="?", default=17)
    args = parser.parse_args()
    if args.n < 0:
        parser.error("length must be nonnegative")
    p = polynomial(args.n)
    writer = csv.writer(sys.stdout, lineterminator="\n")
    writer.writerow(["k", "matchings"])
    writer.writerows(enumerate(p))
    print(f"Total incl. empty = {sum(p)}, reduced chi = {reduced_chi(p)}",
          file=sys.stderr)

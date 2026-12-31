"""Check the two top-size pairings and the five-column strict upper bound."""
from collections import Counter
from itertools import product
from pathlib import Path
import sys

from check_four_row_cycles import graph, require, verify
from check_four_row_support import SPLITS, UPPER, replace

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from edge_cones import compute  # noqa: E402


TREE = "B0 A0 C0 D0 D0 C0 D0 D1 D0 C0 A0 A1 A1 C0 C1"
TERMS = [(1, "025 156 135 246 147 037"), (-1, "256 035 024 146 047 137")]


def cycle(names):
    return [(sign, tuple(names[int(i)] for i in triple))
            for sign, group in TERMS for triple in group.split()]


def pairings():
    two = cycle("L1 M1 N1 L2 M2 N2 A1 D1".split())
    a = ("M1", "L2", "N2")
    verify(2, [], range(4), two, [a])
    top = cycle("A1 A2 A3 B1 B2 B3 L1 L4".split())
    bottom = cycle("C1 C2 C3 D1 D2 D3 N1 N4".split())
    four = [(s*t, p+q) for (s, p), (t, q) in product(top, bottom)]
    b = ("L4", "N4", "A1", "C1", "B2", "D2")
    verify(4, [], range(4), four, [b])
    require(all(not set(a) <= set(face) for _, face in four), "cross term")
    require("B2" in b, "four-column cochain must cross the middle cut")


def terminal(n, word):
    """Integral homology in the size grading, with word on the last column."""
    leaves = [i for i, letter in enumerate(word) if letter == "P"]
    deleted = {(i, n) for i, letter in enumerate(word) if letter == "D"}
    edges = [e for e in graph(n, [], leaves).values() if deleted.isdisjoint(e)]
    edges.sort(key=lambda e: max(v[1] for v in e if isinstance(v[0], int)))
    ranks = compute(edges).ordinary
    require(ranks == compute(reversed(edges)).ordinary, "order disagreement", n, word)
    return {i+1: b for i, b in ranks.items()}


def remainder(word):
    result = Counter(terminal(5, word))
    for n, shift in [(3, 3), (1, 6)]:
        for q, b in terminal(n, word).items():
            result[q+shift] -= b
    require(min(result.values()) >= 0, "negative residual rank", word)
    return +result


def check():
    pairings()
    for n, rank in [(2, 1), (4, 2)]:
        require(terminal(n, "RRRR").get(3*n//2) == rank, "initial rank", n)
    tokens = iter(TREE.split())

    def walk(free, left, right, shift):
        if not free:
            ranks = remainder(left)
            slack = max(2*(q+shift)-15+UPPER[right] for q in ranks)
            require(slack < 0, "non-strict branch", left, right, shift)
            print(left, right, shift, dict(sorted(ranks.items())), UPPER[right], slack)
            return 1
        row, rule = next(tokens)
        i = "ABCD".index(row)
        require(i in free, "repeated row", i)
        return sum(walk(free-{i}, replace(left, i, x), replace(right, i, y), shift+h)
                   for x, y, h in SPLITS[int(rule)])

    require(walk(set(range(4)), "RRRR", "RRRR", 0) == 16, "missing leaf")
    require(next(tokens, None) is None, "trailing node")
    print("OK. All 16 terminal bounds are strict.")


if __name__ == "__main__":
    check()

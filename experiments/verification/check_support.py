"""Check all finite inputs and the seam choices for the support and rank bounds."""
from collections import Counter
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from edge_cones import compute  # noqa: E402

BASE = {"RRR": (1, 2, 5), "RPR": (2, 2, 5), "RRP": (1, 2, 4),
        "PRP": (0, 0, 1), "RRD": (0, 0, 1), "RDP": (0, 1, 2)}
# Last word on the left block, first word of the suffix, charge,
# Betti polynomial of the left block (exponent -> rank), suffix potential.
CUT = [
    ("RRR", "RRR", 0, {0: 26, 1: 1}, 0),
    ("RDR", "RDR", 1, {0: 18}, -5),
    ("DDR", "DPR", 1, {-1: 5, 0: 4}, -1),
    ("DPR", "DRR", 1, {0: 29}, -3),
    ("RDD", "RPD", 1, {-1: 4, 0: 2}, -1),
    ("DDD", "DPD", 2, {-1: 17}, -6),
    ("DPD", "PRD", 1, {0: 10}, -1),
    ("PPD", "RRD", 1, {0: 19}, -3),
]


def demand(ok, data):
    if not ok:
        raise ArithmeticError(data)


def edges(n, left, right):
    """Column-major vertices, followed by private leaves."""
    demand(n > 1 or right == "RRR", (n, left, right))
    pairs = [(v, v+1) for v in range(3*n) if v % 3 < 2]
    pairs += [(v, v+3) for v in range(3*n-3)]
    removed = set()
    for end, word in [(0, left), (n-1, right)]:
        for r, mode in enumerate(word):
            if mode == "D":
                removed.add(3*end+r)
            if mode == "P":
                pairs.append((3*end+r, 3*n+(0 if end == 0 else 3)+r))
    return sorted((a, b) for a, b in pairs if a not in removed and b not in removed)


def critical(pairs):
    """Sizes left by the greedy toggle matching, for n <= 3 only."""
    neighbors = {e: {f for f in pairs if f != e and set(e) & set(f)}
                 for e in pairs}

    def visit(vertices, k):
        if not vertices:
            counts[k] += 1
            return
        degree = {e: len(neighbors[e] & vertices) for e in vertices}
        pivot = min(vertices, key=lambda e: (degree[e], e))
        remaining = vertices.copy()
        for e in sorted(neighbors[pivot] & vertices, key=lambda v: (-degree[v], v)):
            remaining.remove(e)
            visit(remaining - neighbors[e], k+1)

    counts = Counter()
    visit(set(pairs), 0)
    return dict(counts)


def verify_graph(n, left, right, polynomial):
    pairs = edges(n, left, right)
    if n <= 3:
        wanted = {n+j: v for j, v in polynomial.items()}
        demand(critical(pairs) == wanted, (n, left, right, critical(pairs), wanted))
    # Interleave by rightmost incident grid column. End leaves appear locally.
    pairs.sort(key=lambda e: max(v for v in e if v < 3*n))
    for sweep in [pairs, pairs[::-1]]:
        actual = {d+1-n: v for d, v in compute(sweep).total.items()}
        demand(actual == polynomial, (n, left, right, actual, polynomial))


def seams():
    rules = [(("R", "R", 0), ("D", "D", 1)), (("D", "P", 0), ("P", "R", 0))]
    for b, bottom in enumerate(rules[0]):
        for a, second in enumerate(rules[b]):
            for third in rules[a]:
                top, middle = (second, third) if b == 0 else (third, second)
                triple = top, middle, bottom
                yield ("".join(t[0] for t in triple), "".join(t[1] for t in triple),
                       sum(t[2] for t in triple))


def verify():
    for left, values in BASE.items():
        for n, count in enumerate(values, 1):
            verify_graph(n, left, "RRR", {0: count} if count else {})
    print("All 18 base graphs agree with both edge orders and the greedy matching.")
    demand(list(seams()) == [row[:3] for row in CUT], list(seams()))
    for left, right, h, poly, weight in CUT:
        verify_graph(7, "RRP", left, poly)
        slack = 10*(h+max(poly))-7-3+weight
        demand(slack <= 0 and (slack == 0) == (left == "RRR"), (left, slack))
        print(left, right, h, poly, "upper estimate", slack)


if __name__ == "__main__":
    verify()

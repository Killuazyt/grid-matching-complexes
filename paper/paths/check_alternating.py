"""Cross-check of the two smallest alternating examples."""

import sys
from pathlib import Path

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent.parent / "experiments" / "scripts"))


from edge_cones import compute
from check_small_grids import product


def alternating(k):
    n = 4 * k + 1
    edges = product(n, 4)
    edges += [(4 * i, 4 * i + 3) for i in range(1, n, 2)]
    edges.sort(key=lambda e: min(e))
    result = compute(edges)
    return result.total, result.peak_cells


if __name__ == "__main__":
    for k in (1, 2):
        ranks, peak = alternating(k)
        if dict(ranks) != {1: {5: 2, 6: 74}, 2: {10: 4, 11: 1033, 12: 1928}}[k]:
            raise AssertionError((k, ranks))
        print(k, ranks, peak)

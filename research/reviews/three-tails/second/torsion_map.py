"""Check the map on integral 3-torsion via mod-9 lifts of mod-3 dependencies.

Run python3 -B torsion_map.py 11 in the same directory as grid_check.py.
"""

from collections import Counter, defaultdict
import sys
from grid_check import (
    ROWS,
    advance,
    check_complex,
    expand,
    features,
    formula,
    reduce_units,
)


def eliminate(columns):
    """Return rank mod 3 and Bockstein representatives mod 3 in the row basis."""
    pivots, bockstein = {}, []
    for d in columns:
        x = {i: a % 9 for i, a in d.items()}
        while True:
            i = min((i for i, a in x.items() if a % 3), default=None)
            if i is None:
                if any(x.values()):
                    bockstein.append({r: a // 3 for r, a in x.items() if a})
                break
            if i not in pivots:
                if x[i] % 3 == 2:
                    x = {r: -a % 9 for r, a in x.items()}
                pivots[i] = x
                break
            q = x[i] % 3
            for j, a in pivots[i].items():
                x[j] = (x.get(j, 0) - q * a) % 9
    return len(pivots), bockstein


def image_dimensions(cells):
    """Triples of dimensions for source, induced image and target, by size."""
    source, target = defaultdict(list), defaultdict(list)
    for degree, extra_edge, d in cells:
        if d:
            target[degree - 1].append(d)
            if not extra_edge:
                source[degree - 1].append(d)
    out = {}
    for q, K in target.items():
        P = source[q]
        rp, bp = eliminate(P)
        rk, bk = eliminate(K)
        dims = (
            eliminate(P + bp)[0] - rp,
            eliminate(K + bp)[0] - rk,
            eliminate(K + bk)[0] - rk,
        )
        if any(dims):
            out[q] = dims
    return out


def main(limit):
    four = [f for f in range(512) if features(f, False)[3] >= 2]
    # Include two negative controls, one with three triples and one with four.
    controls = [
        next(
            f
            for f in range(512)
            if features(f, False)[1] == t and features(f, False)[3] < 2
        )
        for t in (3, 4)
    ]
    print("Both tails with torsion:", four, "Controls:", controls)
    grid = [(0, 7, {})]
    states = Counter({("7", 0, False, 0): 1})
    for n in range(1, limit + 1):
        states = advance(states)
        grid = reduce_units(expand(grid, [(e, 0) for e in (9, 18, 36, 24, 48)], True))
        if n < 8:
            continue
        result = {}
        for f in four + controls:
            # Label only the extra edge xy. Its absence gives the path subcomplex.
            joins = [
                ((1 << i) | (8 << j), 0)
                for i in ROWS
                for j in ROWS
                if f & (1 << (3 * i + j))
            ]
            ambient = expand(grid, joins + [(40, 0), (48, 0), (24, 1)], False)
            cells = reduce_units(ambient)
            check_complex(cells)
            result[f] = image_dimensions(cells)
            path, triangle = [formula(states, f, flag)[1] for flag in (False, True)]
            expected = {
                q: (path[q, 3], path[q, 3], triangle[q, 3]) for q, _ in triangle
            }
            assert result[f] == expected, (n, f, result[f], expected)
        print(n, result, flush=True)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without optimization to enable checks")
    main(int(sys.argv[1]) if len(sys.argv) > 1 else 11)

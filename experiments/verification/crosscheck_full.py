"""Direct small checks of the 41 by 41 boundary support calculations."""
from collections import Counter
from check_full_boundaries import advance, conditions, second, support
from pathlib import Path
import sys

root = Path(__file__).resolve().parents[2]
for candidate in (root / "experiments" / "scripts",
                  root / "grid-matching-complexes" / "experiments" / "scripts"):
    if (candidate / "edge_cones.py").is_file():
        sys.path.insert(0, str(candidate))
        break
from edge_cones import Cell, attach, contract, check


def raw(s, f):
    cells = []
    masks = sorted(f)
    for h in masks:
        bd = {}
        sign = 1
        for bit in (1, 2, 4):
            if bit & h:
                bd[masks.index(h ^ bit)] = sign
                sign = -sign
        cells.append(Cell(bin(h).count("1"), (7 ^ s) | h, bd))
    check(cells)
    for v in (3, 6):
        attach(cells, v, 0)
        cells = contract(cells, 7)
    return cells


def extend(c):
    for v, keep in ((9, 62), (18, 60), (36, 56), (24, 56), (48, 56)):
        attach(c, v, 0)
        c = contract(c, keep)
    for x in c:
        x.used >>= 3
    return c


def terminal(c, s, f, *, counts=False):
    out = []
    ids = {}
    for h in sorted(f):
        for i, x in enumerate(c):
            if x.used & ~s or x.used & h:
                continue
            bd = {ids[j, h]: v for j, v in x.boundary.items()}
            sign = (-1)**x.size
            for bit in (1, 2, 4):
                if h & bit:
                    bd[ids[i, h ^ bit]] = sign
                    sign = -sign
            ids[i, h] = len(out)
            out.append(Cell(x.size+bin(h).count("1"), 0, bd))
    out = contract(out, 0)
    if any(x.boundary for x in out):
        raise ArithmeticError("unit pivots exhausted")
    if counts:
        return dict(Counter(x.size-1 for x in out))
    return {x.size for x in out}


def main():
    all_ends = list(conditions())
    for left in all_ends:
        cells = raw(*left)
        terms = second(*left)
        for n in range(2, 6):
            cells = extend(cells)
            for right in all_ends:
                actual = terminal(cells, *right)
                predicted = {r+a for x, r in terms for a in support(x, *right)}
                if actual != predicted:
                    raise ArithmeticError((left, right, n, actual, predicted))
            terms = {(y, r+t) for x, r in terms for y, t in advance(x)}
    print("Direct integral checks passed", len(all_ends)**2*4)


if __name__ == "__main__":
    main()

"""Separate terminal dual-Smith and simultaneous quotient-width checks.

Uses SymPy for Smith normal forms on the reversed matrices.
Imports the existing elementary horizontal, fiber and bounds routines
for the chain evolution only. No imports from check_four_row_moore.
Use Python 3.9+ with SymPy and assertions enabled.
"""

from collections import defaultdict, Counter
from itertools import permutations
from pathlib import Path
import sys
import json
from sympy import Matrix, ZZ
from sympy.matrices.normalforms import smith_normal_form

base = Path(__file__).resolve().parents[2] / "experiments"
sys.path.insert(0, str(base / "verification"))
import check_four_row_cyclic_bottom as C

raw = json.loads((base / "certificates" / "four-row-cyclic-bottom.json").read_text())


def terminal():
    tally = Counter()
    for i, cells in enumerate(raw["states"]):
        t = raw["weights"][i]
        assert t % 3 == 0
        for p in permutations(range(4)):
            edges = [(1 << j) | (16 << p[j]) for j in range(4)]
            grades = defaultdict(list)
            for x, (k, mask, _) in enumerate(cells):
                if min(mask & e for e in edges) > 0:
                    grades[4 + t // 3 - k].append(x)
            f = Counter({g: len(c) for g, c in grades.items()})
            tors = defaultdict(list)
            for g, c in grades.items():
                if g - 1 not in grades:
                    continue
                # A in model degrees g -> g-1 has rows indexed by original
                # differential sources and columns by original targets.
                d = grades[g - 1]
                a = Matrix.zeros(len(d), len(c))
                for r, y in enumerate(d):
                    v = cells[y][2]
                    for h, b in zip(v[::2], v[1::2]):
                        if h in c:
                            a[r, c.index(h)] += b
                smith = smith_normal_form(a, domain=ZZ)
                for b in smith.diagonal():
                    if b:
                        f[g] -= 1
                        f[g - 1] -= 1
                        if abs(b) > 1:
                            tors[g - 1].append(abs(int(b)))
            assert all(x >= 0 for x in f.values())
            key = tuple(
                sorted((g, f[g], tuple(tors[g])) for g in grades if f[g] or tors[g])
            )
            if i == 36:
                assert tuple(len(grades[g]) for g in (-1, 0, 1)) == (2, 48, 64)
                if p == tuple(range(4)):
                    assert key == ((0, 2, ()), (1, 20, ()))
                else:
                    assert key == ((0, 0, (3,)), (1, 18, ()))
            elif i == 34:
                assert key == (((0, 1, ()),) if {p[1], p[2]} == {0, 3} else ())
            else:
                assert all(g in (1, 2) and not u for g, _, u in key)
            tally[key] += 1
    print("Independent terminal calculation", tally, flush=True)
    assert sum(tally.values()) == 1272


def widths():
    # Model common shifts explicitly at columns 2,...,10.
    values = C.bounds(raw["bounds"])
    counts = Counter()
    reach = Counter()

    def verify_stage(all_states, m):
        base = 1 - 4 * m
        for r in range(9):
            top, bottom = {}, {}
            replacement = []
            for cells, shift in all_states:
                chosen = []
                for h, g in enumerate(cells):
                    if bin(g.used).count("1") != r:
                        continue
                    deg = -g.size - shift
                    bottom[g.used] = min(deg, bottom.get(g.used, 10**6))
                    if values[g.used] - 3 * deg < base:
                        chosen.append(h)
                        top[g.used] = max(deg, top.get(g.used, -(10**6)))
                replacement.append((C.fiber(cells, chosen) if chosen else cells, shift))
            all_states = replacement
            for mask, hi in top.items():
                delta = hi - bottom[mask]
                assert 0 <= delta <= 3
                counts[delta] += 1
                if delta == 3:
                    reach[m] += 1
        return all_states

    def grow(states):
        out = []
        for a, r in states:
            x = C.horizontal(C.dual(a), 0)
            x = C.transfer(x)
            x = C.horizontal(C.horizontal(x), 0)
            out.append((C.dual(x, 4), r))
        return out

    a = C.two_columns()
    for k in (4, 4, 0, 0):
        a = C.horizontal(a, k)
    init = [(C.dual(a, 8), 0)]
    for m in range(2, 8):
        if m > 2:
            init = grow(init)
        init = verify_stage(init, m)
    assert len(init[0][0]) == 777
    models, weights = C.models(raw)
    simultaneous = [(v, (-27 - t) // 3) for v, t in zip(models, weights)]
    assert all(t % 3 == 0 for t in weights)
    for m in range(8, 11):
        simultaneous = verify_stage(grow(simultaneous), m)
    print(
        "Widths from explicit column shifts",
        counts,
        "maximal-width stages",
        reach,
        flush=True,
    )
    assert counts == Counter({0: 132, 1: 407, 2: 450, 3: 51})


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("enable Python assertions")
    terminal()
    widths()

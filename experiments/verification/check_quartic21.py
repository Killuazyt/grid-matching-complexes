"""Complete matching-complex check for four quartic polyhedra of order 21.

The additional census check groups all positive cases at this order by
vertex connectivity. No graph generator is needed. Python 3.9+.
"""

from collections import Counter
from itertools import combinations
import json
from pathlib import Path
import sys

from check_census import decode6
from check_planar import check_graph, check_with_scan, require
from plane_faces import reduced, smith

BASE = Path(__file__).resolve().parents[1]
# Triangles, quadrilaterals, pentagons, connectivity, b_6, b_7 and torsion order.
CASES = {
    "Q4": (10, 11, 2, 4, 109, 97, 4),
    "Q4b": (10, 11, 2, 4, 114, 136, 4),
    "Q5": (9, 13, 1, 4, 103, 180, 5),
    "Q7": (11, 9, 3, 3, 108, 98, 7),
}


def separated(rows, cut):
    left = set(range(len(rows))) - set(cut)
    queue = [left.pop()]
    while queue:
        for j in rows[queue.pop()]:
            if j in left:
                queue.append(j)
                left.remove(j)
    return bool(left)


def small_smith(columns):
    """Peel unit columns by integral substitution before dense Smith reduction."""
    active = [dict(c) for c in columns if c]
    units = 0
    while active:
        col = min(
            (c for c in active if any(abs(b) == 1 for b in c.values())),
            key=len,
            default=None,
        )
        if col is None:
            break
        a = next(i for i in col if abs(col[i]) == 1)
        updates = [(i, -b * col[a]) for i, b in col.items() if i != a]
        for c in active:
            t = c.pop(a, 0)
            if t:
                for i, b in updates:
                    x = c.get(i, 0) + b * t
                    if x:
                        c[i] = x
                    else:
                        c.pop(i, None)
        require(not col, "failed substitution")
        active = [c for c in active if c]
        units += 1
    return [1] * units + smith(active)


def all_faces(edges):
    counts, ds = reduced(edges)
    ranks = Counter({k: len(c) for k, c in ds.items()})
    print(
        "   faces", sum(counts.values()), "critical", sorted(ranks.items()), flush=True
    )
    torsion = {}
    for size, cols in sorted(ds.items()):
        factors = small_smith(cols)
        ranks[size] -= len(factors)
        ranks[size - 1] -= len(factors)
        if any(x > 1 for x in factors):
            torsion[size - 1] = tuple(x for x in factors if x > 1)
    require(min(ranks.values()) >= 0, "negative rank")
    return dict(+ranks), torsion


def census():
    data = json.loads((BASE / "results/planar-census.json").read_text())
    profile = Counter()
    for name, group in data.items():
        if not name.startswith("quartic-23-"):
            continue
        for code, result in group["residual"].items():
            if not result["torsion"]:
                continue
            n, edges = decode6(code)
            require(n == 21 and list(result["torsion"]) == ["6"], "degree")
            rows = [set() for _ in range(n)]
            for x, y in edges:
                rows[x].add(y)
                rows[y].add(x)
            require(all(len(x) == 4 for x in rows), "degree four")
            # Each input is polyhedral. Check every smaller cut as well.
            for t in range(3):
                require(
                    not any(separated(rows, A) for A in combinations(range(n), t)),
                    "small cut",
                )
            k = 3 if any(separated(rows, A) for A in combinations(range(n), 3)) else 4
            profile[tuple(result["torsion"]["6"]), k] += 1
    require(
        profile
        == {
            ((2,), 4): 45,
            ((2, 2), 3): 5,
            ((3,), 3): 27,
            ((3,), 4): 15,
            ((4,), 4): 2,
            ((5,), 4): 1,
            ((7,), 3): 1,
        },
        profile,
    )
    print("Torsion and connectivity", sorted(profile.items()))


def verify(program=None):
    data = json.loads((BASE / "certificates/quartic-21.json").read_text())
    expected = {}
    for k, (t, q, p, conn, b, c, a) in CASES.items():
        rec = data[k]
        print(k, flush=True)
        edges = check_graph(rec, 21, 4, {3: t, 4: q, 5: p}, conn)
        require(
            len(set(rec["cut"])) == conn and separated(rec["rotation"], rec["cut"]),
            "cut",
        )
        groups = ({7: b, 8: c}, {7: (a,)})
        expected[rec["graph6"]] = groups
        for order in (edges, edges[::-1]):
            actual = all_faces(order)
            require(actual == groups, k, actual)
    if program:
        for mode in ("greedy", "forward", "backward"):
            check_with_scan(program, mode, expected)
    census()
    print("Quartic examples verified.")


if __name__ == "__main__":
    verify(sys.argv[1] if len(sys.argv) > 1 else None)

"""Finite integral certificates for the three-row cylinder proof.

Requires Python 3.9+ and experiments/scripts/edge_cones.py. The import
uses a sibling repository by default, or put edge_cones.py on PYTHONPATH.
"""
from heapq import heapify, heappop, heappush
from itertools import combinations
from pathlib import Path
import sys

root = Path(__file__).resolve().parents[2]
for candidate in (root / "experiments" / "scripts",
                  root / "grid-matching-complexes" / "experiments" / "scripts"):
    if (candidate / "edge_cones.py").is_file():
        sys.path.insert(0, str(candidate))
        break
from edge_cones import Cell, attach, check, compute, contract, encode, ranks


def flat(n):
    edges = []
    for c in range(n):
        if c:
            edges.extend((3*c-3+r, 3*c+r) for r in range(3))
        edges.extend(((3*c, 3*c+1), (3*c+1, 3*c+2)))
    return edges


def wheel(n):
    return flat(n) + [(r, 3*n-3+r) for r in range(3)]


def sparse_contract(cells, keep):
    """Use the same integral unit cancellation with sparse pivot ordering.

    A pivot at row i in column j eliminates the generators j and d j.
    For i' != i and j' != j update
        d[i',j'] -= d[i',j] * d[i,j'] * d[i,j].
    Only pivots with equal retained masks and absolute value one occur.
    """
    labels = [g.used & keep for g in cells]
    cols = [dict(g.boundary) for g in cells]
    rows = [set() for g in cells]
    for j, col in enumerate(cols):
        for i in col:
            rows[i].add(j)
    live = set(range(len(cells)))

    def remove(k):
        live.remove(k)
        for j in rows[k]:
            del cols[j][k]
        for i in cols[k]:
            rows[i].remove(k)
        cols[k].clear()
        rows[k].clear()

    def score(i, j):
        return (len(rows[i])-1)*(len(cols[j])-1)

    queue = [(score(i, j), i, j) for j, col in enumerate(cols)
             for i, v in col.items() if labels[i] == labels[j] and abs(v) == 1]
    heapify(queue)
    while queue:
        cost, i, j = heappop(queue)
        if abs(cols[j].get(i, 0)) != 1:
            continue
        if score(i, j) > cost:
            heappush(queue, (score(i, j), i, j))
            continue
        for t in tuple(rows[i]):
            if t == j:
                continue
            factor = -cols[j][i] * cols[t][i]
            for p, w in cols[j].items():
                if p == i:
                    continue
                v = cols[t].get(p, 0) + factor*w
                if v:
                    cols[t][p] = v
                    rows[p].add(t)
                else:
                    del cols[t][p]
                    rows[p].remove(t)
                if abs(v) == 1 and labels[p] == labels[t]:
                    heappush(queue, (score(p, t), p, t))
        remove(i)
        remove(j)
    serial = {x: i for i, x in enumerate(sorted(live))}
    out = [Cell(cells[x].size, labels[x], {serial[y]: v for y, v in cols[x].items()})
           for x in sorted(live)]
    check(out)
    return out


def cylinder(n):
    masks, _, _ = encode(wheel(n), ())
    suffix = [0]*(len(masks)+1)
    for j in reversed(range(len(masks))):
        suffix[j] = suffix[j+1] | masks[j]
    cells = [Cell(0, 0, {})]
    for j, mask in enumerate(masks):
        attach(cells, mask, 0)
        reducer = sparse_contract if j >= len(masks)-3 else contract
        cells = reducer(cells, suffix[j+1])
    return ranks(cells, 0)


def simply_connected_three():
    """Collapse a spanning tree and use the relations of the 2-simplices."""
    vertices = [set(e) for e in wheel(3)]
    edges = [a for a in combinations(range(len(vertices)), 2)
             if vertices[a[0]].isdisjoint(vertices[a[1]])]
    reached = {0}
    trivial = set()
    while len(reached) < len(vertices):
        e = next(a for a in edges if (a[0] in reached) != (a[1] in reached))
        reached.update(e)
        trivial.add(e)
    triangles = [list(combinations(t, 2)) for t in combinations(range(len(vertices)), 3)
                 if all(a in edges for a in combinations(t, 2))]
    while True:
        extra = {e for t in triangles if sum(a in trivial for a in t) >= 2 for e in t}
        if extra <= trivial:
            break
        trivial.update(extra)
    if trivial != set(edges):
        raise ArithmeticError("remaining generators")
    print("n = 3, all", len(trivial), "edges trivial after tree collapse")


def auxiliary(mask):
    left = [(-1, 0)]
    right = [(27+r, 30+int(r == 1) if mask == 7 else 30+r)
             for r in range(3) if mask & (1 << r)]
    return compute(left+flat(10)+right, left+right if mask != 7 else ())


def union_v(n):
    """Union of the ordinary strip and the right-deleted strip with left leaves.

    Each left pendant sets but does not test a temporary flag. Each edge
    through the right middle vertex tests and sets it. Those edges already
    meet one another, so only the desired new conflicts are imposed.
    """
    left = [(-1, 0), (-3, 2)]
    edges = left+flat(n)
    masks, _, flag = encode(edges, ())
    for j, e in enumerate(edges):
        if 3*n-2 in e:
            masks[j] |= flag
    suffix = [0]*(len(masks)+1)
    for j in reversed(range(len(masks))):
        suffix[j] = suffix[j+1] | masks[j]
    cells = [Cell(0, 0, {})]
    for j, mask in enumerate(masks):
        attach(cells, mask, flag if j < len(left) else 0)
        cells = contract(cells, suffix[j+1])
    return ranks(cells, 0)


def verify(tag, actual, expected):
    if actual != expected:
        raise ArithmeticError((tag, actual, expected))
    print(tag, actual, flush=True)


def verify_blocks():
    ordinary = {9: 273, 10: 2}
    verify("P", auxiliary(6)[:3], (ordinary, {10: 431}, {9: 16, 10: 176}))
    verify("Q", auxiliary(3)[:3], (ordinary, {10: 431}, {9: 12, 10: 172}))
    verify("I", auxiliary(2)[:3], (ordinary, {10: 327}, {9: 41, 10: 97}))
    verify("U", auxiliary(7).total, {10: 265, 11: 1})
    for n, a, b in [(5, 2, 12), (6, 6, 19)]:
        left = [e for e in flat(n) if 1 in e]
        right = [(3*n-2, 3*n+1)]
        verify(("first", n), compute(flat(n)+right, left+right)[:3],
               ({n-1: a}, {n-1: b}, {n-1: a+b}))
    for n, expected in [
            (10, (ordinary, {10: 535}, {10: 264})),
            (11, ({10: 444, 11: 12}, {11: 923, 12: 2}, {11: 489}))]:
        left = [(-1, 0), (-3, 2)]
        right = [(3*n-2, 3*n+1)]
        verify(("interior", n), compute(left+flat(n)+right, left+right)[:3], expected)
    for n, first, second, merged in [
            (8, ({7: 30}, {7: 66, 8: 2}, {7: 94}), {7: 23}, {7: 87}),
            (9, ({8: 66}, {8: 105, 9: 8}, {8: 163}), {8: 28, 9: 4}, {8: 127, 9: 6})]:
        right = [e for e in flat(n) if 3*n-2 in e]
        verify(("last", n), compute(flat(n), right)[:3], first)
        left = [(-1, 0), (-3, 2)]
        verify(("last with pendants", n),
               compute(left+[e for e in flat(n) if 3*n-2 not in e]).total, second)
        verify(("last union", n), union_v(n), merged)


def verify_residue_six():
    for n, deleted, retained_deletion, mask, expected in [
            (3, 1, 0, 5, ({2: 1}, {}, {2: 1})),
            (8, 3, 1, 2, ({6: 26, 7: 1}, {7: 90}, {7: 65})),
            (8, 3, 1, 5, ({6: 26, 7: 1}, {7: 34, 8: 10}, {7: 9, 8: 10}))]:
        right = [(3*n-3+i, 3*n+i) for i in range(3) if mask & (1 << i)]
        edges = [f for f in flat(n) if all(v >= 3 or not retained_deletion & (1 << v)
                                          for v in f)]
        marked = [f for f in edges if any(v < 3 and deleted & (1 << v) for v in f)]
        verify(("residue six", n, mask), compute(edges+right, marked+right)[:3], expected)
    left = [(-1-i, i) for i in range(3)]
    right = [(28, 31)]
    verify(("residue six", 10), compute(left+flat(10)+right, left+right)[:3],
           ({9: 273, 10: 2}, {10: 561, 11: 2}, {10: 290, 11: 2}))


def verify_cylinders():
    simply_connected_three()
    expected = {3: (16,), 4: (15,), 5: (24, 3), 6: (48,), 7: (58, 1),
                8: (84, 21), 9: (94, 6), 10: (129, 86), 11: (143, 274),
                12: (185, 689)}
    for n in expected:
        verify(("cylinder", n), cylinder(n), {n-1+j: b for j, b in enumerate(expected[n])})


if __name__ == '__main__':
    verify_blocks()
    verify_residue_six()
    verify_cylinders()

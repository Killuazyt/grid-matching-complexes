"""Short cyclic and twisted four-row strips by two integral calculations.

Run under Python 3.9+ from the project root. All homology keys here are
matching sizes. The second component lists nonunit invariant factors.
"""

from collections import Counter, defaultdict
from check_four_row_pairs import Cell, attach, eliminate, require, check


def divisors(columns):
    """Integral diagonalization with divisibility on each next corner."""
    if not columns:
        return []
    rows = sorted({i for col in columns for i in col})
    a = [[col.get(i, 0) for col in columns] for i in rows]
    out = []
    while a and a[0]:
        first = min(
            ((abs(c), i, j) for i, r in enumerate(a) for j, c in enumerate(r) if c),
            default=None,
        )
        if first is None:
            break
        _, i, j = first
        a[0], a[i] = a[i], a[0]
        for r in a:
            r[0], r[j] = r[j], r[0]
        if a[0][0] < 0:
            a[0] = [-c for c in a[0]]
        p = a[0][0]
        for t in range(1, len(a)):
            q = a[t][0] // p
            if q:
                a[t] = [c - q * d for c, d in zip(a[t], a[0])]
        if any(r[0] for r in a[1:]):
            continue
        # Clearing the first row now leaves the lower right block unchanged.
        a[0][1:] = [c % p for c in a[0][1:]]
        if any(a[0][1:]):
            continue
        row = next((r for r in a[1:] if any(c % p for c in r)), None)
        if row is not None:
            a[0] = [c + d for c, d in zip(a[0], row)]
            continue
        out.append(p)
        a = [r[1:] for r in a[1:]]
    require(all(b % a == 0 for a, b in zip(out, out[1:])), "divisibility")
    return out


def homology(cells):
    check(cells)
    counts = Counter(g.size for g in cells)
    bars = defaultdict(list)
    for g in cells:
        if g.boundary:
            bars[g.size].append(g.boundary)
    torsion = {}
    for k, cols in bars.items():
        ds = divisors(cols)
        counts[k] -= len(ds)
        counts[k - 1] -= len(ds)
        if any(d > 1 for d in ds):
            torsion[k - 1] = tuple(d for d in ds if d > 1)
    require(min(counts.values(), default=0) >= 0, "negative rank")
    return dict(+counts), torsion


def strip(n, twist, quotient):
    """Actual graph. With quotient=True retain the outer bits to the end."""
    edges = []
    for j in range(n):
        if j:
            edges.extend((4 * j + i - 4, 4 * j + i) for i in range(4))
        edges.extend((4 * j + i, 4 * j + i + 1) for i in range(3))
    wrap = [(4 * n - 4 + i, 3 - i if twist else i) for i in range(4)]
    require(len(set(tuple(sorted(e)) for e in edges + wrap)) == 7 * n, "simple graph")
    if quotient:
        # Sweep in the opposite row order, with no crossing edges.
        edges = [(4 * (i // 4) + 3 - i % 4, 4 * (j // 4) + 3 - j % 4) for i, j in edges]
    else:
        edges += wrap
    active = Counter(v for e in edges for v in e)
    if quotient:
        active.update(v for e in wrap for v in e)
    a = [Cell(0, 0, {})]
    for i, j in edges:
        attach(a, (1 << i) | (1 << j), 0)
        active[i] -= 1
        active[j] -= 1
        keep = sum(1 << v for v, count in active.items() if count)
        a = eliminate(a, keep)
    if quotient:
        take = [
            t
            for t, g in enumerate(a)
            if all(g.used & ((1 << i) | (1 << j)) for i, j in wrap)
        ]
        pos = {j: i for i, j in enumerate(take)}
        a = [
            Cell(
                a[i].size, 0, {pos[j]: c for j, c in a[i].boundary.items() if j in pos}
            )
            for i in take
        ]
    return homology(eliminate(a, 0))


EXPECTED = {
    (3, False): ({4: 41}, {}),
    (3, True): ({4: 19}, {}),
    (4, False): ({5: 2, 6: 27}, {}),
    (4, True): ({6: 39}, {5: (3,)}),
    (5, False): ({7: 141, 8: 5}, {}),
    (5, True): ({7: 164}, {}),
    (6, False): ({8: 95, 9: 42}, {}),
    (6, True): ({8: 34, 9: 31}, {}),
    (7, False): ({9: 2, 10: 869}, {}),
    (7, True): ({10: 925}, {9: (3,)}),
}

if __name__ == "__main__":
    for n in range(3, 8):
        for twist in (False, True):
            result = strip(n, twist, False)
            require(result == EXPECTED[n, twist], "table", n, twist)
            print(n, "twist" if twist else "cylinder", result, flush=True)
            require(result == strip(n, twist, True), "disagreement", n, twist)

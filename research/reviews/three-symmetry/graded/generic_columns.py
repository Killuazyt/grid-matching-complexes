"""Incremental Gaussian reduction with arbitrary pivot choices.
This script uses no hand-crafted states or transition table.
"""

from collections import Counter, defaultdict
from time import perf_counter
from morse_grid import countbits, boundaries, apply
from raw_halves import invmod, minus_scaled, odd_ranks, binary_ranks


def split(half):
    neighbors = {i: set(v) for i, (q, S, v) in enumerate(half)}
    for i, (q, S, v) in enumerate(half):
        for j in v:
            neighbors[j].add(i)
    while neighbors:
        todo = {next(iter(neighbors))}
        found = set()
        while todo:
            i = todo.pop()
            found.add(i)
            todo |= neighbors.pop(i) - found
        indices = {x: i for i, x in enumerate(sorted(found))}
        yield [
            (half[i][0], half[i][1], {indices[j]: v for j, v in half[i][2].items()})
            for i in indices
        ]


def grow(half, p):
    levels = defaultdict(list)
    for i, (q, S, dx) in enumerate(half):
        for h in range(8):
            if S & h:
                continue
            for v in (0, 3, 6):
                if h & v:
                    continue
                k = q + countbits(h) + int(v != 0)
                key = (i, v, h)
                levels[k].append((countbits(h | v), h | v, key, (i, h, v)))
    raw = {}
    for q in sorted(levels):
        pivots = {}
        for _, label, _, key in sorted(levels[q]):
            i, h, v = key
            a, S, dx = half[i]
            d = {(j, h, v): x for j, x in dx.items() if (j, h, v) in raw}
            for z, sg in boundaries(h):
                if (i, z, v) in raw:
                    d[i, z, v] = sg * (-1) ** a
            if v and (i, h, 0) in raw:
                d[i, h, 0] = (-1) ** (q - 1)
            while d:
                rows = d.keys() & pivots.keys()
                if not rows:
                    break
                x = max(rows)
                minus_scaled(d, pivots[x], d[x], p)
            eligible = [x for x in d if raw[x][1] == label]
            if not eligible:
                raw[key] = (q, label, d)
            else:
                x = max(eligible, key=lambda x: (x[0], x[2], x[1]))
                scale = invmod(d[x], p)
                pivots[x] = {j: (scale * t) % p for j, t in d.items()}
        for x in pivots:
            del raw[x]
    indices = {x: j for j, x in enumerate(raw)}
    out = [
        (q, S, {indices[b]: v % p for b, v in d.items()}) for q, S, d in raw.values()
    ]
    columns = [c[2] for c in out]
    for q, S, d in out:
        for b in d:
            assert out[b][0] == q - 1 and out[b][1] & ~S == 0
        assert not apply(columns, d, p)
    return out


def half_groups(m, p):
    # Carry multiplicities of literally equal labelled matrices. Different
    # connected components are retained even when their labels are identical.
    groups = [(1, [(0, 7, {})])]
    for _ in range(m):
        unique = Counter()
        representatives = {}
        for multiplicity, component in groups:
            for block in split(grow(component, p)):
                key = tuple((q, S, tuple(sorted(d.items()))) for q, S, d in block)
                representatives[key] = block
                unique[key] += multiplicity
        groups = [(unique[key], v) for key, v in representatives.items()]
    return groups


def measure(n, g, groups, p):
    results = defaultdict(lambda: [0, 0])
    for mult, block in groups:
        if p == 2:
            ans = binary_ranks(n, g, custom=block)
        else:
            ans = odd_ranks(n, g, p=p, custom=block)[0]
        for e, (dim, val) in ans.items():
            results[e][0] += mult * dim
            results[e][1] += mult * val
    return dict(results)


def run(lengths):
    actual = {}
    start = perf_counter()
    for n in lengths:
        a = half_groups(n // 2, 1000003)
        b = half_groups(n // 2, 2)
        for g in ("C", "H"):
            odd = measure(n, g, a, 1000003)
            binary = measure(n, g, b, 2)
            assert set(odd) == set(binary)
            # The chain decomposition may in general vary over the fields.
            # This chosen ordering gives the same diagonal rank in both.
            assert all(odd[e][0] == binary[e][0] for e in odd)
            actual[n, g] = {e: (odd[e][1], binary[e][1]) for e in odd}
            print(
                n,
                g,
                "half blocks",
                sum(k for k, _ in a),
                "largest",
                max(len(c) for _, c in a),
                "(trace,defect)",
                dict(sorted(actual[n, g].items())),
                "elapsed",
                round(perf_counter() - start, 2),
                flush=True,
            )
    from seam_check import predicted

    expected = predicted(max(lengths))
    for (n, g), data in actual.items():
        assert set(data) <= set(expected[n])
        assert all(data.get(e, (0, 0)) == gs[g] for e, (_, gs) in expected[n].items())
    print("Incremental direct diagonal matrix checks agree.")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without optimization to enable checks")
    import sys

    run([int(s) for s in sys.argv[1:]] or [10, 11, 13, 20, 24, 30])

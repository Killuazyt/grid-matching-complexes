#!/usr/bin/env python3
"""Row involution test via labelled elimination with transported chain maps.

The maps need only square to the identity on homology. No state descriptions
or assumptions about interchanged pairs are used in the reduction.
"""

from collections import Counter, defaultdict
from time import perf_counter
from morse_grid import countbits, boundaries, apply
from raw_halves import invmod, minus_scaled, rev


def grow(half, action, p):
    levels = defaultdict(list)
    for i, (q, S, dx) in enumerate(half):
        for h in range(8):
            if h & S:
                continue
            for v in (0, 3, 6):
                if v & h:
                    continue
                k = q + countbits(h) + int(v != 0)
                levels[k].append((countbits(h | v), h | v, (i, v, h)))
    raw = {}
    op = {}
    previous = []
    for q in sorted(levels):
        pivots = {}
        images = {}
        surviving = []
        for _, label, key in sorted(levels[q]):
            i, v, h = key
            a, S, dx = half[i]
            d = {(j, v, h): x for j, x in dx.items() if (j, v, h) in raw}
            for z, sg in boundaries(h):
                if (i, v, z) in raw:
                    d[i, v, z] = sg * (-1) ** a
            if v and (i, 0, h) in raw:
                d[i, 0, h] = (-1) ** (q - 1)
            # The transported row map on the original column. The only
            # local reordering is reversal of the selected horizontals.
            sign = (-1) ** (countbits(h) * (countbits(h) - 1) // 2)
            w = {(j, rev(v), rev(h)): b * sign for j, b in action[i].items()}
            while d:
                rows = d.keys() & pivots.keys()
                if not rows:
                    break
                x = max(rows)
                minus_scaled(w, images[x], d[x], p)
                minus_scaled(d, pivots[x], d[x], p)
            eligible = [x for x in d if raw[x][1] == label]
            if eligible:
                x = max(eligible)
                scale = invmod(d[x], p)
                pivots[x] = {j: (scale * t) % p for j, t in d.items()}
                images[x] = {j: (scale * t) % p for j, t in w.items()}
            else:
                raw[key] = (q, label, d)
                op[key] = w
                surviving.append(key)
        # Project away the matched upper generators. On lower generators
        # replace the pivot by the negative of the rest of the boundary.
        for key in surviving:
            op[key] = {b: t for b, t in op[key].items() if b in raw}
        for x in pivots:
            del raw[x], op[x]
        for key in previous:
            if key not in raw:
                continue
            w = op[key]
            while w:
                rows = w.keys() & pivots.keys()
                if not rows:
                    break
                x = max(rows)
                minus_scaled(w, pivots[x], w[x], p)
        previous = surviving
    indices = {x: j for j, x in enumerate(raw)}
    out = [
        (q, S, {indices[b]: v % p for b, v in d.items()}) for q, S, d in raw.values()
    ]
    matrices = [{indices[b]: v % p for b, v in op[key].items()} for key in raw]
    columns = [c[2] for c in out]
    for i, (q, S, d) in enumerate(out):
        for b in d:
            assert out[b][0] == q - 1 and out[b][1] & ~S == 0
        for b in matrices[i]:
            assert out[b][0] == q and out[b][1] & ~rev(S) == 0
        assert not apply(columns, d, p)
        assert apply(columns, matrices[i], p) == apply(matrices, d, p)
    return out, matrices


def measure(half, op, n, p):
    levels = defaultdict(list)
    for i, (q, S, d) in enumerate(half):
        levels[q].append(i)
    chain_trace = Counter()
    boundary_trace = Counter()
    boundary_rank = Counter()
    defect_rank = Counter()
    for q in list(levels):
        lower = {}
        for i in levels[q]:
            chain_trace[q] += op[i].get(i, 0)
            x = half[i][2].copy()
            while x:
                j = max(x)
                if j not in lower:
                    c = invmod(x[j], p)
                    lower[j] = {k: (a * c) % p for k, a in x.items()}
                    break
                minus_scaled(x, lower[j], x[j], p)
        boundary_rank[q - 1] = len(lower)
        for pivot, y in lower.items():
            z = apply(op, y, p)
            while z:
                j = max(z)
                if j == pivot:
                    boundary_trace[q - 1] += z[j]
                minus_scaled(z, lower[j], z[j], p)
    # Compute the binary rank via the mapping cone for 1+R.
    if p == 2:
        for q in list(levels):
            pivots = {}

            def columns():
                N = len(half)
                for i in levels[q + 1]:
                    yield set(half[i][2])
                for i in levels[q]:
                    yield {i} ^ set(op[i]) ^ {N + j for j in half[i][2]}

            for x in columns():
                while x:
                    j = max(x)
                    if j not in pivots:
                        pivots[j] = x
                        break
                    x ^= pivots[j]
            defect_rank[q] = len(pivots) - boundary_rank[q] - boundary_rank[q - 1]
    results = {}
    for q in levels:
        rank = len(levels[q]) - boundary_rank[q] - boundary_rank[q - 1]
        if not rank:
            continue
        if p == 2:
            assert 0 <= 2 * defect_rank[q] <= rank
            results[q - n] = (rank, rank - 2 * defect_rank[q])
        else:
            t = chain_trace[q] - boundary_trace[q] - boundary_trace[q - 1]
            assert rank < p // 2
            results[q - n] = (rank, (t + p // 2) % p - p // 2)
    return results


def run(N):
    start = perf_counter()
    result = {}
    for p in (1000003, 2):
        half = [(0, 7, {})]
        op = [{0: 1}]
        for n in range(1, N + 1):
            half, op = grow(half, op, p)
            result[n, p] = measure(half, op, n, p)
            print(
                n,
                p,
                "cells",
                len(half),
                result[n, p],
                "elapsed",
                round(perf_counter() - start, 2),
                flush=True,
            )
    from seam_check import predicted

    references = predicted(N)
    for n in range(1, N + 1):
        for j, p in enumerate((1000003, 2)):
            assert result[n, p] == {
                e: (rank, gs["R"][j]) for e, (rank, gs) in references[n].items()
            }
    print("All transported row-map checks agree.")


def triangular_blocks(half, op):
    """Strong components with undirected boundary edges and directed R edges."""
    adj = [set(d) for q, S, d in half]
    for i, (_, _, d) in enumerate(half):
        for j in d:
            adj[j].add(i)
    reverse = [set(rows) for rows in adj]
    for i, v in enumerate(op):
        adj[i].update(v)
        for j in v:
            reverse[j].add(i)
    visited = set()
    order = []
    for i in range(len(half)):
        if i in visited:
            continue
        visited.add(i)
        stack = [(i, iter(adj[i]))]
        while stack:
            u, items = stack[-1]
            v = next(items, None)
            if v is None:
                order.append(u)
                stack.pop()
            elif v not in visited:
                visited.add(v)
                stack.append((v, iter(adj[v])))
    free = set(order)
    for i in reversed(order):
        if i not in free:
            continue
        todo = {i}
        group = []
        while todo:
            u = todo.pop()
            free.remove(u)
            group.append(u)
            todo |= reverse[u] & free
        ids = {u: k for k, u in enumerate(sorted(group))}
        left = [
            (half[u][0], half[u][1], {ids[v]: b for v, b in half[u][2].items()})
            for u in ids
        ]
        right = [{ids[v]: b for v, b in op[u].items() if v in ids} for u in ids]
        yield left, right


def triangular_run(N):
    """Keep triangular blocks, and certify sharpness of the resulting defect bound."""
    import marshal
    import zlib

    def encode(X, F):
        values = tuple(
            (q, S, tuple(sorted(d.items())), tuple(sorted(F[i].items())))
            for i, (q, S, d) in enumerate(X)
        )
        return zlib.compress(marshal.dumps(values, 2), 1)

    def decode(key):
        # These bytes are generated solely by the encode function above.
        values = marshal.loads(zlib.decompress(key))
        return [(q, S, dict(d)) for q, S, d, _ in values], [
            dict(w) for _, _, _, w in values
        ]

    result = {}
    start = perf_counter()
    for p in (1000003, 2):
        groups = Counter({encode([(0, 7, {})], [{0: 1}]): 1})
        for n in range(1, N + 1):
            mult = Counter()
            largest = 0
            for key, weight in groups.items():
                h, a = decode(key)
                for X, F in triangular_blocks(*grow(h, a, p)):
                    largest = max(largest, len(X))
                    mult[encode(X, F)] += weight
            groups = mult
            dims = Counter()
            vals = Counter()
            for key, weight in groups.items():
                X, F = decode(key)
                for e, (rank, t) in measure(X, F, n, p).items():
                    dims[e] += weight * rank
                    vals[e] += weight * t
            # A triangular matrix has rank at least the sum of its diagonal
            # ranks. The binary upper bound is exact if it already has the
            # smallest value of the required parity.
            if p == 2:
                assert all(vals[e] == dims[e] % 2 for e in dims), (n, dims, vals)
            result[n, p] = {e: (dims[e], vals[e]) for e in sorted(dims)}
            print(
                n,
                p,
                "distinct",
                len(groups),
                "largest",
                largest,
                result[n, p],
                "elapsed",
                round(perf_counter() - start, 2),
                flush=True,
            )
    from seam_check import predicted

    references = predicted(N)
    for n in range(1, N + 1):
        for j, p in enumerate((1000003, 2)):
            assert result[n, p] == {
                e: (rank, gs["R"][j]) for e, (rank, gs) in references[n].items()
            }
    print("All triangular row-map checks agree. Every binary upper bound is sharp.")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without optimization to enable checks")
    import sys

    if "--triangular" in sys.argv:
        triangular_run(int(sys.argv[-1]))
    else:
        run(int(sys.argv[1]) if len(sys.argv) > 1 else 15)

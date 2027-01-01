"""Compare three integral presentations on actual small attachment pairs.
Check the ambient fiber description, the raw mixed presentation, and
the overlapping-generator reduction on inclusion and projection.
"""

from states_check import state, which
from joined import table
from itertools import product, combinations
from collections import Counter

# Edges between a row bit and an exterior vertex, or between two exterior vertices.
edges = [("a", "b"), (1, "a"), (2, "b"), (4, "c")]


def matchings(ids):
    out = {}
    for k in range(len(ids) + 1):
        for s in combinations(ids, k):
            used = [x for i in s for x in edges[i]]
            if len(set(used)) != len(used):
                continue
            out[s] = 7 - sum(q for q in used if isinstance(q, int))
    return out


def boundary(X, D, z):
    s, x = z
    total = Counter()
    for j, _ in enumerate(s):
        t = s[:j] + s[j + 1 :]
        if t in D:
            total[t, x] += (-1) ** j
    for y, c in X[x][2].items():
        total[s, y] += c * (-1) ** len(s)
    return dict(total)


def chains(X, D):
    seq = {}
    for s, mask in D.items():
        for x, (q, label, *_) in X.items():
            if label & ~mask:
                continue
            seq.setdefault(q + len(s), {})[s, x] = boundary(X, D, (s, x))
    for k, part in seq.items():
        previous = seq.get(k - 1, {})
        for y, d in part.items():
            c = Counter()
            for u, v in d.items():
                for w, z in previous[u].items():
                    c[w] += v * z
            assert all(x == 0 for x in c.values())
    return seq


def modlength(rows, columns, p, h):
    # Length of coker in ambient (Z/p^h)^rows.
    m = p**h
    total = h * len(rows)
    pivots = {}
    for col in columns:
        assert set(col) <= rows
        row = {k: v % m for k, v in col.items() if v % m}
        if row:
            pivots[len(pivots)] = row
    # Sparse row operations on relation vectors, with a least-valuation pivot.
    for e in range(h):
        power = p**e
        while True:
            best = next(
                (
                    (j, key)
                    for j, v in pivots.items()
                    for key, x in v.items()
                    if (x // power) % p
                ),
                None,
            )
            if best is None:
                break
            j, key = best
            col = pivots.pop(j)
            inv = pow(col[key] // power, -1, m)
            for v in pivots.values():
                if key not in v:
                    continue
                q = (v[key] // power) * inv % m
                for k, x in col.items():
                    v[k] = (v.get(k, 0) - q * x) % m
                    if not v[k]:
                        del v[k]
            total -= h - e
    return total


def pref(d, tag, mul=1):
    return {(tag, k): mul * v for k, v in d.items()}


def push(f, col):
    out = Counter()
    for x, c in col.items():
        for y, d in f[x].items():
            out[y] += c * d
    return {k: v for k, v in out.items() if v}


def maps(X, A, B, C, kind):
    if kind == "inc":
        S = A
        T = B
    elif kind == "proj":
        S = B
        T = C
    else:
        S = C
        T = {
            i + 1: {x: {z: -r for z, r in d.items()} for x, d in a.items()}
            for i, a in A.items()
        }
    f = {}
    for i, part in S.items():
        for k in part:
            if kind == "delta":
                f[k] = {x: v for x, v in B[i][k].items() if x in T.get(i, {})}
            else:
                f[k] = {k: 1} if k in T.get(i, {}) else {}
    for k, dct in S.items():
        for z, d in dct.items():
            assert push(f, d) == push(T.get(k, {}), f[z])
    return S, T, f


def verify(X, A, B, C, kind, p, a, e):
    S, T, f = maps(X, A, B, C, kind)
    n = 0
    active = 0
    for i in set(S) | set(T):
        rowsA = set(S.get(i, {}))
        rowsB = set(T.get(i, {}))
        IA = S.get(i + 1, {})
        IB = T.get(i + 1, {})
        rows = {(0, x) for x in rowsA} | {(1, x) for x in rowsB}
        W = [pref(v, 0) for v in IA.values()] + [pref(v, 1) for v in IB.values()]
        W += [{(0, x): p**a, **pref(f[x], 1, -1)} for x in rowsA]
        W += [{(1, x): p**e} for x in rowsB]
        result = modlength(rows, W, p, a + e)
        Y = [{(0, x): p**a} for x in rowsA]
        Y += [{**pref(v, 0), **pref(push(f, v), 1)} for v in IA.values()]
        Y += [pref(v, 1, p**a) for v in IB.values()]
        expected = modlength(rows, Y, p, a + e) - a * len(rowsB)
        assert result == expected
        n += 1
        active += any(f[x] for x in rowsA)
        if kind == "delta":
            assert not rowsA & rowsB
            continue
        # Eliminate identical common coordinates and their target relations.
        reduced = [dict(v) for v in IA.values()]
        for x, col in IB.items():
            if x not in IA:
                reduced.append(
                    {k: (p**a if k in rowsA else 1) * v for k, v in col.items()}
                )
        for x in rowsA - rowsB:
            reduced.append({x: p**a})
        for x in rowsB - rowsA:
            reduced.append({x: p**e})
        assert modlength(rowsA | rowsB, reduced, p, a + e) == result
    return n, active


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without optimization to enable checks")
    B = matchings(range(4))
    counts = Counter()
    acts = Counter()
    for small in ((), (0, 1), (0, 1, 2), (1, 2, 3), (0, 1, 2, 3)):
        A = matchings(small)
        C = {k: v for k, v in B.items() if k not in A}
        for F, j, m in product("ABC", range(3), range(3)):
            X = state(F, j, m)
            a, b, c = [chains(X, D) for D in (A, B, C)]
            for kind in ("inc", "proj", "delta"):
                for p, q, e in ((2, 1, 2), (3, 2, 1)):
                    total, active = verify(X, a, b, c, kind, p, q, e)
                    counts[kind] += total
                    acts[kind] += active
    print("actual mixed chain blocks:", dict(counts), "with nonzero map:", dict(acts))

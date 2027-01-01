#!/usr/bin/env python3
"""Raw labelled half-grid reduction plus direct central matrices.
No state descriptions, state transitions, or phase lemma in the computation.
Only final answers are compared with the proposed character formula.
"""

from functools import lru_cache
from collections import defaultdict, Counter
from time import perf_counter
from morse_grid import grid, bits, countbits, boundaries, combine, apply


def rev(S):
    return (S & 2) | ((S & 1) << 2) | ((S & 4) >> 2)


def matchings(m):
    edges = grid(m)
    incident = defaultdict(list)
    for j, (v, w) in enumerate(edges):
        incident[v].append((1 << j, 1 << w))

    def recurse(vertices, match):
        if not vertices:
            yield match
            return
        v = vertices & -vertices
        yield from recurse(vertices ^ v, match)
        for edge, w in incident[v.bit_length() - 1]:
            if vertices & w:
                yield from recurse(vertices ^ v ^ w, match | edge)

    return recurse((1 << (3 * m)) - 1, 0)


def invmod(v, p):
    return v if abs(v) == 1 else pow(v, -1, p)


def minus_scaled(d, u, scalar, p):
    for j, x in u.items():
        v = (d.get(j, 0) - x * scalar) % p
        if v:
            d[j] = v
        else:
            d.pop(j, None)


@lru_cache(2)
def reduce_half(m, p):
    if m == 0:
        return [(0, 7, {})], 1
    # Sort by increasing mask cardinality. Gaussian cancellation is
    # permitted only when both ends have exactly the same mask.
    edges = grid(m)
    last = {
        1 << j: ((1 << v) | (1 << w)) >> (3 * m - 3) for j, (v, w) in enumerate(edges)
    }
    levels = defaultdict(list)
    for f in matchings(m):
        S = sum(last[b] for b in bits(f))
        levels[countbits(f)].append((countbits(S), S, f))
    total = sum(map(len, levels.values()))
    surviving = {}
    for q in sorted(levels):
        pivots = {}
        for _, S, f in sorted(levels[q]):
            v = {b: x for b, x in boundaries(f) if b in surviving}
            while v:
                rows = v.keys() & pivots.keys()
                if not rows:
                    break
                b = max(rows, key=lambda a: (countbits(surviving[a][1]), a))
                minus_scaled(v, pivots[b], v[b], p)
            eligible = [b for b in v if surviving[b][1] == S]
            if not eligible:
                surviving[f] = (q, S, v)
            else:
                b = max(eligible)
                sc = invmod(v[b], p)
                pivots[b] = {j: (x * sc) % p for j, x in v.items()}
        for b in pivots:
            del surviving[b]
    indices = {f: j for j, f in enumerate(surviving)}
    out = [
        (q, S, {indices[b]: x % p for b, x in v.items()})
        for q, S, v in surviving.values()
    ]
    for q, S, v in out:
        for b in v:
            assert out[b][0] == q - 1 and out[b][1] & ~S == 0
        assert not apply([c[2] for c in out], v, p)
    return out, total


def faces(n, g):
    # Left/right row coordinates are physical. Local vertices 0..2 are
    # left, 3..5 are right, 6..8 central in odd width.
    odd = n % 2
    if odd:
        es = (
            [(6, 7), (7, 8)]
            + [(i, 6 + i) for i in range(3)]
            + [(i + 3, 6 + i) for i in range(3)]
        )
    else:
        es = [(i, i + 3) for i in range(3)]

    def transform(v):
        block, row = divmod(v, 3)
        return (1 - block if block < 2 else block) * 3 + (2 - row if g == "H" else row)

    perm = [es.index(tuple(sorted([transform(v), transform(w)]))) for v, w in es]
    entries = {}
    for f in range(1 << len(es)):
        vertices = [a for b in bits(f) for a in es[b.bit_length() - 1]]
        if len(vertices) != len(set(vertices)):
            continue
        left = sum(1 << a for a in vertices if a < 3)
        right = sum(1 << (a - 3) for a in vertices if 3 <= a < 6)
        im = [perm[b.bit_length() - 1] for b in bits(f)]
        sign = (-1) ** sum(u > v for i, u in enumerate(im) for v in im[i + 1 :])
        entries[f] = (
            left,
            rev(right) if g == "H" else right,
            sum(1 << a for a in im),
            sign,
        )
    return entries


def seam(n, g, p, custom=None):
    half, total = reduce_half(n // 2, p) if custom is None else (custom, len(custom))
    F = faces(n, g)
    levels = defaultdict(list)
    for f, (l, r, _, _) in F.items():
        for i, (q, S, _) in enumerate(half):
            if l & S:
                continue
            for j, (t, U, _) in enumerate(half):
                if r & U:
                    continue
                levels[q + t + countbits(f)].append((f, i, j))

    def involution(c):
        f, i, j = c
        _, _, z, sign = F[f]
        return (z, j, i), sign * (-1) ** (half[i][0] * half[j][0])

    def d(c):
        f, i, j = c
        q = half[i][0]
        a = (-1) ** countbits(f)
        for z, sg in boundaries(f):
            yield (z, i, j), sg
        for k, b in half[i][2].items():
            yield (f, k, j), a * b
        for k, b in half[j][2].items():
            yield (f, i, k), a * (-1) ** q * b

    return levels, d, involution, len(half), total


def odd_ranks(n, g, p=1000003, custom=None):
    levels, d, action, h, total = seam(n, g, p, custom)
    dims = {}
    # A signed involution's + and - eigenspaces are spanned by orbit
    # representatives c+e*g(c) and compatible fixed generators.
    for e in (1, -1):
        prev = {}
        count = Counter()
        rk = Counter()
        for q in sorted(levels):
            mat = {}
            indices = {}
            for cell in levels[q]:
                image, sg = action(cell)
                if cell > image or (cell == image and sg != e):
                    continue
                indices[cell] = len(indices)
                v = {}
                for face, b in d(cell):
                    dest = prev.get(face)
                    if dest is not None:
                        v[dest] = b % p
                if cell != image:
                    for face, b in d(image):
                        dest = prev.get(face)
                        if dest is not None:
                            val = (v.get(dest, 0) + b * sg * e) % p
                            if val:
                                v[dest] = val
                            else:
                                v.pop(dest, None)
                while v:
                    pivot = max(v)
                    if pivot in mat:
                        minus_scaled(v, mat[pivot], v[pivot], p)
                    else:
                        sc = invmod(v[pivot], p)
                        mat[pivot] = {key: (x * sc) % p for key, x in v.items()}
                        break
            rk[q] = len(mat)
            count[q] = len(indices)
            prev = indices
        dims[e] = {q: count[q] - rk[q] - rk[q + 1] for q in sorted(levels)}
    result = {}
    for q in sorted(levels):
        a, b = dims[1][q], dims[-1][q]
        assert a >= 0 and b >= 0
        if a + b:
            result[q - n] = (a + b, a - b)
    return result, h, total, sum(map(len, levels.values()))


def binary_ranks(n, g, custom=None):
    levels, d, action, _, _ = seam(n, g, 2, custom)

    # For N=1+g, rank of the matrix [[d_q, N_{q-1}],[0, d_{q-1}]]
    # of the mapping cone is rank(d_q)+rank(d_{q-1})+rank(N on H_{q-1}).
    def sparse_rank(columns):
        pivots = {}
        for col in columns:
            while col:
                j = max(col)
                if j not in pivots:
                    pivots[j] = col
                    break
                col ^= pivots[j]
        return len(pivots)

    def rows(q):
        return {key: j for j, key in enumerate(levels[q])}

    ans = {}
    prev = {}
    prevprev = {}
    rank_prev = 0
    for q in range(min(levels), max(levels) + 2):

        def differential(x, index):
            return {index[y] for y, n in d(x) if n % 2}

        def columns():
            for x in levels[q]:
                yield differential(x, prev)
            for y in levels[q - 1]:
                a, _ = action(y)
                yield (
                    {prev[y]}
                    ^ {prev[a]}
                    ^ {len(prev) + i for i in differential(y, prevprev)}
                )

        rank = sparse_rank(differential(x, prev) for x in levels[q])
        r = sparse_rank(columns()) - rank - rank_prev
        hom = len(prev) - rank - rank_prev
        assert 0 <= 2 * r <= hom
        if hom:
            ans[q - 1 - n] = (hom, hom - 2 * r)
        prevprev, prev, rank_prev = prev, rows(q), rank
    return ans


def run(lengths):
    data = {}
    for n in lengths:
        for g in ("C", "H"):
            start = perf_counter()
            a, h, total, N = odd_ranks(n, g)
            b = binary_ranks(n, g)
            assert set(a) == set(b) and all(a[j][0] == b[j][0] for j in a)
            data[n, g] = {j: (a[j][0], a[j][1], b[j][1]) for j in a}
            print(
                n,
                g,
                "half",
                total,
                "->",
                h,
                "seam",
                N,
                "(rank,trace,defect)",
                data[n, g],
                round(perf_counter() - start, 2),
                flush=True,
            )
    from seam_check import predicted

    expect = predicted(max(lengths))
    for (n, g), actual in data.items():
        assert actual == {j: (rank, *gs[g]) for j, (rank, gs) in expect[n].items()}, (
            n,
            g,
            actual,
        )
    print("All raw half-grid checks agree.")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without optimization to enable checks")
    import sys

    run([int(s) for s in sys.argv[1:]] or list(range(1, 14)))

"""Direct integer calculation on the full face poset.

The boundary of a matching uses the given total order of graph edges.
At a pivot remove the upper face and rewrite the lower one by the
other terms of its boundary, with their incidence signs.
"""

from collections import Counter, defaultdict
from functools import lru_cache


def indices(bits):
    while bits:
        b = bits & -bits
        yield b
        bits ^= b


def boundary(face):
    for j, b in enumerate(indices(face)):
        yield face ^ b, (-1) ** j


def reduced(edges):
    matching = {0: 0}
    for j, (a, b) in enumerate(edges):
        acc = {}
        flag = (1 << a) | (1 << b)
        for face, s in matching.items():
            if not s & flag:
                acc[face | (1 << j)] = s | flag
        matching.update(acc)
    free = set(matching)
    up = {}
    down = set()
    for j in range(len(edges)):
        b = 1 << j
        pairs = [f for f in free if not f & b and (f | b) in free]
        for f in pairs:
            up[f] = f | b
            down.add(f | b)
            free.remove(f)
            free.remove(f | b)

    @lru_cache(None)
    def project(f):
        if f in free:
            return {f: 1}
        if f in down:
            return {}
        return reduce_boundary(up[f], f)

    def reduce_boundary(f, skip=None):
        d = defaultdict(int)
        scale = 1
        for g, s in boundary(f):
            if g == skip:
                scale = -s
            else:
                for h, v in project(g).items():
                    d[h] += s * v
        return {h: scale * v for h, v in d.items() if v}

    matrices = defaultdict(list)
    for f in sorted(free):
        matrices[bin(f).count("1")].append(reduce_boundary(f))
    project.cache_clear()
    up.clear()
    down.clear()
    free.clear()
    return Counter(bin(f).count("1") for f in matching), matrices


def smith(columns):
    labels = sorted({i for col in columns for i in col})
    A = [[col.get(i, 0) for i in labels] for col in columns]
    out = []
    while A and A[0]:
        nz = [(abs(x), i, j) for i, row in enumerate(A) for j, x in enumerate(row) if x]
        if not nz:
            break
        a, p, q = min(nz)
        A[0], A[p] = A[p], A[0]
        for row in A:
            row[0], row[q] = row[q], row[0]
        if A[0][0] < 0:
            A[0] = [-x for x in A[0]]
        for row in A[1:]:
            c = row[0] // a
            if c:
                row[:] = [x - c * y for x, y in zip(row, A[0])]
        if any(row[0] for row in A[1:]):
            continue
        for j in range(1, len(A[0])):
            c = A[0][j] // a
            if c:
                for row in A:
                    row[j] -= c * row[0]
        if any(A[0][1:]):
            continue
        bad = next((row for row in A[1:] if any(x % a for x in row)), None)
        if bad is not None:
            A[0] = [x + y for x, y in zip(A[0], bad)]
            continue
        out.append(a)
        A = [row[1:] for row in A[1:]]
    return out


def homology(ds, verbose=False):
    betti = Counter({k: len(cols) for k, cols in ds.items()})
    tors = {}
    for k, cols in sorted(ds.items()):
        v = smith([col for col in cols if col])
        if verbose:
            print("  From size", k, "Smith", dict(Counter(v)))
        if any(x > 1 for x in v):
            tors[k - 1] = tuple(x for x in v if x > 1)
        betti[k] -= len(v)
        betti[k - 1] -= len(v)
    if min(betti.values(), default=0) < 0:
        raise ValueError("negative rank")
    return dict(+betti), tors

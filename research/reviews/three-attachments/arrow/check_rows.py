#!/usr/bin/env python3
"""Verify the restricted attachment formulas using the graph alone.

The integral grid calculation uses generic unit cancellations at equal
labels, never the named states or their transition matrices. A second,
small-size calculation enumerates all matchings and works over F_2.
Run with Python 3.9+ and no third-party modules.
"""
from collections import defaultdict, Counter
from functools import lru_cache
from argparse import ArgumentParser
from heapq import heappop, heappush


def eliminate(columns, labels=None):
    """Modify an integer matrix by unit pivots. Return canceled pairs.

    For labelled reduction keep the row and column labels equal at every
    pivot. For ordinary rank certification require zero residual matrix.
    """
    rows, todo, pairs = defaultdict(set), [], []

    def record(y, x, a):
        if abs(a) == 1 and (labels is None or labels[x] == labels[y]):
            heappush(todo, (len(columns[y]), len(rows[x]), y, x))

    for y, col in columns.items():
        for x, a in col.items():
            rows[x].add(y)
            record(y, x, a)
    while todo:
        _, _, y, x = heappop(todo)
        if y not in columns or abs(columns[y].get(x, 0)) != 1:
            continue
        src = columns.pop(y)
        pairs.append((y, x))
        for k in src:
            rows[k].remove(y)
        for z in tuple(rows[x]):
            col = columns[z]
            factor = col[x] * src[x]
            for k, a in src.items():
                b = col.get(k, 0) - factor * a
                if b:
                    col[k] = b
                    rows[k].add(z)
                    record(z, k, b)
                else:
                    del col[k]
                    rows[k].remove(z)
    if labels is None and any(columns.values()):
        raise ArithmeticError("Nonzero residual matrix. This run is inconclusive.")
    return pairs


def reduce_grid(K):
    """Kill pairs (y,dy), in ascending source degree."""
    by_deg, labels = defaultdict(list), {}
    for y, (q, mask, _) in K.items():
        by_deg[q].append(y)
        labels[y] = mask
    for q in sorted(by_deg):
        m = {y: {x: a for x, a in K[y][2].items() if x in K}
             for y in by_deg[q]}
        for y, x in eliminate(m, labels):
            del K[y], K[x]
        for y, col in m.items():
            K[y] = q, labels[y], col
    for y, (q, mask, col) in K.items():
        d2 = defaultdict(int)
        for x, a in col.items():
            t, u, dx = K[x]
            assert t == q-1 and u & ~mask == 0 and a
            for v, b in dx.items():
                d2[v] += a*b
        assert not any(d2.values())


def column(K, n):
    """Add a column with a different edge order from the manuscript."""
    # Old bits 1,2,4 and new bits 8,16,32.
    order = [48, 24] if n == 1 else [48, 9, 24, 36, 18]
    for endpoints in order:
        start = max(K, default=-1) + 1
        allowed = [y for y, (_, s, _) in K.items() if not endpoints & s]
        copy = {y: start + i for i, y in enumerate(allowed)}
        for y, z in copy.items():
            q, s, old = K[y]
            new = {copy[x]: -a for x, a in old.items()}
            new[y] = 1
            K[z] = q+1, s | endpoints, new
    for y, (q, mask, d) in K.items():
        K[y] = q, mask >> 3, d
    reduce_grid(K)


def integral_images(K):
    """Degree q is simplex size. Compute ranks on cycles, then mod boundaries."""
    def selected(R, covering):
        cells, blocks = defaultdict(int), defaultdict(dict)
        for y, (q, m, d) in K.items():
            if ((m & R) == R) == covering:
                cells[q] += 1
                blocks[q][y] = {x: a for x, a in d.items()
                                if ((K[x][1] & R) == R) == covering}
        ranks = defaultdict(int, {q: len(eliminate(b)) for q,b in blocks.items()})
        return cells, ranks

    _, full = selected(0, True)
    out = {}
    for R in range(1,8):
        _, sub = selected(R, False)
        size, quo = selected(R, True)
        out[R] = {q: size[q] - full[q] + sub[q] - quo[q+1]
                  for q in {d for d, _, _ in K.values()}}
    return out


def direct(n):
    """Literal matching enumeration and binary boundary matrices."""
    vertices = range(3*n)
    edges = [(1 << v) | (1 << w) for v in vertices for w in vertices
             if w == v+3 or (w == v+1 and w//3 == v//3)]
    faces = defaultdict(list)

    def enumerate_from(i, f, used, k):
        faces[k].append((f, used >> (3*n-3)))
        for j in range(i, len(edges)):
            if not (edges[j] & used):
                enumerate_from(j+1, f | (1 << j), used | edges[j], k+1)

    enumerate_from(0, 0, 0, 0)
    def selected(R, covering):
        cells, ranks, prev = defaultdict(int), defaultdict(int), {}
        for q in sorted(faces):
            basis = [f for f, m in faces[q] if ((m & R) == R) == covering]
            pivots = {}
            for f in basis:
                h, col = f, 0
                while h:
                    bit = h & -h
                    h ^= bit
                    i = prev.get(f ^ bit)
                    if i is not None:
                        col ^= 1 << i
                while col:
                    lead = col.bit_length()
                    if lead not in pivots:
                        pivots[lead] = col
                        break
                    col ^= pivots[lead]
            prev = {f:i for i,f in enumerate(basis)}
            cells[q], ranks[q] = len(basis), len(pivots)
        return cells, ranks

    _, full = selected(0, True)
    out = {}
    for R in range(1,8):
        _, sub = selected(R, False)
        size, quo = selected(R, True)
        out[R] = {q: size[q] - full[q] + sub[q] - quo[q+1] for q in faces}
    return out


def coefficients(N):
    """Truncated series for the five predicted suffix factors and W."""
    def add(*series):
        return [sum(row) for row in zip(*series)]

    def mul(f, g):
        return [sum(f[j]*g[i-j] for j in range(i+1)) for i in range(N+1)]

    def div(f, den):
        assert den[0] == 1
        out = []
        for i in range(N+1):
            out.append(f[i]-sum(den[k]*out[i-k] for k in range(1,i+1)))
        return out

    def x(i=0, a=1):
        return [a if j == i else 0 for j in range(N+1)]

    d1 = add(x(), x(1,-1))
    d3 = add(x(), x(3,-1))
    d13 = add(d1, x(3,-1))
    L = mul(d1, d3)
    Q = mul(mul(L,L), mul(L,d13))
    Rpoly = add(*(x(10+i,2*a) for i,a in enumerate([1,1,1,4,5,3,1])))
    W = div(Rpoly,Q)
    s = div(add(x(1),x(2)), L)
    u = div(mul(x(2), s), d13)
    base = add(x(), mul(x(1), add(s, div(x(),d1))))
    S = {7:x(), 5:div(x(),d3), 3:add(div(x(),d1),u),
         1:add(base, mul(add(x(),x(2)), u)),
         2:add(base, div(mul(x(0,2),u),d3))}
    S[4], S[6] = S[1], S[3]
    out = {}
    for R in range(1,8):
        value = S[R]
        for j in range(1+N//10):
            for n in range(1,N+1):
                out[n,R,n+j] = value[n]
            value = mul(W, value)
    return out


def compare(n, ranks, expected):
    for R in range(1,8):
        for q in range(2*n+1):
            a, b = ranks[R].get(q,0), expected.get((n,R,q),0)
            if a != b:
                raise AssertionError((n,R,q,a,b))


def components(K):
    """Reuse only literally equal differential blocks up to degree translation."""
    graph = {i: set() for i in K}
    for y, (_, _, col) in K.items():
        for x in col:
            graph[x].add(y)
            graph[y].add(x)
    while graph:
        stack, block = [next(iter(graph))], []
        while stack:
            x = stack.pop()
            if x in graph:
                stack.extend(graph.pop(x))
                block.append(x)
        block.sort()
        ids = {x: i for i, x in enumerate(block)}
        shift = min(K[x][0] for x in block)
        shape = tuple((q-shift, s, tuple(sorted((ids[y],a) for y,a in col.items())))
                      for q,s,col in map(K.__getitem__, block))
        yield shape, shift


def unpack(shape):
    return {i:(q,s,dict(col)) for i,(q,s,col) in enumerate(shape)}


@lru_cache(None)
def successor(shape, first):
    K = unpack(shape)
    column(K, 1 if first else 2)
    return tuple(components(K))


@lru_cache(None)
def block_images(shape):
    return integral_images(unpack(shape))


@lru_cache(None)
def obstruction(shape, q):
    """Dimension of the binary obstruction quotient for changing masks.

    All subspaces are formed inside H(V2). V2 has exactly the cells whose
    mask covers the middle bit. The two kernel subspaces are the images of
    the cycle spaces of P3/P2 and P6/P2. q is the shifted matching size.
    """
    def reduce_binary(pivots, v, witness=0):
        while v:
            i = v.bit_length()
            if i not in pivots:
                pivots[i] = v, witness
                return 0
            w, history = pivots[i]
            v ^= w
            witness ^= history
        return witness

    def rank(vectors):
        pivots = {}
        for v in vectors:
            reduce_binary(pivots, v)
        return len(pivots)

    def intersection(first, second):
        # The history of a pivot records its representative from the
        # second space, modulo the first. Dependencies give intersections.
        pivots = {}
        for v in first:
            reduce_binary(pivots, v)
        result = []
        for v in second:
            w = reduce_binary(pivots, v, v)
            if w:
                result.append(w)
        return result

    def boundary(i, accept):
        return sum(1 << x for x, a in shape[i][2]
                   if (a & 1) and accept(shape[x][1]))

    def cycles(accept):
        pivots = {}
        out = []
        for i, (d, mask, _) in enumerate(shape):
            if d == q and accept(mask):
                h = reduce_binary(pivots, boundary(i, accept), 1 << i)
                if h:
                    out.append(h)
        return out

    def middle(m):
        return bool(m & 2)

    keep = sum(1 << i for i, (_, m, _) in enumerate(shape) if middle(m))
    B = [boundary(i, middle) for i, (d, m, _) in enumerate(shape)
         if d == q+1 and middle(m)]
    L = [v & keep for v in cycles(lambda m: True)]
    K3 = cycles(lambda m: middle(m) and not m & 1)
    K6 = cycles(lambda m: middle(m) and not m & 4)
    numerator = intersection(B+L, B+K3+K6)
    denominator = intersection(B+L, B+K3) + intersection(B+L, B+K6)
    return rank(numerator) - rank(denominator)


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--through", type=int, default=20)
    parser.add_argument("--direct", type=int, default=6)
    args = parser.parse_args()
    expected = coefficients(args.through)
    pieces = Counter({(((0,0,()),), 0): 1})
    print(" n   cells    image ranks by mask 1,2,3,4,5,6,7 (one row per excess)")
    for n in range(1, args.through+1):
        new, cells = Counter(), 0
        for (shape,offset), count in pieces.items():
            for next_shape, extra in successor(shape, n == 1):
                new[next_shape, offset + extra] += count
        pieces = new
        ranks = {R:defaultdict(int) for R in range(1,8)}
        for (shape,offset), count in pieces.items():
            cells += count * len(shape)
            for R, result in block_images(shape).items():
                for q, a in result.items():
                    ranks[R][q+offset] += a * count
        compare(n, ranks, expected)
        if n >= 4:
            obstruction_ranks = defaultdict(int)
            for (shape, offset), count in pieces.items():
                for q in {d for d, _, _ in shape}:
                    obstruction_ranks[q+offset] += count * obstruction(shape, q)
            for q in range(2*n+1):
                wanted = expected.get((n-1, 7, q-1), 0)
                if obstruction_ranks[q] != wanted:
                    raise AssertionError(("row obstruction", n, q,
                                          obstruction_ranks[q], wanted))
            if n == 11:
                print("    Binary obstruction dimension in H_11(V_2):",
                      obstruction_ranks[12])
        if n <= args.direct:
            compare(n, direct(n), expected)
        for j in range(1+n//10):
            counts = [ranks[R].get(n+j,0) for R in range(1,8)]
            print(f"{n:2} {cells:7}    j={j}   {counts}",flush=True)
    print(f"Passed over Z through {args.through}, direct F_2 through "
          f"{min(args.through,args.direct)}.")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without optimization to enable checks")
    main()

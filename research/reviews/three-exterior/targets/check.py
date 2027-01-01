#!/usr/bin/env python3
"""Independent finite checks for the three-row target theorem. Python 3.9+, standard library."""
from collections import Counter
from functools import lru_cache
from itertools import combinations, combinations_with_replacement
import sys


if not __debug__:
    raise RuntimeError("These checks require enabled assertions.")

BITS = (1, 2, 4)


def boards(q):
    for u in range(q+1):
        yield from combinations_with_replacement(range(1, 8), u)


def cells(F):
    return tuple((r, j) for j, col in enumerate(F) for r in BITS if r & col)


def mirror(F):
    return tuple(sorted((col & 2) + ((col & 1) << 2) + ((col & 4) >> 2) for col in F))


def faces(edges, start=0, used=0, face=()):
    """Matchings given the two endpoints of each graph edge in a binary mask."""
    yield face
    for j in range(start, len(edges)):
        if not used & edges[j]:
            yield from faces(edges, j+1, used | edges[j], face+(j,))


def delete(s):
    return ((s[:i]+s[i+1:], (-1)**i) for i in range(len(s)))


def grid(n):
    e = [(3*j+r, 3*j+r+1) for j in range(n) for r in (0, 1)]
    e += [(v, v+3) for v in range(3*(n-1))]
    return [(1 << u) | (1 << v) for u, v in e]


def literal(n, F):
    """All actual matchings. n=0 means the board alone."""
    edges = grid(n)
    cut = len(edges)
    offset = max(0, 3*(n-1))
    edges.extend((r | (8 << j)) << offset for r, j in cells(F))
    # Every old basis element must precede every relative basis element.
    order = sorted(faces(edges), key=lambda s: bool(s) and s[-1] >= cut)
    idx = {s: i for i, s in enumerate(order)}
    for s in order:
        yield len(s), not s or s[-1] < cut, {idx[t]: val for t, val in delete(s)}


def sub(col, pivot, a):
    for j, b in pivot.items():
        t = col.get(j, 0)-a*b
        if t:
            col[j] = t
        elif j in col:
            del col[j]


def clean(h):
    return {i: z for i, z in h.items() if z}


def integral(matrix):
    """Reduce over Z, testing primitivity of the old, full, and quotient matrices.

    Pivot on greatest row index and put the old rows/columns first.
    The submatrix of new pivots on new rows also computes the quotient.
    Euclidean swaps are confined to one differential. The final triangular
    minors with unit diagonal certify saturation, without reducing mod p.
    """
    counts, ranks, oldrk, relrk, oldcounts = (Counter() for _ in range(5))
    piv = {}
    cutoff = 0
    for k, (d, old, c) in enumerate(matrix):
        counts[d] += 1
        if old:
            assert k == cutoff
            cutoff += 1
            oldcounts[d] += 1
        elif k == cutoff:
            assert all(c[j] == 1 for j, c in piv.items()), 'old matrix needs Smith reduction'
        while c:
            j = max(c)
            if c[j] < 0:
                c = {a: -b for a, b in c.items()}
            if j not in piv:
                piv[j] = c
                oldrk[d] += int(old)
                relrk[d] += int(not old and j >= cutoff)
                ranks[d] += 1
                break
            if piv[j][j] > c[j]:
                piv[j], c = c, piv[j]
            sub(c, piv[j], c[j] // piv[j][j])
    assert all(c[j] == 1 for j, c in piv.items()), 'non-unit pivot needs Smith reduction'
    h = {i: counts[i] - ranks[i] - ranks[i+1] for i in counts}
    image = {i: oldcounts[i] - oldrk[i] - ranks[i+1] + relrk[i+1] for i in counts}
    assert min(h.values()) >= 0 and min(image.values()) >= 0
    return clean(h), clean(image)


@lru_cache(4096)
def placements(F):
    return tuple((s, sum(s0 & 7 for s0 in s))
                 for s in faces_as_edges(tuple(r | (8 << j) for r, j in cells(F))))


def faces_as_edges(e):
    for s in faces(e):
        yield tuple(e[i] for i in s)


def state(W, k):
    """Encode the signed, labelled matrices of states.tex independently of ranks."""
    x = []
    def add(d, m, *boundary):
        c = {abs(z)-1: (1 if z > 0 else -1) for z in boundary if z}
        assert all(x[j][0] == d-1 and x[j][1] | m == m for j in c)
        square = {}
        for j, a in c.items():
            sub(square, x[j][2], -a)
        assert not square
        x.append((d, m, c))
        return len(x)  # signs on 1-based indices allow negative terms

    if W == 'J':
        add(0, k)
    if W == 'D':
        v = add(0, 0)
        add(2, 7, add(1, 4, v), -add(1, 3, v))
    if W == 'E':
        add(1, 7, add(0, 6), -add(0, 5))
    if W == 'G':
        v = add(0, 0)
        a = add(1, 1, v)
        add(1, 2, v)
        add(2, 7, a, -add(1, 6, v))
    if W == 'C':
        v = [add(0, BITS[(k+1+i) % 3]) for i in range(k)] or [add(0, 3)]
        for a, b in zip(v, v[1:]):
            add(1, x[a-1][1] | x[b-1][1], b, -a)
        add(1, 7, v[-1])
    if W in ('A', 'B'):
        p, l, start = (2*k+1)//3, int(k%3 == 1), int(k%3 != 2)
        if W == 'A':
            v = [add(0, 2 if i == 0 and l else 0) for i in range(p+1)]
            if not start:
                add(1, 5, v[0])
            for i in range(1, p+1):
                add(2, 7, add(1, 3, v[i], -v[i-1]),
                    -add(1, 5, v[i]), add(1, 6, v[i-1]))
            add(1, 3, v[p])
            add(1, 6, v[p])
        else:
            v = [0]*l + [add(0, 0) for i in range(l, p+1)]
            a = [0]*l + [add(1, 1, v[i], -v[i-1] if i else 0) for i in range(l, p+1)]
            if not start:
                add(1, 2, v[0])
            for i in range(1, p+1):
                add(2, 7, a[i], -add(1, 2, v[i]), add(1, 5 if not v[i-1] else 4, v[i-1]))
            add(2, 7, a[l], -add(1, 6, v[l]))
            add(2, 7, add(1, 4, v[p]), -add(1, 3, v[p]))
    assert x
    return x


def tensor(old, F):
    index = {}
    for t, m in sorted(placements(F), key=lambda x: len(x[0])):
        for j, (degree, label, boundary) in enumerate(old):
            if label & m:
                continue
            index[t, j] = len(index)
            c = {index[s, j]: a for s, a in delete(t)}
            c.update({index[t, i]: (-1)**len(t)*a for i, a in boundary.items()})
            yield len(t)+degree, not t, c


@lru_cache(4096)
def top(F, U):
    aug = tuple(sorted(F+((U,) if U else ())))
    return integral(literal(0, aug))[0].get(3, 0)


def graph(C, F):
    # Compute components directly on the pairs (path position, board cell).
    V = [(i, f) for i, z in enumerate(C) for f in cells(F) if not z & f[0]]
    rep = {v: v for v in V}
    def root(v):
        while v != rep[v]:
            v = rep[v]
        return v
    ne = 0
    for u, v in combinations(V, 2):
        i, f = u
        j, g = v
        if (i == j and f[0] != g[0] and f[1] != g[1]) or (j == i+1 and f == g):
            ne += 1
            rep[root(u)] = root(v)
    cc = len({root(v) for v in V})
    return clean({1: cc, 2: ne-len(V)+cc})


@lru_cache(32768)
def predicted(W, k, F):
    E = cells(F)
    if W in ('J', 'E'):
        m = sum(bool(r & ((7-k) if W == 'J' else 3)) for r, j in E)
        a = int(m == 0)
        return clean({0: a, 1: max(0, m-1)}), clean({0: a})
    if W == 'C':
        order = [2, 4, 1] if k % 3 == 0 else ([4, 1, 2] if k % 3 == 1 else [1, 2, 4])
        return graph([order[i%3] for i in range(k)] or [3], F), {}

    S = sum({r for r, _ in E})
    pair = any(r != t and j != l for (r, j), (t, l) in combinations(E, 2))
    iota = sum(all(t == 2 or j == l for t, l in E) for r, j in E if r == 2)
    b = (2*k+2)//3+1
    eps = int(k%3 == 2)
    if W == 'D':
        old, top_rank = 0, top(F, 4)
    elif W == 'G':
        old, top_rank = int(S in (0, 2)), top(F, 3)
    elif W == 'B':
        old = b if S == 0 else eps * int(S == 2)
        top_rank = (b-1)*top(F, 7) + int(k % 3 == 0)*top(F, 5)
    else:
        assert W == 'A'
        old = b if not pair else {3: 1, 6: 1, 5: eps, 7: 0}[S]
        top_rank = ((2*k+1)//3+1-int(k%3 == 1))*top(F, 0)
    h1 = old + (iota if W == 'A' and k%3 == 0 else 0)
    assert h1*top_rank == 0, (W, k, F, h1, top_rank)
    chi = sum((-1)**(d+len(t)) for d, label, _ in state(W, k)
              for t, m in placements(F) if not label & m)
    return clean({1: h1, 2: chi+h1+top_rank, 3: top_rank}), clean({1: old})


def short(n, F):
    # Only A, J, D, E appear before step six. Explicitly propagate shifts.
    assert 1 <= n <= 5
    terms = Counter({('A', 0, False, 0): 1})
    for _ in range(n-1):
        out = Counter()
        for (W, k, ref, s), count in terms.items():
            if W == 'A':
                out['A', k+1, ref, s+1] += count
                for r in (3, 6):
                    out['J', r, ref, s+2] += count*((2*k+2)//3)
            elif W == 'J':
                out['J', 9-k, ref, s+1] += count
                out['D', 0, k == 6, s] += count
            elif W == 'D':
                out['E', 0, ref, s+2] += count
            else:
                assert not count
        terms = +out
    h, a = Counter(), Counter()
    for (W, k, ref, s), count in terms.items():
        p, q = predicted(W, k, mirror(F) if ref else F)
        for i, z in p.items():
            h[i+s] += count*z
        for i, z in q.items():
            a[i+s] += count*z
    return clean(h), clean(a)


def test_short(n, q):
    count = 0
    for F in boards(q):
        actual = integral(literal(n, F))
        pred = short(n, F)
        assert actual == pred, (n, F, actual, pred)
        count += 1
    print('Literal grid n=%d, <=%d columns, %d boards' % (n, q, count), flush=True)


def test_state(W, k, q):
    old = state(W, k)
    count = 0
    for F in boards(q):
        actual = integral(tensor(old, F))
        pred = predicted(W, k, F)
        assert actual == pred, (W, k, F, actual, pred)
        count += 1
    print('Extended %s%d, <=%d columns, %d boards' % (W, k, q, count), flush=True)


if __name__ == '__main__':
    if len(sys.argv) > 1 and sys.argv[1] == 'short':
        test_short(int(sys.argv[2]), int(sys.argv[3]))
    elif len(sys.argv) > 1 and sys.argv[1] == 'state':
        test_state(sys.argv[2], int(sys.argv[3]), int(sys.argv[4]))
    else:
        for n, q in [(1, 7), (2, 6), (3, 5), (4, 3), (5, 2)]:
            test_short(n, q)
        for W, k in [('J', 3), ('J', 6), ('J', 7), ('D', 0), ('E', 0), ('G', 0)]:
            test_state(W, k, 6)
        for W in 'ABC':
            for k in range(9):
                test_state(W, k, 6)

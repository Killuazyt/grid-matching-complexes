"""Check first returns and all six mod-two series for a fixed attachment pair.
Run next to check.py with Python 3.9+ and assertions enabled.
"""
from collections import Counter, defaultdict
from functools import lru_cache
from itertools import combinations
from math import comb

from check import matching_pair


LIMIT = 125
F0 = [(0, 0)]
F1 = [(0, 0), (1, 0), (1, 1), (2, 1)]
# H0 = K1, H1 = K2. Rows are 0,1,2. The new vertices are 3,4.
edges = [(3, 4)] + [(i, j+3) for i, j in F1]
faces = []
for size in range(len(edges)+1):
    for f in combinations(range(len(edges)), size):
        if len(set(u for e in f for u in edges[e])) == 2*size:
            faces.append(f)
M = len(faces)


def rank(vectors):
    pivots = {}
    for x in vectors:
        while x:
            i = x.bit_length()-1
            if i not in pivots:
                pivots[i] = x
                break
            x ^= pivots[i]
    return len(pivots)


def six(cells, shift):
    # Each tuple is (degree, sparse boundary, in subcomplex).
    mask = sum(1 << i for i, (_, _, b) in enumerate(cells) if b)
    dim, columns = Counter(), defaultdict(list)
    for i, (k, d, small) in enumerate(cells):
        v = sum(1 << j for j in d)
        assert not small or (v | mask) == mask
        dim[k, 1] += 1
        dim[k, 0 if small else 2] += 1
        columns[k, 1].append(v)
        columns[k, 0 if small else 2].append(v if small else v & ~mask)
    r = Counter({key: rank(v) for key, v in columns.items()})
    out = Counter()
    for k in range(1+max(i for i, _, _ in cells)):
        a, b, c = (dim[k, j]-r[k, j]-r[k+1, j] for j in range(3))
        # B_k(big) intersect C_k(small) has rank r[k+1,1]-r[k+1,2].
        u = dim[k, 0]-r[k, 0]-r[k+1, 1]+r[k+1, 2]
        for group, count in enumerate([a, b, c, a-u, u, b-u]):
            assert count >= 0 and (not count or k >= shift)
            if count:
                out[group, k-shift] = count
    return out


@lru_cache(maxsize=None)
def terminal(state):
    name, k, sign = state
    cells = {}

    def add(x, deg, label, *d):
        if sign < 0:
            label = ((label & 1) << 2) | (label & 2) | ((label & 4) >> 2)
        cells[x] = (deg, label, list(d))

    if name in ('J', 'Z'):
        add(0, 0, 3 if name == 'J' else 7)
    elif name == 'D':
        add(0, 0, 0)
        add(1, 1, 4, 0)
        add(2, 1, 3, 0)
        add(3, 2, 7, 1, 2)
    elif name == 'E':
        add(0, 0, 5)
        add(1, 0, 6)
        add(2, 1, 7, 0, 1)
    elif name == 'G':
        add(0, 0, 0)
        for i in [1, 2, 6]:
            add(i, 1, i, 0)
        add(7, 2, 7, 1, 6)
    elif name == 'C':
        if not k:
            add(0, 0, 3)
        old = 0
        for i in range(k):
            m = (1, 2, 4)[(i+k+1) % 3]
            add(i, 0, m)
            if i:
                add(('e', i), 1, m | old, i-1, i)
            old = m
        add('fill', 1, 7, 0)
    else:
        assert name in ('A', 'B')
        A = name == 'A'
        p, l = (2*k+1)//3, int(k % 3 == 1)
        for i in range(0 if A else l, p+1):
            add(i, 0, 2 if i == 0 and l else 0)
        if k % 3 == 2:
            add(('b', 0), 1, 5 if A else 2, 0)
        for i in range(1, p+1):
            absent = (not A and l and i == 1)
            old = [] if absent else [i-1]
            add(('a', i), 1, 3 if A else 1, i, *old)
            add(('b', i), 1, 5 if A else 2, i)
            add(('g', i), 1, 6 if A else 5 if absent else 4, *old)
            add(('r', i), 2, 7, ('a', i), ('b', i), ('g', i))
        if A:
            add('mu', 1, 3, p)
            add('nu', 1, 6, p)
        else:
            if not l:
                add(('a', 0), 1, 1, 0)
            add(('g', p+1), 1, 4, p)
            add('L', 1, 6, l)
            add('R', 1, 3, p)
            add('rL', 2, 7, ('a', l), 'L')
            add('rR', 2, 7, ('g', p+1), 'R')
    ext = {}
    for f in faces:
        used = sum(1 << j for e in f for j in edges[e] if j < 3)
        for x, (i, label, d) in cells.items():
            if label & used:
                continue
            b = [(f, y) for y in d]+[(f[:j]+f[j+1:], x) for j in range(len(f))]
            ext[f, x] = (i+len(f), b, all(j == 1 for j in f))
    ids = {z: i for i, z in enumerate(ext)}
    return six([(i, [ids[z] for z in b], small) for i, b, small in ext.values()],
               int(name in ('A', 'B', 'D', 'G')))


def transitions(state):
    name, k, sign = state
    s = (2*k+2)//3
    if name == 'Z':
        return [('A', 0, 1, 1)]
    if name in ('A', 'B'):
        exit_to = 'J' if name == 'A' else 'C'
        return [(name, k+1, sign, 1), (exit_to, 0, 1, s), (exit_to, 0, -1, s)]
    if name == 'C':
        return [('C', k+1, sign, 1), ('Z', 0, 1, 2*k//3)]
    return {'J': [('D', 0, sign, 1), ('J', 0, -sign, 1)],
            'D': [('E', 0, sign, 1)],
            'E': [('G', 0, sign, 1), ('J', 0, sign, 1)],
            'G': [('B', 0, sign, 1), ('C', 0, sign, 1)]}[name]


def mul(a, b):
    c = [0]*(len(a)+len(b)-1)
    for i, u in enumerate(a):
        for j, v in enumerate(b):
            c[i+j] += u*v
    return c


def main():
    z = ('Z', 0, 1)
    paths = Counter({(z, 0): 1})
    U = [Counter() for _ in range(6)]
    N = [Counter() for _ in range(6)]
    first = Counter()
    for n in range(LIMIT+1):
        nxt = Counter()
        for (state, r), mult in paths.items():
            if state == z and r == 1:
                first[n] = mult
            for (g, k), w in terminal(state).items():
                if not r:
                    N[g][n, k] += w*mult
                if n:
                    U[g][n, k+r] += w*mult
            for name, k, sign, b in transitions(state):
                if b:
                    nxt[(name, k, sign), r+int(name == 'Z')] += b*mult
        paths = nxt
    L = mul([1, -1], [1, 0, 0, -1])
    Q = mul(mul(L, L), mul(L, [1, -1, 0, -1]))
    R = [0]*10+[2, 2, 2, 8, 10, 6, 2]
    # R/(2x^10 Q) - (1-x)^(-5) equals x^3 times bracket/Q.
    bracket = [7, 9, 8, 1, -2, -4, -2, -1]
    assert min(sum(bracket[:i+1]) for i in range(len(bracket))) == 7
    diff = [r//2 for r in R[10:]] + [0]*4
    for i, a in enumerate(bracket):
        diff[i+3] -= a
    assert mul(diff, [1, -5, 10, -10, 5, -1]) == Q
    for n in range(LIMIT+1):
        assert sum(q*first[n-i] for i, q in enumerate(Q)) == (R[n] if n < len(R) else 0)
        assert (first[n] >= 2) == (n >= 10)
    for n in range(1, 5):
        B, subset = matching_pair(n, 1, 2, F0, F1)
        direct = six([(k, list(d), i in subset) for i, (k, d) in
                      enumerate(zip(B.degree, B.d))], n)
        assert direct == Counter({(g, j): w for g, u in enumerate(U)
                                  for (m, j), w in u.items() if n == m})
    for n in range(1, LIMIT+1):
        for j in range(LIMIT//10+6):
            a, b, c, kernel, image, cokernel = [u[n, j] for u in U]
            assert a == kernel + image and b == image + cokernel
            assert c == cokernel + U[3][n, j-1]
        signed = [sum((-1)**j*u[n, j] for j in range(LIMIT//10+6)) for u in U]
        assert signed[2] == signed[1]-signed[0] == signed[5]-signed[3]
    for g, u in enumerate(U):
        assert u
        h = max(j for _, j in N[g])
        c = min(n-10*j for n, j in N[g])
        H = {}
        degree = 0
        for n in range(LIMIT+1):
            for j in range(h+LIMIT//10+3):
                a = sum(q*u[n-i, j] for i, q in enumerate(Q))
                b = sum(r*u[n-i, j-1] for i, r in enumerate(R))
                if a != b:
                    degree = n
                w = sum(q*N[g][n-i, j] for i, q in enumerate(Q))
                if w:
                    H[n, j] = w
                assert w == (a-b + (Q[n]*N[g][0, j] if n < len(Q) else 0)
                                  - (R[n]*N[g][0, j-1] if n < len(R) else 0))
                if n and j > h:
                    assert (u[n, j] > 0) == (n >= 10*j+c)
        assert degree <= 3*M+16
        assert h == max(j for n, j in H) and c == min(n-10*j for n, j in H)
        for (n, j), v in u.items():
            for q in range(1, (LIMIT-n)//10+1):
                for m in range(n+10*q, LIMIT+1):
                    r = m-n-10*q
                    assert u[m, j+q] >= 2**q*comb(5*q+r-1, r)*v
        # Clear denominators by 2^h, then test the leading coefficient.
        head = sum(v*2**(h-j) for (n, j), v in N[g].items() if n-10*j == c)
        for r in range(7):
            row = []
            for j in range(h+1, (LIMIT-c-r)//10+1):
                a, b = divmod(u[10*j+c+r, j], 2**(j-h))
                assert b == 0
                row.append(a)
            assert len(row) >= r+2
            for _ in range(r):
                row = [y-x for x, y in zip(row, row[1:])]
            assert set(row) == {head*5**r}
        print(g, "deg_x", degree, "bound", 3*M+16, "h", h, "c", c)
    print("Passed first-return and six mod-two series checks through", LIMIT)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without optimization to enable checks")
    main()

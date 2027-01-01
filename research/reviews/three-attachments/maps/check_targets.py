"""Finite tests of the target and attachment calculations.

The input graphs are generated here. The only local import is the companion
test's state constructors and sparse field elimination. No manuscript code
or saved data are required. Run with Python 3.9 or later.
"""
from collections import Counter, defaultdict
from functools import lru_cache
from itertools import combinations, product
from argparse import ArgumentParser

from check_images import State, fixed, family, minus, refl, predicted, grow


@lru_cache(None)
def model(kind, k=0, mirror=False):
    if mirror:
        return model(kind, k).reflect()
    if kind in ('A', 'B'):
        return family(kind, k)
    if kind == 'D':
        d = State('D', 0)
        d.add(0, 'x', 0)
        d.add(1, 'a', 4, 'x')
        d.add(1, 'b', 3, 'x')
        d.add(2, 'r', 7, minus('a', 'b'))
        return d
    if kind == 'C':
        c = State('C' + str(k), 0)
        word = ([1 << ((i+k+1)%3) for i in range(k)] if k else [3])
        for i, mask in enumerate(word):
            c.add(0, f'v{i}', mask)
            if i:
                c.add(1, f'p{i}', mask | word[i-1], minus(f'v{i}', f'v{i-1}'))
        c.add(1, 'sink', 7, 'v0')
        return c
    return next(s for s in fixed() if s.name == kind)


@lru_cache(maxsize=1024)
def matchings(edges):
    # Vertices -1,-2,-4 denote the three boundary bits.
    out = [((), 0, frozenset())]
    for edge in sorted(edges):
        occupied = set(edge)
        row = sum(-i for i in edge if i in (-1, -2, -4))
        out += [(tau + (edge,), mask | row, seen | occupied)
                for tau, mask, seen in out if not seen & occupied]
    return tuple((t, m) for t, m, _ in out)


def chain_data(edges, sub=None):
    old = set(sub) if sub is not None else None
    faces = {t: m for t, m in matchings(edges)
             if old is None or not all(e in old for e in t)}
    return faces


def reduce_complex(st, faces, p, size):
    rows = [dict() for _ in range(size)]
    for i, cells in enumerate(st.cells):
        for z, (mask, _) in cells.items():
            for t, used in faces.items():
                if mask & used:
                    continue
                q = i+len(t)
                rows[q][z, t] = len(rows[q])
    rk = [0]*(size+1)
    for q in range(1, size):
        basis = {}
        prev = rows[q-1]
        for z, t in rows[q]:
            col = {}
            for j in range(len(t)):
                face = (z, t[:j]+t[j+1:])
                if face in prev:
                    col[prev[face]] = (-1)**j
            bd = st.cells[q-len(t)][z][1]
            for key, coeff in bd.items():
                col[prev[key, t]] = (-1)**len(t)*coeff
            grow(basis, col, p)
        rk[q] = len(basis)
    return tuple(len(row)-rk[q]-rk[q+1] for q, row in enumerate(rows))


def betti(st, edges, p, size, sub=None):
    return reduce_complex(st, chain_data(edges, sub), p, size)


point = State('point', 0)
point.add(0, 'pt', 0)


def board(edges):
    return tuple(sorted((-row, v) for row, v in edges))


def graph_components(vertices, edges):
    rep = {v: v for v in vertices}

    def find(v):
        while rep[v] != v:
            rep[v] = rep[rep[v]]
            v = rep[v]
        return v
    for x, y in edges:
        rep[find(x)] = find(y)
    return len(set(find(v) for v in vertices))


@lru_cache(maxsize=8192)
def board_top(edges):
    return betti(point, edges, 101, 4)[3]


def target_prediction(kind, k, mirror, f):
    if mirror:
        f = [(refl(row), v) for row, v in f]
    st = model(kind, k)
    edges = board(f)
    h = [0]*4
    if kind[0] == 'J' or kind == 'E':
        allowed = 3 if kind == 'E' else 7-int(kind[-1])
        n = sum(bool(r & allowed) for r, _ in f)
        h[0], h[1] = int(n == 0), max(n-1, 0)
        return tuple(h)
    if kind == 'C':
        nodes = {(i, z) for i in range(max(k, 1)) for z in f
                 if not st.cells[0][f'v{i}'][0] & z[0]}
        lines = [(x, y) for x, y in combinations(nodes, 2)
                 if (x[1] == y[1] and abs(x[0]-y[0]) == 1)
                 or (x[0] == y[0] and x[1][0] != y[1][0]
                     and x[1][1] != y[1][1])]
        h[1] = graph_components(nodes, lines)
        h[2] = len(lines)-len(nodes)+h[1]
        return tuple(h)
    chi = sum((-1)**(q+len(t)) for q, cc in enumerate(st.cells)
              for mask, bd in cc.values() for t, used in matchings(edges)
              if not mask & used)
    h[1] = 0 if kind == 'D' else len(predicted(st, f))
    if kind == 'A' and k%3 == 0:
        h[1] += sum(all(rr == r or v == w for rr, w in f)
                    for r, v in f if r == 2)
    for name, (mask, _) in st.cells[0].items():
        if mask:
            continue
        if kind == 'B':
            extra = (1, 2, 4) if 'b'+name[1:] in st.cells[1] else (1, 4)
        else:
            extra = {'A': (), 'D': (4,), 'G': (1, 2)}[kind]
        h[3] += board_top(board(f+[(r, 99) for r in extra]))
    h[2] = chi+h[1]+h[3]
    return tuple(h)


def verify_targets(vertices, through, primes):
    cells = list(product((1, 2, 4), range(vertices)))
    specs = [(a, 0, False) for a in ['J7', 'J3', 'J6', 'D', 'E', 'G']]
    specs += [(a, k, False) for a in ['A', 'B', 'C'] for k in range(through+1)]
    count = 0
    for selector in range(1 << len(cells)):
        f = [edge for j, edge in enumerate(cells) if selector >> j & 1]
        faces = chain_data(board(f))
        for spec in specs:
            expected = target_prediction(*spec, f)
            for p in primes:
                got = reduce_complex(model(*spec), faces, p, 4)
                assert got == expected, (f, spec, p, got, expected)
                count += 1
    print(f'Extended-state tests passed: {count} matrices for {1<<len(cells)} boards.', flush=True)


def grid(n):
    pts = [[-1, -2, -4]] + [[-10*i-j for j in range(3)] for i in range(1, n)]
    edges = [tuple(sorted((col[i], col[i+1]))) for col in pts for i in range(2)]
    edges += [tuple(sorted((col[j], nxt[j]))) for col, nxt in zip(pts, pts[1:])
              for j in range(3)]
    return tuple(sorted(edges))


def pair_stats(st, d, e, p, size, direct=False):
    get = betti if direct else None
    if direct:
        a = get(st, d, p, size)
        b = get(st, e, p, size)
        c = get(st, e, p, size, d)
    else:
        a, b, c = [reduce_complex(st, f, p, size) for f in d]
    u = []
    for i in range(size):
        u.append(b[i] - c[i] + (a[i-1]-u[i-1] if i else 0))
        assert 0 <= u[i] <= min(a[i], b[i])
    return tuple(zip(a, b, c, u))


def advance(spec):
    kind, k, mirror = spec
    j = 'J6' if mirror else 'J3'
    if kind == 'J7':
        yield ('A', 0, False), 0, 1
    elif kind in ('J3', 'J6'):
        yield ('D', 0, kind == 'J6'), 0, 1
        yield ('J6' if kind == 'J3' else 'J3', 0, False), 1, 1
    elif kind == 'D':
        yield ('E', 0, mirror), 2, 1
    elif kind == 'E':
        yield ('G', 0, mirror), 0, 1
        yield (j, 0, False), 1, 1
    elif kind == 'G':
        yield ('B', 0, mirror), 1, 1
        yield ('C', 0, mirror), 2, 1
    else:
        yield (kind, k+1, mirror), 1, 1
        if kind == 'C':
            yield ('J7', 0, False), 2, 2*k//3
        elif kind == 'A':
            for j0 in ('J3', 'J6'):
                yield (j0, 0, False), 2, (2*k+2)//3
        else:
            for sign in (True, False):
                yield ('C', 0, sign), 2, (2*k+2)//3


def poly_mul(a, b):
    out = [0]*(len(a)+len(b)-1)
    for i, u in enumerate(a):
        for j, v in enumerate(b):
            out[i+j] += u*v
    return out


def verify_pair(d, e, p, through, direct_lengths):
    d, e = tuple(sorted(d)), tuple(sorted(e))
    assert set(d) <= set(e)
    faces = chain_data(d), chain_data(e), chain_data(e, d)
    max_faces = max(len(t) for t in faces[1])
    size = max_faces + 3
    total_dim = []
    for s in range(8):
        vertex = State('vertex', 0)
        vertex.add(0, 'v', s)
        for f in faces:
            total_dim.append(sum(reduce_complex(vertex, f, p, size)))
    bound = max(total_dim)

    @lru_cache(None)
    def stat(spec):
        return pair_stats(model(*spec), faces, None, p, size)

    columns = {(('J7', 0, False), 0): 1}
    all_counts = defaultdict(int)
    for n in range(through+1):
        nxt = Counter()
        for (spec, shift), m in columns.items():
            for q, vals in enumerate(stat(spec)):
                for index, val in enumerate(vals):
                    if val:
                        assert q+shift >= n
                        all_counts[n, q+shift-n, index] += m*val
            for target, h, c in advance(spec):
                if c:
                    nxt[target, shift+h] += m*c
        columns = nxt
        if 0 < n <= direct_lengths:
            g = grid(n)
            actual = pair_stats(point, d+g, e+g, p, size+2*n, direct=True)
            for q, row in enumerate(actual):
                for index, val in enumerate(row):
                    got = all_counts.get((n, q-n, index), 0)
                    assert got == val, (n, q, d, e, p, index, val, got)
    ell = poly_mul([1,-1], [1,0,0,-1])
    q_poly = poly_mul(poly_mul(ell, ell), poly_mul(ell, [1,-1,0,-1]))
    r_poly = [0]*10 + [2,2,2,8,10,6,2]
    assert through > 3*bound+18, (through, bound)
    high = 0
    for n in range(through+1):
        for j in range(through//10+size+1):
            for index in range(4):
                numer = sum(a*all_counts.get((n-i, j, index), 0)
                            for i, a in enumerate(q_poly) if i <= n)
                numer -= sum(a*all_counts.get((n-i, j-1, index), 0)
                             for i, a in enumerate(r_poly) if i <= n)
                if numer:
                    high = max(n, high)
                    assert n <= 3*bound+18, (p, n, j, index, numer)
    print(f'Pair check passed over F_{p}: {len(d)} to {len(e)} attachment edges, '
          f'direct lengths 1-{direct_lengths}, series through {through}, '
          f'numerator x-degree {high} (bound {3*bound+18}).', flush=True)


def main():
    args = ArgumentParser(description=__doc__)
    args.add_argument('--through', type=int, default=8)
    args.add_argument('--vertices', type=int, default=3)
    args.add_argument('--series', type=int, default=38)
    args.add_argument('--direct-lengths', type=int, default=4)
    args.add_argument('--primes', type=int, nargs='+', default=[2, 3, 101])
    a = args.parse_args()
    verify_targets(a.vertices, a.through, a.primes)
    tri = ((0, 1), (0, 2), (1, 2))
    examples = [
        ((), ((-1, 0), (-2, 0), (-4, 1))),
        (tri, tri+((-1, 0), (-2, 1), (-4, 2))),
        (((0, 1), (-1, 0), (-4, 1)),
         tri+((-1, 0), (-4, 1), (-2, 1))),
    ]
    for d, e in examples:
        for p in a.primes:
            verify_pair(d, e, p, a.series, a.direct_lengths)


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError("Run without optimization to enable checks")
    main()

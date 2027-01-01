"""Independent checks of the pullback, map groups and exterior examples.
Run with Python 3.9+ and assertions enabled. No external packages or input files.
"""
from collections import Counter, defaultdict
from itertools import combinations, product
from math import gcd, prod
from random import Random


def axpy(x, c, y):
    """x <- x + c y on sparse vectors."""
    if c:
        for i, v in y.items():
            t = x.get(i, 0) + c * v
            if t:
                x[i] = t
            else:
                x.pop(i, None)


def apply(f, x):
    y = {}
    for j, c in x.items():
        axpy(y, c, f[j])
    return y


def neg(v):
    return {i: -x for i, x in v.items()}


class Chain:
    def __init__(self, degree, d):
        self.degree = degree
        self.d = d
        assert len(degree) == len(d)
        for i, v in enumerate(d):
            assert all(degree[j] + 1 == degree[i] and v[j] for j in v)
            assert not apply(d, v)

    def suspend(self):
        return Chain([i+1 for i in self.degree], [neg(x) for x in self.d])


def diagonal(C):
    """Integral basis changes to isolated arrows, with both changes retained.
    Divisibility between the resulting arrows is unnecessary.
    """
    n = len(C.d)
    d = [dict(v) for v in C.d]
    inc = [{j: 1} for j in range(n)]
    proj = [{j: 1} for j in range(n)]
    active = set(range(n))

    def basis(j, c, i):
        # New e_j = e_j + c e_i. The inverse subtracts c times row j from row i.
        assert j != i and C.degree[i] == C.degree[j]
        axpy(d[j], c, d[i])
        axpy(inc[j], c, inc[i])
        for matrix in (d, proj):
            for v in matrix:
                if j in v:
                    t = v.get(i, 0) - c*v[j]
                    if t:
                        v[i] = t
                    else:
                        v.pop(i, None)

    orders = {}
    while True:
        pivot = min(((abs(v), len(d[j]), j, i) for j in active
                     for i, v in d[j].items()), default=None)
        if pivot is None:
            break
        _, _, j, i = pivot
        b = d[j][i]
        for l in active:
            if l != j and i in d[l]:
                basis(l, -(d[l][i]//b), j)
        for h, v in list(d[j].items()):
            if h != i:
                basis(i, v//b, h)
        if len(d[j]) != 1 or any(i in d[l] for l in active if l != j):
            # Euclidean remainder of smaller absolute value.
            continue
        assert not d[i] and all(j not in w for w in d)
        active.difference_update((j, i))
        orders[i] = abs(b)
    for j in range(n):
        assert apply(proj, inc[j]) == {j: 1}
        assert apply(C.d, inc[j]) == apply(inc, d[j])
    H = {j: orders.get(j, 0) for j in range(n)
         if not d[j] and orders.get(j) != 1}
    return H, inc, proj


def valuation(x, p):
    assert x
    r = 0
    while x % p == 0:
        x //= p
        r += 1
    return r


def modular_image_length(columns, p, k):
    """Log order of the column span in a free module over Z/p^k."""
    q = p**k
    cols = [{i: v % q for i, v in w.items() if v % q} for w in columns]
    length = 0
    while True:
        cols = [w for w in cols if w]
        if not cols:
            return length
        # Any unit pivot works. Without a unit, choose minimum valuation.
        j = min(range(len(cols)), key=lambda j: len(cols[j]))
        i = next((i for i, v in cols[j].items() if v % p), None)
        if i is None:
            _, j, i = min((valuation(v, p), j, i) for j, w in enumerate(cols)
                          for i, v in w.items())
        col = cols.pop(j)
        b = valuation(col[i], p)
        length += k-b
        g = p**b
        inv = pow(col[i]//g, -1, q)
        for w in cols:
            if i in w:
                assert w[i] % g == 0
                t = (w[i]//g)*inv % q
                for l, v in col.items():
                    x = (w.get(l, 0) - t*v) % q
                    if x:
                        w[l] = x
                    else:
                        w.pop(l, None)
                assert i not in w
        # The pivot column has order p^(k-b), detected by its i-coordinate.
        # Its span therefore intersects the remaining columns trivially.


def homology_lengths(chains, boundaries, p, k, top):
    images = [modular_image_length(boundaries[i], p, k)
              for i in range(top+2)]
    result = [chains[i] - images[i] - images[i+1] for i in range(top+1)]
    assert min(result) >= 0
    return result


def ordinary(C, p, k, top):
    chains, boundaries = Counter(), defaultdict(list)
    for i, v in zip(C.degree, C.d):
        chains[i] += k
        boundaries[i].append(v)
    return homology_lengths(chains, boundaries, p, k, top)


def pullback(S, T, f, p, a, e, top):
    """Compute dY on generators inside (S mod p^a) + (T mod p^(a+e)).
    Embed the first component into the common modulus via multiplication by p^e.
    """
    chains, boundaries = Counter(), defaultdict(list)
    r = len(S.degree)
    for i, v, w in zip(S.degree, S.d, f):
        chains[i] += a
        col = {j: p**e*x for j, x in v.items()}
        col.update({j+r: x for j, x in apply(T.d, w).items()})
        boundaries[i].append(col)
    for i, w in zip(T.degree, T.d):
        chains[i] += e
        boundaries[i].append({j+r: p**a*x for j, x in w.items()})
    return homology_lengths(chains, boundaries, p, a+e, top)


def direct_orders(S, T, f, p, a, top, ds, dt):
    """Enumerate the p^a-torsion on integral homology in isolated-arrow bases."""
    hs, inc, _ = ds
    ht, _, proj = dt
    out = []
    for i in range(top+1):
        source = [(j, m) for j, m in hs.items()
                  if S.degree[j] == i and m and m % p == 0]
        target = [(j, m) for j, m in ht.items() if T.degree[j] == i]
        columns = [apply(proj, apply(f, inc[j])) for j, _ in source]
        choices = [range(0, m, m//gcd(m, p**a)) for _, m in source]
        size = prod(map(len, choices))
        assert size <= 400000
        image = set()
        for coef in product(*choices):
            val = apply(columns, dict(enumerate(coef)))
            assert all(m or not val.get(j, 0) for j, m in target)
            image.add(tuple(val.get(j, 0) % m for j, m in target if m))
        assert size % len(image) == 0
        s, j = valuation(size, p), valuation(len(image), p)
        assert p**s == size and p**j == len(image)
        out.append((s, j))
    return out


stats = Counter()


def verify(S, T, f, p, e=None, ds=None, dt=None):
    assert len(f) == len(S.degree)
    for i, v, w in zip(S.degree, S.d, f):
        assert all(T.degree[j] == i for j in w)
        assert apply(T.d, w) == apply(f, v)
    top = max([0] + S.degree + T.degree) + 1
    ds = diagonal(S) if ds is None else ds
    dt = diagonal(T) if dt is None else dt
    required = max([1] + [valuation(m, p) for h in (ds[0], dt[0])
                          for m in h.values() if m])
    e = required if e is None else e
    assert e >= required
    target = ordinary(T, p, e, top)
    K = [[0]*(top+1)]
    for a in range(1, e+1):
        source = ordinary(S, p, a, top)
        Y = pullback(S, T, f, p, a, e, top)
        direct = direct_orders(S, T, f, p, a, top, ds, dt)
        J = 0
        previous = 0
        row = []
        for i, (s, j) in enumerate(direct):
            rank = sum(m == 0 and S.degree[l] == i for l, m in ds[0].items())
            assert source[i] == a*rank + s + previous
            previous = s
            J = source[i]+target[i]-Y[i]-J
            assert J == j
            row.append(s-J)
            stats["nonzero J"] += int(J > 0)
        assert J == 0
        assert sum((-1)**i*(source[i]+target[i]-Y[i]) for i in range(top+1)) == 0
        K.append(row)
        stats["pullbacks"] += 1
    K.append(K[-1])
    result = {}
    for a in range(1, e+1):
        for i in range(top+1):
            count = 2*K[a][i] - K[a-1][i] - K[a+1][i]
            assert count >= 0
            if count:
                result[i, a] = count
    stats["maps"] += 1
    return result


def random_examples():
    rng = Random(19358)
    for p in (2, 3, 5):
        for _ in range(100):
            def make():
                degree, d, arrows = [], [], []
                for j in range(rng.randint(1, 3)):
                    l = rng.randrange(3)
                    m = rng.choice([0, 1, p, p*p, p**3, (p+1)*p, (p+1)*p*p])
                    degree.extend((l, l+1))
                    d.extend(({}, {2*j: m} if m else {}))
                    arrows.append((l, m))
                return Chain(degree, d), arrows

            S, sm = make()
            T, tm = make()
            f = [{} for _ in S.d]
            for i, (l, m) in enumerate(sm):
                for j, (h, n) in enumerate(tm):
                    c = rng.randint(-8, 8)
                    if l == h:
                        if m or n:
                            f[2*i][2*j] = c*n//gcd(m, n)
                            f[2*i+1][2*j+1] = c*m//gcd(m, n)
                        else:
                            f[2*i][2*j] = c
                            f[2*i+1][2*j+1] = rng.randint(-8, 8)
                    elif h == l+1:
                        f[2*i+1][2*j] = c
                    elif h == l-1 and not m and not n:
                        f[2*i][2*j+1] = c
            # Keep enumeration tiny even if the source has three large summands.
            if any(prod(gcd(p**3, m) for l, m in sm if l == h and m)
                   > 200000 for h in range(3)):
                continue
            verify(S, T, f, p)
            stats["random maps"] += 1


def split_pair(B, subset):
    """The coordinate subcomplex, quotient and all three integral arrows."""
    left = {x: i for i, x in enumerate(sorted(subset))}
    right = {x: i for i, x in enumerate(sorted(set(range(len(B.d))) - subset))}
    assert all(j in left for i in left for j in B.d[i])

    def restrict(rows, columns):
        return [{rows[j]: t for j, t in B.d[i].items() if j in rows}
                for i in columns]

    A = Chain([B.degree[x] for x in left], restrict(left, left))
    C = Chain([B.degree[x] for x in right], restrict(right, right))
    return (A, C, [{i: 1} for i in left],
            [{right[i]: 1} if i in right else {} for i in range(len(B.d))],
            restrict(left, right))


def verify_pair(B, subset, p):
    A, C, inc, proj, delta = split_pair(B, subset)
    da, db, dc = (diagonal(X) for X in (A, B, C))
    e = max([1] + [valuation(m, p) for h in (da, db, dc)
                   for m in h[0].values() if m])
    groups = []
    for X, dx in ((A, da), (B, db), (C, dc)):
        groups.append(dict(Counter((X.degree[i], valuation(m, p))
                          for i, m in dx[0].items() if m and m % p == 0)))
    groups += [verify(A, B, inc, p, e, da, db),
               verify(B, C, proj, p, e, db, dc),
               verify(C, A.suspend(), delta, p, e, dc, da)]
    return groups


def algebraic_pairs():
    for p in (2, 3, 5):
        for r, s in product(range(1, 5), repeat=2):
            for v in range(max(0, r-s), r+1):
                k = -(p+1)*p**v if v < r else 0
                B = Chain([0, 1, 1, 2], [{}, {0: p**r}, {0: k} if k else {},
                           {1: k*p**s//p**r, 2: -p**s} if k else {2: -p**s}])
                groups = verify_pair(B, {0, 1}, p)
                cyclic = lambda i, h: {(i, h): 1} if h else {}
                assert groups == [cyclic(0, r), {**cyclic(0, v), **cyclic(1, s-r+v)},
                                  cyclic(1, s), cyclic(0, r-v), cyclic(0, v),
                                  cyclic(1, s-r+v)]
                stats["split-coordinate pairs"] += 1
            # Nonsplit homology extension. The kernel on integral groups
            # vanishes, but the map modulo p vanishes on a nonzero class.
            B = Chain([0, 1, 0, 1], [{}, {0: p**r}, {}, {0: 1, 2: p**s}])
            groups = verify_pair(B, {0, 1}, p)
            assert groups == [{(0, r): 1}, {(0, r+s): 1}, {(0, s): 1},
                              {}, {(0, r): 1}, {(0, s): 1}]
            stats["nonsplit homology extensions"] += 1


def matching_pair(n, H0, H1, F0, F1):
    """Build the augmented matching chains with the exterior edges ordered first."""
    assert 0 < H0 <= H1 and set(F0) <= set(F1)
    boundary = 3*(n-1)
    external = [(3*n+i, 3*n+j) for i, j in combinations(range(H1), 2)]
    external.extend((boundary+r, 3*n+u) for r, u in F1)
    initial = {(3*n+i, 3*n+j) for i, j in combinations(range(H0), 2)}
    initial.update((boundary+r, 3*n+u) for r, u in F0)
    grid = [(3*i+r, 3*i+r+1) for i in range(n) for r in (0, 1)]
    grid.extend((3*i+r, 3*i+r+3) for i in range(n-1) for r in (0, 1, 2))
    initial.update(grid)
    edges = external + grid
    masks = [(1 << i) | (1 << j) for i, j in edges]
    faces = []

    def extend(t, used):
        faces.append(t)
        for i in range(t[-1]+1 if t else 0, len(edges)):
            if not masks[i] & used:
                extend(t + (i,), used | masks[i])

    extend((), 0)
    ids = {f: i for i, f in enumerate(faces)}
    subset = {i for f, i in ids.items() if all(edges[j] in initial for j in f)}
    d = [{ids[f[:j]+f[j+1:]]: (-1)**j for j in range(len(f))} for f in faces]
    return Chain(list(map(len, faces)), d), subset


def graphs():
    for n, H0, H1, F0, F1 in [
        (2, 2, 4, [(0, 0)], [(0, 0), (1, 1), (2, 3)]),
        (1, 1, 7, [], []),
        (1, 6, 7, [], []),
        (1, 7, 8, [], []),
        (1, 7, 7, [], [(1, 0)]),
        (1, 7, 7, [(0, 1)], [(0, 1), (1, 0)]),
        (1, 6, 7, [(1, 0)], [(1, 0), (0, 2), (2, 1)]),
    ]:
        B, subset = matching_pair(n, H0, H1, F0, F1)
        g = verify_pair(B, subset, 3)
        if n == 1 and not F1:
            # The examples place the Z/3 at size three in distinct map groups.
            which = {1: 5, 6: 4, 7: 3}[H0]
            assert all(g[j] == ({(3, 1): 1} if j == which else {})
                       for j in (3, 4, 5))
        print("graph", n, H0, H1, F0, F1, "chains", len(subset), len(B.d), "p=3", g)
        stats["graph pairs"] += 1


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without optimization to enable checks")
    random_examples()
    algebraic_pairs()
    graphs()
    print("passed", dict(stats))

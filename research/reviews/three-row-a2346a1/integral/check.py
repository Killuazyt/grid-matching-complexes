"""Standalone finite tests for the referee report. Python 3.9+, standard library.
Run as python3 -B check.py. No file inputs, network calls or third-party packages.
These tests do not certify the infinite families or any homotopy statement.
"""
from collections import Counter
from functools import lru_cache
from itertools import combinations, permutations, product
from math import comb


def graph_ok():
    # Use actual grid edges. Rows and columns in the marker use one-based indices.
    def marker(sign):
        def point(code):
            row = "abc".index(code[0]) + 1
            return (row if sign == "+" else 4 - row, int(code[1:]))
        words = ("b3 b2 a2 a1 b1 c1 c2 c3", "b6 b5 b4 c4 c5 c6 c7 b7",
                 "c9 c10 b10 a10 a9 b9 b8 c8", "a3 a4 a5", "a6 a7 a8")
        used, marked, support = set(), set(), set()
        for word in words:
            path = list(map(point, word.split()))
            assert not used.intersection(path)
            used.update(path)
            if len(path) == 8:
                path.append(path[0])
            edges = [frozenset((a, b)) for a, b in zip(path, path[1:])]
            for (x, y), (u, v) in edges:
                assert abs(x-u)+abs(y-v) == 1
            support.update(edges)
            marked.update(edges[i] for i in ([0, 2, 5] if len(edges) == 8 else [1]))
        return support, marked

    triangles = [tuple(sorted((i, (i+2) % 8, (i+5) % 8))) for i in range(8)]
    triangles.extend([(0, 2, 4), (0, 4, 6), (1, 3, 5), (1, 5, 7)])
    pairs = Counter(e for tri in triangles for e in combinations(tri, 2))
    assert set(pairs.values()) == {2} and 8 - len(pairs) + len(triangles) == 2
    assert all((i-j) % 8 not in {0, 1, 7} for i, j in pairs)

    def connected(vertices, adjacent):
        seen = {next(iter(vertices))}
        for _ in vertices:
            seen |= {w for w in vertices if any(adjacent(v, w) for v in seen)}
        return seen == set(vertices)

    for i in range(8):
        link = {frozenset(tri) - {i} for tri in triangles if i in tri}
        assert connected(set.union(set(), *link), lambda x, y: {x, y} in link)
    assert connected(range(8), lambda x, y: tuple(sorted((x, y))) in pairs)

    blocks = {s: marker(s) for s in "+-"}
    for n in range(3, 32):
        words = []

        def walk(k, support, marked, run, j):
            if k == n:
                assert len(marked) == n+j
                occupied = set.union(set(), *marked)
                assert len(occupied) == 2*(n+j)
                holes = set(product(range(1, 4), range(1, n+1))) - occupied
                assert all((r+1, c) not in holes and (r, c+1) not in holes for r, c in holes)
                assert all(not other <= support for other, _ in words)
                words.append((marked, j))
                return
            if k+10 <= n:
                for sign in "+-":
                    def shift(edges):
                        return {frozenset((r, c+k) for r, c in e) for e in edges}
                    edges, face = blocks[sign]
                    walk(k+10, support | shift(edges), marked | shift(face), 0, j+1)
            verticals = [frozenset(((r, k+1), (r+1, k+1))) for r in (1, 2)]
            walk(k+1, support | set(verticals), marked | {verticals[1-run % 2]}, run+1, j)

        walk(0, set(), set(), 0, 0)
        assert Counter(j for _, j in words) == {j: 2**j*comb(n-9*j, j) for j in range(n//10+1)}

    previous = ["47", "89", "12", "56"]
    for e in ("14", "23", "25", "36", "45", "58", "69", "78"):
        link = [w for w in previous if set(e).isdisjoint(w)]
        assert connected(link, lambda x, y: set(x).isdisjoint(y))
        previous.append(e)
    print("Grid markers through n = 31 and all eight links at n = 3 passed.")


# Sparse polynomials over Z. Powers of x are the keys.
def add(*terms):
    out = Counter()
    for f in terms:
        out.update(f)
    return {i: a for i, a in out.items() if a}


def mul(*terms):
    out = {0: 1}
    for f in terms:
        temp = Counter()
        for i, a in out.items():
            for j, b in f.items():
                temp[i+j] += a*b
        out = {i: a for i, a in temp.items() if a}
    return out


L = mul({0:1, 1:-1}, {0:1, 3:-1})
D = {0:1, 1:-1, 3:-1}
Q = mul(L, L, L, D)
P = mul(L, {0:1, 2:1}, {0:1, 1:-2, 2:1, 4:3, 5:-3, 6:1, 7:1, 8:2})
R = {10:2, 11:2, 12:2, 13:8, 14:10, 15:6, 16:2}


def series_ok():
    reflect = lambda m: (m & 2) | ((m & 1) << 2) | ((m & 4) >> 2)
    masks = (0, 1, 2, 3, 5, 7)
    def weight(s, t):
        if s & t:
            return 0
        return (-1)**(1+bin(t).count("1")) * (1-sum((s | t) & v == 0 for v in (3, 6)))
    B = [[sum(weight(r, t) for r in {s, reflect(s)}) for s in masks] for t in masks]

    def determinant(start):
        indices = tuple(range(start, 6))
        terms = []
        for columns in permutations(indices):
            sign = (-1)**sum(j < i for i, j in combinations(columns, 2))
            entries = [{0:int(i == j), 1:-B[i][j]} for i, j in zip(indices, columns)]
            terms.append(mul({0:sign}, *entries))
        return add(*terms)

    det = determinant(0)
    assert determinant(1) == L and det == {0:1, 1:-2, 3:-2, 4:4, 5:2, 6:1}
    assert mul(P, det) == mul(L, add(Q, R))
    v, signed = [1, 0, 0, 0, 0, 0], []
    for n in range(18):
        signed.append(v[0])
        if n == 16:
            assert v == [1369, -5739, -5151, 1932, 1371, 1605]
        v = [sum(a*b for a, b in zip(r, v)) for r in B]
    assert signed == [1,1,2,5,9,16,31,55,94,163,271,432,673,993,1346,1605,1369,-320]

    U = {0:1, 1:1}
    assert R == mul({10:2}, U, U, add(L, mul({2:2}, U)))
    assert P == mul(L, {0:1, 2:1}, add(mul(L, D), mul({3:2}, U, L), mul({6:2}, U)))

    def H(a, k):
        return comb(a+k-1, k) if a else int(k == 0)

    @lru_cache(None)
    def T(j, h, q, c, r):
        total = 0
        for i in range(j+1):
            for k in range((r-2*i)//4+1):
                m = 3*j+q+c+i+k
                for u in range(min(2*j+i+h, r-2*i-4*k)+1):
                    a = r-2*i-4*k-u
                    total += (2**i * comb(j, i) * H(j+c, k) * comb(2*j+i+h, u)
                              * sum(H(m, z)*H(m, a-3*z) for z in range(a//3+1)))
        return total

    for numerator in [P, Q]:
        coef = Counter()
        for n in range(61):
            for j in range(7):
                r = n-10*j
                coef[n, j] = ((not j)*numerator.get(n, 0)
                              + sum(a*coef[n-i, j-1] for i, a in R.items())
                              - sum(a*coef[n-i, j] for i, a in Q.items() if i))
                rhs = T(j, 0, 0, 0, r) if numerator == Q else sum(
                    T(j, 0, 1, 0, r-e) + 2*T(j, 1, 1, 1, r-e-3)
                    + 2*T(j, 1, 2, 1, r-e-6) for e in (0, 2))
                assert coef[n, j] == 2**j*rhs
        if numerator == P:
            assert [coef[10, i] for i in (0, 1)] == [273, 2]
    print("Signed transfer, exact polynomial identities and both finite sums through n = 60 passed.")

# A chain basis is a dictionary from a name to (degree, mask, differential).
# A differential or an image of a generator is an integer coordinate dictionary.
def lin(*terms):
    out = Counter()
    for z in terms:
        out[z.lstrip("-")] += 1 if not z.startswith("-") else -1
    return {e: a for e, a in out.items() if a}


def apply(f, vector):
    sums = Counter()
    for e, a in vector.items():
        for z, b in f[e].items():
            sums[z] += a*b
    return {e: a for e, a in sums.items() if a}


def validate(C):
    d = {e: chain for e, (_, _, chain) in C.items()}
    for e, (q, s, chain) in C.items():
        assert all(q == C[z][0]+1 and C[z][1] & ~s == 0 for z in chain), (e, C[e])
        assert not apply(d, chain)


def make(name, k=0, m=None):
    C = {}
    def cell(e, q, s, *terms):
        assert e not in C
        C[e] = q, s, lin(*terms)
    if name.startswith("J"):
        cell("x", 0, int(name[1]))
    if name in ("A", "B"):
        lam = k % 3
        l = int(lam == 1)
        p = (2*k+1)//3 if m is None else m+l
        for i in range(l if name == "B" else 0, p+1):
            cell(f"v{i}", 0, 2*int(i == 0 and lam == 1))
        for i in range(int(lam != 2), p+1):
            cell(f"b{i}", 1, 5 if name == "A" else 2, f"v{i}")
        for i in range(1, p+1):
            exc = name == "B" and l == i
            prior = [] if exc else [f"v{i-1}"]
            cell(f"a{i}", 1, 3 if name == "A" else 1, f"v{i}", *["-"+v for v in prior])
            cell(f"g{i}", 1, 6 if name == "A" else 5 if exc else 4, *prior)
            cell(f"r{i}", 2, 7, f"a{i}", f"-b{i}", f"g{i}")
        if name == "A":
            cell("mu", 1, 3, f"v{p}")
            cell("nu", 1, 6, f"v{p}")
        else:
            if l == 0:
                cell("a0", 1, 1, "v0")
            cell(f"g{p+1}", 1, 4, f"v{p}")
            cell("L", 1, 6, f"v{l}")
            cell("R", 1, 3, f"v{p}")
            cell("left", 2, 7, f"a{l}", "-L")
            cell("right", 2, 7, f"g{p+1}", "-R")
    if name == "C":
        k += 3*(m or 0)
        if k == 0:
            cell("v0", 0, 3)
        else:
            colors = [2**((k+1+i) % 3) for i in range(k)]
            for i, color in enumerate(colors):
                cell(f"v{i}", 0, color)
                if i:
                    cell(f"e{i}", 1, color | colors[i-1], f"v{i}", f"-v{i-1}")
        cell("fill", 1, 7, "v0")
    if name in ("D", "G"):
        cell("x", 0, 0)
        for s in ((4, 3) if name == "D" else (1, 2, 6)):
            cell(f"e{s}", 1, s, "x")
        cell("f", 2, 7, *(("e4", "-e3") if name == "D" else ("e1", "-e6")))
    if name == "E":
        cell("v5", 0, 5)
        cell("v6", 0, 6)
        cell("e", 1, 7, "v6", "-v5")
    assert C
    validate(C)
    return C


def reflect(C):
    return {z:(q, 4*(s & 1) + (s & 2) + (s >> 2), d) for z, (q, s, d) in C.items()}


def lengthen(name, k, m):
    A, B = make(name, k, m), make(name, k, m+1)
    u, v = {}, {z:lin(z) for z in A}
    l = int(k % 3 == 1)
    p = m+l
    for z in A:
        u[z] = lin(z)
        if z[1:].isdigit():
            u[z] = lin(z[0]+str(int(z[1:])+(3 if name == "C" else 1)))
    if name == "A":
        v["mu"], v["nu"] = lin("mu", f"-a{p+1}"), lin(f"g{p+1}")
    elif name == "B":
        v["R"], v["right"] = lin(f"b{p+1}", f"-a{p+1}"), lin(f"r{p+1}")
        u[f"a{l}"] = lin(f"a{l}", f"a{l+1}")
        u["L"] = lin("L", f"b{l+1}", f"-g{l+1}")
        u["left"] = lin("left", f"r{l+1}")
        if l:
            u["g1"] = lin("g2", "-a1")
    else:
        u["fill"] = lin("fill", "e1", "e2", "e3")

    boundary = {z:d for z, (_, _, d) in B.items()}
    for f in (u, v):
        for z, (q, s, d) in A.items():
            assert all(B[w][0] == q and B[w][1] & ~s == 0 for w in f[z])
            assert apply(boundary, f[z]) == apply(f, d)
    return A, B, u, v


def maps_ok():
    for name in "ABC":
        for k in (1, 2, 3):
            deltas = []
            for m in range(8):
                A, B, u, v = lengthen(name, k, m)
                _, C, next_u, next_v = lengthen(name, k, m+1)
                for z in A:
                    assert apply(next_v, u[z]) == apply(next_u, v[z])
                covered = {z for f in (next_u, next_v) for e in B for z in f[e]
                           if f[e] == {z:1} and B[e][1] == C[z][1]}
                assert covered == set(C)
                for e in A:
                    # The pivot can occupy a smaller mask than the input cell.
                    assert any(abs(a) == 1 and all(z not in v[t] for t in A if t != e)
                               for z, a in v[e].items())
                deltas.append(Counter((q,s) for q,s,_ in B.values())
                              - Counter((q,s) for q,s,_ in A.values()))
            assert all(d == deltas[0] for d in deltas)
    print("Lengthening maps: chain identities, labels, commutation, coverage and pivots passed.")


def append_column(C):
    """Insert edges using the cone rule, on six active bits before the cut."""
    def cone(C, edge):
        out = C.copy()
        for z, (q, s, d) in C.items():
            if s & edge:
                continue
            terms = {(edge, t):-a for t, a in d.items()}
            terms[z] = 1
            out[edge, z] = q+1, s | edge, terms
        return out
    for bit in [4, 2, 1]:
        C = cone(C, 9*bit)
    C = {z:(q, s >> 3, d) for z, (q, s, d) in C.items()}
    C = cone(cone(C, 3), 6)
    validate(C)
    return C


def successors(name, k=0, flipped=False):
    s = (2*k+2)//3
    shifts = {
        "J7":[("A", 0, 0, False, 1)],
        "A":[("A", k+1, 1, False, 1), ("J3", 0, 2, False, s), ("J3", 0, 2, True, s)],
        "J3":[("D", 0, 0, False, 1), ("J3", 0, 1, True, 1)],
        "D":[("E", 0, 2, False, 1)],
        "E":[("G", 0, 0, False, 1), ("J3", 0, 1, False, 1)],
        "G":[("B", 0, 1, False, 1), ("C", 0, 2, False, 1)],
        "B":[("B", k+1, 1, False, 1), ("C", 0, 2, False, s), ("C", 0, 2, True, s)],
        "C":[("C", k+1, 1, False, 1), ("J7", 0, 2, False, 2*k//3)]}
    for new, i, shift, opposite, mult in shifts[name]:
        if mult:
            yield new, i, shift, (opposite != flipped) and new != "J7", mult


def image_length(cols, p, a):
    """log_p of the size of a column span over Z/p^a.
    Remove unit pivots. Divide the remaining matrix by p and recurse.
    """
    if not a:
        return 0
    modulus = p**a
    pivots, residual = {}, []
    def remove(c, row, basis):
        factor = c.get(row, 0)
        if factor:
            for z, b in basis.items():
                t = (c.get(z, 0)-factor*b) % modulus
                if t:
                    c[z] = t
                else:
                    c.pop(z, None)
    for col in cols:
        c = {r:v % modulus for r, v in col.items() if v % modulus}
        if a == 1:
            while c:
                i = min(c)
                if i not in pivots:
                    break
                remove(c, i, pivots[i])
        else:
            for r, basis in pivots.items():
                remove(c, r, basis)
        i = min(c, default=None) if a == 1 else next((r for r, v in c.items() if v % p), None)
        if i is not None:
            inv = pow(c[i], -1, modulus)
            pivots[i] = {r:v*inv % modulus for r, v in c.items()}
        elif c:
            residual.append(c)
    if not residual:
        return a*len(pivots)
    for c in residual:
        for r, basis in pivots.items():
            remove(c, r, basis)
    return a*len(pivots)+image_length([{r:v//p for r, v in c.items()} for c in residual], p, a-1)


def hom(C, p=2, a=1, subset=None):
    counts = Counter()
    cols = {}
    ids = {z:i for i,z in enumerate(C)}
    for e, (q, mask, d) in C.items():
        if subset is None or mask in subset:
            counts[q] += a
            cols.setdefault(q, []).append({ids[z]:v for z,v in d.items()})
    for q, vectors in cols.items():
        b = image_length(vectors, p, a)
        counts[q] -= b
        counts[q-1] -= b
    assert all(v >= 0 for v in counts.values())
    return +counts


def transitions_ok():
    ideals = []
    for r in range(256):
        members = {s for s in range(8) if r & (1 << s)}
        if all(t in members for s in members for t in range(8) if t & ~s == 0):
            ideals.append(members)
    assert len(ideals) == 20
    cases = [(x, 0) for x in ("J7", "J3", "D", "E", "G")]
    cases += list(product("ABC", range(10)))
    for name, k in cases:
        actual = append_column(make(name, k))
        nexts = [(reflect(make(x, j)) if r else make(x, j), d, b)
                 for x, j, d, r, b in successors(name, k)]
        for subset in ideals:
            for p in (2, 3):
                h = hom(actual, p, subset=subset)
                rhs = Counter()
                for C, d, b in nexts:
                    rhs.update({i+d:b*v for i, v in hom(C, p, subset=subset).items()})
                assert h == rhs, (name, k, subset, p, h, rhs)
    print("Column update under 20 label ideals, 35 inputs and characteristics 2 and 3 passed.")


def matchings(edges):
    """Edges with disjoint sets of endpoints. Return matching -> free mask."""
    out = {():7}
    for e in edges:
        for face, mask in list(out.items()):
            if all(set(f).isdisjoint(e) for f in face):
                out[face+(e,)] = mask & ~sum(z for z in e if z in (1, 2, 4))
    return out


def extension(C, allowed, omit=None):
    out = {}
    for f, level in allowed.items():
        if omit and f in omit:
            continue
        m = len(f)
        for z, (q, label, dz) in C.items():
            if label & ~level:
                continue
            d = {(f, w):(-1)**m*b for w, b in dz.items()}
            for i in range(m):
                g = f[:i]+f[i+1:]
                if not omit or g not in omit:
                    d[g, z] = (-1)**i
            out[f, z] = q+m, 0, d
    return out


def all_stats(C, source, target, p, a):
    A = hom(extension(C, source), p, a)
    B = hom(extension(C, target), p, a)
    Rl = hom(extension(C, target, source), p, a)
    im, ker, cok = Counter(), Counter(), Counter()
    for i in range(max([0] + list(A)+list(B)+list(Rl))+2):
        im[i] = B[i]+A[i-1]-Rl[i]-im[i-1]
        ker[i] = A[i]-im[i]
        cok[i] = B[i]-im[i]
        assert 0 <= im[i] <= min(A[i], B[i])
    return A, B, Rl, +im, +ker, +cok


def ordinary_grid(n):
    edges = []
    for i in range(n):
        for j in range(3):
            point = 8+3*i+j
            if j < 2:
                edges.append((point, point+1))
            if i:
                edges.append((point, point-3))
    C = {}
    for f in matchings(edges):
        s = 0
        for e in f:
            for z in e:
                if z >= 8+3*(n-1):
                    s |= 1 << ((z-8) % 3)
        C[f] = len(f), s, {f[:i]+f[i+1:]:(-1)**i for i in range(len(f))}
    return C


def direct_stats(n, source, target, p):
    """Construct all faces of the actual grid and the attachment.
    Compute image ranks from intersections with target boundaries.
    """
    C = ordinary_grid(n)
    A, B, Rl = extension(C, source), extension(C, target), extension(C, target, source)

    def boundaries(X):
        ids = {e:i for i, e in enumerate(X)}
        cols = {}
        dims = Counter()
        for e, (q, _, d) in X.items():
            dims[q] += 1
            cols.setdefault(q, []).append({ids[z]:v for z,v in d.items()})
        r = Counter({i:image_length(v, p, 1) for i, v in cols.items()})
        cycles = Counter({i:d-r[i] for i,d in dims.items()})
        h = Counter({i:b-r[i+1] for i,b in cycles.items()})
        return +h, cycles, r
    ha, za, _ = boundaries(A)
    hb, _, db = boundaries(B)
    hr, _, dr = boundaries(Rl)
    im = Counter({i:z-db[i+1]+dr[i+1] for i,z in za.items()})
    assert all(t >= 0 for t in im.values())
    return ha, hb, hr, +im, ha-im, hb-im


def check_arrow(source, target, p, a, end, direct):
    M = len(target)
    series = [Counter() for _ in range(6)]
    paths = {("J7", 0, False, 0):1}

    @lru_cache(None)
    def at(x, k, flip):
        C = make(x, k)
        return all_stats(reflect(C) if flip else C, source, target, p, a)

    for n in range(1, end+1):
        nxt = Counter()
        for (name, k, flip, shift), count in paths.items():
            for x, j, d, f, b in successors(name, k, flip):
                nxt[x, j, f, shift+d] += count*b
        paths = nxt
        totals = [Counter() for _ in range(6)]
        for (name, k, flip, shift), count in paths.items():
            for total, stat in zip(totals, at(name, k, flip)):
                total.update({i+shift:count*v for i, v in stat.items()})
        if n <= direct:
            assert a == 1 and tuple(totals) == direct_stats(n, source, target, p)
        for series_i, row in zip(series, totals):
            assert all(q >= n for q in row)
            series_i.update({(n, q-n):w for q,w in row.items()})
    for i, s in enumerate(series):
        if not s:
            continue
        for n in range(3*a*M+17, end+1):
            for j in range(max(t for m,t in s)+2):
                assert (sum(v*s[n-z, j] for z,v in Q.items())
                        == sum(v*s[n-z, j-1] for z,v in R.items())), (i,n,j)
        for (n, j), value in s.items():
            for q in range(1, (end-n)//10+1):
                for length in range(n+10*q, end+1):
                    assert s[length, j+q] >= 2**q*value
    print(f"Exterior M={M}, coefficients modulo {p**a}, through n={end}, "
          f"direct through n={direct}, nonzero statistics {[i for i,s in enumerate(series) if s]}.")


def exterior_ok():
    # A disjointness pattern with unequal roles for the top and bottom rows.
    source = matchings([(1, 101)])
    target = matchings([(1, 101), (2, 103), (4, 103), (101, 102)])
    assert len(target) == 9
    for p in (2, 3):
        check_arrow(source, target, p, 1, 60, 4)
    # A second inclusion for lengths over a non-field.
    small = matchings([(2, 101)])
    check_arrow(small, matchings([(2, 101), (1, 102)]), 2, 2, 48, 0)

    edges = list(combinations(range(101,108), 2))
    K7 = extension(make("J7"), matchings(edges))
    assert hom(K7, 2) == Counter({3:20})
    assert hom(K7, 3) == Counter({2:1, 3:21})
    assert hom(K7, 3, 2) == Counter({2:1, 3:41})
    print("K7 size-graded lengths modulo 2, 3 and 9 passed.")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without optimization to enable checks")
    graph_ok()
    series_ok()
    maps_ok()
    transitions_ok()
    exterior_ok()

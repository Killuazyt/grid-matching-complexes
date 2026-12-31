#!/usr/bin/env python3
"""Independent integer arithmetic for the source-level report. No project imports."""
from functools import lru_cache, reduce
from collections import Counter, defaultdict
from itertools import combinations, permutations
from math import gcd


def trim(a):
    z = list(a)
    while z and z[-1] == 0:
        z.pop()
    return tuple(z)


def add(*args):
    z = [0] * max(map(len, args))
    for a in args:
        for j, c in enumerate(a):
            z[j] += c
    return trim(z)


def mul(*args):
    z = (1,)
    for a in args:
        tmp = [0] * (len(z) + len(a))
        for i, b in enumerate(z):
            for j, c in enumerate(a):
                tmp[i+j] += b*c
        z = trim(tmp)
    return z


def mon(k, c=1):
    return (0,) * k + (c,)


def rational(a, b, N=40):
    assert b[0] == 1
    v = list(a[:N+1]) + [0] * (N + 1 - min(N+1, len(a)))
    for i in range(N+1):
        for j, b_j in enumerate(b[1:], 1):
            if i+j <= N:
                v[i+j] -= b_j * v[i]
    return v


def grid_count(n):
    # Independent vertex deletion in the original graph, in column-major order.
    adjacency = {u: sum(1 << v for v in range(3*n)
                        if abs(u//3-v//3)+abs(u%3-v%3) == 1) for u in range(3*n)}

    @lru_cache(maxsize=None)
    def visit(mask):
        if not mask:
            return (1,)
        bit = mask & -mask
        r = mask ^ bit
        v = bit.bit_length() - 1
        z = visit(r)
        choices = r & adjacency[v]
        while choices:
            b = choices & -choices
            z = add(z, (0,) + visit(r ^ b))
            choices ^= b
        return z

    out = visit((1 << (3*n)) - 1)
    visit.cache_clear()
    return out


def det_I_minus_x(B):
    total = ()
    for p in permutations(range(len(B))):
        parity = sum(u > v for i, u in enumerate(p) for v in p[i+1:])
        total = add(total, mul(((-1)**parity,),
                    *((int(i == j), -B[i][j]) for i, j in enumerate(p))))
    return total


def euler():
    vals = []
    # Unsigned monomer-dimer count by columns. Use 3-bit occupancy masks.
    v = [(1,)] + [()] * 7
    for n in range(41):
        z = grid_count(n)
        assert v[0] == z
        vals.append(sum((-1)**(n+k) * c for k, c in enumerate(z)))
        if n == 17:
            assert sum(z) == 16841658983944
            print("Z_17 coefficients", list(z), "total", sum(z))
        w = [()] * 8
        for s in range(8):
            for t in range(8):
                if s & t:
                    continue
                for pair in (0, 3, 6):
                    if not ((s | t) & pair):
                        k = bin(t).count("1") + int(bool(pair))
                        w[t] = add(w[t], (0,) * k + v[s])
        v = w
    print("Normalized reduced Euler", vals[:18])
    assert vals[:18] == [1, 1, 2, 5, 9, 16, 31, 55, 94, 163, 271, 432,
                         673, 993, 1346, 1605, 1369, -320]
    def entry(t, s):
        if t & s:
            return 0
        return sum((-1)**(1+bin(t).count("1")+int(bool(pair)))
                   for pair in (0, 3, 6) if not ((s | t) & pair))
    orbits = [(0,), (1,4), (2,), (3,6), (5,), (7,)]
    B = [[sum(entry(r[0], s) for s in c) for c in orbits] for r in orbits]
    for i, r in enumerate(orbits):
        for t in r:
            assert [sum(entry(t, s) for s in c) for c in orbits] == B[i]
    v = [1] + [0] * 5
    for n in range(17):
        assert v[0] == vals[n]
        if n == 16:
            assert v == [1369, -5739, -5151, 1932, 1371, 1605]
        v = [sum(x*y for x, y in zip(v, row)) for row in B]
    assert v[0] == -320
    print("Orbit matrix", B)
    numerator = det_I_minus_x([row[1:] for row in B[1:]])
    denominator = det_I_minus_x(B)
    print("Uncancelled cofactor and determinant", numerator, denominator)
    assert numerator == (1, -1, 0, -1, 1)
    assert denominator == (1, -2, 0, -2, 4, 2, 1)
    assert rational(numerator, denominator) == vals
    return vals, numerator, denominator


def series(vals, L, D):
    one = (1,)
    L3 = mul(L, L, L)
    Q = mul(L3, (1,-1,0,-1))
    P = mul(L, (1,0,1), (1,-2,1,0,3,-3,1,1,2))
    R = mul(mon(10,2), (1,1,1,4,5,3,1))
    assert mul(P, D) == mul(L, add(Q, R))
    # Eliminate denominators symbolically in Z[x].
    S = (0,1,1)   # L*s
    U = add(S, (1,0,0,-1))   # L*b
    W = mul((0,1), S)   # L*c
    term1 = mul(L, L, add(L, mul((0,1), U)), (1,-1,0,-1))
    term2 = mul(mon(2,2), L, S,
                add(mul(L, (1,0,1,1)), mul(mon(4), U)))
    assert add(term1, term2) == P
    assert mul(mon(7,2), S, W, add(L, mul((0,2), S))) == R
    assert rational(S, L) == [(2*k+2)//3 for k in range(41)]
    assert rational(U, L) == [1+(2*k+2)//3 for k in range(41)]
    assert rational(W, L) == [(2*k)//3 for k in range(41)]
    coeff = [rational(mul(P, *([R]*j)), mul(*([Q]*(j+1)))) for j in range(5)]
    print("Low-degree Betti table")
    for n in (3, 7, 9, 10, 11, 16, 17, 20):
        print(n, [row[n] for row in coeff[:3]], vals[n])
    for n in range(41):
        assert sum((-1)**j * row[n] for j,row in enumerate(coeff)) == vals[n]
        assert all((row[n] > 0) == (10*j <= n) for j,row in enumerate(coeff))
    # Unweighted graph walks with total degree shifts. Use only return visits.
    weight = rational(R, Q, 100)
    current = Counter({("J", 0, 0): 1})
    for n in range(1, 101):
        def next_states(name, k):
            s = (2*k + 2) // 3
            if name == "J":
                return [("A",0,0,1)]
            if name == "A":
                return [("A",k+1,1,1), ("U",0,2,2*s)]
            if name == "U":
                return [("U",0,1,1), ("D",0,0,1)]
            if name == "D":
                return [("E",0,2,1)]
            if name == "E":
                return [("G",0,0,1), ("U",0,1,1)]
            if name == "G":
                return [("B",0,1,1), ("C",0,2,1)]
            if name == "B":
                return [("B",k+1,1,1), ("C",0,2,2*s)]
            assert name == "C"
            return [("C",k+1,1,1), ("J",0,2,2*k//3)]
        nxt = Counter()
        for (name,k,u), count in current.items():
            for a,b,shift,mult in next_states(name,k):
                if mult:
                    nxt[a,b,u+shift] += count*mult
        current = nxt
        returns = {u-n: c for (name,k,u),c in current.items() if name=="J"}
        assert set(returns.keys()) == set(range(1,n//10+1))
        vec = [1]+[0]*n
        for j in range(1, n//10+1):
            vec = [sum(weight[i]*vec[d-i] for i in range(d+1)) for d in range(n+1)]
            assert vec[n] == returns[j]
    print("Exact elimination and Euler identity OK, return shifts agree through 100")


def raw_generator_count():
    weights = [sum(1 for h in range(8) for v in (0,3,6)
                   if not (s & h or v & h)) for s in range(8)]
    models = [[7],[3],[0,4,3,7],[5,6,7],[0,1,2,6,7]]
    for k in range(101):
        p = (2*k+1)//3
        s = (2*k+2)//3
        l = int(k%3 == 1)
        A = [0]*(p+1-l) + [2]*l + [3,6]*(p+1) + [5]*s + [7]*p
        B = [0,1,4]*(p+1-l) + [2]*s + [5]*l + [6,3] + [7]*(p+2)
        colors = [1 << ((k+j+1)%3) for j in range(k)]
        C = (colors + [x|y for x,y in zip(colors,colors[1:])] + [7]) if k else [3,7]
        models.extend([A,B,C])
    total = sum(weights[s] for model in models for s in model)
    assert len(models)==308 and total==288721
    print("Raw generators from model labels", weights, len(models), total)


def k7():
    edges = list(combinations(range(1,8),2))
    pairs = [(i,j) for i,j in combinations(range(21),2)
             if len(set(edges[i]+edges[j])) == 4]
    triangles = [(i,j,k) for i,j,k in combinations(range(21),3)
                 if len(set(edges[i]+edges[j]+edges[k])) == 6]
    # Spanning tree gives an integral basis of graph cycles by non-tree coordinates.
    component = list(range(21))
    chords = {}
    for (i,j) in pairs:
        if component[i] == component[j]:
            chords[(i,j)] = len(chords)
        else:
            x,y=component[i],component[j]
            component = [x if a==y else a for a in component]
    assert len(set(component)) == 1
    assert len(pairs) == len(triangles) == 105 and len(chords) == 85
    def coordinates(c):
        v = [0] * len(chords)
        d = [0] * 21
        for i,j,a in c:
            assert (i,j) in pairs
            d[i]-=a
            d[j]+=a
            if (i,j) in chords:
                v[chords[(i,j)]] += a
        assert not any(d)
        return v
    columns = [coordinates([(i,j,1),(j,k,1),(i,k,-1)]) for i,j,k in triangles]
    gamma = coordinates([(edges.index(x),edges.index(y),a*b)
                         for x,a in [((1,2),1),((2,3),-1)]
                         for y,b in [((4,5),1),((5,6),-1)]])
    pivots=0
    while True:
        loc = next(((i,j) for j,v in enumerate(columns)
                    for i,a in enumerate(v) if abs(a)==1),None)
        if loc is None:
            break
        i,j=loc
        col=columns.pop(j)
        pivots += 1
        for v in columns+[gamma]:
            q=col[i]*v[i]
            for h,a in enumerate(col):
                v[h]-=q*a
            assert v.pop(i)==0
    assert pivots==84 and len(gamma)==1 and abs(gamma[0])==1
    g = reduce(gcd, [abs(v[0]) for v in columns])
    assert g==3
    print("K7 quotient: 85 cycle coordinates,", pivots, "unit pivots, gcd", g,
          "join cycle coordinate", gamma[0])


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled")
    series(*euler())
    raw_generator_count()
    k7()

"""Independent checks of the witnesses, generating functions and terminal ranks.

Requires Python 3.9+ and the accompanying check_lifts.py. Use python3 -B.
"""
from collections import Counter, defaultdict
from functools import lru_cache
from itertools import combinations, product, permutations
import argparse
from math import gcd

from check_lifts import cancel, axpy, unit

assert __debug__


def add(*terms):
    p = [0] * max(map(len, terms))
    for v in terms:
        for i, a in enumerate(v):
            p[i] += a
    while len(p) > 1 and not p[-1]:
        p.pop()
    return tuple(p)


def mul(*terms):
    total = (1,)
    for v in terms:
        p = [0] * (len(total)+len(v)-1)
        for i, a in enumerate(total):
            for j, b in enumerate(v):
                p[i+j] += a*b
        total = add(p)
    return total


def x(n, a=1):
    return (0,)*n + (a,)


def det(M):
    n = len(M)
    terms = []
    for p in permutations(range(n)):
        inv = sum(p[i] > p[j] for i in range(n) for j in range(i+1, n))
        terms.append(mul(((-1)**inv,), *(M[i][p[i]] for i in range(n))))
    return add(*terms)


L = mul((1, -1), (1, 0, 0, -1))
P = mul(L, (1, 0, 1), (1, -2, 1, 0, 3, -3, 1, 1, 2))
Q = mul(L, L, L, (1, -1, 0, -1))
R = mul(x(10, 2), (1, 1, 1, 4, 5, 3, 1))
signed_denom = (1, -2, 0, -2, 4, 2, 1)


def polynomial_checks():
    # Numerators over L of the three path coefficient series.
    S, C = (0, 1, 1), (0, 0, 1, 1)
    B = add(S, (1, 0, 0, -1))
    D = (1, -1, 0, -1)
    assert P == add(mul(L, L, D, add(L, mul(x(1), B))),
                    mul(x(2, 2), L, S, add(mul((1, 0, 1, 1), L), mul(x(4), B))))
    assert R == mul(x(7, 2), S, C, add(L, mul(x(1, 2), S)))
    assert mul(P, signed_denom) == mul(L, add(Q, R))
    # Exact signed six-state compression.
    orbits = [(0,), (1, 4), (2,), (3, 6), (5,), (7,)]
    def w(a, b):
        if a & b:
            return 0
        return (-1)**(1+bin(a).count("1")) * (1-sum(not (a|b) & i for i in (3, 6)))
    B6 = [[sum(w(o[0], v) for v in t) for t in orbits] for o in orbits]
    assert B6 == [[1, 0, -1, -2, -1, -1], [0, 1, 1, 1, 0, 0],
                  [1, 2, 0, 0, 1, 0], [-1, -1, 0, 0, 0, 0],
                  [-1, 0, -1, 0, 0, 0], [1, 0, 0, 0, 0, 0]]
    K = [[add((int(i == j), -a)) for j, a in enumerate(row)] for i, row in enumerate(B6)]
    assert det(K) == signed_denom
    assert det([r[1:] for r in K[1:]]) == L
    v = [1, 0, 0, 0, 0, 0]
    signed = []
    for n in range(41):
        if n == 16:
            assert v == [1369, -5739, -5151, 1932, 1371, 1605]
        signed.append(v[0])
        v = [sum(a*b for a, b in zip(r, v)) for r in B6]
    assert signed[:18] == [1, 1, 2, 5, 9, 16, 31, 55, 94, 163, 271,
                           432, 673, 993, 1346, 1605, 1369, -320]
    return signed


def graph_edges(n):
    return [(i, i+t) for i in range(3*n) for t in (1, 3)
            if i+t < 3*n and (t != 1 or i % 3 != 2)]


def poly_by_vertex(n):
    adj = [0]*(3*n)
    for i, j in graph_edges(n):
        adj[i] |= 1 << j
        adj[j] |= 1 << i
    @lru_cache(None)
    def Z(mask):
        if not mask:
            return (1,)
        v = mask & -mask
        z = Z(mask ^ v)
        nbr = adj[v.bit_length()-1] & mask
        while nbr:
            w = nbr & -nbr
            z = add(z, (0,)+Z(mask ^ v ^ w))
            nbr ^= w
        return z
    result = Z((1 << (3*n))-1)
    Z.cache_clear()
    return result


def unsigned_checks(signed):
    v = [(1,)] + [(0,)]*7
    for n, a_n in enumerate(signed):
        z = poly_by_vertex(n)
        assert v[0] == z
        assert sum(a*(-1)**(n+i) for i, a in enumerate(z)) == a_n
        if n == 10:
            assert sum(z) == 47177097
        if n == 17:
            assert sum(z) == 16841658983944
        # Incoming and outgoing edges chosen at each cut, ordered by masks.
        v = [add(*(mul(x(bin(out).count("1")),
                       (1, sum(not (out|inc) & h for h in (3, 6))), v[inc])
                   for inc in range(8) if not inc & out)) for out in range(8)]
    print("Signed determinant, six-state transfer and matching polynomials through n=40 agree.")


def state_paths(N):
    # Keep the reflection quotient only after recording both branch counts.
    # Each transition returns (next state, index, degree shift, multiplicity).
    def walk(S, k):
        s, c = (2*k+2)//3, 2*k//3
        return {
            "J": [("A", 0, 0, 1)],
            "A": [("A", k+1, 1, 1), ("U", 0, 2, 2*s)],
            "U": [("D", 0, 0, 1), ("U", 0, 1, 1)],
            "D": [("E", 0, 2, 1)],
            "E": [("G", 0, 0, 1), ("U", 0, 1, 1)],
            "G": [("B", 0, 1, 1), ("C", 0, 2, 1)],
            "B": [("B", k+1, 1, 1), ("C", 0, 2, 2*s)],
            "C": [("C", k+1, 1, 1), ("J", 0, 2, c)]
        }[S]
    def advance(active):
        out = Counter()
        for (S, k, q), val in active.items():
            for T, l, d, mult in walk(S, k):
                if mult:
                    out[T, l, q+d] += val * mult
        return out
    paths = first = {("J", 0, 0): 1}
    F, first_returns, visits = [], [], []
    for n in range(N+1):
        row = Counter()
        for (S, k, q), val in paths.items():
            if S in ("J", "U", "E"):
                row[q-n] += val
            if S in ("A", "B", "G"):
                row[q+1-n] += val * (1+(2*k+2)//3)
        F.append(row)
        visits.append(Counter({q-n: v for (S, k, q), v in paths.items() if S == "J"}))
        returns = {q-n: v for (S, k, q), v in first.items() if S == "J" and n}
        assert all(j == 1 for j in returns)
        first_returns.append(returns.get(1, 0))
        if returns:
            first = {key: v for key, v in first.items() if key[0] != "J"}
        paths, first = advance(paths), advance(first)
    assert first_returns[:11] == [0]*10+[2]
    assert mul(first_returns, Q)[:N+1] == R + (0,)*(N+1-len(R))
    for n in range(N+1):
        assert set(F[n]) == set(range(n//10+1))
        assert set(visits[n]) == ({0} if n == 0 else set(range(1, n//10+1)))
        for j in range(n//10+2):
            expected = int(j == 0 and n < len(P))* (P[n] if n < len(P) else 0)
            lhs = sum(a*F[n-i][j] for i, a in enumerate(Q) if i <= n)
            lhs -= sum(a*F[n-i][j-1] for i, a in enumerate(R) if i <= n)
            assert lhs == expected
            if j:
                assert visits[n][j] == sum(first_returns[i]*visits[n-i][j-1] for i in range(10, n+1))
        if n and not n % 10:
            assert F[n][n//10] == 2**(n//10)
    for n, row in {3: [5], 7: [55], 9: [163], 10: [273, 2], 11: [444, 12],
                   16: [4191, 2822], 17: [6352, 6672], 20: [21394, 68696, 4]}.items():
        assert F[n] == dict(enumerate(row))
    print(f"State paths, support, terminal counts, first and repeated returns through n={N} agree.")
    return F


def primitive_rank(matrix):
    # Integer row/column operations in an individual differential. Require
    # every invariant factor to be 1. After unit cancellation most matrices
    # are empty, but even a unimodular 2x2 block need not display a unit.
    M = [col.copy() for col in matrix if col]
    rank = 0
    while M:
        m, i, r = min((abs(b), i, r) for i, c in enumerate(M) for r, b in c.items())
        pivot = M[i]
        a = pivot[r]
        if m == 1:
            M.pop(i)
            for col in M:
                axpy(col, -a*col.get(r, 0), pivot)
            M = [col for col in M if col]
            rank += 1
            continue
        # A Euclidean step decreases the smallest nonzero magnitude.
        b = next((c for c in M if c.get(r, 0) % m), None)
        if b is not None:
            axpy(b, -(b[r]//a), pivot)
            continue
        j = next((j for j, b in pivot.items() if b % m), None)
        if j is not None:
            mult = pivot[j]//a
            for col in M:
                v = col.get(j, 0) - mult*col.get(r, 0)
                if v:
                    col[j] = v
                else:
                    col.pop(j, None)
            continue
        # If the whole block has common divisor m, its image is unsaturated.
        # Otherwise mix a nondivisible entry into the chosen column.
        b = next((c for c in M if any(j % m for j in c.values())), None)
        assert b is not None, ("nonunit invariant factor", m)
        axpy(b, -(b.get(r, 0)//a), pivot)
        axpy(pivot, 1, b)
    return rank


def terminal(Z, n, mask):
    out = Counter(q-n for q, _, _ in Z.values())
    blocks = defaultdict(list)
    for q, _, d in Z.values():
        if d:
            blocks[q].append(d)
    for q, M in blocks.items():
        rank = primitive_rank(M)
        print(f"n={n}, mask={mask}, size degree {q}: {rank} further primitive pivots.")
        out[q-n] -= rank
        out[q-n-1] -= rank
        assert out[q-n] >= 0 and out[q-n-1] >= 0
    return +out


def direct_chains(F, N):
    # No transitions, state formula or horizontal simplification are used
    # here. Add vertical edges BEFORE crossing edges on a fresh column.
    # Use global vertex labels until every incident edge has arrived.
    X = {0: (0, 0, {})}
    serial = 1
    for n in range(1, N+1):
        a = 3*(n-1)
        steps = [(a+1, a+2), (a, a+1)]
        if n > 1:
            steps += [(a+i-3, a+i) for i in (1, 2, 0)]
        for i, j in steps:
            e = (1 << i) | (1 << j)
            new = {}
            for x, (_, m, _) in X.items():
                if not m & e:
                    new[x] = serial
                    serial += 1
            for x, y in new.items():
                q, m, d = X[x]
                b = unit(x)
                b.update({new[t]: -w for t, w in d.items()})
                X[y] = (q+1, m | e, b)
            if i < a:
                X = {x: (q, m & ~(1 << i), d) for x, (q, m, d) in X.items()}
            X = cancel(X)
        for mask in range(8):
            Z = cancel({x: (q, 0, d) for x, (q, m, d) in X.items() if not m & ~(mask << a)})
            ranks = terminal(Z, n, mask)
            if mask == 7:
                assert ranks == F[n]
            del Z
    print(f"Independent edge-cone reductions through n={N} agree. All terminal sublevels free.")


def oriented_sphere():
    triangles = [tuple(sorted((i, (i+2) % 8, (i+5) % 8))) for i in range(8)]
    triangles += [(0, 2, 4), (0, 4, 6), (1, 3, 5), (1, 5, 7)]
    incidence = defaultdict(list)
    for t in triangles:
        assert all((a-b) % 8 not in (0, 1, 7) for a, b in combinations(t, 2))
        for i in range(3):
            incidence[t[:i]+t[i+1:]].append((t, (-1)**i))
    assert len(incidence) == 18 and all(len(v) == 2 for v in incidence.values())
    for v in range(8):
        link = [tuple(x for x in t if x != v) for t in triangles if v in t]
        assert all(d == 2 for d in Counter(x for e in link for x in e).values())
        reached = {link[0][0]}
        for _ in link:
            for a, b in link:
                if a in reached or b in reached:
                    reached.update((a, b))
        assert all(a in reached and b in reached for a, b in link)
    sign = {(0, 2, 5): 1}
    for _ in triangles:
        for (a, x), (b, y) in incidence.values():
            if a in sign:
                sign[b] = -x*y*sign[a]
            if b in sign:
                sign[a] = -x*y*sign[b]
    assert len(sign) == 12
    assert all(sign[a]*x+sign[b]*y == 0 for (a, x), (b, y) in incidence.values())
    return sign


def markers():
    sign = oriented_sphere()
    E = graph_edges(10)
    cycles = ["b3 b2 a2 a1 b1 c1 c2 c3", "b6 b5 b4 c4 c5 c6 c7 b7", "c9 c10 b10 a10 a9 b9 b8 c8"]
    paths = ["a3 a4 a5", "a6 a7 a8"]
    def vertex(s):
        return 3*(int(s[1:])-1)+"abc".index(s[0])
    def edges(line, cycle):
        v = [vertex(s) for s in line.split()]
        if cycle:
            v += [v[0]]
        return [E.index(tuple(sorted(e))) for e in zip(v, v[1:])]
    C = [edges(line, True) for line in cycles]
    D = [edges(line, False) for line in paths]
    mirror = {i: E.index(tuple(sorted(3*(v//3)+2-v%3 for v in e))) for i, e in enumerate(E)}
    p = tuple(c[j] for c in C for j in (0, 2, 5)) + tuple(d[1] for d in D)
    markers = [tuple(sorted(p)), tuple(sorted(mirror[i] for i in p))]
    assert set(range(30)) - {v for i in p for v in E[i]} == {
        vertex(s) for s in "b1 a3 c3 c5 a6 b7 c8 a9".split()}
    for m in markers:
        covered = {v for i in m for v in E[i]}
        assert len(covered) == 22
        assert all(set(e) & covered for e in E)
        assert set(range(27, 30)) <= covered
    for refl in (False, True):
        cycle = {}
        for t1, t2, t3, a, b in product(sign, sign, sign, range(2), range(2)):
            t = [c[i] for c, u in zip(C, (t1, t2, t3)) for i in u] + [D[0][a], D[1][b]]
            if refl:
                t = [mirror[i] for i in t]
            assert len({v for i in t for v in E[i]}) == 22
            parity = sum(i > j for i, j in combinations(t, 2))
            cycle[tuple(sorted(t))] = sign[t1]*sign[t2]*sign[t3]*(-1)**(a+b+parity)
        assert len(cycle) == 6912
        boundary = {}
        for t, value in cycle.items():
            for j in range(len(t)):
                axpy(boundary, value*(-1)**j, unit(t[:j]+t[j+1:]))
        assert not boundary
        assert abs(cycle[markers[int(refl)]]) == 1 and markers[1-int(refl)] not in cycle
    print("Both oriented 6912-facet chains close. Facets are maximal with diagonal unit pairings.")


def K7():
    graph = list(combinations(range(1, 8), 2))
    one = [p for p in combinations(graph, 2) if len(set(sum(p, ()))) == 4]
    two = [p for p in combinations(graph, 3) if len(set(sum(p, ()))) == 6]
    assert (len(graph), len(one), len(two)) == (21, 105, 105)
    # Integral coordinates on graph cycles by projection to non-tree edges.
    comp = {v: v for v in graph}
    rows = set()
    for e in one:
        i, j = map(comp.get, e)
        if i == j:
            rows.add(e)
        else:
            comp = {x: j if u == i else u for x, u in comp.items()}
    assert len(set(comp.values())) == 1 and len(rows) == 85
    cols = [{t[:i]+t[i+1:]: (-1)**i for i in range(3)
             if t[:i]+t[i+1:] in rows} for t in two]
    probe = {(e, f): (-1)**(i+j) for i, e in enumerate(((1, 2), (2, 3)))
             for j, f in enumerate(((4, 5), (5, 6))) if (e, f) in rows}
    count = 0
    while True:
        pivot = next(((c, a) for c in sorted(cols, key=len) for a, b in c.items() if abs(b) == 1), None)
        if pivot is None:
            break
        count += 1
        c, a = pivot
        cols.remove(c)
        for z in cols+[probe]:
            axpy(z, -z.get(a, 0)*c[a], c)
    assert count == 84 and len(probe) == 1 and abs(next(iter(probe.values()))) == 1
    assert all(z.keys() <= probe.keys() for z in cols)
    assert gcd(*(w for z in cols for w in z.values())) == 3
    print("K7 has 84 unit pivots after a spanning tree, final gcd 3, probe class a generator.")


def small_and_tail():
    current = "47 89 12 56".split()
    expected = ["89 56", "47 89 56 14", "47 89 14", "47 89 12 14 25",
                "89 12 23 36", "47 12 14 23 36", "47 12 14 23 25 45 58",
                "12 56 14 23 25 36 45 69"]
    for e, t in zip("14 23 25 36 45 58 69 78".split(), expected):
        disjoint = [v for v in current if set(v).isdisjoint(e)]
        assert disjoint == t.split()
        seen = {disjoint[0]}
        for _ in disjoint:
            seen.update(v for v in disjoint if any(set(w).isdisjoint(v) for w in tuple(seen)))
        assert len(seen) == len(disjoint)
        current.append(e)
    for n in range(10, 5001):
        m, h = 3*n//2, (3*n+3)//2
        for r in range(8):
            c, a = (m+r-1)//2-1, n+(r-1)//2
            assert n+r+n//10-1 <= 2*c+1
            assert h+r-1 <= 2*a+1 and h+r-1 < a+c+2
            assert n+(m-1)//2-m-2 == (n+3)//4-3
    print("The eight n=3 link lists and tail dimension inequalities pass.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--direct", type=int, default=14)
    parser.add_argument("--paths", type=int, default=150)
    args = parser.parse_args()
    assert args.paths >= max(20, args.direct)
    unsigned_checks(polynomial_checks())
    F = state_paths(args.paths)
    markers()
    K7()
    small_and_tail()
    direct_chains(F, args.direct)

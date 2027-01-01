"""Independent finite checks. Run with Python 3.9+ and assertions enabled.

All computations are integral. No file I/O, external data, or computer algebra
system is used. Finite comparisons are separate from the all-index proof.
"""
from functools import lru_cache
from itertools import combinations, permutations, product
from math import gcd, prod


def add(acc, q, shift=0):
    if not q:
        return
    acc.extend([0] * max(0, len(q) + shift - len(acc)))
    for i, a in enumerate(q, shift):
        acc[i] += a


@lru_cache(None)
def matchings(mask):
    """Delete the first available vertex in column-major order."""
    if not mask:
        return (1,)
    bit = mask & -mask
    rest = mask ^ bit
    out = list(matchings(rest))
    for neighbor in (bit << 3, (bit << 1) if bit.bit_length() % 3 else 0):
        if neighbor & rest:
            add(out, matchings(rest ^ neighbor), 1)
    return tuple(out)


def grid():
    # Independent polynomial transfer indexed by the outgoing rows.
    a = [[1]] + [[] for _ in range(7)]
    signs = []
    for n in range(41):
        p = matchings((1 << (3*n)) - 1)
        assert p == tuple(a[0])
        signs.append(sum((-1)**(n+i) * c for i, c in enumerate(p)))
        if n in (10, 17):
            assert sum(p) == {10: 47177097, 17: 16841658983944}[n]
        b = [[] for _ in range(8)]
        for s, t in product(range(8), repeat=2):
            if s & t:
                continue
            for v in (0, 3, 6):
                if not v & (s | t):
                    add(b[t], a[s], bin(t).count("1") + bool(v))
        a = b
    assert min(signs[:17]) > 0 and signs[17] == -320
    print("Grid counts agree through 40. Signed prefix:", signs[:18])
    return signs


def det(M):
    n = len(M)
    return sum((-1)**sum(p[i] > p[j] for i, j in combinations(range(n), 2))
               * prod(row[k] for row, k in zip(M, p)) for p in permutations(range(n)))


def polynomials(signs):
    orbits = ((0,), (1, 4), (2,), (3, 6), (5,), (7,))
    def signed(t, s):
        if t & s:
            return 0
        return (-1)**(1 + bin(t).count("1")) * (
            1 - sum(not (s | t) & v for v in (3, 6)))
    B = [[sum(signed(t[0], s) for s in S) for S in orbits] for t in orbits]
    u = [1, 0, 0, 0, 0, 0]
    for i in range(1, 41):
        u = [sum(a*b for a,b in zip(row,u)) for row in B]
        assert u[0] == signs[i]
        if i == 16:
            assert u == [1369, -5739, -5151, 1932, 1371, 1605]
    # The highest-degree expression below is P*E or L*(Q+R), of degree <=20.
    # Equality at 21 distinct integers proves each polynomial identity.
    for x in range(-10, 11):
        L, D, S = (1-x)*(1-x**3), 1-x-x**3, x+x*x
        W = S + 1-x**3  # numerator of b
        E = 1-2*x-2*x**3+4*x**4+2*x**5+x**6
        M = [[int(i == j) - x*a for j, a in enumerate(r)] for i, r in enumerate(B)]
        assert det(M) == E and det([r[1:] for r in M[1:]]) == L
        P = L*(1+x*x)*(1-2*x+x*x+3*x**4-3*x**5+x**6+x**7+2*x**8)
        Q = L**3*D
        R = 2*x**10*(1+x+x*x+4*x**3+5*x**4+3*x**5+x**6)
        assert P == L*L*(L+x*W)*D + 2*x*x*L*S*(L*(1+x*x+x**3)+x**4*W)
        assert R == 2*x**8*S*S*(L+2*x*S)
        assert P*E == L*(Q+R)
    beta = [(1,)]
    # Count paths directly. Increment the excess at each return to J7.
    nmax = 40
    paths = {(0, 'J', 0): 1}
    def step(state, k):
        s = (2*k+2)//3
        return {
            'J': [('A', 0, 1)], 'A': [('A', k+1, 1), ('U', 0, 2*s)],
            'U': [('U', 0, 1), ('D', 0, 1)], 'D': [('E', 0, 1)],
            'E': [('U', 0, 1), ('G', 0, 1)], 'G': [('B', 0, 1), ('C', 0, 1)],
            'B': [('B', k+1, 1), ('C', 0, 2*s)],
            'C': [('C', k+1, 1), ('J', 0, (2*k)//3)]}[state]
    for n in range(1, nmax+1):
        new = {}
        for (j, v, k), a in paths.items():
            for w, i, m in step(v, k):
                if m:
                    key = (j + (w == 'J'), w, i)
                    new[key] = new.get(key, 0) + m*a
        paths = new
        if n == 11:
            assert paths[1, 'J', 0] == 10
        row = [0]*(1+n//10)
        for (j,v,k), a in paths.items():
            if v not in ('D', 'C'):
                row[j] += a * (1+(2*k+2)//3 if v in ('A', 'B') else 1)
        assert all(row) and sum((-1)**j*a for j,a in enumerate(row)) == signs[n]
        beta.append(tuple(row))
    assert [beta[n] for n in (3,7,9,10,11,16,17,20)] == [
        (5,), (55,), (163,), (273,2), (444,12), (4191,2822),
        (6352,6672), (21394,68696,4)]
    print("Exact polynomial and rank-table checks passed.")


def seven():
    # Coordinates of a 1-cycle on the chords of a spanning tree are free.
    V = [10*i+j for i, j in combinations(range(1, 8), 2)]
    E = [(u,v) for u,v in combinations(V, 2) if set(str(u)).isdisjoint(str(v))]
    forest = {u:u for u in V}
    chords = []
    for e in E:
        a,b = map(forest.get, e)
        if a == b:
            chords.append(e)
        else:
            forest = {u:a if c == b else c for u,c in forest.items()}
    faces = [{(u,v):1,(u,w):-1,(v,w):1} for u,v,w in combinations(V,3)
             if (u,v) in E and (u,w) in E and (v,w) in E]
    assert (len(V),len(E),len(faces),len(chords)) == (21,105,105,85)
    z = {(12,45):1,(12,56):-1,(23,45):-1,(23,56):1}
    assert all(sum(a*((v == t)-(u == t)) for (u,v),a in z.items()) == 0 for t in V)
    rows = [[r.get(e,0) for e in chords] for r in faces + [z]]
    for _ in range(84):
        i,j = next((i,j) for i,r in enumerate(rows[:-1]) for j,v in enumerate(r)
                   if abs(v) == 1)
        pivot = rows.pop(i)
        rows = [[v - r[j]*pivot[j]*w for v,w in zip(r,pivot)] for r in rows]
    j = chords.index((27,35))
    assert all(not a or i == j for r in rows for i,a in enumerate(r))
    assert gcd(*(r[j] for r in rows[:-1])) == 3 and rows[-1][j] == 1
    print("M(K7) presentation: one generator, relation gcd 3, marked cycle = +1.")


def masks():
    # Each tuple (+ labels, - labels) lists the even and odd cells.
    # The alternating count at each exact label is invariant by Mobius
    # inversion from sublevel Euler characteristics.
    def A(k):
        p, l, s = (2*k+1)//3, int(k%3 == 1), (2*k+2)//3
        return [0]*(p+1-l)+[2]*l+[7]*p, [3,6]*(p+1)+[5]*s

    def B(k):
        p, l, s = (2*k+1)//3, int(k%3 == 1), (2*k+2)//3
        return [0]*(p+1-l)+[7]*(p+2), [1,4]*(p+1-l)+[2]*s+[5]*l+[3,6]

    def C(k):
        if not k:
            return [3], [7]
        colors = [(2,4,1)[(k+i)%3] for i in range(k)]
        return colors, [u|v for u,v in zip(colors,colors[1:])] + [7]

    def chi(X):
        return [X[0].count(i)-X[1].count(i) for i in range(8)]

    choices = [[(h|v,(-1)**(bin(h).count("1")+bool(v)))
                for h in range(8) for v in (0,3,6) if not ((h & s) or (v & h))]
               for s in range(8)]

    def T(X):
        y = [0]*8
        for s,x in enumerate(chi(X)):
            for t,a in choices[s]:
                y[t] += a*x
        return y

    def rhs(*terms):
        return [sum(a*chi(X)[i] for a,X in terms) for i in range(8)]

    J7, J3, J6 = ([7],[]), ([3],[]), ([6],[])
    D, E, G = ([0,7],[4,3]), ([5,6],[7]), ([0,7],[1,2,6])
    fixed = (J7,J3,D,E,G)
    assert T(J7) == chi(A(0))
    assert T(J3) == rhs((1,D),(-1,J6))
    assert T(D) == chi(E) and T(E) == rhs((1,G),(-1,J3))
    assert T(G) == rhs((-1,B(0)),(1,C(0)))
    # Two values in each residue suffice by affinity. C0 is exceptional.
    for k in range(7):
        s = (2*k+2)//3
        assert T(A(k)) == rhs((-1,A(k+1)),(s,J3),(s,J6))
        assert T(B(k)) == rhs((-1,B(k+1)),(s,C(0)),(s,([6],[7])))
        assert T(C(k)) == rhs((-1,C(k+1)),((2*k)//3,J7))

    def raw(X):
        return sum(len(choices[s]) for group in X for s in group)

    totals = [sum(raw(F(k)) for k in range(101)) for F in (A,B,C)] + [sum(map(raw,fixed))]
    assert sum(totals) == 288721
    positions = 6+sum(n*n for n in range(2,30))
    positions += 2*sum(n*n for first in (2,3,3) for n in range(first,18))
    assert positions == 19248
    print("Mask Euler identities passed. Raw totals A, B, C, fixed:", totals, "pairs:", positions)


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError("Checks require assertions enabled.")
    polynomials(grid())
    seven()
    masks()

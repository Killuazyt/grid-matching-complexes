#!/usr/bin/env python3
"""Independent raw-grid checks. No input files, third-party libraries, or network.

Python 3.9+. Run with no arguments for a quick check. Supply n,m,p triples
for other small tests, for example 'python3 check_raw.py 4,3,0 5,3,3'.
Use p=0 for exact integer elimination using only unit pivots, or p prime.
Here m is the number of isolated exterior vertices. All subsets of joining
edges are tested up to permutations of those vertices, without quotienting
by row reflection. The actual homology matrices use only raw matchings.
The separate prediction routine records the proposed coordinate signatures.
"""
from collections import Counter
from itertools import combinations_with_replacement
import sys
import time

class Eliminate:
    """Sparse column reduction over Z or F_p with optional relation labels."""
    def __init__(self, p):
        self.p = p
        self.table = {}

    def extend(self, v, tag=None):
        """None means independent. Otherwise the returned tag is a relation."""
        v = v.copy()
        tag = {} if tag is None else tag.copy()
        p, table = self.p, self.table
        while v:
            pivot = max(v)
            coeff = v[pivot]
            if pivot not in table:
                if coeff != 1:
                    assert p or coeff == -1, ("nonunit pivot", coeff)
                    f = pow(coeff, -1, p) if p else -1
                    v = {i: (a*f % p if p else a*f) for i, a in v.items()}
                    tag = {i: (a*f % p if p else a*f) for i, a in tag.items()}
                table[pivot] = (v, tag)
                return None
            row, lab = table[pivot]
            for i, a in row.items():
                b = v.get(i, 0) - coeff*a
                if p:
                    b %= p
                if b:
                    v[i] = b
                else:
                    v.pop(i, None)
            for i, a in lab.items():
                b = tag.get(i, 0) - coeff*a
                if p:
                    b %= p
                if b:
                    tag[i] = b
                else:
                    tag.pop(i, None)
        return tag

    def clone(self):
        out = Eliminate(self.p)
        out.table = dict(self.table)
        return out

def intersect(A, B, p):
    R = Eliminate(p)
    for b in B:
        assert R.extend(b) is None
    answer = []
    for a in A:
        dep = R.extend(a, a)
        if dep is not None:
            answer.append(dep)
    return answer

def grid_edges(n):
    # Vertex 3*j+r is row r of column j. Edges are endpoint bitsets.
    return [(1 << i) | (1 << (i+d))
            for i in range(3*n) for d in (1, 3)
            if (d == 1 and i%3 != 2) or (d == 3 and i+3 < 3*n)]

def matchings(edges, size, start=0, used=0, code=0):
    if size == 0:
        yield code
        return
    for i in range(start, len(edges)-size+1):
        if not edges[i] & used:
            yield from matchings(edges, size-1, i+1, used | edges[i], code | (1 << i))

def boundary(face, p):
    row, sign, t = {}, 1, face
    while t:
        b = t & -t
        row[face ^ b] = sign
        sign = ((-sign) % p) if p else -sign
        t ^= b
    return row

def raw_data(n, m, p):
    # The old reduced homology in dimension n-1 is obtained in a fixed
    # basis from the actual grid matching matrices d_n, d_(n+1).
    edges = grid_edges(n)
    span = Eliminate(p)
    for face in matchings(edges, n+1):
        span.extend(boundary(face, p))
    null = Eliminate(p)
    b = 0
    for i, face in enumerate(matchings(edges, n)):
        dep = null.extend(boundary(face, p), {face: 1})
        if dep is not None and span.extend(dep, {b: 1}) is None:
            b += 1
    # New d_(n+1) columns are grouped only by their exact exterior part.
    # The same old span, with coordinate tags, is reused for every pattern.
    extra = [(1 << (3*(n-1)+r)) | (1 << (3*n+j))
             for j in range(m) for r in range(3)]
    batches = {}
    for k in range(1, min(3,m)+1):
        for exterior in matchings(extra, k):
            occupied = 0
            for i, e in enumerate(extra):
                if (exterior >> i) & 1:
                    occupied |= e
            high = exterior << len(edges)
            batches[exterior] = [boundary(high | g, p) for g in
                                  matchings(edges, n+1-k, used=occupied)]
    return b, span, batches

def kernel(span, batches, F):
    R, K = span.clone(), Eliminate(span.p)
    for exterior, columns in batches.items():
        if exterior & ~F:
            continue
        for col in columns:
            dep = R.extend(col)
            if dep:
                K.extend(dep)
    return [v for v, _ in K.table.values()]

def family(columns):
    S = 0
    for c in columns:
        S |= c
    disjoint = any(i < j and a and b and (a|b) not in (1,2,4)
                   for i,a in enumerate(columns) for j,b in enumerate(columns))
    return (S, int(disjoint)+1)

def predict(n, families):
    """Expected coordinate signatures from the table, independently of raw_data."""
    assert 4 <= n <= 9  # all old homology is at n-1 for these tests
    paths = Counter({('J7',0,False): 1})
    for _ in range(n):
        nxt = Counter()
        for (x,k,r), mult in paths.items():
            def put(name, j=0, ref=r, count=1):
                if count:
                    nxt[name, j, ref] += mult*count
            s = (2*k+2)//3
            if x == 'J7':
                put('A', ref=False)
            elif x == 'A':
                put('A', k+1)
                put('J3', count=s)
                put('J3', ref=not r, count=s)
            elif x == 'J3':
                put('J3', ref=not r)
                put('D')
            elif x == 'D':
                put('E')
            elif x == 'E':
                put('G')
                put('J3')
            elif x == 'G':
                put('B')
                put('C')
            elif x == 'B':
                put('B', k+1)
                put('C', count=s)
                put('C', ref=not r, count=s)
            else:
                assert x == 'C'
                put('C', k+1)
                put('J7', ref=False, count=(2*k)//3)
        paths = nxt
    answer = Counter()
    for (x,k,r), mult in paths.items():
        if x in ('D','C'):
            continue
        p, eps = (2*k+1)//3, int(k%3 == 2)
        indices = range(-eps,p+1) if x in ('A','B') else (0,)
        for i in indices:
            signature = set()
            for S, typ in families:
                z = ((S&1)<<2 | (S&2) | (S&4)>>2) if r else S
                if x == 'A':
                    survives = typ == 1 or {3:0,6:p,5:-1}.get(z) == i
                elif x == 'B':
                    survives = z == 2 and i == -1
                elif x == 'G':
                    survives = z == 2
                elif x == 'E':
                    survives = z == 4
                else:
                    survives = x == 'J7' or not (z&4)
                if S and not survives:
                    signature.add((S,typ))
            answer[frozenset(signature)] += mult
    return answer

def check(n, m, p):
    start = time.monotonic()
    b, span, batches = raw_data(n, m, p)
    examples, totals = {}, Counter()
    for cols in combinations_with_replacement(range(8), m):
        F = sum(c << (3*j) for j,c in enumerate(cols))
        fam = family(cols)
        K = kernel(span, batches, F)
        if fam in examples:
            V = examples[fam]
            assert len(V) == len(K) == len(intersect(V, K, p)), (cols, fam)
        else:
            examples[fam] = K
        totals[fam] += 1
    expected = predict(n, examples)
    assert sum(expected.values()) == b
    # Construct one basis adapted to all measured kernels. For each expected
    # signature T take vectors from the intersection of K_f for f in T.
    # Independence and the count per kernel prove simultaneous coordinateness.
    # Over Z, unit pivots ensure every reduced submodule is saturated, so
    # containment and equality of ranks suffice for equality here.
    standard = [{i:1} for i in range(b)]
    basis = Eliminate(p)
    for T in sorted(expected, key=len, reverse=True):
        subspace = standard
        for f in sorted(T, key=lambda f:len(examples[f])):
            subspace = intersect(subspace, examples[f], p)
        assert len(subspace) == sum(k for U,k in expected.items() if T<=U)
        n_before = len(basis.table)
        for v in subspace:
            basis.extend(v)
        assert len(basis.table) - n_before == expected[T]
    assert len(basis.table) == b
    for f, K in examples.items():
        assert len(K) == sum(k for T,k in expected.items() if f in T), f
    ranks = ' '.join(f'{s}/{t}={b-len(examples[(s,t)])}' for s,t in sorted(examples) if s)
    print(f'OK n={n} m={m} p={p} old={b} reps={sum(totals.values())} '
          f'patterns={8**m} signatures={len(expected)} seconds={time.monotonic()-start:.2f}\n'
          f'  image ranks by mask/family {ranks}', flush=True)

if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError("Run without optimization to enable checks")
    for arg in sys.argv[1:] or ['4,3,0', '4,3,2', '4,3,3']:
        check(*(int(a) for a in arg.split(',')))

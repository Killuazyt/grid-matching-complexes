#!/usr/bin/env python3
"""Finite independent arithmetic checks for the review. Requires Python 3.9+."""

from functools import lru_cache
from itertools import combinations
from math import gcd


def check(ok):
    if not ok:
        raise ValueError('An arithmetic check failed')


def matching_counts(n):
    """Split at the least remaining vertex. Return the total and signed counts."""
    adjacency = [sum(1 << j for j in range(3*n)
                     if abs(i//3-j//3) + abs(i%3-j%3) == 1)
                 for i in range(3*n)]

    @lru_cache(None)
    def visit(mask):
        if not mask:
            return 1, 1
        i = mask & -mask
        rest = mask - i
        total, signed = visit(rest)
        possible = adjacency[i.bit_length()-1] & rest
        while possible:
            j = possible & -possible
            t, a = visit(rest - j)
            total += t
            signed -= a
            possible -= j
        return total, signed

    return visit((1 << (3*n))-1)


def signed_and_ranks():
    # Truncate x polynomials at degree 20. Coefficients of t^j,
    # j=0,1,2, suffice since R has x-adic order 10.
    def mul(*factors):
        v = [1] + [0]*20
        for f in factors:
            v = [sum(f[i] * v[k-i] for i in range(min(k+1,len(f))))
                 for k in range(21)]
        return v

    def divide(f, g):
        check(g[0] == 1)
        w = []
        for k in range(21):
            w.append(f[k] - sum(g[i]*w[k-i] for i in range(1,k+1)))
        return w

    ell = mul([1,-1], [1,0,0,-1])
    p = mul(ell,[1,0,1],[1,-2,1,0,3,-3,1,1,2])
    q = mul(ell,ell,ell,[1,-1,0,-1])
    r = [0]*10 + [2,2,2,8,10,6,2]+[0]*4
    layers = [divide(p,q)]
    for _ in range(2):
        layers.append(divide(mul(layers[-1],r),q))
    actual = list(zip(*layers))
    claimed = {3:(5,0,0), 7:(55,0,0), 9:(163,0,0), 10:(273,2,0),
               11:(444,12,0),16:(4191,2822,0),17:(6352,6672,0),20:(21394,68696,4)}
    check(all(actual[n] == row for n,row in claimed.items()))
    values = []
    for n in range(21):
        total, signed = matching_counts(n)
        if n == 10:
            check(total == 47177097)
        if n == 17:
            check(total == 16841658983944)
        v = (-1)**n * signed
        values.append(v)
        a,b,c = actual[n]
        check(v == a-b+c)
    check(min(values[:17]) > 0 and values[17] == -320)
    print('Normalized signed counts from 0 to 20:', values)


def margins(length, r):
    m = 3*length//2
    h = (3*length+3)//2
    c = (m+r-1)//2 - 1
    a = length + (r-1)//2
    return (2*c+1-(length+r+length//10-1), 2*a+1-(h+r-1), a+c+2-(h+r))


def tails():
    base = []
    for length in range(10,30):
        for r in (0,1):
            v = margins(length,r)
            check(v == margins(length,r+2))
            check(tuple(x+y for x,y in zip(v,(8,10,5))) == margins(length+20,r))
            check(min(v) >= 0)
            base.append(v)
    print('Smallest dimension margins on the 40 base cases:', tuple(map(min,zip(*base))))


def complete_seven():
    """Project integral 1-cycles to their chords in a spanning tree basis."""
    vertices = list(combinations(range(1,8),2))
    edges = [(u,v) for u,v in combinations(vertices,2) if not set(u) & set(v)]
    triangles = [f for f in combinations(vertices,3) if len(set().union(*f)) == 6]
    check((len(vertices),len(edges),len(triangles)) == (21,105,105))
    tree, seen = set(), {vertices[0]}
    while len(seen) < 21:
        e = next(e for e in edges if len(set(e) & seen) == 1)
        tree.add(e)
        seen.update(e)
    chords = [e for e in edges if e not in tree]
    check(len(chords) == 85)
    relations = []
    for u,v,w in triangles:
        boundary = {(v,w):1, (u,w):-1, (u,v):1}
        relations.append([boundary.get(e,0) for e in chords])
    cycle = {(u,v):s*t for u,s in [((1,2),1),((2,3),-1)]
             for v,t in [((4,5),1),((5,6),-1)]}
    z = [cycle.get(e,0) for e in chords]
    while len(z) > 1:
        row, col = next((i,j) for i,line in enumerate(relations)
                        for j,value in enumerate(line) if abs(value) == 1)
        rel = relations.pop(row)
        for line in relations + [z]:
            factor = line[col] * rel[col]
            if factor:
                for j,value in enumerate(rel):
                    line[j] -= factor * value
            check(line[col] == 0)
            del line[col]
    modulus = gcd(*(rel[0] for rel in relations))
    check(modulus == 3 and z[0] % modulus)
    print(f'M(K7) has H1 of order {modulus} and the displayed cycle maps to {z[0]}.')


if __name__ == '__main__':
    signed_and_ranks()
    tails()
    complete_seven()

#!/usr/bin/env python3
"""The short 6/13 refinement. Uses only the basic state and matrix generator."""

from collections import Counter
from itertools import chain, product

from check_cut import Pair, audit_states, cases, examples, exhaustive, extras

totals = Counter()


def refine(E, kind, c, types):
    pair = Pair(E, kind, c, types)
    N = E.N
    mask = lambda x: E.masks[x[1]]
    for i in sorted(set(pair.byq) | {j - 1 for j in pair.byq}):
        rows, cols = pair.present(i)
        A = {j: {x for (x, t) in col} for j, col in cols.items() if pair.g[j[1]] == 0}
        D = {
            j: {x for (x, t) in col if t == "1"}
            for j, col in cols.items()
            if pair.g[j[1]] == 1
        }
        U, V = (
            {
                j: {x for (x, t) in col if t == q}
                for j, col in cols.items()
                if any(t == q for x, t in col)
            }
            for q in ("u", "v")
        )
        ru = set().union(*U.values())
        rv = set().union(*V.values())
        bounds = [len(U), len(V), len(ru), len(rv)]

        def rowbound(fn, omit=()):
            a = {y for y in rows if fn(y) and mask(y) not in omit}
            b = {y for y in rows if not fn(y) and mask(y) not in omit}
            assert (ru <= a and rv <= b) or (ru <= b and rv <= a)
            hits = [j for j, L in A.items() if L & a and L & b]
            bound = len({x for j in hits for x in A[j] & a}) + sum(N[m] for m in omit)
            bounds.extend([bound, len(hits) + sum(N[m] for m in omit)])
            return {x[1] for j in hits for x in A[j] & a}

        def colbound(part, omit=()):
            omit = {j for j in D if mask(j[1]) in omit}
            a = {j for j in D if mask(j[1]) in part} - omit
            b = set(D) - omit - a
            assert (set(U) <= a and set(V) <= b) or (set(U) <= b and set(V) <= a)
            shared = set().union(*(D[j] for j in a)) & set().union(*(D[j] for j in b))
            assert len(omit) == len({x[1] for k, x in omit})
            bounds.append(1 + len(shared) + len(omit))
            return {x[1] for x in shared}

        if c[0] != "C":
            if c == "A0":
                rowbound(lambda x: mask(x) == 7)
                rowbound(lambda x: mask(x) == 5)
            elif c == "B0":
                rowbound(lambda x: mask(x) == 2)
                rowbound(lambda x: x[2] == 0)
            elif c == "A2":
                assert not colbound({1, 5}, {0, 4})
            elif c in ("B1", "B2"):
                assert not colbound({2}, {0})
            assert 4 * min(bounds) <= E.M + 1
        else:
            P = {
                m: {
                    x
                    for sig in E.large
                    if E.masks[sig] == 4
                    for x, b in E.delmap[sig]
                    if E.masks[x] == m
                }
                for m in (5, 6)
            }
            assert len(P[5]) + len(P[6]) <= N[4] + 2 * N[7]
            if c == "C1":
                for m in (5, 6):
                    assert rowbound(lambda x: mask(x) == m) <= P[m]
                colbound({2})
            elif c == "C2":
                for y in ru | rv:
                    assert y[1] in P[mask(y)]
                rowbound(lambda x: mask(x) == 5)
                rowbound(lambda x: mask(x) == 6)
                rowbound(lambda x: mask(x) in {6, 2}, {3})
            else:
                assert colbound({1, 5}) <= P[5]
                assert colbound({2, 6}) <= P[6]
                assert not colbound({2, 6}, {4})
            assert 13 * min(bounds) <= 2 * E.M + {"C1": 2, "C2": 0, "C3": 7}[c]
        totals[c] += 1


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without optimization to enable checks")
    types = audit_states()
    for E in chain(examples(), exhaustive(), extras(240)):
        for c, kind in product(cases, E.sides):
            refine(E, kind, c, types)
    for M in range(1, 100001):
        K = max(1, 6 * M // 13)
        for k in range(K, K + 3):
            assert (2 * k + 2) // 3 >= (M + 1) // 4
            assert k // 3 >= (2 * M + {1: 2, 2: 0, 0: 7}[k % 3]) // 13
    print(totals)
    print(
        "matrices checked", sum(totals.values()), "cutoff arithmetic through M=100000"
    )

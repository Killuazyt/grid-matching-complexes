#!/usr/bin/env python3
"""Additional checks specific to periodic.md. Run with python3 -B."""

from collections import Counter
from itertools import chain, combinations, product
from time import monotonic

from check_cut import Exterior, Pair, audit_states, examples, extras
from check_lengths import length_W
from check_profiles import count as profile

stats = Counter()


def check_relations(n, p, op):
    """All subgroups of X times X, for small cyclic or elementary X."""
    A = range(n)
    all_pairs = list(product(A, repeat=2))
    add = [[op(x, y) for y in A] for x in A]

    def extend(B, z):
        x, y = z
        u, v = x, y
        out = set(B)
        while (u, v) not in B:
            out.update((add[a][u], add[b][v]) for a, b in B)
            u, v = add[u][x], add[v][y]
        return frozenset(out)

    def d(B):
        pB = {0}
        for x in B:
            y = 0
            for _ in range(p):
                y = add[y][x]
            pB.add(y)
        r = 0
        while len(B) > len(pB) * p**r:
            r += 1
        assert len(B) == len(pB) * p**r
        return r

    initial = frozenset([(0, 0)])
    todo = [initial]
    seen = {initial}
    while todo:
        B = todo.pop()
        for z in all_pairs:
            if z not in B:
                C = extend(B, z)
                if C not in seen:
                    seen.add(C)
                    todo.append(C)
        L = R = {0}
        for _ in A:
            L = {x for x, y in B if y in L}
            R = {y for x, y in B if x in R}
        H = R & L
        W = {x for x, y in B if (y, x) in B}
        depth = [{0}]
        for _ in range(n + 3):
            depth.append({y for x, y in B if x in depth[-1] and y in H})
        for h in range(4):
            rank = dq(H, depth[h], d)
            assert depth[h + rank] == H
        assert dq(H, depth[2], d) <= dq(set(A), W, d)
        stats["finite relations"] += 1


def dq(H, K, d):
    # In each check X is cyclic or elementary. A nonzero quotient of
    # cyclic H needs one generator. In elementary H subtract dimensions.
    if H == K:
        return 0
    return max(1, d(H) - d(K))


def active_counts(E):
    """Use actual raw join and matching lists, without any chain reduction."""
    P = Counter()
    D = Counter()
    marked = Counter()
    joins = {(a, b) for a, b in E.edges if a < 3}
    common = set.intersection(*({b for a, b in joins if a == r} for r in range(3)))
    for sig in E.large:
        occ = [E.edges[j] for j in sig if E.edges[j][0] < 3]
        if len(occ) == 1:
            ((r, x),) = occ
            used = {v for j in sig for v in E.edges[j]}
            for t in range(3):
                if t != r and any(a == t and b not in used for a, b in joins):
                    P[r, t] += 1
        if len(occ) == 2:
            R = tuple(sorted(a for a, b in occ))
            D[R] += 1
            x, y = sorted(b for a, b in occ)
            if x in common and y in common:
                if not set(occ) <= E.smaller or all(
                    e in E.smaller for e in product(range(3), (x, y))
                ):
                    marked[R] += 1
    F = 0
    for sig in E.large:
        if E.masks[sig] == 7:
            used = {v for j in sig for v in E.edges[j]}
            t = len(common - used)
            F += t * (t - 1)
    assert sum(marked.values()) >= F
    assert 7 * sum(P.values()) + 5 * (sum(D.values()) - F) <= 8 * E.M
    r = min(
        [P[i, j] for i, j in product(range(3), repeat=2) if i != j]
        + [2 + D[u] - marked[u] for u in combinations(range(3), 2)]
    )
    assert 57 * r <= 8 * E.M + 30
    return r


def verify_periods(E, types, p=2, a=1, e=3):
    r = active_counts(E)
    K = 3 * r + 2
    for kind in E.sides:
        deltas = []
        for c in ("C1", "C2", "C3"):
            pair = Pair(E, kind, c, types)
            support = sorted(set(pair.byq) | {i - 1 for i in pair.byq})
            matrices = {i: pair.present(i, p, a, e) for i in support}

            def h(z):
                W = {i: length_W(pair, A, z, p, a, e) for i, A in matrices.items()}
                Y = {
                    i: sum((e if x[0] else a) * (z + 1 - pair.g[x]) for x in xs)
                    for i, xs in pair.byq.items()
                }
                out = {
                    i: W.get(i, 0) + W.get(i - 1, 0) - Y.get(i - 1, 0) for i in pair.byq
                }
                assert all(v >= 0 for v in out.values())
                return out

            k = next(u for u in range(K, K + 3) if u % 3 == int(c[1]) % 3)
            z = k // 3
            h0, h1, h2 = h(z), h(z + 1), h(z + 2)
            assert all(h2[i] - 2 * h1[i] + h0[i] == 0 for i in h0)
            deltas.append({i: h1[i] - h0[i] for i in h0 if h1[i] != h0[i]})
            stats["mixed or single residue tests"] += 1
        assert deltas[0] == deltas[1] == deltas[2]
        stats["family increments"] += 1


def regular_pairs():
    edges = list(product(range(3), [3, 4]))
    for mask in range(64):
        small = [e for i, e in enumerate(edges) if mask & (1 << i)]
        yield Exterior(edges, small)
    for edge in ((3, 5), (5, 6)):
        for mask in [0, 1, 3, 7, 15, 31, 47, 55, 62, 63, 95, 110, 127]:
            full = edges + [edge]
            small = [e for i, e in enumerate(full) if mask & (1 << i)]
            yield Exterior(full, small)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without optimization to enable checks")
    stamp = monotonic()
    for n in [2, 4, 8]:
        check_relations(n, 2, lambda x, y: (x + y) % n)
    for n in [3, 9]:
        check_relations(n, 3, lambda x, y: (x + y) % n)
    for n in [4, 8]:
        check_relations(n, 2, lambda x, y: x ^ y)
    for cells in product(range(5), repeat=7):
        R, P, D, F, T, M = profile(cells)
        assert T >= 0
        assert 7 * P + 5 * (D - F) <= 8 * M
        stats["local endpoint patterns"] += 1
    types = audit_states()
    for E in chain(examples(), regular_pairs(), extras(30)):
        verify_periods(E, types)
        verify_periods(E, types, 3, 2, 1)
        stats["exterior pairs"] += 1
    print(stats, "seconds", round(monotonic() - stamp, 3))

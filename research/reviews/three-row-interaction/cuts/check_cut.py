#!/usr/bin/env python3
"""Independent audit of the uniform cutoff. Run with python3 -B check_cut.py.
No imports from any of the paper or previous verification directories.
"""

import argparse
import random
from collections import Counter, defaultdict
from itertools import combinations, product
from time import monotonic

if not __debug__:
    raise SystemExit("Assertions must be enabled.")

cases = ("A0", "A1", "A2", "B0", "B1", "B2", "C1", "C2", "C3")
masks = range(8)
checks = Counter()


def addvec(x, y, t=1):
    for i, a in y.items():
        r = x.get(i, 0) + t * a
        if r:
            x[i] = r
        elif i in x:
            del x[i]
    return x


def linear(M, x):
    y = {}
    for i, a in x.items():
        addvec(y, M[i], a)
    return y


def bit_subset(m, U):
    return m & U == m


def transpose(M):
    rows = defaultdict(dict)
    for j, col in M.items():
        for i, a in col.items():
            rows[i][j] = a
    return rows


class State:
    """The actual labelled old cells at one segment length."""

    def __init__(self, c, m):
        family, r = c[0], int(c[1])
        self.c, self.m, self.r = c, m, r
        L = self.L = int(r == 1)
        p = self.p = L + m
        self.dim, self.label, self.d = {}, {}, {}
        self.up, self.rt = {}, {}

        def cell(x, j, S, d=None, up=None, rt=None):
            assert x not in self.dim
            self.dim[x], self.label[x], self.d[x] = j, S, d or {}
            self.up[x] = {x: 1} if up is None else up
            self.rt[x] = {x: 1} if rt is None else rt

        def ordinary(k, i, j, S, d=None, up=None):
            cell((k, i), j, S, d, {(k, i + 1): 1} if up is None else up)

        if family == "C":
            self.z = m + int(r == 3)
            n = r + 3 * m
            colors = [[4, 1, 2], [1, 2, 4], [2, 4, 1]][r - 1]
            for i in range(n):
                cell(("v", i), 0, colors[i % 3], up={("v", i + 3): 1})
                if i > 0:
                    cell(
                        ("e", i),
                        1,
                        colors[(i - 1) % 3] | colors[i % 3],
                        {("v", i): 1, ("v", i - 1): -1},
                        {("e", i + 3): 1},
                    )
            cell(
                ("F", 0),
                1,
                7,
                {("v", 0): 1},
                {("F", 0): 1, ("e", 1): 1, ("e", 2): 1, ("e", 3): 1},
            )
        else:
            self.z = m + int(r != 0)
            start = L if family == "B" else 0
            for i in range(start, p + 1):
                ordinary("v", i, 0, 2 if (family == "A" and L == 1 and i == 0) else 0)
            for i in range(0 if r == 2 else 1, p + 1):
                ordinary("b", i, 1, 5 if family == "A" else 2, {("v", i): 1})
            for i in range(1, p + 1):
                ordinary("r", i, 2, 7, {("a", i): 1, ("b", i): -1, ("g", i): 1})
            if family == "A":
                for i in range(1, p + 1):
                    ordinary("a", i, 1, 3, {("v", i): 1, ("v", i - 1): -1})
                    ordinary("g", i, 1, 6, {("v", i - 1): 1})
                cell(
                    ("mu", 0), 1, 3, {("v", p): 1}, rt={("mu", 0): 1, ("a", p + 1): -1}
                )
                cell(("nu", 0), 1, 6, {("v", p): 1}, rt={("g", p + 1): 1})
            else:
                for i in range(L, p + 1):
                    ordinary(
                        "a",
                        i,
                        1,
                        1,
                        {("v", i): 1, ("v", i - 1): -1} if i > L else {("v", i): 1},
                        None if i > L else {("a", L): 1, ("a", L + 1): 1},
                    )
                for i in range(1, p + 2):
                    if L and i == 1:
                        ordinary("g", i, 1, 5, {}, {("g", 2): 1, ("a", 1): -1})
                    else:
                        ordinary("g", i, 1, 4, {("v", i - 1): 1})
                cell(
                    ("L", 0),
                    1,
                    6,
                    {("v", L): 1},
                    {("L", 0): 1, ("b", L + 1): 1, ("g", L + 1): -1},
                )
                cell(
                    ("R", 0),
                    1,
                    3,
                    {("v", p): 1},
                    rt={("b", p + 1): 1, ("a", p + 1): -1},
                )
                cell(
                    ("l", 0),
                    2,
                    7,
                    {("a", L): 1, ("L", 0): -1},
                    {("l", 0): 1, ("r", L + 1): 1},
                )
                cell(
                    ("t", 0),
                    2,
                    7,
                    {("g", p + 1): 1, ("R", 0): -1},
                    rt={("r", p + 1): 1},
                )
        for x, col in self.d.items():
            assert all(
                self.dim[y] == self.dim[x] - 1
                and bit_subset(self.label[y], self.label[x])
                for y in col
            )
            assert not linear(self.d, col)
            checks["raw cells"] += 1
        self.q = {U: Quotient(self, U) for U in masks}

    def check_extensions(self, nxt, nxt2):
        for x in self.d:
            assert linear(nxt.rt, self.up[x]) == linear(nxt.up, self.rt[x])
            for F in [self.up, self.rt]:
                assert all(
                    nxt.dim[y] == self.dim[x]
                    and bit_subset(nxt.label[y], self.label[x])
                    for y in F[x]
                )
                assert linear(nxt.d, F[x]) == linear(F, self.d[x])
                assert all(y in nxt2.d for y in linear(nxt.rt, self.up[x]))
                checks["raw chain map columns"] += 1
        for U, Q in self.q.items():
            Q.check_extension(nxt.q[U], self.up, 1)
            Q.check_extension(nxt.q[U], self.rt, 0)
            for W in masks:
                if bit_subset(U, W):
                    target = self.q[W]
                    for col in Q.removed:
                        assert not linear(target.pi, col)
                        checks["removed vectors under inclusions"] += 1


class Quotient:
    """Remove the indicated actual disks by integer pivot elimination.
    The free lists are *computed* as the nonpivot cells.
    """

    def __init__(self, X, U):
        self.X, self.mask = X, U
        family, L, p = X.c[0], X.L, X.p
        old = [x for x in X.d if bit_subset(X.label[x], U)]
        self.removed = []
        pivots = []

        def disk(top, x, y):
            assert all(t in old for t in top)
            bot = linear(X.d, top)
            assert all(t in old for t in bot)
            assert not linear(X.d, bot)
            self.removed.extend([top, bot])
            pivots.extend([x, y])

        if family == "A":
            if bit_subset(3, U):
                a = {("mu", 0): 1}
                for i in range(p, -1, -1):
                    if i < p:
                        a[("a", i + 1)] = -1
                    disk(dict(a), ("mu", 0) if i == p else ("a", i + 1), ("v", i))
            if U == 7:
                for i in range(1, p + 1):
                    disk({("r", i): 1}, ("r", i), ("b", i))
        elif family == "B":
            a, f, h = {}, {("L", 0): 1}, {("l", 0): 1}
            for i in range(L, p + 1):
                a[("a", i)] = 1
                if i > L:
                    f[("b", i)], f[("g", i)], h[("r", i)] = 1, -1, 1
                assert linear(X.d, a) == linear(X.d, f) == {("v", i): 1}
                assert linear(X.d, h) == addvec(dict(a), f, -1)
                if U & 1:
                    disk(dict(a), ("a", i), ("v", i))
                if U == 6:
                    disk(dict(f), ("L", 0) if i == L else ("b", i), ("v", i))
                if U == 7:
                    disk(
                        dict(h),
                        ("l", 0) if i == L else ("r", i),
                        ("L", 0) if i == L else ("b", i),
                    )
            if U == 7:
                disk({("t", 0): 1}, ("t", 0), ("R", 0))
                if L:
                    disk({("r", 1): 1}, ("r", 1), ("b", 1))
        else:
            if U == 7:
                disk({("F", 0): 1}, ("F", 0), ("v", 0))
            for x in old:
                if x[0] == "e":
                    disk({x: 1}, x, ("v", x[1]))
        assert len(set(pivots)) == len(pivots)
        pi = {x: {x: 1} for x in old}
        for col, pivot in zip(self.removed, pivots):
            x = linear(pi, col)
            unit = x.pop(pivot)
            assert abs(unit) == 1
            for y in pi.values():
                coeff = y.pop(pivot, 0)
                if coeff:
                    addvec(y, x, -coeff * unit)
            checks["integral disk pivots"] += 1
        for col in self.removed:
            assert not linear(pi, col)
        self.pi = pi
        surviving = sorted(
            set(old) - set(pivots),
            key=lambda x: ("v b g R nu".split().index(x[0]), x[1]),
        )
        assert len(surviving) + len(self.removed) == len(old)
        assert all(X.dim[x] in [0, 1] and pi[x] == {x: 1} for x in surviving)
        self.list = {j: [x for x in surviving if X.dim[x] == j] for j in (0, 1)}
        self.d = {x: linear(pi, X.d[x]) for x in surviving}
        for x in old:
            assert linear(pi, X.d[x]) == linear(self.d, pi[x])
        checks["old mask quotients"] += 1

    def check_extension(self, target, F, shift):
        for col in self.removed:
            assert not linear(target.pi, linear(F, col))
            checks["removed vectors under extensions"] += 1
        for h, src in self.list.items():
            for i, x in enumerate(src):
                assert linear(target.pi, F[x]) == {target.list[h][i + shift]: 1}
                checks["surviving vectors under extensions"] += 1


def infer_types(c, states):
    """Find the generator degree and the monomial for every reduced map."""
    deg = {}
    for U in masks:
        for h in (0, 1):
            lengths = [len(X.q[U].list[h]) for X in states]
            if any(lengths):
                b = states[-1].z + 1 - lengths[-1]
                assert b in (0, 1)
                assert lengths == [X.z + 1 - b for X in states]
                deg[(U, h)] = b
    maps = {}
    for U in masks:
        for h in (0, 1):
            dest = [(V, h) for V in masks if bit_subset(U, V)]
            if h:
                dest.append((U, 0))
            for V, j in dest:
                key = (U, h, V, j)
                hits = []
                for X in states:
                    src, target = X.q[U], X.q[V]
                    for i, x in enumerate(src.list[h]):
                        y = src.d[x] if j < h else target.pi[x]
                        checks["reduced inclusion or differential columns"] += 1
                        if y:
                            assert len(y) == 1
                            t, a = next(iter(y.items()))
                            assert a == 1
                            shift = target.list[j].index(t) - i
                            diff = deg[(U, h)] - deg[(V, j)]
                            assert (diff, shift) in ((0, 0), (1, 1), (1, 0))
                            hits.append(
                                {(0, 0): "1", (1, 1): "u", (1, 0): "v"}[diff, shift]
                            )
                        else:
                            hits.append("0")
                if hits:
                    assert len(set(hits)) == 1
                    if hits[0] != "0":
                        maps[key] = hits[0]
    return deg, maps


# Masks here always mean allowed rows.
expected = {
    "A0": ({"5>5"}, {"5>7"}),
    "A1": ({"0>2", "4>6"}, {"5>7"}),
    "A2": ({"6>7"}, {"5>7"}),
    "B0": ({"2>2"}, {"2>3", "2>6"}),
    "B1": ({"4>5", "4>6"}, {"2>3", "2>6"}),
    "B2": ({"4>6", "5>7"}, {"2>3", "2>6"}),
    "C1": ({"2>6"}, {"1>5"}),
    "C2": ({"4>5"}, {"4>6"}),
    "C3": ({"1>3"}, {"2>3"}),
}


def audit_states():
    types = {}
    for c in cases:
        states = [State(c, m) for m in range(8)]
        for i in range(len(states) - 2):
            states[i].check_extensions(states[i + 1], states[i + 2])
        deg, maps = types[c] = infer_types(c, states)
        changed = [
            (U, h, V, j, t)
            for (U, h, V, j), t in maps.items()
            if (U == V or U ^ V in (1, 2, 4)) and t != "1"
        ]
        got = tuple(
            {f"{U}>{V}" for U, h, V, j, t in changed if t == q} for q in ("u", "v")
        )
        assert got == expected[c], (c, got)
        print(
            c,
            "u",
            ",".join(sorted(got[0])),
            "v",
            ",".join(sorted(got[1])),
            "long",
            ",".join(f"{U}.{h}" for U, h in deg if not deg[U, h]),
            "short",
            ",".join(f"{U}.{h}" for U, h in deg if deg[U, h]),
        )
    return types


# Boundaries across a matching pair are computed using the inherited order of
# edges. Vertices 0,1,2 mean rows 1,2,4 and all others are exterior.
class Exterior:
    def __init__(self, edges, smaller, flip=False):
        assert set(smaller) <= set(edges)
        self.edges, self.smaller, self.flip = tuple(edges), frozenset(smaller), flip
        self.masks = {}
        self.small = set()

        def extend(sigma, vertices, start, small):
            U = 7 - (vertices & 7)
            self.masks[sigma] = ((U & 1) << 2) | (U & 2) | ((U & 4) >> 2) if flip else U
            if small:
                self.small.add(sigma)
            for i in range(start, len(edges)):
                a, b = edges[i]
                assert b >= 3 and a != b
                bits = (1 << a) | (1 << b)
                if not (bits & vertices):
                    extend(
                        sigma + (i,),
                        vertices | bits,
                        i + 1,
                        small and edges[i] in self.smaller,
                    )

        extend((), 0, 0, True)
        self.M = len(self.masks)
        self.N = Counter(self.masks.values())
        self.large = frozenset(self.masks)
        self.small = frozenset(self.small)
        self.rel = self.large - self.small
        self.delmap = {
            sig: tuple((sig[:i] + sig[i + 1 :], (-1) ** i) for i in range(len(sig)))
            for sig in self.large
        }
        self.sides = {
            "small": (self.small, frozenset()),
            "large": (self.large, frozenset()),
            "relative": (self.rel, frozenset()),
            "inclusion": (self.small, self.large),
            "projection": (self.large, self.rel),
            "connecting": (self.rel, self.small),
        }
        assert self.N[7] >= 1
        assert all(
            self.masks[x] == U or (self.masks[x] ^ U) in (1, 2, 4)
            for sig, U in self.masks.items()
            for x, s in self.delmap[sig]
        )

    def __repr__(self):
        return f"Exterior({self.edges!r},{sorted(self.smaller)!r},{self.flip!r})"


def compose(M, col):
    out = {}
    for (i, t), b in col.items():
        for (j, w), a in M[i].items():
            assert "1" in (w, t)
            pos = (j, t if w == "1" else w)
            v = out.get(pos, 0) + b * a
            if v:
                out[pos] = v
            elif pos in out:
                del out[pos]
    return out


class Pair:
    """Generate the source, target, and chain map, including all coefficients."""

    def __init__(self, E, kind, c, types, raw=None, chain_check=True):
        self.E, self.kind, self.c = E, kind, c
        self.sides = E.sides[kind]
        self.delta = kind == "connecting"
        self.common = self.sides[0] & self.sides[1]
        self.q, self.g = {}, {}
        self.d, self.f = {}, {}
        old = {}
        if raw is None:
            deg, arrows = types[c]
            cells = {
                U: [(h, h, b) for (V, h), b in deg.items() if U == V] for U in masks
            }
            for (U, h), b in deg.items():
                old[U, h] = (
                    {h - 1: arrows[U, h, U, h - 1]}
                    if (U, h, U, h - 1) in arrows
                    else {}
                )

            def deletion(U, h, V):
                t = arrows.get((U, h, V, h), "0")
                return t if t != "0" else None
        else:
            cells = {
                U: [(x, raw.dim[x], 0) for x in raw.d if bit_subset(raw.label[x], U)]
                for U in masks
            }

            def deletion(U, x, V):
                assert bit_subset(raw.label[x], V)
                return "1"

        for side, sigs in enumerate(self.sides):
            susp = int(side == 1 and self.delta)
            for sig in sigs:
                U = E.masks[sig]
                for x, h, b in cells[U]:
                    key = side, sig, x
                    self.g[key], self.q[key] = b, len(sig) + h + susp
                    d = self.d[key] = {}
                    f = self.f[key] = {}
                    if raw is None:
                        for y, t in old[U, x].items():
                            d[((side, sig, y), t)] = (-1) ** (susp + len(sig))
                    else:
                        for y, a in raw.d[x].items():
                            d[((side, sig, y), "1")] = a * (-1) ** (susp + len(sig))
                    if side == 0 and sig in self.common:
                        f[((1, sig, x), "1")] = 1
                    for tau, a in E.delmap[sig]:
                        V = E.masks[tau]
                        t = deletion(U, x, V)
                        if t:
                            if tau in sigs:
                                d[((side, tau, x), t)] = a * (-1) ** susp
                            elif side == 0 and self.delta:
                                assert tau in self.sides[1]
                                f[((1, tau, x), t)] = a
        byq = defaultdict(list)
        for key, i in self.q.items():
            byq[i].append(key)
            if chain_check:
                for M, s in ((self.d, 1), (self.f, 0)):
                    for y, t in M[key]:
                        assert (
                            self.q[y] == i - s and self.g[y] + (t != "1") == self.g[key]
                        )
                assert not compose(self.d, self.d[key])
                assert compose(self.d, self.f[key]) == compose(self.f, self.d[key])
                checks["chain and map identities"] += 1
        self.byq = byq

    def present(self, i, p=2, a=2, e=3, omit=True):
        """Return rows and columns of a single chain group modulo boundaries."""
        rows = {x: self.g[x] for x in self.byq[i]}
        cols = {}
        for x in self.byq[i + 1]:
            if omit and x[0] == 1 and x[1] in self.common:
                # Check the identity used to remove this column, with signs.
                s = (0, x[1], x[2])
                assert self.f[s] == {(x, "1"): 1}
                assert self.d[x] == compose(self.f, self.d[s])
                checks["redundant common boundaries"] += 1
                continue
            cols["B", x] = self.d[x]
        for x in rows:
            z = {(x, "1"): p ** (a if x[0] == 0 else e)}
            if x[0] == 0:
                addvec(z, self.f[x], -1)
            cols["C", x] = z
        if omit and self.common:
            # Use the mixed unit on the target generator as an actual pivot.
            sub = {}
            for x in self.byq[i]:
                if x[0] == 0 and x[1] in self.common:
                    y = (1, x[1], x[2])
                    assert cols.pop(("C", x)) == {(x, "1"): p**a, (y, "1"): -1}
                    assert rows.pop(y) == rows[x]
                    sub[y] = x
                    checks["common target pivots"] += 1
            for j, col in list(cols.items()):
                if any(y in sub for y, t in col):
                    r = {}
                    for (y, t), k in col.items():
                        if y in sub:
                            y, k = sub[y], k * p**a
                        r[y, t] = r.get((y, t), 0) + k
                    cols[j] = {pos: a for pos, a in r.items() if a}
        return rows, cols


def audit_support(pair, i, rows, cols):
    """Certify the two block counts on the actual matrix, after pivots."""
    E, c, g = pair.E, pair.c, pair.g
    N = E.N

    def mask(x):
        return E.masks[x[1]]

    # A row count is per matching. A changing column count is per
    # matching *and* old degree, including the suspended side.
    assert len(rows) == len({x[1] for x in rows})
    changing = set()
    A, D = {}, {}
    U, V = defaultdict(set), defaultdict(set)
    for j, col in cols.items():
        tag, x = j
        s, h = mask(x), x[2]
        if g[x] == 0:
            A[j] = set()
        else:
            D[j] = set()
        change = False
        for (y, t), a in col.items():
            assert a and y in rows and rows[y] + (t != "1") == g[x]
            r, l = mask(y), y[2]
            assert s == r or (bit_subset(s, r) and (s ^ r) in (1, 2, 4) and l == h)
            assert h == l or (s == r and h == l + 1 and y[1] == x[1])
            if (s, h) != (r, l):
                change = True
            if t != "1":
                assert f"{s}>{r}" in expected[c][t == "v"]
                (U if t == "u" else V)[j].add(y)
            else:
                (A if g[x] == 0 else D)[j].add(y)
        if change:
            assert (x[1], h) not in changing
            changing.add((x[1], h))
        if tag == "C" and not pair.delta:
            assert not change
    checks["symbolic matrix entries"] += sum(len(col) for col in cols.values())
    # Use actual sets of nonzero columns and rows, independently for u and v.
    ru = set().union(*U.values())
    rv = set().union(*V.values())
    for block in (U, V):
        assert len(block) == len({x[1] for tag, x in block})
    dI = min(len(ru), len(rv), len(U), len(V))
    dJplus = None

    def Ibound(part, bridge, shared=None):
        nonlocal dI
        ignore = {y for y in rows if g[y] == 0 and mask(y) == shared}
        assert not ignore or len(ignore) <= N[shared]
        a = {y for y in rows if g[y] == 0 and mask(y) in part} - ignore
        b = {y for y in rows if g[y] == 0} - ignore - a
        assert ((ru - ignore) <= a and (rv - ignore) <= b) or (
            (ru - ignore) <= b and (rv - ignore) <= a
        )
        cross = [j for j, L in A.items() if L & a and L & b]
        if bridge is None:
            assert not cross
        else:
            assert all(mask(x) == bridge for tag, x in cross)
            assert len({x[1] for tag, x in cross}) == len(cross) <= N[bridge]
        dI = min(dI, len(ignore) + len(cross))
        checks["row partitions"] += 1
        checks["constant crossing columns"] += len(cross)
        if cross:
            checks[f"nonempty I partition {c} {bridge}"] += 1

    def Jbound(part, bridge, extra=None):
        nonlocal dJplus
        rem = {j for j in D if mask(j[1]) == extra}
        if extra is not None:
            assert len({x[1] for tag, x in rem}) == len(rem) <= N[extra]
        a = {j for j in D if mask(j[1]) in part} - rem
        b = set(D) - rem - a
        assert ((set(U) - rem) <= a and (set(V) - rem) <= b) or (
            (set(U) - rem) <= b and (set(V) - rem) <= a
        )
        shared = set().union(*(D[j] for j in a)) & set().union(*(D[j] for j in b))
        if bridge is None:
            assert not shared
        else:
            assert all(mask(y) == bridge for y in shared)
            assert len(shared) <= N[bridge]
        k = 1 + len(rem) + len(shared)
        dJplus = k if dJplus is None else min(dJplus, k)
        checks["column partitions"] += 1
        checks["shared constant rows"] += len(shared)
        if shared:
            checks[f"nonempty J partition {c} {bridge}"] += 1

    if c[0] in "AB":
        if c == "A0":
            Ibound({7}, 6)
            assert dI <= min(N[5], N[7], N[6])
        elif c == "B0":
            Ibound({2}, 0)
            assert dI <= min(N[2], N[3] + N[6], N[0])
        else:
            elems = (
                {mask(x) for tag, x in U},
                {mask(x) for tag, x in V},
                {mask(y) for y in ru | rv},
            )
            assert sum(map(len, elems)) == len(set().union(*elems))
            assert dI <= min(sum(N[r] for r in cls) for cls in elems)
        assert 3 * dI <= E.M
        return dI
    if c == "C1":
        Ibound({6}, 4)
        Jbound({2}, 3)
        budget = [N[1], N[2], 1 + N[3], N[4], N[5], N[6]]
    elif c == "C2":
        Ibound({6}, 2)
        Ibound({5}, 1)
        Ibound({6, 2}, None, 3)
        budget = [N[1], N[2], N[3], N[4], N[5], N[6]]
    else:
        Jbound({2, 6}, 6)
        Jbound({1, 5}, 5)
        Jbound({2, 6}, None, 4)
        budget = [N[1], N[2], N[3], 1 + N[4], 1 + N[5], 1 + N[6]]
    s = dI if dJplus is None else min(dI, dJplus)
    assert s <= min(budget)
    assert 6 * s <= sum(budget) <= E.M + {"C1": 0, "C2": -1, "C3": 2}[c]
    return s


def examples():
    def e(edges, small):
        return Exterior(edges, [edges[j] for j in small])

    yield e([], [])
    yield e([(0, 3), (1, 3), (2, 3)], (1,))
    yield e([(0, 3), (1, 4), (2, 5)], ())
    yield e([(0, 3), (1, 4), (2, 5), (3, 6), (4, 5)], (0, 2, 4))
    yield e([(2, 3), (2, 4), (2, 5), (4, 5)], (0, 1, 2, 3))
    yield e([(0, 3), (1, 4), (2, 5), (3, 4), (4, 5), (5, 6)], (1, 3, 4, 5))
    yield e([(0, 3), (1, 4), (2, 5), (3, 6), (4, 6), (5, 6)], (0, 1, 2, 3))
    yield e([(i, j) for i in range(3) for j in range(3, 5)], (0, 2, 4))
    yield e(
        [(i, j) for i in range(3) for j in range(3, 6)] + [(3, 4), (4, 5), (3, 5)],
        (0, 1, 5, 7, 9, 10),
    )
    yield e(
        [(0, 3), (1, 4), (2, 5), (0, 6), (1, 6), (2, 6), (5, 7), (4, 7), (3, 7)],
        (0, 1, 2, 6, 7, 8),
    )


def exhaustive():
    edges = [(i, j) for i in range(3) for j in range(3, 5)] + [(3, 4)]
    for choice in product(range(3), repeat=len(edges)):
        yield Exterior(
            [e for e, v in zip(edges, choice) if v],
            [e for e, v in zip(edges, choice) if v == 2],
        )


def extras(count):
    rng = random.Random(2718281828)
    for nr in range(count):
        size = rng.randrange(3, 6)
        ext = list(range(3, size + 3))
        edges = list(product(range(3), ext)) + list(combinations(ext, 2))
        rng.shuffle(edges)
        edges = edges[: rng.randrange(4, min(14, len(edges)) + 1)]
        yield Exterior(edges, [x for x in edges if rng.randrange(2)], bool(nr % 2))


def audit_counts(types, fixtures, mode):
    begin = monotonic()
    max_M = 0
    for E in fixtures:
        max_M = max(max_M, E.M)
        checks["exterior pairs"] += 1
        for c, kind in product(cases, E.sides):
            pair = Pair(E, kind, c, types)
            for i in sorted(set(pair.byq) | {j - 1 for j in pair.byq}):
                rows, cols = pair.present(i)
                s = audit_support(pair, i, rows, cols)
                checks[f"matrices {kind}"] += 1
                if s:
                    checks[f"positive count bound {c}"] += 1
    print(mode, "max M", max_M, "seconds", round(monotonic() - begin, 3), flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--quick", action="store_true")
    args = parser.parse_args()
    types = audit_states()
    audit_counts(types, examples(), "hand-chosen pairs")
    if not args.quick:
        audit_counts(types, exhaustive(), "all 2-exterior-vertex pairs")
        audit_counts(types, extras(240), "random larger pairs")
    for what, count in sorted(checks.items()):
        print(what, count)

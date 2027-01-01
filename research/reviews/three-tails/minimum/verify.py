#!/usr/bin/env python3
"""Independent checks for small fixed tails. Run with Python 3.9+, without -O.

No third-party packages, paper code, stored matrices, data files, or network.
Two unrelated grid constructions are used. One builds the grid itself,
column by column, cancelling only unit pairs of equal row mask. The other
builds the displayed terminal complexes and checks individual attachments.
"""

from collections import Counter, defaultdict
from itertools import combinations, permutations
from functools import lru_cache

assert __debug__


# --- Integer linear algebra; vectors are sparse column dictionaries. ---


def addto(u, v, c=1):
    if c:
        for x, a in v.items():
            b = u.get(x, 0) + c * a
            if b:
                u[x] = b
            elif x in u:
                del u[x]
    return u


def lin(*terms):
    u = {}
    for c, v in terms:
        addto(u, v, c)
    return u


def sub(u, v):
    return addto(dict(u), v, -1)


def unit(x):
    return {x: 1}


def combine(columns, vec):
    result = {}
    for x, a in vec.items():
        addto(result, columns[x], a)
    return result


def rank_and_minor(M):
    """Fraction-free elimination. The last nonzero pivot is a maximal minor."""
    A = [row[:] for row in M]
    m, n = len(A), len(A[0])
    rank, prev = 0, 1
    for p in range(min(m, n)):
        item = next(((i, j) for i in range(p, m) for j in range(p, n) if A[i][j]), None)
        if item is None:
            break
        i, j = item
        A[p], A[i] = A[i], A[p]
        if j != p:
            for row in A:
                row[p], row[j] = row[j], row[p]
        a = A[p][p]
        for i in range(p + 1, m):
            b = A[i][p]
            if a == prev and b == 0:
                continue
            for j in range(p + 1, n):
                v = a * A[i][j] - b * A[p][j]
                assert v % prev == 0
                A[i][j] = v // prev
            A[i][p] = 0
        prev = a
        rank += 1
    return rank, abs(prev)


def smith_dense(columns):
    """Exact integer Smith invariants without unbounded intermediate growth.

    Compute rank r and a nonzero maximal minor M by Bareiss elimination.
    Every nonzero invariant divides M. Diagonalize modulo M by elementary
    operations. Each diagonal p means gcd(p,M), and modular zeros give M
    up to rank r. We require each pivot p to divide the remaining entries
    before reducing the remaining block, so gcd(p,M) divides every later
    entry, including after any further reductions modulo M.
    """
    from math import gcd

    if not columns:
        return []
    keys = list(dict.fromkeys(k for c in columns for k in c))
    if not keys:
        return []
    A = [[c.get(k, 0) for c in columns] for k in keys]
    m, n = len(A), len(columns)
    rank, mod = rank_and_minor(A)
    if mod == 1:
        return [1] * rank
    A = [[x % mod for x in row] for row in A]
    out = []
    for p in range(rank):
        item = next(((i, j) for i in range(p, m) for j in range(p, n) if A[i][j]), None)
        if item is None:
            break
        i, j = item
        A[p], A[i] = A[i], A[p]
        if j != p:
            for row in A:
                row[p], row[j] = row[j], row[p]
        while True:
            i = next((i for i in range(p + 1, m) if A[i][p]), None)
            if i is not None:
                q = A[i][p] // A[p][p]
                if q:
                    A[i][p:] = [(a - q * b) % mod for a, b in zip(A[i][p:], A[p][p:])]
                if A[i][p]:
                    A[p], A[i] = A[i], A[p]
                continue
            # The pivot column is now clear. A column reduction changes
            # only the entry in its pivot row, unless the columns swap.
            j = next((j for j in range(p + 1, n) if A[p][j]), None)
            if j is not None:
                A[p][j] %= A[p][p]
                if A[p][j]:
                    for row in A:
                        row[p], row[j] = row[j], row[p]
                continue
            i = (
                None
                if A[p][p] == 1
                else next(
                    (
                        i
                        for i in range(p + 1, m)
                        if any(x % A[p][p] for x in A[i][p + 1 :])
                    ),
                    None,
                )
            )
            if i is None:
                break
            # Inject one offending row and strictly decrease the pivot.
            A[p][p + 1 :] = A[i][p + 1 :]
        out.append(gcd(A[p][p], mod))
    out.extend([mod] * (rank - len(out)))
    assert all(b % a == 0 for a, b in zip(out, out[1:]))
    return out


def smith(columns):
    """Return rank and nonunit invariant factors, by exact integral pivots."""
    pending = sorted(columns, key=len)
    base, order = {}, {}
    while True:
        before = len(base)
        again = []
        for original in pending:
            if not original:
                continue
            c = dict(original)
            while c:
                # Earliest-first avoids repeated reductions along long paths.
                r = min((r for r in c if r in base), key=order.get, default=None)
                if r is None:
                    break
                addto(c, base[r], -c[r])
            if not c:
                continue
            r = next((r for r, a in c.items() if abs(a) == 1), None)
            if r is None:
                again.append(c)
            else:
                if c[r] == -1:
                    c = {i: -a for i, a in c.items()}
                order[r] = len(base)
                base[r] = c
        if not again:
            return len(base), ()
        if before == len(base):
            diag = smith_dense(again)
            return len(base) + len(diag), tuple(a for a in diag if a > 1)
        pending = again


def smith_smoke_test():
    # Compare with determinantal divisors in tiny rectangular matrices.
    from math import gcd
    from random import Random

    rng = Random(737150)
    for _ in range(200):
        m, n = (rng.randrange(1, 6) for _ in range(2))
        A = [[rng.randrange(-4, 5) for j in range(n)] for i in range(m)]
        cols = [{i: A[i][j] for i in range(m) if A[i][j]} for j in range(n)]

        def det(rows, cols):
            if not rows:
                return 1
            return sum(
                (-1) ** j * A[rows[0]][c] * det(rows[1:], cols[:j] + cols[j + 1 :])
                for j, c in enumerate(cols)
            )

        prev = 1
        expected = []
        for r in range(1, min(m, n) + 1):
            g = 0
            for I in combinations(range(m), r):
                for J in combinations(range(n), r):
                    g = gcd(g, det(I, J))
            if not g:
                break
            expected.append(g // prev)
            prev = g
        assert smith_dense(cols) == expected
        assert smith(cols) == (len(expected), tuple(x for x in expected if x > 1))
    print("Smith implementation matched determinantal divisors on 200 test matrices.")


# --- Labelled chain complexes, generated independently from incidence. ---


class State:
    def __init__(self, kind, k=0):
        self.kind, self.k = kind, k
        self.d, self.deg, self.mask = {}, {}, {}
        self.fill, self.w, self.dual = {}, {}, {}

    def cell(self, z, degree, mask, diff=None):
        assert z not in self.d
        self.deg[z], self.mask[z] = degree, mask
        self.d[z] = dict(diff or {})

    def check(self):
        for z, col in self.d.items():
            assert not combine(self.d, col), (self.kind, self.k, z)
            for y, a in col.items():
                assert a and self.deg[y] + 1 == self.deg[z]
                assert (self.mask[y] & ~self.mask[z]) == 0
        for z, t in self.fill.items():
            assert combine(self.d, t) == unit(z)
        for j, w in self.w.items():
            assert not combine(self.d, w)
            for i, lam in self.dual.items():
                assert dot(lam, w) == int(i == j)
        for lam in self.dual.values():
            assert all(not dot(lam, col) for col in self.d.values())

    def __repr__(self):
        return self.kind + (
            str(self.k) if self.kind in ("A", "B", "C", "J", "raw") else ""
        )


def dot(f, x):
    return sum(f.get(i, 0) * a for i, a in x.items())


def reduce_equal_masks(W):
    """Cancel x -> +/- y whenever the two masks agree.

    Only integral cancellations respecting every row restriction are used.
    No state recognition, transition rules, or predicted ranks occur here.
    """
    d = W.d
    inverse = {z: set() for z in d}
    for x, col in d.items():
        for y in col:
            inverse[y].add(x)
    candidates = sorted(d, key=lambda x: -len(d[x]))
    while candidates:
        x = candidates.pop()
        if x not in d:
            continue
        y = next(
            (y for y, a in d[x].items() if abs(a) == 1 and W.mask[x] == W.mask[y]), None
        )
        if y is None:
            continue
        a = d[x][y]
        for z in sorted(inverse[y] - {x}):
            c = d[z]
            for t in c:
                inverse[t].remove(z)
            addto(c, d[x], -a * c[y])
            assert y not in c
            for t in c:
                inverse[t].add(z)
            candidates.append(z)
        for z in inverse[x]:
            del d[z][x]
        for z in (x, y):
            for t in d[z]:
                inverse[t].remove(z)
            del d[z], inverse[z], W.deg[z], W.mask[z]
    W.check()
    assert all(
        W.mask[x] != W.mask[y] or abs(a) != 1
        for x, col in d.items()
        for y, a in col.items()
    )
    return W


def extend_grid(old):
    """One new column. Bits 1,2,4 are horizontals; 3 and 6 are verticals."""
    new = State("raw", old.k + 1)
    cells = {}
    for size in range(4):
        for edges in combinations((1, 2, 4, 3, 6), size):
            if any(a & b for a, b in combinations(edges, 2)):
                continue
            incoming = sum(e for e in edges if e in (1, 2, 4))
            for z in old.d:
                if incoming & old.mask[z]:
                    continue
                i = cells[edges, z] = len(cells)
                new.cell(i, old.deg[z] + size, sum(edges))
    for (edges, z), i in cells.items():
        for j in range(len(edges)):
            new.d[i][cells[edges[:j] + edges[j + 1 :], z]] = (-1) ** j
        for y, a in old.d[z].items():
            new.d[i][cells[edges, y]] = (-1) ** len(edges) * a
    new.check()
    return reduce_equal_masks(new)


# --- Exterior construction by direct enumeration of graph matchings. ---

TAILS = {
    "P": (3, ((0, 2), (1, 2))),
    "K": (3, ((0, 2), (1, 2), (0, 1))),
    "Q": (4, ((1, 3), (1, 2), (0, 3), (0, 2))),
    "N1": (1, ()),
    "N2": (2, ()),
    "N3": (3, ()),
}


@lru_cache(None)
def matchings(tail):
    n, edges = TAILS[tail]
    masks = [((1 << r), 1 << c) for r in range(3) for c in range(n)]
    masks.extend((0, (1 << a) + (1 << b)) for a, b in edges)
    out = []
    for size in range((n + 3) // 2 + 1):
        for placed in combinations(range(len(masks)), size):
            if any(
                masks[i][0] & masks[j][0] or masks[i][1] & masks[j][1]
                for i, j in combinations(placed, 2)
            ):
                continue
            mask = sum(masks[i][0] for i in placed)
            support = sum(1 << i for i in placed if i < 3 * n)
            out.append((placed, mask, support))
    return out


def board(*indices):
    return sum(1 << j for j in set(indices))


class Complex:
    def __init__(self, W, tail):
        self.W, self.tail = W, tail
        self.n = TAILS[tail][0]
        self.full = (1 << (3 * self.n)) - 1
        self.d, self.need, self.cell = [], [], []
        self.index = {}
        self.degree = defaultdict(list)
        self.byneed = defaultdict(list)
        for edges, blocked, req in matchings(tail):
            for z in W.d:
                if W.mask[z] & blocked:
                    continue
                key = (edges, z)
                k = self.index[key] = len(self.cell)
                self.cell.append(key)
                self.need.append(req)
                self.degree[W.deg[z] + len(edges)].append(k)
                self.byneed[req].append(k)
        for edges, z in self.cell:
            col = {
                self.index[edges, t]: (-1) ** len(edges) * a for t, a in W.d[z].items()
            }
            for j in range(len(edges)):
                col[self.index[edges[:j] + edges[j + 1 :], z]] = (-1) ** j
            self.d.append(col)
        for i, col in enumerate(self.d):
            assert not combine(self.d, col)
            assert all(self.need[k] & ~self.need[i] == 0 for k in col)
        self.maxdeg = max(self.degree)

    def vec(self, edges, t):
        if not isinstance(t, dict):
            t = unit(t)
        sign = (-1) ** sum(a > b for a, b in combinations(edges, 2))
        ordered = tuple(sorted(edges))
        return {self.index[ordered, z]: sign * a for z, a in t.items()}

    def left(self, e, v):
        out = {}
        for i, a in v.items():
            edges, t = self.cell[i]
            addto(out, self.vec((e,) + edges, t), a)
        return out

    def diff(self, v):
        return combine(self.d, v)

    def sub(self, F):
        # A tuple denotes the union of the specified subcomplexes.
        if isinstance(F, tuple):
            ok = lambda b: any(b & ~a == 0 for a in F)
        else:
            ok = lambda b: b & ~F == 0
        return [
            [i for i in self.degree[k] if ok(self.need[i])]
            for k in range(self.maxdeg + 1)
        ] + [[]]

    def check_chain(self, F, v, cycle=True):
        assert all(self.need[i] & ~F == 0 for i in v)
        if cycle:
            assert not self.diff(v)

    def mats(self, C, k):
        return [self.d[i] for i in C[k]]

    def profile(self, C):
        stats = [smith(self.mats(C, k)) for k in range(len(C))]
        ans = {}
        for k in range(self.maxdeg + 1):
            free = len(C[k]) - stats[k][0] - stats[k + 1][0]
            torsion = stats[k + 1][1]
            assert free >= 0
            if free or torsion:
                ans[k] = (free, torsion)
        return ans, stats

    def image_check(self, C, old, stats, oldstats, k):
        """Ranks and torsion of image and quotient when the source is free.

        The cokernel of [d_{k+1}, C_old,k] has torsion equal to that
        of H_k(target) / im H_k(old), since the remaining summand is free.
        """
        with_old = smith(self.mats(C, k + 1) + [unit(i) for i in old[k]])
        image_rank = with_old[0] - stats[k + 1][0] - oldstats[k][0]
        return image_rank, with_old[1]


def raw_grid_tests(stop=8):
    W = State("raw")
    W.cell(0, 0, 7)
    print("Direct grid without terminal-state identification.")
    print("Extra partial-board grid checks in lengths 7 and higher:", SAMPLE)
    # Endpoints 0,1 are leaves and 2 is the centre.
    f1, g, h1, f2, h2 = 0, 5, 7, 1, 6
    branches = (board(f1, g, h1), board(f2, g, h2))
    for n in range(1, stop + 1):
        W = extend_grid(W)
        J = Complex(W, "P")
        P0 = J.sub(0)
        oldprof, olds = J.profile(P0)
        assert all(not t for _, t in oldprof.values())
        for B in (0, board(g), *branches, J.full, branches):
            X = J.sub(B)
            pp, stats = J.profile(X)
            if B == J.full:
                assert {k - 1: a for k, a in pp.items()} == by_paths(n, B, "P")
            for k, (d, _) in oldprof.items():
                ir, qt = J.image_check(X, P0, stats, olds, k)
                if B == J.full and k == n + 1:
                    full_loss = d - ir
                if B == branches and k == n + 1:
                    fork_loss = d - ir
                if n <= 7 or B in (0, board(g), *branches):
                    assert ir == d and qt == stats[k + 1][1], (n, k, B, ir, d, qt)
                elif k == n + 1:
                    assert ir < d, (n, k, B)
        K = Complex(W, "K")
        K0, KK = K.sub(0), K.sub(K.full)
        oldkp, ko = K.profile(K0)
        kp, ks = K.profile(KK)
        for k, (d, _) in oldkp.items():
            ir, qt = K.image_check(KK, K0, ks, ko, k)
            assert not qt
            if n <= 7:
                assert ir == d
        torsion = {k - 1: t for k, (_, t) in kp.items() if t}
        expected = {n: (3,) * torsion_coeffs(n, 0, 4)} if n >= 8 else {}
        assert torsion == expected, (n, torsion, expected)
        actual = {k - 1: a for k, a in kp.items()}
        assert actual == by_paths(n, 511, "K"), (n, actual, by_paths(n, 511, "K"))
        if n >= 7:
            # One representative per attainable (triple, double-centre) count.
            for F in SAMPLE:
                for J0 in (J, K):
                    C = J0.sub(F)
                    profile, st = J0.profile(C)
                    observed = {k - 1: a for k, a in profile.items()}
                    predicted = by_paths(n, F, J0.tail)
                    assert observed == predicted, (J0.tail, n, F, observed, predicted)
                    X0, stats0 = (P0, olds) if J0.tail == "P" else (K0, ko)
                    ir, qt = J0.image_check(C, X0, st, stats0, n + 1)
                    assert not qt
                    src = (oldprof if J0.tail == "P" else oldkp)[n + 1][0]
                    cutoff = centres(F)[2] if J0.tail == "P" else counts(F)[1]
                    assert (ir == src) == (n <= 7 or not cutoff)
        print(
            "  length",
            n,
            "reduced cells",
            len(W.d),
            "P3 source rank",
            oldprof[n + 1][0],
            "full/fork losses",
            full_loss,
            fork_loss,
            "K3 full (simplicial degrees)",
            {k - 1: a for k, a in kp.items()},
            flush=True,
        )


# --- Independent terminal model from the defining labelled differential. ---


def terminal(kind, k=0):
    W = State(kind, k)
    add = W.cell
    if kind in ("A", "B"):
        r = k % 3
        p = (2 * k + 1) // 3
        l = int(r == 1)
        I = range(int(r != 2), p + 1)
        W.p, W.l, W.I = p, l, I
        W.a, W.g = {}, {}
        for i in range(l if kind == "B" else 0, p + 1):
            add(f"v{i}", 0, 2 if i == 0 and l else 0)
        for i in range(l if kind == "B" else 1, p + 1):
            diff = unit(f"v{i}")
            if f"v{i - 1}" in W.d:
                diff[f"v{i - 1}"] = -1
            add(f"a{i}", 1, 3 if kind == "A" else 1, diff)
        for i in I:
            add(f"b{i}", 1, 5 if kind == "A" else 2, unit(f"v{i}"))
        for i in range(1, p + 1 + int(kind == "B")):
            z = f"v{i - 1}"
            add(
                f"g{i}",
                1,
                6 if kind == "A" else (4 if z in W.d else 5),
                unit(z) if z in W.d else {},
            )
        if kind == "A":
            add("mu", 1, 3, unit(f"v{p}"))
            add("nu", 1, 6, unit(f"v{p}"))
            for i in range(p + 1):
                t = unit("mu")
                for j in range(i + 1, p + 1):
                    t[f"a{j}"] = -1
                W.a[i] = t
                W.g[i] = unit("nu" if i == p else f"g{i + 1}")
        else:
            add("L", 1, 6, unit(f"v{l}"))
            add("R", 1, 3, unit(f"v{p}"))
            add("rL", 2, 7, {f"a{l}": 1, "L": -1})
            add("rR", 2, 7, {f"g{p + 1}": 1, "R": -1})
            for i in range(p + 1):
                W.a[i] = {f"a{j}": 1 for j in range(l, i + 1)}
                W.g[i] = unit(f"g{i + 1}")
        for i in range(1, p + 1):
            add(f"r{i}", 2, 7, {f"a{i}": 1, f"b{i}": -1, f"g{i}": 1})
        for i in range(p + 1):
            if f"v{i}" in W.d:
                W.fill[f"v{i}"] = W.a[i]
            W.w[i] = sub(W.g[i], W.a[i])
            lam = dict(W.g[i])
            if i < p:
                lam[f"b{i + 1}"] = 1
            elif kind == "B":
                lam["R"] = 1
            W.dual[i] = lam
        if 0 in I:
            W.w[-1] = sub(unit("b0"), W.a[0])
            W.dual[-1] = unit("b0")
    elif kind in ("D", "G"):
        add("x", 0, 0)
        for bit in (4, 3) if kind == "D" else (1, 2, 6):
            add(f"e{bit}", 1, bit, unit("x"))
        if kind == "G":
            add("top", 2, 7, {"e1": 1, "e6": -1})
            W.w[0] = {"e1": 1, "e2": -1}
            W.dual[0] = {"e2": -1}
            W.fill["x"] = unit("e1")
        else:
            add("top", 2, 7, {"e4": 1, "e3": -1})
            W.fill["x"] = unit("e4")
    elif kind == "E":
        add("x", 0, 5)
        add("y", 0, 6)
        add("t", 1, 7, {"y": 1, "x": -1})
        W.w[0] = unit("x")
        W.dual[0] = {"x": 1, "y": 1}
    elif kind == "J":
        add("x", 0, k)
        W.w[0] = unit("x")
        W.dual[0] = unit("x")
    elif kind == "C":
        if k == 0:
            add("v0", 0, 3)
        else:
            for i in range(k):
                add(f"v{i}", 0, 1 << ((i + k + 1) % 3))
                if i:
                    add(
                        f"p{i}",
                        1,
                        W.mask[f"v{i - 1}"] | W.mask[f"v{i}"],
                        {f"v{i}": 1, f"v{i - 1}": -1},
                    )
        add("cap", 1, 7, unit("v0"))
        for i in range(max(k, 1)):
            W.fill[f"v{i}"] = dict({"cap": 1}, **{f"p{j}": 1 for j in range(1, i + 1)})
    else:
        raise ValueError(kind)
    W.q = 0 if kind in ("J", "E") else 1
    W.check()
    return W


def terminals():
    return (
        [terminal("J", i) for i in (3, 6, 7)]
        + [terminal(c) for c in "DEG"]
        + [
            terminal(c, i)
            for c, top in (("A", 7), ("B", 9), ("C", 6))
            for i in range(top + 1)
        ]
    )


def Hasse(width):
    for F in range(1 << width):
        for bit in range(width):
            if not (F >> bit) & 1:
                yield F, F | (1 << bit)


TRIPLES = tuple(
    tuple(3 * i + c for i, c in enumerate(p)) for p in permutations(range(3))
)
TBOARDS = tuple(board(*T) for T in TRIPLES)
ROWS = (1, 2, 4)
COMPANION = (10, 9, 11)  # x->b, y->a, z->c


def q(e):
    return COMPANION[e % 3]


def PAIRS(T):
    f, g, h = T
    return ((1, g, h, 1), (2, f, h, -1), (4, f, g, 1))


@lru_cache(None)
def counts(F):
    N = Counter(
        i for T in TRIPLES for i, f, h, sgn in PAIRS(T) if board(f, h) & ~F == 0
    )
    return N, sum(b & ~F == 0 for b in TBOARDS)


def b_image(s, t):
    assert t in (0, 1, 2, 3, 4, 6)
    if not s or not t:
        return 2 * (s + 1), ()
    if t == 1:
        return s + 2, ()
    if t == 2:
        return 2, ()
    if s == 1 and t == 3:
        return 1, ()
    return 0, (3,)


def k_prediction(W, F):
    """Predicted homology, image and relative rank. Not used to build matrices."""
    N, t = counts(F)
    old, tor = 2 * len(W.w), ()
    extra = h3 = 0
    if W.kind == "A":
        extra = (N[1] + N[4] - t) * (W.p + 1 - W.l) + N[2] * (W.p + 1)
    elif W.kind == "D":
        extra = N[1] + N[2] - t
    elif W.kind == "C":
        extra = sum(N[W.mask[f"v{i}"]] for i in range(W.k))
    elif W.kind == "G":
        extra = N[4] - t
    elif W.kind == "B":
        s = len(W.I)
        old, tor = b_image(s, t)
        extra = (N[2] - t) if W.k % 3 == 0 else 0
        h3 = t * s - 2 * (s + 1) + old
    ans = {}
    if old + extra or tor:
        ans[W.q + 1] = (old + extra, tor)
    if h3:
        ans[3] = (h3, ())
    return ans, old, extra


def single_filling(W, z, i):
    if W.kind == "B":
        j = int(z[1:])
        if i == 1:
            return W.a[j]
        if i == 2 and j in W.I:
            return unit(f"b{j}")
        if i == 4:
            return W.g[j]
    if W.kind == "G" and i in (1, 2):
        return unit(f"e{i}")
    if W.kind == "D" and i == 4:
        return unit("e4")
    return None


def old_tensor(J):
    n = J.n * 3
    pairs = ((n, n + 1), (n + 1, n + 2)) if J.tail == "K" else ((n, n + 1),)
    return [
        sub(J.vec((x,), w), J.vec((y,), w)) for w in J.W.w.values() for x, y in pairs
    ]


def section_data(K):
    """Verify exact lifts and completed-triple identities, before homology.

    Each pair is in just one maximal triple. 'vanish' is nonzero when
    this particular pair is the redundant one after a triple appears.
    """
    W = K.W
    V = K.vec
    data = {}
    boundaries = {}
    for T in TRIPLES:
        Tmask = board(*T)
        for z, anchor in W.fill.items():

            def pair_cycle(f, h, t):
                return lin(
                    (1, V((f, h), z)),
                    (1, V((q(f), f), z)),
                    (-1, V((q(h), h), z)),
                    (1, V((q(h),), t)),
                    (-1, V((q(f),), t)),
                )

            free = []
            correction = {}
            chain = V(T, z) if W.mask[z] == 0 else {}
            for i, f, h, eps in PAIRS(T):
                if W.mask[z] & ~i:
                    continue
                L = pair_cycle(f, h, anchor)
                K.check_chain(board(f, h), L)
                t = single_filling(W, z, i)
                if t is None:
                    free.append(((f, h, z), eps, L))
                    continue
                B = lin((1, V((f, h), t)), (1, V((q(f), f), t)), (-1, V((q(h), h), t)))
                K.check_chain(board(f, h), B, False)
                assert K.diff(B) == pair_cycle(f, h, t)
                O = sub(V((q(h),), sub(anchor, t)), V((q(f),), sub(anchor, t)))
                K.check_chain(0, O)
                assert sub(L, K.diff(B)) == O
                addto(correction, O, eps)
                addto(chain, B, -eps)
            if W.mask[z]:
                assert not correction
                for key, eps, L in free:
                    data[key] = (board(*key[:2]), 0, L, {})
                continue
            if not free:
                assert W.kind == "B"
                f, g, h = T
                j = int(z[1:])
                D = lin(
                    (1, V((q(h),), W.w[j - 1])),
                    (-1, V((q(f),), W.w[j - 1])),
                    (1, V((q(f),), W.w[j])),
                    (-1, V((q(g),), W.w[j])),
                )
                assert K.diff(chain) == correction
                if j:
                    addto(chain, V((q(h),), f"r{j}"), -1)
                    addto(chain, V((q(f),), f"r{j}"), 1)
                K.check_chain(Tmask, chain, False)
                assert K.diff(chain) == D
                boundaries[T, z] = D
                continue
            key, e, L = free[0]
            addto(L, correction, e)
            altsum = {}
            for k, s, c in free:
                assert k not in data
                K.check_chain(board(*k[:2]), c)
                addto(altsum, c, s)
                data[k] = (
                    board(*k[:2]),
                    Tmask if k == key else 0,
                    c,
                    {j: -e * a for j, a, _ in free[1:]} if k == key else {},
                )
            K.check_chain(Tmask, chain, False)
            assert K.diff(chain) == altsum
    if W.kind == "B":
        assert len(boundaries) == 6 * len(W.I)
    return data


def test_k3(W):
    K = Complex(W, "K")
    old = old_tensor(K)
    for c in old:
        K.check_chain(0, c)
    lifts = section_data(K)
    bases = []
    for F in range(512):
        X = K.sub(F)
        result, stats = K.profile(X)
        predicted, old_rank, extra = k_prediction(W, F)
        assert result == predicted, (W, F, result, predicted)
        active = frozenset(
            k
            for k, (b, vanish, c, alt) in lifts.items()
            if not b & ~F and (not vanish or vanish & ~F)
        )
        bases.append(active)
        assert len(active) == extra
        k = W.q + 1
        upper = K.mats(X, k + 1)
        dim_cycles = len(X[k]) - stats[k][0]
        # This test measures the actual image as a lattice in the target.
        assert smith(upper + old) == (dim_cycles - extra, ()), (W, F)
        assert smith(upper + old + [lifts[a][2] for a in active]) == (dim_cycles, ())
        assert dim_cycles - stats[k + 1][0] - extra == old_rank
    for F, FF in Hasse(9):
        # Old representatives are identical on every board. A pair stays
        # identical unless it is eliminated by the checked boundary above.
        for k in bases[F] - bases[FF]:
            b, vanish, c, alt = lifts[k]
            assert vanish and not (vanish & ~FF)
            assert set(alt) <= bases[FF]
    return len(K.cell), len(lifts)


def test_all_k3():
    expected = Counter({0: 265, 1: 150, 2: 69, 3: 18, 4: 9, 6: 1})
    assert Counter(counts(F)[1] for F in range(512)) == expected
    print("K3 boards by number of complete triples:", dict(sorted(expected.items())))
    for W in terminals():
        size, lifts = test_k3(W)
        print(
            "  K3",
            W,
            "full cells",
            size,
            "pair lifts",
            lifts,
            "512 homology matrices and 2304 covers passed",
            flush=True,
        )


# --- Path, edgeless boards, and the square witness. ---


def is_boundary(J, X, degree, v):
    d = J.mats(X, degree + 1)
    return smith(d) == smith(d + [v])


def check_detectors(J, F, detectors, zs, need_identity=True):
    W = J.W
    X = J.sub(F)
    for j, lam in detectors.items():
        assert all(dot(lam, J.d[i]) == 0 for i in X[W.q + 2]), (W, F, j)
        if need_identity:
            for i, z in zs.items():
                assert dot(lam, z) == (i == j)


def path_checks():
    states = (
        [terminal("J", i) for i in (3, 6, 7)]
        + [terminal("G"), terminal("E"), terminal("B", 0)]
        + [terminal("A", i) for i in range(7)]
    )
    for W in states:
        J = Complex(W, "P")
        zs = dict(zip(W.w, old_tensor(J)))
        theta = {}
        for i, oldlam in W.dual.items():
            lam = theta[i] = {}
            tau = lambda e: int(e == 9 or (e < 9 and e % 3 == 1))
            for u in J.degree[W.q + 1]:
                edges, z = J.cell[u]
                if len(edges) == 1:
                    lam[u] = tau(edges[0]) * oldlam.get(z, 0)
            if W.kind in ("B", "G"):
                for T in TRIPLES:
                    z = "x" if W.kind == "G" else "v0"
                    total = 0
                    unfilled = []
                    for row, f, h, sig in PAIRS(T):
                        u = J.index[(f, h), z]
                        t = single_filling(W, z, row)
                        if t is not None:
                            lam[u] = (tau(f) - tau(h)) * dot(oldlam, t)
                            total += sig * lam[u]
                        else:
                            unfilled.append((u, sig))
                    assert len(unfilled) == 1
                    u, sig = unfilled[0]
                    lam[u] = -sig * total
        check_detectors(J, J.full, theta, zs)
        for F in range(512):
            X = J.sub(F)
            upper = J.mats(X, W.q + 2)
            a, b = smith(upper)
            assert smith(upper + list(zs.values())) == (a + len(zs), b)
    print(
        "P3 full-board detector equations and primitive source images on 512 boards for",
        len(states),
        "positive-case states passed.",
    )
    W = terminal("B", 1)
    P, K = Complex(W, "P"), Complex(W, "K")
    a, b, g = 9, 10, 5
    t1, t2, t4, v = "a1", "b1", "g2", "v1"
    src = dict(zip(W.w, old_tensor(P)))
    eta = sub(P.vec((g,), W.w[1]), P.vec((b,), W.w[1]))
    P.check_chain(board(g), eta)
    for f, h, force in ((0, 7, 0), (1, 6, 1)):
        F = board(f, g, h)
        Z = lin(
            (1, P.vec((f, g, h), v)),
            (-1, P.vec((f, g), t4)),
            (1, P.vec((f, h), t2)),
            (-1, P.vec((g, h), t1)),
        )
        P.check_chain(F, Z, False)
        rhs = lin(
            (1, P.vec((h,), sub(unit(t2), unit(t1)))),
            (1, P.vec((f,), sub(unit(t4), unit(t2)))),
            (-1, P.vec((g,), sub(unit(t4), unit(t1)))),
        )
        assert P.diff(Z) == rhs
        expected = src[0] if not force else sub(src[1], src[0])
        assert is_boundary(P, P.sub(F), 2, sub(eta, expected))
        lam = {}
        for i in P.sub(F)[2]:
            edges, z = P.cell[i]
            if len(edges) == 1:
                e = edges[0]
                tau = int(e in (a, 1, 7)) if e != g else force
                lam[i] = tau * W.dual[1].get(z, 0)
        check_detectors(P, F, {1: lam}, src)
        assert dot(lam, eta) == force
        # Independent proof by completing the tail with the edge xy.
        for J in (P, K):
            B = J.mats(J.sub(F), 3)
            d = smith(B)
            assert smith(
                B + [sub(J.vec((a,), w), J.vec((b,), w)) for w in W.w.values()]
            ) == (d[0] + 2, d[1])
    print(
        "B1 path fork passed over the integers, including both signs and the K3 shortcut."
    )


def survives(W, F, n):
    S = sum(1 << r for r in range(3) if (F >> (n * r)) & ((1 << n) - 1))
    edges = [e for e in range(3 * n) if F & (1 << e)]
    has_pair = any(
        e // n != f // n and e % n != f % n for e, f in combinations(edges, 2)
    )
    if not F:
        return set(W.w)
    if W.kind == "J":
        return {0} if not S & ~W.k else set()
    if W.kind == "E":
        return {0} if S == 4 else set()
    if W.kind == "G":
        return {0} if S == 2 else set()
    if W.kind == "B":
        return {-1} if S == 2 and -1 in W.w else set()
    assert W.kind == "A"
    if not has_pair:
        return set(W.w)
    if S == 3:
        return {0}
    if S == 6:
        return {W.p}
    return {-1} if S == 5 and -1 in W.w else set()


def edgeless_checks():
    cases = 0
    covers = 0
    for W in terminals() + [terminal("A", 8), terminal("A", 9)]:
        if not W.w:
            continue
        for n in (1, 2, 3):
            if n > 1 and W.kind == "A" and W.k == 0:
                continue
            J = Complex(W, "N" + str(n))
            zs, duals = dict(W.w), dict(W.dual)
            if W.kind == "A":
                zs = {i: w if not i else sub(w, W.w[0]) for i, w in W.w.items()}
                duals[0] = lin(*[(1, v) for v in W.dual.values()])
            zs = {i: J.vec((), w) for i, w in zs.items()}
            lam = {i: {} for i in zs}
            for index in J.degree[W.q]:
                E, z = J.cell[index]
                if not E:
                    assign = unit(z)
                elif W.kind != "A":
                    assign = {}
                else:
                    (e,) = E
                    row = 1 << (e // n)
                    j = int(z[1:])
                    if row == 1:
                        assign = W.g[j]
                    elif row == 4:
                        assign = W.a[j]
                    elif j in W.I:
                        assign = unit(f"b{j}")
                    else:
                        assert j == 0 and W.k % 3 == 0
                        assign = W.g[0]
                    assert combine(W.d, assign) == unit(z)
                for i in zs:
                    lam[i][index] = dot(duals[i], assign)
            for i in zs:
                for j in zs:
                    assert dot(lam[i], zs[j]) == (i == j)
            alive = []
            for F in range(1 << (3 * n)):
                X = J.sub(F)
                keep = survives(W, F, n)
                alive.append(keep)
                upper = J.mats(X, W.q + 1)
                for i in keep:
                    assert all(not dot(lam[i], c) for c in upper), (W, n, F, i)
                lost = [c for j, c in zs.items() if j not in keep]
                assert smith(upper) == smith(upper + lost), (W, n, F)
                cases += 1
            for F, target in Hasse(3 * n):
                assert alive[target] <= alive[F]
                covers += 1
    print(
        "Edgeless image, detector and nesting checks:",
        cases,
        "boards,",
        covers,
        "covers.",
    )
    W = terminal("A", 0)
    J = Complex(W, "N2")
    g = 2
    nu, mu, gv = J.vec((), "nu"), J.vec((), "mu"), J.vec((g,), "v0")
    x, y, u = sub(nu, gv), sub(gv, mu), sub(nu, mu)
    assert sub(u, x) == y
    for i, z in ((1, x), (5, y)):
        X = J.sub(board(g, i))
        assert is_boundary(J, X, 1, z)
        B = J.mats(X, 2)
        rank, tor = smith(B)
        assert smith(B + [u]) == (rank + 1, tor)
    print("Edgeless two-vertex A0 fork passed.")


def square_checks():
    for k in range(10):
        W = terminal("A", k)
        J = Complex(W, "Q")
        g, a, b = 4, 12, 13
        U0, E0 = None, None
        for reflect in range(1 + int(k == 0)):
            e4 = 9 if not reflect else 1
            v = "v1" if k else "v0"
            t1 = J.vec((), W.g[int(k > 0)])
            t4 = J.vec((), W.a[int(k > 0)])
            t2 = J.vec((), "b1") if k else J.vec((g,), v)
            if reflect:
                t1, t4 = t4, t1
            L14, L24 = sub(t1, t4), sub(t2, t4)
            U = sub(J.left(a, L14), J.left(b, L14))
            E = sub(J.left(a, L24), J.left(b, L24))
            if not reflect:
                U0, E0 = U, E
            else:
                assert E == sub(E0, U0) and U == sub({}, U0)
            J.check_chain(0, U)
            J.check_chain(board(g), E)
            if k:
                assert is_boundary(J, J.sub(0), 2, sub(U, old_tensor(J)[1]))
                assert is_boundary(J, J.sub(0), 2, sub(E, old_tensor(J)[0]))
            x24 = lin(
                (1, J.left(g, t2) if k else {}),
                (-1, J.left(e4, t4)),
                (-1, J.vec((g, e4), v)),
            )
            assert J.diff(x24) == L24
            Y = sub(x24, J.left(a, L24))
            J.check_chain(board(g, e4), Y)
            for edge in (2, 3):
                e1 = edge + 8 * reflect
                F = board(e1, g, e4)
                expected = sub({}, U) if edge == 2 else sub(U, E)
                assert is_boundary(J, J.sub(F), 2, sub(Y, expected))
                for B in (board(g), board(g, e4), F):
                    d = J.mats(J.sub(B), 3)
                    rank, tor = smith(d)
                    assert smith(d + old_tensor(J)) == (rank + len(W.w), tor)
    print(
        "C4 two-branch signs, old injection and initial coordinates passed for A0 through A9."
    )


# --- Additional result for arbitrary path-tail boards. ---


@lru_cache(None)
def centres(F):
    R = {r for j, r in enumerate(ROWS) if F & (1 << (3 * j + 2))}
    counts_by_row = Counter()
    for T in TRIPLES:
        if not board(*T) & ~F:
            row = next(1 << (e // 3) for e in T if e % 3 == 2)
            counts_by_row[row] += 1
    return R, len(counts_by_row), sum(a == 2 for a in counts_by_row.values())


def p_prediction(W, F):
    N, t = counts(F)
    R, c, d = centres(F)
    assert c + d == t
    h1 = h2 = h3 = 0
    torsion = ()
    old = len(W.w)
    if W.kind == "J":
        h1 = 1 + sum(not W.k & r for r in R)
    elif W.kind == "E":
        h1 = 1 + len(R & {1, 2})
    elif W.kind == "D":
        h2 = N[1] + N[2] - t
    elif W.kind == "A":
        single = int(2 in R and W.k % 3 == 0)
        hit = int(single and bool(F & board(0, 1, 6, 7)))
        h1 = single - hit
        h2 = old + (N[1] + N[4] - t) * (W.p + 1 - W.l) + N[2] * (W.p + 1) - hit
    elif W.kind == "G":
        h2 = 1 + len(R & {1, 4}) + N[4] - t
    elif W.kind == "B":
        s = len(W.I)
        if s and d:
            old = int(d == 1)
            torsion = (3,) if d >= 2 else ()
        single = sum(W.p + 1 if r == 2 else s + 1 for r in R)
        extra = N[2] - t if W.k % 3 == 0 else 0
        h2 = old + single - s * c + extra
        h3 = s * d - (s + 1) + old
    elif W.kind == "C":
        if not W.k:
            h1 = int(4 in R)
        else:
            colours = [W.mask[f"v{i}"] for i in range(W.k)]
            h2 = sum(N[x] for x in colours)
            for r in R:
                run = []
                for col in colours + [r]:
                    if col != r:
                        run.append(col)
                    elif run:
                        hit = any(
                            (F & (1 << e))
                            and e % 3 in (0, 1)
                            and (1 << (e // 3)) == (7 - r - x)
                            for x in run
                            for e in range(9)
                        )
                        h1 += not hit
                        h2 -= hit
                        run = []
    else:
        raise ValueError(W)
    assert min(h1, h2, h3) >= 0
    pred = {}
    if h1:
        pred[1] = (h1, ())
    if h2 or torsion:
        pred[2] = (h2, torsion)
    if h3:
        pred[3] = (h3, ())
    return pred, old


def test_all_paths():
    distribution = Counter(centres(F)[2] for F in range(512))
    print(
        "P3 boards by number of doubly completed centre rows",
        dict(sorted(distribution.items())),
    )
    for F in range(512):
        R, c, d = centres(F)
        assert (d >= 2) == (len(R) >= 2 and not board(0, 1, 3, 4, 6, 7) & ~F)
    for W in terminals():
        P = Complex(W, "P")
        old = old_tensor(P)
        for F in range(512):
            X = P.sub(F)
            result, stats = P.profile(X)
            expected, old_rank = p_prediction(W, F)
            assert result == expected, (W, F, result, expected)
            k = W.q + 1
            r, torsion = smith(P.mats(X, k + 1) + old)
            assert not torsion and r - stats[k + 1][0] == old_rank, (W, F)
    print(
        "P3 full homology and old quotient matrices passed on 512 boards for",
        len(terminals()),
        "states.",
    )


# --- Count all paths with literal shifts, and check the series separately. ---


def step(kind, k):
    s = (2 * k + 2) // 3
    if kind == "J" and k == 7:
        return (("A", 0, 0, 1),)
    if kind == "J":
        # Merge the two orientations. The full board is reflection-invariant.
        return (("D", 0, 0, 1), ("J", 3, 1, 1))
    if kind == "A":
        return (("A", k + 1, 1, 1), ("J", 3, 2, 2 * s))
    if kind == "D":
        return (("E", 0, 2, 1),)
    if kind == "E":
        return (("G", 0, 0, 1), ("J", 3, 1, 1))
    if kind == "G":
        return (("B", 0, 1, 1), ("C", 0, 2, 1))
    if kind == "B":
        return (("B", k + 1, 1, 1), ("C", 0, 2, 2 * s))
    assert kind == "C"
    return (("C", k + 1, 1, 1), ("J", 7, 2, (2 * k) // 3))


@lru_cache(None)
def paths(n):
    if n == 0:
        return Counter({("J", 7, 0, 0): 1})
    out = Counter()
    for (kind, k, r, j), mult in paths(n - 1).items():
        for a, b, shift, c in step(kind, k):
            if not c:
                continue
            jj = j + int((a, b) == ("J", 7))
            assert r + shift == n + jj - int(a in ("A", "B", "D", "G"))
            out[a, b, r + shift, jj] += c * mult
    return out


@lru_cache(None)
def powers(limit):
    # Polynomial arithmetic modulo x^(limit+1).
    zero = [0] * (limit + 1)
    one = [1] + [0] * limit

    def prod(*polys):
        out = one[:]
        for b in polys:
            p = zero[:]
            for i, x in enumerate(out):
                if x:
                    for j, y in enumerate(b[: limit + 1 - i]):
                        p[i + j] += x * y
            out = p
        return out

    def shift(a, k):
        return ([0] * k + a)[: limit + 1]

    s = [(2 * k + 2) // 3 for k in range(limit + 1)]
    c = shift(s, 1)
    loops = one[:]
    for i in range(1, limit + 1):
        loops[i] = loops[i - 1] + (loops[i - 3] if i >= 3 else 0)
    one_plus = [x + 2 * y for x, y in zip(one, c)]
    returns = shift(prod([2], s, c, one_plus, loops), 7)
    base = shift(prod([2], s, loops, [1] * (limit + 1)), 7)
    answer = [base]
    for j in range(limit // 10):
        answer.append(prod(answer[-1], returns))
    return answer


def torsion_coeffs(n, j, t):
    if t <= 2 or j > n // 10:
        return 0
    idx = n - int(t == 3)
    return powers(max(60, n))[j][idx] if idx >= 0 else 0


def path_counts(limit):
    for n in range(1, limit + 1):
        P = paths(n)
        assert bool(sum(c for (a, b, r, j), c in P.items() if (a, b) == ("A", 0))) == (
            n == 1 or n >= 11
        )
        assert bool(P.get(("B", 1, n - 1, 0), 0)) == (n >= 8)
        for j in range(n // 10 + 1):
            for t in (3, 4, 6):
                k0 = 2 if t == 3 else 1
                total = sum(
                    c
                    for (a, b, r, z), c in P.items()
                    if a == "B" and z == j and b >= k0
                )
                assert total == torsion_coeffs(n, j, t), (n, j, t, total)
    print(
        "Shifted path counts, A0/B1 thresholds and torsion series agree through", limit
    )
    print(
        "Full-board torsion counts, j=0, n=8..18:",
        [torsion_coeffs(n, 0, 6) for n in range(8, 19)],
    )


SAMPLE = tuple(sorted({(counts(F)[1], centres(F)[2]): F for F in range(511)}.values()))


def by_paths(n, F, tail):
    reflected = ((F & 7) << 6) | (F & 56) | (F >> 6)
    predict = p_prediction if tail == "P" else k_prediction
    free, tors = Counter(), Counter()
    for (a, b, r, j), c in paths(n).items():
        # Prefixes reaching J3/J6 occur in reflected pairs, of equal weight.
        copies = [(F, c)]
        if a != "A" and (a, b) != ("J", 7):
            assert c % 2 == 0
            copies = [(F, c // 2), (reflected, c // 2)]
        for B, mult in copies:
            H = predict(terminal(a, b), B)[0]
            for i, (d, t) in H.items():
                free[r + i - 1] += mult * d
                tors[r + i - 1] += mult * len(t)
    return {i: (d, (3,) * tors[i]) for i, d in free.items()}


def main():
    import argparse

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--raw",
        type=int,
        default=10,
        choices=range(8, 11),
        help="direct matrix grid length, 8 through 10, default 10",
    )
    parser.add_argument(
        "--part", choices=("all", "raw", "triangle", "minimum"), default="all"
    )
    args = parser.parse_args()
    if not __debug__:
        raise RuntimeError("Do not use python -O; the checks require assertions")
    smith_smoke_test()
    path_counts(60)
    if args.part in ("all", "raw"):
        raw_grid_tests(args.raw)
    if args.part in ("all", "triangle"):
        test_all_k3()
    if args.part in ("all", "minimum"):
        path_checks()
        test_all_paths()
        edgeless_checks()
        square_checks()
    print("All requested checks passed.")


if __name__ == "__main__":
    main()

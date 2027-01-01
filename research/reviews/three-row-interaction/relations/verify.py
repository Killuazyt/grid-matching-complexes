"""Independent finite checks on linear presentations and finite-group relations.

Every measured Hilbert value comes from the full monomial presentation in that
degree by elementary-divisor elimination.  No path recurrence computes a measured
value. The relation analysis is a separate implementation of the predictions.
"""

from argparse import ArgumentParser
from collections import Counter, deque
from itertools import product
from random import Random
from time import perf_counter


def length(n, p):
    k = 0
    while n > 1:
        n, r = divmod(n, p)
        assert r == 0
        k += 1
    assert n == 1
    return k


def pval(x, p):
    assert x
    k = 0
    while not x % p:
        x //= p
        k += 1
    return k


def smith_length(n, columns, p, a):
    """Length of a quotient of (Z/p^a)^n by given columns."""
    mod = p**a
    cols = [[y % mod for y in c] for c in columns]
    result = 0
    while n:
        choice = None
        for j, c in enumerate(cols):
            for i, x in enumerate(c):
                if not x:
                    continue
                cand = (pval(x, p), j, i)
                if choice is None or cand < choice:
                    choice = cand
                if not choice[0]:
                    break
            if choice and not choice[0]:
                break
        if choice is None:
            return result + n * a
        w, j, i = choice
        result += w
        pivot = cols.pop(j)
        scale = p**w
        factor = pow(pivot.pop(i) // scale, -1, mod)
        pivot = [(x * factor) % mod for x in pivot]
        for c in cols:
            q = c.pop(i) // scale
            if q:
                c[:] = [(v - q * b) % mod for v, b in zip(c, pivot)]
        n -= 1
    return result


def graded_length(p, exps, gens, m, cap=None, D=(), matrix=None):
    """Present generators X_0 and a shifted part with diagonal D.

    A column (x,y) contributes ux-vy and, for the first len(D) columns,
    p**D[j] in the respective shifted row. Each such row gets m copies.
    """
    b = len(exps)
    d = len(D) if matrix is None else len(matrix)
    n = b * (m + 1) + d * m
    a = cap if cap is not None else max(exps, default=0) + max(D, default=0)
    cols = []
    for j in range(m + 1):
        for h, e in enumerate(exps):
            if e >= a:
                continue
            c = [0] * n
            c[j * b + h] = p**e
            cols.append(c)
    for j in range(m):
        for h, (x, y) in enumerate(gens):
            c = [0] * n
            c[j * b : (j + 1) * b] = x
            c[(j + 1) * b : (j + 2) * b] = [-r for r in y]
            if matrix is None:
                if h < d:
                    c[(m + 1) * b + j * d + h] = p ** D[h]
            else:
                for r, row in enumerate(matrix):
                    c[(m + 1) * b + j * d + r] = row[h]
            cols.append(c)
    return smith_length(n, cols, p, a)


class Group:
    def __init__(self, p, exps):
        self.p = p
        self.exps = tuple(exps)
        self.mod = [p**e for e in exps]
        self.v = list(product(*(range(v) for v in self.mod)))
        n = self.n = len(self.v)
        self.idx = {v: i for i, v in enumerate(self.v)}
        self.add = [
            [
                self.idx[tuple((x + y) % m for x, y, m in zip(a, b, self.mod))]
                for b in self.v
            ]
            for a in self.v
        ]
        self.mul = [
            [self.idx[tuple((t * x) % m for x, m in zip(a, self.mod))] for a in self.v]
            for t in range(max(self.mod) + 1)
        ]
        self.px = self.mul[p]

    def size(self, H):
        return length(len(H), self.p)

    def d(self, H):
        return self.size(H) - self.size({self.px[h] for h in H})

    def subrelations(self):
        """Enumerate subgroups by adjoining each possible order-p coset."""
        n = self.n
        zero = frozenset([(0, 0)])
        seen = {zero}
        search = deque([(zero, ())])
        while search:
            H, base = search.popleft()
            yield H, base
            for x in range(n):
                for y in range(n):
                    if (x, y) in H or (self.px[x], self.px[y]) not in H:
                        continue
                    new = set(H)
                    for t in range(1, self.p):
                        a = self.add[self.mul[t][x]]
                        b = self.add[self.mul[t][y]]
                        new.update((a[u], b[v]) for u, v in H)
                    new = frozenset(new)
                    if new not in seen:
                        seen.add(new)
                        search.append((new, base + ((self.v[x], self.v[y]),)))

    def span(self, gens):
        H = {(0, 0)}
        for a, b in gens:
            x = self.idx[tuple(u % m for u, m in zip(a, self.mod))]
            y = self.idx[tuple(u % m for u, m in zip(b, self.mod))]
            old = tuple(H)
            u, v = x, y
            while (u, v) not in H:
                H.update((self.add[u][c], self.add[v][d]) for c, d in old)
                u, v = self.add[u][x], self.add[v][y]
        return H

    def analyse(self, R):
        def reach(S):
            seq = [{0}]
            while True:
                nxt = {b for a, b in S if a in seq[-1]}
                if nxt == seq[-1]:
                    break
                assert nxt > seq[-1]
                seq.append(nxt)
            return seq

        A = reach(R)
        B = reach({(y, x) for x, y in R})
        C = A[-1] & B[-1]
        T = {(x, y) for x, y in R if x in C and y in C}
        assert {x for x, y in T} == C == {y for x, y in T}
        chain = reach(T)
        s = len(chain) - 1
        assert chain[-1] == C
        assert all(chain[i] == C & A[i] for i in range(s + 1))
        K = {x for x, y in T if not y}
        mu = [
            self.size(chain[i] & K) - self.size(chain[i - 1] & K)
            for i in range(1, s + 1)
        ]
        assert sum((i + 1) * u for i, u in enumerate(mu)) == self.size(C)
        assert s == 0 or mu[-1] > 0
        pC = {self.px[x] for x in C}
        rep = {x: min(self.add[x][u] for u in pC) for x in C}
        Tbar = {(rep[x], rep[y]) for x, y in T}
        bar = reach(Tbar)
        assert [{rep[x] for x in H} for H in chain] == bar
        kb = {x for x, y in Tbar if y == 0}
        indices = [
            self.size(bar[i] & kb) - self.size(bar[i - 1] & kb) for i in range(1, s + 1)
        ]
        r = sum(indices)
        b = self.d(C)
        assert sum((i + 1) * t for i, t in enumerate(indices)) == b
        assert not s or s <= b - r + 1
        for i, H in enumerate(chain):
            assert sum(
                max(j - i, 0) * t for j, t in enumerate(indices, 1)
            ) == b - self.size(bar[i])
        U = {x for x, y in R}
        V = {y for x, y in R}
        assert C <= U & V and s <= b <= self.d(U & V)
        M = {y for x, y in R if x == 0}
        axis_rank = self.size(V) - self.size(
            {self.add[a][self.px[y]] for y in V for a in M}
        )
        assert s <= 1 + b - r <= 1 + axis_rank
        for t in range(max(self.mod)):
            assert C <= {self.add[x][self.mul[t][y]] for x, y in R}
            if t % self.p == 0:
                assert C <= {self.add[self.mul[t][x]][y] for x, y in R}
        c = self.size(C)
        base = sum(self.exps) - c
        slope = base - self.size(R) + self.size(T)

        def predicted(m):
            residue = sum(max(j - m, 0) * q for j, q in enumerate(mu, 1))
            assert residue == c - self.size(chain[min(m, s)])
            return base + slope * m + residue

        return predicted, s, tuple(mu), tuple(indices), C


def start(values):
    return max(
        (
            i
            for i in range(1, len(values) - 1)
            if values[i + 1] + values[i - 1] != 2 * values[i]
        ),
        default=0,
    )


def exhaustive():
    total = 0
    for p, E in [
        (2, (1,)),
        (2, (2,)),
        (2, (3,)),
        (2, (1, 1)),
        (2, (2, 1)),
        (2, (1, 1, 1)),
        (2, (2, 2)),
        (3, (1,)),
        (3, (2,)),
        (3, (1, 1)),
    ]:
        t = perf_counter()
        G = Group(p, E)
        profile = Counter()
        for R, gens in G.subrelations():
            f, s, mu, indices, C = G.analyse(R)
            vals = [graded_length(p, E, gens, i) for i in range(len(E) + 3)]
            assert vals == [f(i) for i in range(len(vals))], (p, E, R, vals, mu)
            assert start(vals) == s
            profile[s] += 1
        total += sum(profile.values())
        print(
            "p",
            p,
            "exponents",
            E,
            "starts",
            dict(sorted(profile.items())),
            "seconds",
            round(perf_counter() - t, 3),
            flush=True,
        )
    print("relations checked", total, flush=True)


def random_blocks(trials=150):
    rng = Random(740)
    for _ in range(trials):
        p = rng.choice((2, 3))
        b = rng.choice((1, 2))
        E = [rng.randint(1, 2) for _ in range(b)]
        D = [rng.randint(0, 2) for _ in range(rng.randint(0, 3))]
        # Keep group enumeration small, independently of the size of D.
        if p ** sum(E) > 32:
            E = [1] * b
        elem = lambda: tuple(rng.randint(-9, 9) for h in E)
        gens = [(elem(), elem()) for _ in range(len(D) + rng.randint(0, 4))]
        for a in (None, 1, 2, 3):
            Er = [min(e, a) if a else e for e in E]
            Dr = [min(d, a) if a else d for d in D]
            G = Group(p, Er)
            L = gens[len(D) :]
            if a is not None:
                for j, d in enumerate(D):
                    k = p ** max(0, a - d)
                    L.append(tuple(tuple(k * x for x in v) for v in gens[j]))
            f, s, *_ = G.analyse(G.span(L))
            vals = [graded_length(p, E, gens, m, a, D) for m in range(b + 3)]
            assert vals == [f(m) + m * sum(Dr) for m in range(b + 3)], (
                p,
                E,
                D,
                a,
                gens,
                vals,
            )
            assert start(vals) == s
    print("general block and coefficient tests", 4 * trials, flush=True)


def peak(p, b, e, guard=True):
    exps = [e] * b + ([e + 1] * 2 if guard else [])

    def x(i):
        return tuple(p ** (exps[j] - 1) if j == i else 0 for j in range(len(exps)))

    R = (
        [(x(0), x(b))]
        + [(x(i), x(i - 1)) for i in range(1, b)]
        + [(x(b + 1), x(b - 1))]
    )
    return exps, R


def profiles():
    total = 0
    for b, e, p, guard in product(range(1, 8), range(1, 5), (2, 3), (True, False)):
        E, R = peak(p, b, e, guard)
        seq = [
            start([graded_length(p, E, R, m, a) for m in range(b + 3)])
            for a in range(1, 7)
        ]
        assert seq == [
            b if a == e or (a >= e and not guard) else 0 for a in range(1, 7)
        ]
        total += 1
    print("single-peak and constant-tail tests", total, flush=True)


def realize(p, a, d, weights):
    """Realize a prescribed convex profile using a chain of nonuniform orders."""
    b = len(weights)
    t = min(a, d)
    exps = [sum(weights[j:]) for j in range(b)]
    if b:
        exps[0] += a
    elif a:
        exps = [a]
    unit = lambda j, q=0: tuple(p**q if j == i else 0 for i in range(len(exps)))
    zero = unit(-1)
    gens = []
    if b:
        gens.append((unit(0, t), zero))
        for j in range(1, b):
            gens.append((unit(j), unit(j - 1, a if j == 1 else 0)))
        gens.append((zero, unit(b - 1, a if b == 1 else 0)))
    elif t < a:
        gens.append((unit(0, t), zero))
    if d > a:
        gens.insert(0, (zero, zero))
        D = (d - a,)
    else:
        D = ()
    return exps, gens, D


def realizations():
    total = 0
    for b in range(5):
        for w in product(range(3), repeat=b):
            if w and w[-1] == 0:
                continue
            for a, d in product(range(4), repeat=2):
                p = 2 + (total % 2)
                E, R, D = realize(p, a, d, w)
                assert len(E) == max(b, int(a > 0))
                assert len(D) == int(d > a)
                assert len(R) - len(D) == (b + 1 if b else int(a > d))
                vals = [graded_length(p, E, R, m, D=D) for m in range(b + 3)]
                expect = [
                    a + d * m + sum(u * max(0, j - m) for j, u in enumerate(w, 1))
                    for m in range(b + 3)
                ]
                assert vals == expect, (a, d, w, E, R, vals, expect)
                assert start(vals) == b
                total += 1
    print("prescribed Hilbert profiles", total, flush=True)


def qrank(block):
    from fractions import Fraction as F

    pivots = {}
    for row in block:
        c = list(map(F, row))
        for j in range(len(c)):
            if c[j] and j in pivots:
                a = c[j]
                c = [x - a * y for x, y in zip(c, pivots[j])]
            if c[j]:
                pivots[j] = [x / c[j] for x in c]
                break
    return len(pivots)


def cuts():
    # Genuine non-diagonal D, including both one-sided and mixed columns.
    rng = Random(487)
    total = 0
    for _ in range(200):
        p = rng.choice((2, 3))
        b = rng.randint(1, 4)
        E = [rng.randint(1, 3) for _ in range(b)]
        n = rng.randint(2, 7)
        g = rng.randint(0, min(n, 3))
        D = [rng.randint(0, 2) for _ in range(g)]
        order = list(range(n))
        rng.shuffle(order)
        mat = [
            [
                p ** D[j]
                * (int(k == order[j]) if k in order[:g] else rng.choice((-1, 0, 1)))
                for k in range(n)
            ]
            for j in range(g)
        ]
        tags = [rng.choice("UUVV*") for j in range(n)]
        rows = [rng.choice("UUVV*") for j in range(b)]

        def vec(q, h):
            return tuple(
                rng.randint(-3, 3) if tags[h] in (q, "*") and x in (q, "*") else 0
                for x in rows
            )

        gens = [(vec("U", h), vec("V", h)) for h in range(n)]
        m = tags.count("*")
        sides = {
            q: [[z for j, z in enumerate(row) if tags[j] == q] for row in mat]
            for q in "UV"
        }
        both = sum(int(any(x) and any(y)) for x, y in zip(sides["U"], sides["V"]))
        for a in (None, 1, 2, 3):
            vals = [graded_length(p, E, gens, j, a, D, mat) for j in range(b + 3)]
            s = start(vals)
            assert s <= rows.count("*") and s <= both + m + 1
            for j in (0, 1):
                assert s <= qrank([pair[j] for pair in gens])
            if a is None:
                assert s <= 1 + m + sum(qrank(x) for x in sides.values()) - g
            total += 1
    # A rational intersection dimension would fail on reduction modulo p.
    for p in [2, 3, 5]:
        x = (1, 0)
        y = (0, 1)
        z = (0, 0)
        mat = [[0, 1, 1, 0], [0, 0, p, 0]]
        gens = [(x, z), (y, z), (z, (-1, 0)), (z, (0, -1))]
        assert [
            start([graded_length(p, [1, 1], gens, j, a, [0, 1], mat) for j in range(5)])
            for a in (None, 1, 2)
        ] == [0, 2, 0]
    print(
        "row and column cut tests",
        total,
        "and 3 coefficient counterexamples",
        flush=True,
    )


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without optimization to enable checks")
    ap = ArgumentParser()
    ap.add_argument("--small", action="store_true")
    args = ap.parse_args()
    if not args.small:
        exhaustive()
    random_blocks()
    profiles()
    realizations()
    cuts()

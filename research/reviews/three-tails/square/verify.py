#!/usr/bin/env python3
"""Independent raw matching-chain audit. Python 3.9+, standard library only.

Run with python3 -B verify.py. The optional single integer replaces the
default upper length. No tables, homology bases, or project imports are used.
"""

from collections import Counter
from fractions import Fraction
from math import gcd
import sys

if not __debug__:
    raise RuntimeError("Use normal Python mode so the certificate checks run.")


def bits(m):
    while m:
        b = m & -m
        yield b
        m -= b


def terms(m):
    return {m ^ b: (-1) ** i for i, b in enumerate(bits(m))}


def axpy(x, scalar, y):
    for i, v in y.items():
        r = x.get(i, 0) + scalar * v
        if r:
            x[i] = r
        else:
            x.pop(i, None)
    return x


def lin(*pairs):
    out = {}
    for scalar, chain in pairs:
        axpy(out, scalar, chain)
    return out


def sub(x, y):
    return lin((1, x), (-1, y))


def plus(x, y):
    return lin((1, x), (1, y))


def bd(x):
    return lin(*[(v, terms(i)) for i, v in x.items()])


def evaluate(cochain, chain):
    return sum(v * cochain.get(i, 0) for i, v in chain.items())


class Grid:
    """Index each genuine graph edge by one bit. A matching is a bit set."""

    def __init__(self, n, H, F):
        self.n = n
        self.edge = {}
        self.end = {}
        self.compatible = {}

        def add(name, u, v):
            assert name not in self.edge and u != v
            b = 1 << len(self.edge)
            self.edge[name] = b
            uv = frozenset((u, v))
            assert uv not in self.end.values()
            self.end[b] = uv
            self.compatible[b] = 0
            for c, xy in self.end.items():
                if not uv & xy:
                    self.compatible[b] |= c
                    self.compatible[c] |= b

        for i in range(1, n + 1):
            add("U" + str(i), (i, 1), (i, 2))
            add("V" + str(i), (i, 2), (i, 4))
            if i > 1:
                for s, j in zip("HML", (1, 2, 4)):
                    add(s + str(i), (i - 1, j), (i, j))
        self.grid = sum(self.edge.values())
        for name, (u, v) in H.items():
            add(name, u, v)
        self.old = sum(self.edge.values())
        for name, (j, x) in F.items():
            add(name, (n, j), x)
        self.all = sum(self.edge.values())

    def faces(self, allowed, size):
        def visit(rest, prefix, k):
            if k == 0:
                yield prefix
            else:
                while rest:
                    b = rest & -rest
                    rest ^= b
                    yield from visit(rest & self.compatible[b], prefix | b, k - 1)

        yield from visit(allowed, 0, size)

    def face(self, name):
        return {self.edge[name]: 1}

    def wedge(self, *args):
        out = {0: 1}
        for term in args:
            x = self.face(term) if isinstance(term, str) else term
            ans = Counter()
            for a, v in out.items():
                for b, w in x.items():
                    parity = 0
                    for e in bits(a):
                        assert b & ~self.compatible[e] == 0, "invalid product"
                        parity ^= bin(b & (e - 1)).count("1") & 1
                    ans[a | b] += (-1) ** parity * v * w
            out = {key: v for key, v in ans.items() if v}
        return out

    def vertical(self, n):
        return self.wedge(
            *(
                sub(self.face("V" + str(i)), self.face("U" + str(i)))
                for i in range(1, n + 1)
            )
        )

    def check(self, chain, allowed, size):
        for m in chain:
            assert not (m & ~allowed) and bin(m).count("1") == size
            for bit in bits(m):
                assert not ((m ^ bit) & ~self.compatible[bit])

    def homologous(self, allowed, lhs, rhs, filler):
        self.check(lhs, allowed, self.n + 1)
        self.check(rhs, allowed, self.n + 1)
        self.check(filler, allowed, self.n + 2)
        assert not bd(lhs) and not bd(rhs)
        assert sub(lhs, rhs) == bd(filler)


def common_dual(G, targets, witness):
    """Solve signed boundary equations on copies identified only on old chains.

    Return a cochain vanishing on every boundary and evaluating to one on
    witness. All actual certificates are checked over Z, including when
    rational arithmetic is used internally to find a pivot.
    """
    assert not bd(witness)
    G.check(witness, G.old, G.n + 1)
    tag = G.all + 1

    def equations():
        for k, allowed in enumerate(targets):
            assert G.old & ~allowed == 0
            for m in G.faces(allowed, G.n + 2):
                if k and not m & ~G.old:
                    continue
                yield {
                    (i if not i & ~G.old else i | (tag * k)): v
                    for i, v in terms(m).items()
                }

    rows = {}
    count = 0
    for row in equations():
        count += 1
        while row:
            p = max(row)
            a = row.pop(p)
            if p in rows:
                axpy(row, -a, rows[p])
                continue
            if a == -1:
                row = {j: -v for j, v in row.items()}
            elif a != 1:
                row = {j: Fraction(v) / a for j, v in row.items()}
            rows[p] = row
            break

    reduced = witness.copy()
    free = {}
    while reduced:
        p = max(reduced)
        a = reduced.pop(p)
        if p in rows:
            axpy(reduced, -a, rows[p])
        else:
            free[p] = a
    assert free, "old discrepancy vanishes over Q"
    # Generalized Bezout on the free coordinates of the discrepancy.
    cochain = {}
    divisor = 0
    for i, a in free.items():
        a = Fraction(a)
        assert a.denominator == 1
        a = a.numerator
        new = gcd(divisor, abs(a))
        if not divisor:
            cochain = {i: 1 if a > 0 else -1}
        else:
            r = pow(a // new, -1, divisor // new)
            coef = (new - r * a) // divisor
            cochain = {j: v * coef for j, v in cochain.items()}
            cochain[i] = r
        divisor = new
        if divisor == 1:
            break
    assert divisor == 1
    for p in sorted(rows):
        v = -evaluate(cochain, rows[p])
        if v:
            assert int(v) == v
            cochain[p] = int(v)

    # Replay all equations in Z, without using the row echelon form.
    assert evaluate(cochain, witness) == 1
    for k, allowed in enumerate(targets):
        for m in G.faces(allowed, G.n + 2):
            assert not sum(
                (-1) ** i
                * cochain.get(
                    (m ^ b) if not (m ^ b) & ~G.old else (m ^ b) | (k * tag), 0
                )
                for i, b in enumerate(bits(m))
            )
    return (count, len(rows), len(cochain))


def variable_tail(n):
    G = Grid(
        n, {"a": "zx", "b": "zy", "d": "yu", "e": "xu"}, {"f": (1, "w"), "g": (4, "z")}
    )
    W, E = G.wedge, G.face
    base = G.old ^ G.edge["d"] ^ G.edge["e"]
    center = base | G.edge["f"] | G.edge["g"]
    T, D = "U" + str(n), "V" + str(n)
    B = G.vertical(n - 1)
    v = W(sub(E(T), E("f")), B)
    old = W(sub(E("a"), E("b")), sub(E(T), E(D)), B)
    c1 = W(sub(E("a"), E("g")), v)
    c2 = W(sub(E("g"), E("b")), v)
    G.check(old, base, n + 1)
    G.homologous(center, plus(c1, c2), old, W(sub(E("a"), E("b")), D, "f", B))
    for tail, target, oldedge, term in (("d", "a", "b", c1), ("e", "b", "a", c2)):
        branch = center | G.edge[tail]
        G.homologous(branch, term, {}, W(tail, term))
        # This vertex map fixes the common f-only intermediate space.
        target_bit = G.edge[target]
        for pair in G.faces(branch, 2):
            image = 0
            for x in bits(pair):
                image |= target_bit if x in (G.edge[tail], G.edge["g"]) else x
            for x in bits(image):
                assert not ((image ^ x) & ~G.compatible[x])
        marker = G.edge[oldedge] | sum(
            G.edge[("V" if (n - i) % 2 else "U") + str(i)] for i in range(1, n + 1)
        )
        assert abs(old[marker]) == 1
        possible = branch
        for x in bits(marker):
            possible &= G.compatible[x]
        assert possible == 0


C4 = {"a": "pr", "b": "ps", "c": "qr", "d": "qs"}


def c4_pairs(G, f, g, h, v, t1, t2, t4, single):
    """Rows read in role order. In the reflected length-one check they swap."""
    W = G.wedge
    assert not bd(v)
    assert bd(t1) == bd(t2) == bd(t4) == v
    L12, L14, L24 = sub(t1, t2), sub(t1, t4), sub(t2, t4)
    mid = {} if single else W(g, t2)
    x12 = lin((1, W(f, t1)), (-1, mid), (-1, W(f, g, v)))
    x14 = lin((1, W(f, t1)), (-1, W(h, t4)), (-1, W(f, h, v)))
    x24 = lin((1, mid), (-1, W(h, t4)), (-1, W(g, h, v)))
    assert (bd(x12), bd(x14), bd(x24)) == (L12, L14, L24)
    triple = W(f, g, h, v)
    assert sub(sub(x14, x12), x24) == bd(triple)
    return (L12, L14, L24, x12, x14, x24, triple)


def multiply(G, x, y):
    """Product of cochains in the exterior algebra modulo nonmatchings."""
    result = Counter()
    for i, u in x.items():
        allowed = G.all
        for b in bits(i):
            allowed &= G.compatible[b]
        for j, v in y.items():
            if j & ~allowed:
                continue
            inv = sum(bin(j & (b - 1)).count("1") for b in bits(i))
            result[i | j] += u * v * (-1) ** inv
    return {i: v for i, v in result.items() if v}


def recurrence(G, targets, t1, t2, t4, discrepancy):
    """Raw integral dual cocycles, with the current grid prefix as domain."""
    E = G.face

    def prod(*items):
        val = {0: 1}
        for item in items:
            val = multiply(G, val, E(item) if isinstance(item, str) else item)
        return val

    def omit(x, i, *rows):
        bad = sum(b for b, ends in G.end.items() if any((i, r) in ends for r in rows))
        return {m: v for m, v in x.items() if not m & bad}

    def omega(mask):
        return {b: 1 for b in bits(mask)}

    for i in range(1, G.n + 1):
        V = E("V" + str(i))
        if i == 1:
            P, R, A, Q = {0: 1}, {}, {}, {}
        else:
            H, M, L = [E(x + str(i)) for x in "HML"]
            P0, R0, A0 = P, R, A
            P = prod(P0, plus(E("V" + str(i - 1)), H))
            R = plus(A0, prod(P0, M))
            Q = plus(A0, prod(R0, H))
            A = plus(prod(Q, V), prod(P0, plus(H, M), L))
            assert omit(Q, i, 1, 2, 4) == omit(R, i, 1, 2, 4) == A0
        D = prod(P, V)
        mask = sum(b for b in bits(G.grid) if all(t[0] <= i for t in G.end[b]))
        om = omega(mask)
        assert not prod(A, om) and not prod(D, om)
        assert not omit(A, i, 4)
        assert omit(prod(P, om), i, 2) == omit(A, i, 2)
        assert omit(prod(P, om), i, 1) == omit(D, i, 1)
        assert omit(prod(R, om), i, 1) == omit(A, i, 1)
        assert not omit(prod(Q, om), i, 2, 4)

    assert (evaluate(A, t1), evaluate(A, t2), evaluate(A, t4)) == (0, -1, 0)
    old = prod(plus(E("b"), E("c")), A)
    assert evaluate(old, discrepancy) == 1
    ex = (-1) ** (G.n + 1)
    dual_r = lin(
        (1, old),
        (ex, prod("c", "g", P)),
        (ex, prod("b", "r", R)),
        (ex, prod("h", "r", R)),
        (-ex, prod("g", "h", Q)),
    )
    dual_s = lin(
        (1, old),
        (ex, prod("c", "g", P)),
        (ex, prod("c", "s", R)),
        (-ex, prod("g", "s", sub(P, R))),
        (-ex, prod("g", "h", sub(P, Q))),
    )
    for allowed, D in zip(targets, (dual_r, dual_s)):
        G.check(D, allowed, G.n + 1)
        assert {m: v for m, v in D.items() if not m & ~G.old} == old
        assert not prod(D, omega(allowed))
        for m in G.faces(allowed, G.n + 2):
            assert evaluate(D, terms(m)) == 0
    return (len(old), len(dual_r), len(dual_s))


def seam_check(G, targets, discrepancy):
    """Produce integral relative fillings ruling out a one-point seam rule."""
    assert G.n == 2
    for branch in targets:
        for row in (1, 2, 4):
            incident = sum(b for b, e in G.end.items() if (1, row) in e)

            def project(x):
                return {m: v for m, v in x.items() if m & incident}

            pivots = {}
            for m in G.faces(branch, 4):
                vec, path = project(terms(m)), {m: 1}
                while vec:
                    j = max(vec)
                    if j not in pivots:
                        assert abs(vec[j]) == 1
                        pivots[j] = vec, path
                        break
                    v, z = pivots[j]
                    scale = -vec[j] * v[j]
                    axpy(vec, scale, v)
                    axpy(path, scale, z)
            vec, filler = project(discrepancy), {}
            while vec:
                j = max(vec)
                v, z = pivots[j]
                scale = vec[j] * v[j]
                axpy(vec, -scale, v)
                axpy(filler, scale, z)
            G.check(filler, branch, 4)
            assert not project(sub(discrepancy, bd(filler)))


def c4_long(n):
    assert n >= 2
    G = Grid(n, C4, {"g": (2, "p"), "h": (4, "q"), "r": (1, "r"), "s": (1, "s")})
    W, E = G.wedge, G.face
    U, V = "U" + str(n - 1), "V" + str(n - 1)
    T, D, H, L = [x + str(n) for x in "UVHL"]
    B = G.vertical(n - 2)
    v = W(sub(E(V), E(U)), B)
    t1, t4 = W(D, v), W(T, v)
    t2 = W(plus(plus(W(U, L), W(L, H)), W(H, V)), B)
    center = G.old | G.edge["g"] | G.edge["h"]
    targets = []
    old = []
    ys = []
    for f, h14, h12, x, z in (("r", "b", "d", "d", "a"), ("s", "a", "c", "c", "b")):
        branch = center | G.edge[f]
        targets.append(branch)
        L12, L14, L24, x12, x14, x24, triple = c4_pairs(
            G, f, "g", "h", v, t1, t2, t4, False
        )
        y = sub(x24, W("a", L24))
        G.check(y, center, n + 1)
        ys.append(y)
        rhs = W(sub(E("b"), E("a")), L14) if f == "r" else W(sub(E("a"), E("b")), L12)
        old.append(rhs)
        filler = lin(
            (1, W(h14, x14)), (-1, W(h12, x12)), (-1, triple), (1, W(x, z, L12))
        )
        G.homologous(branch, y, rhs, filler)
    assert ys[0] == ys[1]
    discrepancy = W(sub(E("b"), E("a")), plus(L14, L12))
    assert discrepancy == sub(*old)
    if n == 2:
        seam_check(G, targets, discrepancy)
        print("C4 n=2: all six relative seam fillings OK", flush=True)
    return (
        common_dual(G, targets, discrepancy),
        recurrence(G, targets, t1, t2, t4, discrepancy),
    )


def short_branch_cocycle(G, branch, f, g, h, u):
    """Check the explicit integral cocycle on each three-join branch."""
    label = {"a": 1, "b": 0, "c": 0, "d": 1}

    def weight(t):
        return {"1": 1, "2": 7, "4": 0, "U": 0, "V": 1}[t[0]]

    def across(z, t):
        allowed = [e for e in C4 if z[1] not in C4[e] and t[1] not in C4[e]]
        assert len(allowed) == 1
        return label[allowed[0]] * (weight(t) - weight(z))

    def value(z, t):
        if z in C4:
            return 0 if t in C4 else label[z] * weight(t)
        if t in C4:
            return -label[t] * weight(z)
        if z[0] in "UV" or t[0] in "UV":
            return 0
        if {z, t} == {g, h}:
            # C(g,h) = C(f,h) - C(f,g).
            return (1 if z == g else -1) * (across(f, h) - across(f, g))
        return across(z, t)

    names = {v: k for k, v in G.edge.items()}
    cochain = {m: value(*(names[b] for b in bits(m))) for m in G.faces(branch, 2)}
    assert evaluate(cochain, u) == 1
    for m in G.faces(branch, 3):
        assert not evaluate(cochain, terms(m))


def c4_short():
    G = Grid(1, C4, {str(j) + x: (j, x) for j in (1, 2, 4) for x in "pqrs"})
    W, E = G.wedge, G.face
    g = "2p"
    v = {0: 1}
    AminusB = sub(E("d"), E("c"))
    u = W(AminusB, sub(E("V1"), E("U1")))
    eta = W(AminusB, sub(E(g), E("U1")))
    G.check(eta, G.old | G.edge[g], 2)
    fillers = []
    sizes = []
    for i, k, t1, t4 in ((1, 4, E("V1"), E("U1")), (4, 1, E("U1"), E("V1"))):
        h = str(k) + "q"
        center = G.old | G.edge[g] | G.edge[h]
        ys = []
        for x, h14, h12, other in (("r", "b", "d", "c"), ("s", "a", "c", "d")):
            f = str(i) + x
            branch = center | G.edge[f]
            L12, L14, L24, x12, x14, x24, triple = c4_pairs(
                G, f, g, h, v, t1, E(g), t4, True
            )
            y = sub(x24, W("d", L24))
            ys.append(y)
            G.check(y, center, 2)
            rhs = W(AminusB, L12) if x == "s" else W(sub(E("c"), E("d")), L14)
            if i == 1:
                assert rhs == (sub(u, eta) if x == "s" else lin((-1, u)))
            else:
                assert rhs == (lin((-1, eta)) if x == "s" else u)
            filler = lin(
                (1, W(h14, x14)),
                (-1, W(h12, x12)),
                (-1, triple),
                (1, W(other, h14, L14)),
            )
            G.homologous(branch, y, rhs, filler)
            fillers.append(filler)
            short_branch_cocycle(G, branch, f, g, h, u)
            sizes.append(common_dual(G, [branch], u))
        assert ys[0] == ys[1]
    full_filler = sub(sub(fillers[0], fillers[1]), sub(fillers[2], fillers[3]))
    G.homologous(G.all, lin((3, u)), {}, full_filler)

    # An explicit alternating 1-cochain on the full 12-join graph over F_3.
    def sigma(x, y):
        return 1 if {x, y} in (set("pr"), set("qs")) else -1

    def coeff(a, b):
        def h_edge(name):
            return name in C4

        def joining(name):
            return name[0] in "124"

        def phi(name):
            return {"1": 1, "2": -1, "4": 0, "V": 1, "U": 0}[name[0]]

        if h_edge(a) and not h_edge(b):
            return sigma(*C4[a]) * phi(b)
        if h_edge(b) and not h_edge(a):
            return -coeff(b, a)
        if joining(a) and joining(b):
            if (a[1] in "pq") != (b[1] in "pq"):
                return sigma(a[1], b[1]) * (phi(b) - phi(a))
        return 0

    names = {v: k for k, v in G.edge.items()}
    cochain = {m: coeff(*(names[b] for b in bits(m))) for m in G.faces(G.all, 2)}
    triangles = list(G.faces(G.all, 3))
    for m in triangles:
        assert evaluate(cochain, terms(m)) % 3 == 0
    assert evaluate(cochain, u) == 2
    return sizes, len(cochain), len(triangles), len(full_filler)


def main():
    N = int(sys.argv[1]) if len(sys.argv) > 1 else 6
    assert N >= 2
    print(
        "C4 n=1: branch (equations, rank, dual support), full edge and triangle",
        "counts, 3u filler support:",
        c4_short(),
        flush=True,
    )
    for n in range(1, N + 1):
        variable_tail(n)
        print(
            f"variable n={n}: chains, maximal faces and simplicial maps OK", flush=True
        )
        if n >= 2:
            print(
                f"C4 n={n}: (equations, rank, dual support), (formula old, r, s supports) = {c4_long(n)}",
                flush=True,
            )
    print("All exact signed raw-grid checks passed.")


if __name__ == "__main__":
    main()

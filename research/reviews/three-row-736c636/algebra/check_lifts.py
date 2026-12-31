"""Independent integral chain-map test for the labelled column transitions.

Run with Python 3.9+ without -O. No files or external packages are needed.
This program constructs a map FROM the claimed direct sum TO the complex
built one edge at a time. A test on every exact-mask quotient of its mapping
cone certifies a filtered equivalence for each tested input.
"""
import argparse
from itertools import permutations
from collections import defaultdict, Counter, deque

assert __debug__


def unit(x, a=1):
    return {x: a} if a else {}


def axpy(x, a, y):
    if a:
        for t, b in y.items():
            v = x.get(t, 0) + a*b
            if v:
                x[t] = v
            else:
                x.pop(t, None)
    return x


def summ(*v):
    x = {}
    for t in v:
        axpy(x, 1, t)
    return x


def neg(v):
    return {x: -a for x, a in v.items()}


def lin(v, f):
    x = {}
    for a, coefficient in v.items():
        axpy(x, coefficient, f(a))
    return x


def verify(X):
    for name, (q, m, d) in X.items():
        for x, b in d.items():
            assert b and X[x][0] == q-1 and (X[x][1] & ~m) == 0, (name, x, q, m)
        assert not lin(d, lambda x: X[x][2]), name


def params(k):
    return k % 3, (2*k+1)//3, int(k % 3 == 1)


def word(k):
    return [1 << ((i + (1+k) % 3) % 3) for i in range(k)]


def anchor(k):
    return next(i for i, a in enumerate(word(k)) if a != 2)


def model(S, k=0):
    X = {}
    def add(x, q, s, *terms):
        assert x not in X
        X[x] = (q, s, summ(*terms))
    if S.startswith("J"):
        add("x", 0, int(S[1:]))
    if S == "D":
        add("x", 0, 0)
        for i in (3, 4):
            add("e%d" % i, 1, i, unit("x"))
        add("r", 2, 7, unit("e4"), unit("e3", -1))
    if S == "E":
        add("x5", 0, 5)
        add("x6", 0, 6)
        add("e", 1, 7, unit("x6"), unit("x5", -1))
    if S == "G":
        add("x", 0, 0)
        for i in (1, 2, 6):
            add("e%d" % i, 1, i, unit("x"))
        add("r", 2, 7, unit("e1"), unit("e6", -1))
    if S in ("A", "B"):
        a = S == "A"
        r, p, l = params(k)
        for i in range(p+1):
            if a or i >= l:
                add(f"v{i}", 0, 2 if a and i < l else 0)
            if i or (not a and l == 0):
                add(f"a{i}", 1, 3 if a else 1, unit(f"v{i}"),
                    unit(f"v{i-1}", -1) if i and (a or i > l) else {})
            if i or r == 2:
                add(f"b{i}", 1, 5 if a else 2, unit(f"v{i}"))
            if i:
                add(f"r{i}", 2, 7, unit(f"a{i}"), unit(f"b{i}", -1), unit(f"g{i}"))
            if not a or i < p:
                add(f"g{i+1}", 1, 6 if a else 5 if i < l else 4,
                    unit(f"v{i}") if a or i >= l else {})
        if a:
            add("mu", 1, 3, unit(f"v{p}"))
            add("nu", 1, 6, unit(f"v{p}"))
        else:
            add("L", 1, 6, unit(f"v{l}"))
            add("R", 1, 3, unit(f"v{p}"))
            add("rL", 2, 7, unit(f"a{l}"), unit("L", -1))
            add("rR", 2, 7, unit(f"g{p+1}"), unit("R", -1))
    if S == "C":
        if k == 0:
            add("v0", 0, 3)
            add("z", 1, 7, unit("v0"))
        else:
            labels = word(k)
            for i, m in enumerate(labels):
                add(f"v{i}", 0, m)
                if i:
                    add(f"e{i}", 1, m | labels[i-1], unit(f"v{i}"), unit(f"v{i-1}", -1))
            add("z", 1, 7, unit(f"v{anchor(k)}"))
    assert X
    verify(X)
    return X


def raw(X, order):
    # Use the actual cone rule for five new edges, including old endpoints.
    # Old vertices are bits 8,16,32. The three fresh vertices use bits 1,2,4.
    C = {(x, 0, 0): (q, m << 3, {(y, 0, 0): a for y, a in d.items()})
         for x, (q, m, d) in X.items()}
    for e in (*order, 6, 3):
        h = e in (1, 2, 4)
        endpoints = (e << 3) | e if h else e
        def cone(t):
            x, H, V = t
            return (x, H | e, V) if h else (x, H, e)
        for t, (q, m, d) in list(C.items()):
            if not endpoints & m:
                C[cone(t)] = (q+1, m | endpoints,
                              summ(unit(t), {cone(y): -a for y, a in d.items()}))
    # Reorient by moving the old generator left of the horizontals.
    def sign(t):
        x, H, _ = t
        b = [i for i in reversed(order) if i & H]
        inv = sum(i > j for n, i in enumerate(b) for j in b[n+1:])
        return (-1)**(len(b)*X[x][0] + inv)
    signs = {t: sign(t) for t in C}
    C = {t: (q, m & 7, {y: a*signs[t]*signs[y] for y, a in d.items()})
         for t, (q, m, d) in C.items()}
    verify(C)
    return C


def old_solvers(X, S, k):
    # Integer back substitution for boundaries in each old restriction.
    result = {}
    for H in range(8):
        P = {}
        first = None
        if S == "B" and k % 3 == 0 and H == 1:
            first = "L"
        if S == "G" and H == 1:
            first = "e6"
        for x in sorted(X, key=lambda t: (t != first, S == "A" and t != "mu" and t[0] != "a")):
            if X[x][1] & H:
                continue
            v = X[x][2].copy()
            pre = unit(x)
            while v:
                y = min(v)
                if y not in P:
                    assert abs(v[y]) == 1
                    if v[y] < 0:
                        v, pre = neg(v), neg(pre)
                    P[y] = (v, pre)
                    break
                z, w = P[y]
                c = -v[y]
                axpy(v, c, z)
                axpy(pre, c, w)
        result[H] = P
    return result


def ats(v, h):
    return {(x, h, 0): c for x, c in v.items()}


def cone(v, V):
    assert all(not z and not h & V for x, h, z in v)
    return {(x, h, V): c for (x, h, z), c in v.items()}


def ab_top(S, k, x):
    # Leading terms of horizontal representatives. These fix the integral
    # basis, but omit all corrections at proper submasks.
    r, p, l = params(k)
    _, _, ll = params(k+1)
    a = S == "A"
    name, j = x[0], int(x[1:])
    i = j - int(r != 1)
    def A(t):
        if a:
            return summ(unit("mu"), *(unit(f"a{d}", -1) for d in range(t+1, p+1)))
        return summ(*(unit(f"a{d}") for d in range(l, t+1)))
    def G(t):
        return unit("nu" if a and t == p else f"g{t+1}")
    def w(t):
        if t == -1:
            return summ(unit("b0"), neg(A(0)))
        return summ(G(t), neg(A(t)))
    def w6(t):
        # Old restriction to 6. Walk from the distinguished basis element w_l.
        v = summ(G(l), unit("L", -1))
        for d in range(min(t, l)+1, max(t, l)+1):
            axpy(v, 1 if t < l else -1, summ(unit(f"b{d}"), neg(G(d))))
        return v
    def w3(t):
        return summ(unit("R" if t == p else f"b{t+1}"), neg(A(min(t+1, p))))
    if name == "v":
        if a and j == 0 and r == 0:
            return ats(unit("v0"), 2)
        return ats(w(i), 0)
    if a:
        return ats(unit(f"v{i}", -1), {"a": 3, "b": 5, "g": 6, "r": 7}[name])
    if name == "r":
        return ats(unit(f"v{i}"), 7)
    if name == "b":
        return ats(neg(w(i)), 2)
    if name == "a":
        return ats(summ(neg(w6(i)), w6(i-1) if j > ll else {}), 1)
    if name == "g":
        if r == 0 and j == 1:
            return ats(unit("v0", -1), 5)
        return ats(neg(w3(i-1)), 4)
    raise ValueError(x)


def horizontal_model(S, k):
    # Return the full principal summand, its horizontal part, and the
    # initial representative on the highest mask of each horizontal cell.
    next_name, t, shift, omit = {
        "J7": ("A", 0, 0, ("mu", "nu")),
        "J3": ("D", 0, 0, ("e3", "r")),
        "D": ("E", 0, 2, ()),
        "E": ("G", 0, 0, ("e6", "r")),
        "G": ("B", 0, 1, ("L", "R", "rL", "rR")),
        "A": ("A", k+1, 1, ("mu", "nu")),
        "B": ("B", k+1, 1, ("L", "R", "rL", "rR")),
        "C": ("C", k+1, 1, ("z",))
    }[S]
    D = {x: (q+shift, m, d) for x, (q, m, d) in model(next_name, t).items()}
    R = {x: z for x, z in D.items() if x not in omit}
    if S == "G":
        R["y"] = (2, 3, {})
        R["u"] = (3, 7, summ(unit("y"), unit("a0"), unit("g1", -1)))
    verify(R)
    if S in ("A", "B"):
        return D, R, {x: ab_top(S, k, x) for x in R}
    if S == "C":
        lead = {}
        W = word(k+1)
        for j, t in enumerate(W):
            v = f"v{max(0, j-1)}"
            lead[f"v{j}"] = ats(unit(v), t)
            if j:
                lead[f"e{j}"] = ats(unit(v, 1 if t > W[j-1] else -1), t | W[j-1])
        return D, R, lead
    lead = {
        "J7": {"v0": ats(unit("x"), 0)},
        "J3": {"x": ats(unit("x"), 0), "e4": ats(unit("x"), 4)},
        "D": {"x5": ats(unit("x"), 5), "x6": ats(unit("x"), 6), "e": ats(unit("x"), 7)},
        "E": {"x": ats(unit("x5"), 0), "e1": ats(unit("x6"), 1), "e2": ats(unit("x5"), 2)},
        "G": {"v0": ats(summ(unit("e1"), unit("e2", -1)), 0),
              "a0": ats(summ(unit("e2"), unit("e6", -1)), 1),
              "g1": ats(summ(unit("e2"), unit("e1", -1)), 4),
              "y": ats(unit("x"), 3), "u": ats(unit("x"), 7)}
    }[S]
    return D, R, lead


def lift(S, k, X, Y, R, lead):
    # Solve dF=Fd independently of any perturbation formula. Only old
    # differentials may be inverted at a fixed exact horizontal mask.
    P = old_solvers(X, S, k)
    f = {}
    for x in sorted(R, key=lambda z: R[z][0]):
        q, U, d = R[x]
        v = lead[x].copy()
        err = summ(lin(v, lambda y: Y[y][2]), neg(lin(d, f.__getitem__)))
        assert all(h != U and not h & ~U and not V for _, h, V in err)
        for H in range(U-1, -1, -1):
            if H & ~U:
                continue
            val = {y: c for (y, h, V), c in err.items() if h == H}
            adj = {}
            while val:
                y = min(val)
                assert y in P[H], (S, k, x, H, val)
                z, w = P[H][y]
                a = -val[y]
                axpy(val, a, z)
                axpy(adj, a, w)
            correction = ats(adj, H)
            axpy(v, 1, correction)
            axpy(err, 1, lin(correction, lambda y: Y[y][2]))
        assert not err, (S, k, x, err)
        f[x] = v
    return f


def extend(S, k, D, f):
    # Insert the end cells. Use the explicit triangular corrections for all
    # additional copies of J and C. Each correction is verified afterwards.
    F = {x: v for x, v in f.items() if x in D}
    def point(m, v, q=2):
        tag = ("pt", len(D))
        D[tag] = (q, m, {})
        F[tag] = v
    def pair(m, v, u):
        j = len(D)
        D["bot", j] = (2, m, {})
        D["top", j] = (3, 7, unit(("bot", j)))
        F["bot", j] = v
        F["top", j] = u
    if S == "J7":
        F["mu"] = cone(f["v0"], 3)
        F["nu"] = cone(f["v0"], 6)
    if S == "J3":
        F["e3"] = cone(f["x"], 3)
        F["r"] = cone(f["e4"], 3)
        point(6, summ(cone(f["x"], 6), neg(f["e4"])), 1)
    if S == "E":
        F["e6"] = cone(f["x"], 6)
        F["r"] = cone(f["e1"], 6)
        point(3, summ(cone(f["x"], 3), neg(f["e1"])), 1)
    if S == "A":
        _, p, l = params(k+1)
        F["mu"] = cone(f[f"v{p}"], 3)
        F["nu"] = cone(f[f"v{p}"], 6)
        for j in range(l, p):
            t = f[f"v{j}"]
            point(6, summ(cone(t, 6), neg(f[f"g{j+1}"])))
            point(3, summ(cone(t, 3), neg(F["mu"]),
                          *(f[f"a{i}"] for i in range(j+1, p+1))))
        assert p-l == (2*k+2)//3
    if S in ("B", "G"):
        _, p, l = params(k+1 if S == "B" else 0)
        F["L"] = cone(f[f"v{l}"], 6)
        F["R"] = cone(f[f"v{p}"], 3)
        F["rL"] = cone(f[f"a{l}"], 6)
        F["rR"] = cone(f[f"g{p+1}"], 3)
        for j in range(l, p):
            y = cone(f[f"v{j}"], 3)
            U = f[f"r{j+1}"]
            pair(3, summ(y, f[f"a{j+1}"], neg(f[f"b{j+1}"])),
                 summ(U, neg(cone(f[f"g{j+1}"], 3))))
        for j in range(l+1, p+1):
            y = cone(f[f"v{j}"], 6)
            v = summ(y, neg(F["L"]))
            U, E = F["rL"].copy(), f[f"a{l}"].copy()
            for i in range(l+1, j+1):
                axpy(v, 1, f[f"g{i}"])
                axpy(v, -1, f[f"b{i}"])
                axpy(U, 1, f[f"r{i}"])
                axpy(E, 1, f[f"a{i}"])
            pair(6, v, summ(U, neg(cone(E, 6))))
        if S == "G":
            pair(3, summ(f["y"], f["a0"], neg(F["R"])), summ(f["u"], F["rR"]))
        else:
            assert p-l == (2*k+2)//3
    if S == "C":
        i = anchor(k+1)
        labels = word(k+1)
        F["z"] = cone(f[f"v{i}"], 7-labels[i])
        for j, m in enumerate(labels):
            if j != i and m != 2:
                assert j > i
                point(7, summ(cone(f[f"v{j}"], 7-m), neg(F["z"]),
                              *(neg(f[f"e{a}"]) for a in range(i+1, j+1))))
        assert sum(isinstance(x, tuple) for x in D) == (2*k)//3
    verify(D)
    assert D.keys() == F.keys()
    return F


def cancel(X):
    # Quotient by a contractible pair u,du with a unit at an equal-label
    # row v. All remaining generators keep their labels and degrees.
    d = {x: c.copy() for x, (_, _, c) in X.items()}
    cols = defaultdict(set)
    todo = deque()
    def enter(x, y, a):
        cols[y].add(x)
        if X[x][1] == X[y][1] and abs(a) == 1:
            todo.append((x, y))
    for x, w in d.items():
        for y, a in w.items():
            enter(x, y, a)
    while todo:
        u, v = todo.popleft()
        if u not in d or abs(d[u].get(v, 0)) != 1:
            continue
        du = d.pop(u)
        for row in du:
            cols[row].remove(u)
        c = du.pop(v)
        for row in d.pop(v):
            cols[row].remove(v)
        for x in cols.pop(u, ()):
            d[x].pop(u)
        for x in cols.pop(v, ()):
            a = -c*d[x].pop(v)
            for y, b in du.items():
                w = d[x].get(y, 0) + a*b
                if w == 0:
                    d[x].pop(y)
                    cols[y].remove(x)
                else:
                    d[x][y] = w
                    enter(x, y, w)
    out = {x: (*X[x][:2], v) for x, v in d.items()}
    verify(out)
    return out


def test(S, k, order):
    X = model(S, k)
    Y = raw(X, order)
    D, R, lead = horizontal_model(S, k)
    f = lift(S, k, X, Y, R, lead)
    F = extend(S, k, D, f)
    cone_map = {(0, y): (q, m, {(0, x): a for x, a in d.items()})
                for y, (q, m, d) in Y.items()}
    for x, (q, m, d) in D.items():
        assert all(Y[y][0] == q and not Y[y][1] & ~m for y in F[x]), (S, k, x)
        assert lin(F[x], lambda y: Y[y][2]) == lin(d, F.__getitem__), (S, k, x)
        cone_map[1, x] = (q+1, m, {(0, y): a for y, a in F[x].items()})
        cone_map[1, x][2].update({(1, z): -c for z, c in d.items()})
    verify(cone_map)
    # Every elimination in the full mapping cone must be within a single
    # mask. This simultaneously contracts its eight graded pieces.
    rem = cancel(cone_map)
    assert not rem, (S, k, order, list(rem)[:8])
    # An additional check of the terminal groups for all restrictions.
    for mask in range(8):
        rest = {x: (q, 0, d) for x, (q, m, d) in X.items() if not m & ~mask}
        small = cancel(rest)
        assert all(q in (0, 1) and not d for q, _, d in small.values())
        if mask == 7:
            betti = Counter(q for q, _, _ in small.values())
            expected = {1: 1+(2*k+2)//3} if S in ("A", "B") else (
                {1: 1} if S == "G" else {} if S in ("D", "C") else {0: 1})
            assert betti == expected, (S, k, betti)
    return len(Y), len(D)


def transitions(through):
    n, size, target, orders = 0, 0, 0, 0
    inputs = [(s, 0) for s in ("J3", "J7", "D", "E", "G")]
    inputs.extend((s, k) for k in range(through+1) for s in ("A", "B", "C"))
    for s, k in inputs:
        a, b = test(s, k, (2, 4, 1))
        n += 1
        size += a
        target += b
        if k <= 5:
            for order in permutations((1, 2, 4)):
                if order != (2, 4, 1):
                    assert test(s, k, order) == (a, b)
                    orders += 1
    print(f"{n} transitions through k={through}. Raw cells {size}, output cells {target}.")
    print(f"{orders} extra tests in other horizontal orders. All filtered cones contracted.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--through", type=int, default=18)
    transitions(parser.parse_args().through)

"""Direct check on unreduced integral TX without computing a transferred differential.

For each old filling u at mask H put u_H and its FULL boundary in a list K.
Do the same for the allowed vertical copies of u_H. Then lift the stated
output basis Z to raw vectors L. Verify the two facts
  [K,L] is an integral labelled basis with a labelled inverse,
  d L - L d_Z has all its columns in K.
Thus TX/K is exactly Z and the kernel is a direct sum of labelled disks.
No horizontal perturbation formula is used. Python 3.9+, standard library.
"""

from integral_diagrams import Matrix, model, rules, bits, mirror


class V(dict):
    def axpy(self, b, other):
        for i, a in other.items():
            x = self.get(i, 0) + b * a
            if x:
                self[i] = x
            else:
                self.pop(i, None)
        return self

    def __add__(self, other):
        return V(self).axpy(1, other)

    def __sub__(self, other):
        return V(self).axpy(-1, other)

    def __neg__(self):
        return V().axpy(-1, self)


def unit(i):
    return V({i: 1})


def tags(state):
    name, k = state
    if name == "J":
        return ["x"]
    if name == "D":
        return ["x", "e4", "e3", "r"]
    if name == "E":
        return ["x5", "x6", "r"]
    if name == "G":
        return ["x", "e1", "e2", "e6", "r"]
    if name == "C":
        if not k:
            return ["v0", "t"]
        return ["v%d" % i for i in range(k)] + ["d%d" % i for i in range(k - 1)] + ["t"]
    p, l, I = params(k)
    if name == "A":
        return (
            ["v%d" % i for i in range(p + 1)]
            + ["a%d" % i for i in range(1, p + 1)]
            + ["b%d" % i for i in I]
            + ["g%d" % i for i in range(1, p + 1)]
            + ["mu", "nu"]
            + ["r%d" % i for i in range(1, p + 1)]
        )
    if name == "B":
        return (
            ["v%d" % i for i in range(l, p + 1)]
            + ["a%d" % i for i in range(l, p + 1)]
            + ["b%d" % i for i in I]
            + ["g%d" % i for i in range(1, p + 2)]
            + ["L", "R", "rL", "rR"]
            + ["r%d" % i for i in range(1, p + 1)]
        )
    raise ValueError(state)


def params(k):
    p = (2 * k + 1) // 3
    return p, int(k % 3 == 1), range(int(k % 3 != 2), p + 1)


def apply(cols, v):
    out = V()
    for i, b in v.items():
        out.axpy(b, cols[i])
    return out


class Test:
    def __init__(self, state):
        self.state = state
        X = model(state)
        self.x = {t: unit(i) for i, t in enumerate(tags(state))}
        assert len(self.x) == len(X)
        Y = Matrix()
        self.Y = Y
        horizontal = {}
        for h in range(8):
            for i, l in enumerate(X.lab):
                if l & h:
                    continue
                ds = [(horizontal[j, h], a) for j, a in X.boundary[i].items()]
                rows = [b for b in (1, 2, 4) if h & b]
                ds.extend(
                    (horizontal[i, h ^ b], (-1) ** (X.dim[i] + r))
                    for r, b in enumerate(rows)
                )
                horizontal[i, h] = Y.add(X.dim[i] + bits(h), h, *ds)
        vertical = {}
        n = len(Y)
        for v in (3, 6):
            for i in range(n):
                if Y.lab[i] & v:
                    continue
                ds = [(i, 1)] + [(vertical[j, v], -a) for j, a in Y.boundary[i].items()]
                vertical[i, v] = Y.add(Y.dim[i] + 1, Y.lab[i] | v, *ds)
        self.horizontal = horizontal
        self.vertical = vertical
        self.pivots = {}
        self.maxentry = 1
        Y.check()

    def h(self, x, mask=0):
        return V({self.horizontal[i, mask]: a for i, a in x.items()})

    def v(self, m, y):
        return V({self.vertical[i, m]: a for i, a in y.items()})

    def reduce(self, z):
        z = V(z)
        while True:
            t = next((t for t in z if t in self.pivots), None)
            if t is None:
                return z
            w = self.pivots[t]
            z.axpy(-z[t] * w[t], w)

    def insert(self, z, q, l):
        Y = self.Y
        assert all(Y.dim[i] == q and Y.lab[i] & ~l == 0 for i in z)
        w = self.reduce(z)
        t = next((t for t in w if Y.lab[t] == l and abs(w[t]) == 1), None)
        if t is None:
            raise AssertionError(("no equal-label unit pivot", self.state, q, l, w))
        self.pivots[t] = w
        self.maxentry = max(self.maxentry, max(map(abs, w.values())))

    def pair(self, y, l):
        q = self.Y.dim[next(iter(y))]
        self.insert(y, q, l)
        self.insert(apply(self.Y.boundary, y), q - 1, l)

    def lifts(self, h, items):
        for u in items:
            y = self.h(u, h)
            self.pair(y, h)
            for m in (3, 6):
                if not (m & h):
                    self.pair(self.v(m, y), m | h)

    def verify(self, parts):
        expected = []
        for state, r, reflect, mult in rules(self.state):
            expected.extend([(state, r, reflect)] * mult)
        assert len(parts) == len(expected)
        Z = Matrix()
        L = []
        for (state, r, reflect), named in zip(expected, parts):
            Z.plus(model(state), r, reflect)
            ts = tags(state)
            assert set(ts) == set(named), (self.state, ts, named.keys())
            L.extend(named[t] for t in ts)
        Z.check()
        assert len(L) == len(Z)
        K = len(self.pivots)
        assert K + len(Z) == len(self.Y)
        for j, w in enumerate(L):
            residual = apply(self.Y.boundary, w) - apply(L, Z.boundary[j])
            assert not self.reduce(residual), (self.state, j, residual)
        for j, w in enumerate(L):
            self.insert(w, Z.dim[j], Z.lab[j])
        assert len(self.pivots) == len(self.Y)
        return len(self.Y), K // 2, len(Z), self.maxentry

    def path(self):
        x, h, v = self.x, self.h, self.v
        k = self.state[1]
        if not k:
            self.lifts(0, [x["t"]])
            y = h(x["v0"], 4)
            return [dict(v0=y, t=v(3, y))]
        old = [1 << ((k + 1 + i) % 3) for i in range(k)]
        for H in range(8):
            lifts = [
                x["d%d" % i] for i in range(k - 1) if H & (old[i] | old[i + 1]) == 0
            ]
            if H == 0:
                lifts.append(x["t"])
            self.lifts(H, lifts)
        new = [1 << ((k + 2 + i) % 3) for i in range(k + 1)]
        # One representative for each horizontal run, using its leftmost vertex.
        y = [h(x["v%d" % max(0, j - 1)], c) for j, c in enumerate(new)]
        z = {"v%d" % i: u for i, u in enumerate(y)}
        for i in range(k):
            a, b = new[i : i + 2]
            t = h(x["v%d" % i], a | b)
            z["d%d" % i] = t if a < b else -t

        def path(i, j):
            if i > j:
                return -path(j, i)
            out = V()
            for a in range(i, j):
                out.axpy(1, z["d%d" % a])
            return out

        allowed = [i for i, c in enumerate(new) if c != 2]
        first = allowed[0]
        t = v(new[first] ^ 7, y[first])
        z["t"] = t + path(first, (k + 1) // 2)
        return [z] + [
            dict(x=v(new[j] ^ 7, y[j]) - t - path(first, j)) for j in allowed[1:]
        ]

    def families(self):
        name, k = self.state
        x, h, v = self.x, self.h, self.v
        p, l, I = params(k)
        new_p, new_l, new_I = params(k + 1)
        offset = int(k % 3 != 1)
        first = -int(k % 3 == 2)
        a, g = {}, {}
        if name == "A":
            a[p] = x["mu"]
            for i in reversed(range(p)):
                a[i] = a[i + 1] - x["a%d" % (i + 1)]
            g = {i: x["g%d" % (i + 1)] if i < p else x["nu"] for i in range(p + 1)}
        else:
            a[-1] = V()
            for i in range(p + 1):
                a[i] = a[i - 1] + x.get("a%d" % i, V())
            g = {i: x["g%d" % (i + 1)] for i in range(p + 1)}
        w = {i: g[i] - a[i] for i in range(p + 1)}
        if first == -1:
            w[-1] = x["b0"] - a[0]
        keys = range(first, p + 1)
        z = {"v%d" % (i + offset): h(w[i]) for i in keys}
        relations = [x[t] for t in x if t.startswith("r")]
        beta = [x["b%d" % i] for i in I]
        if name == "A":
            self.lifts(0, list(a.values()) + relations)
            self.lifts(1, g.values())
            self.lifts(2, beta)
            self.lifts(4, a.values())
            if k % 3 == 0:
                z["v0"] = h(x["v0"], 2)
            for i in range(l, p + 1):
                j = i + offset
                for t, H in [("a", 3), ("g", 6), ("r", 7)]:
                    z[t + str(j)] = -h(x["v%d" % i], H)
            for i in range(p + 1):
                z["b%d" % (i + offset)] = -h(x["v%d" % i], 5)
            z["mu"] = v(3, h(w[p]))
            z["nu"] = v(6, h(w[p]))
            A = {new_p: z["mu"]}
            for j in reversed(range(new_p)):
                A[j] = A[j + 1] - z["a%d" % (j + 1)]
            extra3 = [dict(x=v(3, h(w[i])) - A[i + offset]) for i in range(first, p)]
            extra6 = [
                dict(x=v(6, h(w[i])) - z["g%d" % (i + offset + 1)])
                for i in range(first, p)
            ]
            return [z] + extra3 + extra6
        af = [a[i] for i in range(l, p + 1)]
        gf = [g[i] for i in range(l, p + 1)]
        self.lifts(0, af + relations)
        self.lifts(1, ([x["L"]] + gf[1:]) if k % 3 == 0 else gf)
        for H in (2, 4, 6):
            self.lifts(H, af)
        self.lifts(3, gf)
        self.lifts(5, beta)
        # Choose explicit negative representatives of the three old restriction bases.
        e1 = {l: h(x["L"] - g[l], 1)}
        for i in range(l, first, -1):
            e1[i - 1] = e1[i] + h(g[i] - x["b%d" % i], 1)
        for i in range(l + 1, p + 1):
            e1[i] = e1[i - 1] + h(x["b%d" % i] - g[i], 1)
        e4 = {p: h(a[p] - x["R"], 4)}
        for i in range(first, p):
            e4[i] = h(a[i + 1] - x["b%d" % (i + 1)], 4)
        for i in keys:
            j = i + offset
            z["a%d" % j] = e1[i] if j == new_l else e1[i] - e1[i - 1]
            if j in new_I:
                z["b%d" % j] = -h(w[i], 2)
            z["g%d" % (j + 1)] = e4[i]
        if k % 3 == 0:
            z["g1"] = -h(x["v0"], 5)
        for i in range(l, p + 1):
            z["r%d" % (i + offset)] = h(x["v%d" % i], 7)
        z["L"] = v(6, h(w[first]))
        z["R"] = v(3, h(w[p]))
        z["rL"] = v(6, e1[first])
        z["rR"] = v(3, e4[p])
        extra3 = []
        for i in range(first, p):
            q = i + offset + 1
            F = z["b%d" % q] - z["a%d" % q]
            extra3.append(dict(v0=v(3, h(w[i])) - F, t=z["r%d" % q] - v(3, e4[i])))
        extra6 = []
        F, U = z["L"], z["rL"]
        for i in range(first + 1, p + 1):
            q = i + offset
            F = F + z["b%d" % q] - z["g%d" % q]
            U = U + z["r%d" % q]
            extra6.append(dict(v0=v(6, h(w[i])) - F, t=U - v(6, e1[i])))
        return [z] + extra3 + extra6

    def special(self):
        x, h, v = self.x, self.h, self.v
        if self.state == ("J", 7):
            t = h(x["x"])
            return [dict(v0=t, mu=v(3, t), nu=v(6, t))]
        if self.state == ("J", 3):
            t = h(x["x"])
            e = h(x["x"], 4)
            return [dict(x=t, e4=e, e3=v(3, t), r=v(3, e)), dict(x=v(6, t) - e)]
        if self.state[0] == "D":
            self.lifts(0, [x["e4"], x["r"]])
            for H in (1, 2, 3):
                self.lifts(H, [x["e4"]])
            self.lifts(4, [x["e3"]])
            return [dict(x5=h(x["x"], 5), x6=h(x["x"], 6), r=h(x["x"], 7))]
        if self.state[0] == "E":
            self.lifts(0, [x["r"]])
            t = h(x["x5"])
            a = h(x["x6"], 1)
            b = h(x["x5"], 2)
            return [dict(x=t, e1=a, e2=b, e6=v(6, t), r=v(6, a)), dict(x=v(3, t) - a)]
        assert self.state[0] == "G"
        self.lifts(0, [x["e1"], x["r"]])
        for H, name in [(1, "e6"), (2, "e1"), (4, "e1"), (5, "e2"), (6, "e1")]:
            self.lifts(H, [x[name]])
        t = h(x["e1"] - x["e2"])
        a = h(x["e2"] - x["e6"], 1)
        c = h(x["e2"] - x["e1"], 4)
        return [
            dict(v0=t, a0=a, g1=c, L=v(6, t), R=v(3, t), rL=v(6, a), rR=v(3, c)),
            dict(v0=h(x["x"], 3) + a - v(3, t), t=h(x["x"], 7) + v(3, c)),
        ]


def check(max_k):
    states = [("J", 7), ("J", 3), ("D", 0), ("E", 0), ("G", 0)]
    states.extend((n, k) for k in range(max_k + 1) for n in "ABC")
    cells = pairs = out = maximal = 0
    for state in states:
        T = Test(state)
        try:
            if state[0] in "AB":
                parts = T.families()
            elif state[0] == "C":
                parts = T.path()
            else:
                parts = T.special()
            a, b, c, m = T.verify(parts)
        except Exception:
            print("input", state, flush=True)
            raise
        cells += a
        pairs += b
        out += c
        maximal = max(maximal, m)
    print(
        "Exact integral labelled quotient verified on",
        len(states),
        "inputs,",
        cells,
        "raw cells,",
        pairs,
        "disk pairs,",
        out,
        "output cells. Max absolute pivot-vector entry:",
        maximal,
    )
    assert cells == 2 * pairs + out
    if max_k == 100:
        assert cells == 288721


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without optimization to enable checks")
    check(100)

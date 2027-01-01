"""Small independent semantic checks for ColumnHandoff, ColumnCopies and ColumnSum.
Input is the unmodified output of Lean -j1 Dump.lean.
Uses only Python 3 standard library. No source generator is consulted.
"""

from collections import Counter, defaultdict
from functools import lru_cache
from pathlib import Path

if not __debug__:
    raise RuntimeError("Run without optimization to enable checks")


def refl(m):
    return ((m & 1) << 2) | (m & 2) | ((m & 4) >> 2)


def inc(obj, ident, degree, mask, *terms):
    assert ident not in obj, ident
    obj[ident] = degree, mask, tuple(sorted(terms))


def check_obj(obj):
    for k, (d, m, t) in obj.items():
        bd = Counter()
        for v, c in t:
            dv, mv, tv = obj[v]
            assert dv + 1 == d and mv & m == mv, (k, v, d, dv, m, mv)
            for w, b in tv:
                bd[w] += c * b
        assert not any(bd.values())


# Local generator names follow the paper. At address i, g is gamma_(i+1).
@lru_cache(None)
def paper(name):
    out = {}

    def put(i, n, d, m, *ts):
        inc(out, (i, n), d, m, *ts)

    def plus(i, n):
        return ((i, n), 1)

    def minus(i, n):
        return ((i, n), -1)

    v, a, b, g, mu, nu, r, L, R, rL, rR, e, z, P = (
        10,
        11,
        12,
        13,
        14,
        15,
        16,
        17,
        18,
        19,
        20,
        21,
        22,
        28,
    )
    if name.startswith("J"):
        put(0, P, 0, int(name[1:]))
    elif name == "D":
        put(0, P, 0, 0)
        for h in [3, 4]:
            put(0, h, 1, h, plus(0, P))
        put(0, r, 2, 7, plus(0, 4), minus(0, 3))
    elif name == "E":
        for h in [5, 6]:
            put(0, h, 0, h)
        put(0, e, 1, 7, plus(0, 6), minus(0, 5))
    elif name == "G":
        put(0, P, 0, 0)
        for h in [1, 2, 6]:
            put(0, h, 1, h, plus(0, P))
        put(0, r, 2, 7, plus(0, 1), minus(0, 6))
    elif name == "C0":
        put(0, P, 0, 3)
        put(0, z, 1, 7, plus(0, P))
    elif name.startswith("C"):
        n = int(name[1:])
        colors = [int("241"[(n + i) % 3]) for i in range(n)]
        for i, c in enumerate(colors):
            put(i, v, 0, c)
            if i:
                put(i, e, 1, c | colors[i - 1], plus(i, v), minus(i - 1, v))
        first = next(i for i, c in enumerate(colors) if c != 2)
        put(first, z, 1, 7, plus(first, v))
    else:
        k = int(name[1:])
        p = (2 * k + 1) // 3
        lam = k % 3
        lo = int(lam == 1)
        I = range(int(lam != 2), p + 1)
        if name.startswith("A"):
            for i in range(p + 1):
                put(i, v, 0, 2 if i == 0 and lo == 1 else 0)
            for i in range(1, p + 1):
                put(i, a, 1, 3, plus(i, v), minus(i - 1, v))
                put(i - 1, g, 1, 6, plus(i - 1, v))
            for i in I:
                put(i, b, 1, 5, plus(i, v))
            put(p, mu, 1, 3, plus(p, v))
            put(p, nu, 1, 6, plus(p, v))
        else:
            for i in range(lo, p + 1):
                put(i, v, 0, 0)
                put(i, g, 1, 4, plus(i, v))
                if i == lo:
                    put(i, a, 1, 1, plus(i, v))
                else:
                    put(i, a, 1, 1, plus(i, v), minus(i - 1, v))
            if lo == 1:
                put(0, g, 1, 5)
            for i in I:
                put(i, b, 1, 2, plus(i, v))
            put(lo, L, 1, 6, plus(lo, v))
            put(p, R, 1, 3, plus(p, v))
            put(lo, rL, 2, 7, plus(lo, a), minus(lo, L))
            put(p, rR, 2, 7, plus(p, g), minus(p, R))
        for i in range(1, p + 1):
            put(i, r, 2, 7, plus(i, a), minus(i, b), plus(i - 1, g))
    check_obj(out)
    return out


def horizontal(X):
    Y = {}

    def at(k, h):
        return k[0], 100 * (1 + h) + k[1]

    for k, (q, m, t) in X.items():
        for h in range(8):
            if m & h:
                continue
            rows = [l for l in [1, 2, 4] if l & h]
            inc(
                Y,
                at(k, h),
                q + len(rows),
                h,
                *[(at(a, h), c) for a, c in t],
                *[(at(k, h - l), (-1) ** (q + i)) for i, l in enumerate(rows)],
            )
    return Y


def vertical(Y):
    T = dict(Y)

    def at(k, v):
        return k[0], 1000 * v + k[1]

    for k, (q, m, t) in Y.items():
        for v in [3, 6]:
            if m & v:
                continue
            inc(T, at(k, v), q + 1, m | v, (k, 1), *[(at(a, v), -c) for a, c in t])
    return T


def paper_children(name):
    if name.startswith(("A", "B", "C")):
        t, k = name[0], int(name[1:])
        spine = (t + str(k + 1), 1, 0)
        if t == "C":
            return [spine] + [("J7", 2, 0)] * (2 * k // 3)
        child = "J3" if t == "A" else "C0"
        return [spine] + [(child, 2, 0), (child, 2, 1)] * ((2 * k + 2) // 3)
    return {
        "J7": [("A0", 0, 0)],
        "J3": [("D", 0, 0), ("J3", 1, 1)],
        "D": [("E", 2, 0)],
        "E": [("G", 0, 0), ("J3", 1, 0)],
        "G": [("B0", 1, 0), ("C0", 2, 0)],
    }[name]


class State:
    def __init__(self, name, n, op):
        self.name = name
        self.n = int(n)
        self.op = op
        self.cells = {}
        self.names = {}
        self.keys = {}
        self.copies = {}
        self.wires = defaultdict(list)

    def obj(self, x, decode=True):
        o = "XYZWB".index(x)

        def tr(k):
            return (k[0], self.names[k]) if decode else k

        result = {}
        for k, (q, m) in self.cells.items():
            if k[1] // 10000 == o:
                inc(result, tr(k), q, m, *[(tr(i), c) for i, c in self.wires[x, k]])
        check_obj(result)
        return result


states = {}
grids = defaultdict(list)
for line in Path("dump.tsv").read_text().splitlines():
    tag, *f = line.split()
    if tag == "STATE":
        s = State(*f)
        states[s.name] = s
    elif tag == "COPY":
        a, p, n, d, b = f
        assert (a, int(p)) not in s.copies
        s.copies[a, int(p)] = n, int(d), int(b)
    elif tag == "KEY":
        y, a, x = f
        assert int(y) not in s.keys
        s.keys[int(y)] = (a, int(x))
    elif tag == "CELL":
        i, j, y, t = map(int, f)
        assert i == j and i < s.n and (i, y) not in s.cells and t > 0
        s.cells[i, y] = ((y // 10) % 10, y % 10)
        s.names[i, y] = t
    elif tag == "WIRE":
        op, i, y, j, x, c = f
        s.wires[op, (int(j), int(x))].append(((int(i), int(y)), int(c)))
    elif tag == "GRID":
        n, st, d, b = f
        grids[int(n)].append((st, int(d), int(b)))
    else:
        raise ValueError(line)


def same(name, l, r):
    if l == r:
        return
    key = next(k for k in set(l) | set(r) if l.get(k) != r.get(k))
    raise AssertionError((name, key, l.get(key), r.get(key)))


def identities(s):
    letters = "XYZWBJQKMI"
    domains = "XYZWBZYYBW"
    targets = "XYZWBYZYWB"
    starts = dict(zip(letters, domains))
    ends = dict(zip(letters, targets))
    for (op, k), ts in s.wires.items():
        assert "XYZWB"[k[1] // 10000] == starts[op]
        q, m = s.cells[k]
        for v, c in ts:
            assert "XYZWB"[v[1] // 10000] == ends[op]
            qv, mv = s.cells[v]
            assert qv == q + (1 if op == "K" else -1 if op in "XYZWB" else 0)
            assert mv & m == mv and c in [1, -1]
    tests = [
        "XX",
        "YY",
        "ZZ",
        "WW",
        "BB",
        "YJ -JZ",
        "ZQ -QY",
        "QJ -Z",
        "KJ",
        "JQ YK KY -Y",
        "QK",
        "KK",
        "WM -MB",
        "IM -B",
        "BI -IW",
        "MI -W",
    ]
    for t in tests:
        terms = t.split()
        src = starts[terms[0][-1]]
        for k in s.cells:
            if "XYZWB"[k[1] // 10000] != src:
                continue
            res = Counter()
            for u in terms:
                sign = -1 if u.startswith("-") else 1
                u = u.lstrip("-")
                if len(u) == 1:
                    res[k] += sign
                else:
                    for v, c in s.wires[u[1], k]:
                        for w, b in s.wires[u[0], v]:
                            res[w] += sign * c * b
            assert not any(res.values()), (s.name, t, k, res)


def test_tables():
    nlive = narrows = ncopy = nnext = 0
    for name, s in states.items():
        same((name, "X"), s.obj("X"), paper(name))
        assert Counter(s.copies.values()) == Counter(paper_children(name)), name
        raw = horizontal(paper(name))
        if s.op == "Z":
            raw = vertical(raw)
        else:
            same((name, "W"), s.obj("W"), vertical(s.obj("Z")))
        same((name, "Y"), s.obj("Y"), raw)
        identities(s)
        nlive += len(s.cells)
        narrows += sum(map(len, s.wires.values()))
        ncopy += len(s.copies)
        if not all(n in states for n, d, b in s.copies.values()):
            continue
        nnext += 1

        def as_target(k, s=s):
            i, y = k
            a, x = s.keys[y]
            if a == "S":
                return (a, 0), (i, x)
            return (a, i), (0, x)

        reduced = {}
        for k, (q, m, t) in s.obj(s.op, False).items():
            inc(reduced, as_target(k), q, m, *[(as_target(v), c) for v, c in t])
        wanted = {}
        for slot, (n, d, b) in s.copies.items():
            for k, (q, m, t) in states[n].obj("X", False).items():
                inc(
                    wanted,
                    (slot, k),
                    q + d,
                    refl(m) if b else m,
                    *[((slot, v), c) for v, c in t],
                )
        same((name, "next"), reduced, wanted)
    assert (len(states), nlive, narrows, ncopy, nnext) == (53, 15138, 67661, 681, 47)
    print(
        f"{len(states)} states, {nlive} cells, {narrows} signed entries, {ncopy} occurrences"
    )
    print(
        f"All paper inputs, raw operations, cone objects, 16 matrix identities, child multisets and {nnext} cross-table transitions passed."
    )


# Construct matching chains directly from grid vertices, with one fixed
# lexicographic orientation for all sublevels. The formula for the rank
# of the image of H_q(A)->H_q(B) is
# dim C_q(A)-rank d_q(A)-rank d_{q+1}(B)+rank(pi_{B/A} d_{q+1}(B)).
# This compares maps as well as individual homology dimensions.
def actual(n):
    E = []
    for i in range(n):
        for j in range(3):
            if j + 1 < 3:
                E.append((1 << (3 * i + j)) | (1 << (3 * i + j + 1)))
            if i + 1 < n:
                E.append((1 << (3 * i + j)) | (1 << (3 * i + j + 3)))
    X = {}

    def visit(start, taken, chosen):
        inc(
            X,
            chosen,
            len(chosen),
            taken >> (3 * (n - 1)),
            *((chosen[:i] + chosen[i + 1 :], (-1) ** i) for i in range(len(chosen))),
        )
        for h in range(start, len(E)):
            if taken & E[h] == 0:
                visit(h + 1, taken | E[h], chosen + (h,))

    visit(0, 0, ())
    return X


def listed(n):
    X = {}
    for i, (s, d, b) in enumerate(grids[n]):
        for k, (q, m, t) in states[s].obj("X").items():
            inc(X, (i, k), q + d, refl(m) if b else m, *[((i, u), c) for u, c in t])
    return X


def rank_sparse(columns, p):
    pivots = {}
    for col in columns:
        v = {a: b % p for a, b in col if b % p}
        while v:
            t = max(v)
            c = v[t]
            if t not in pivots:
                s = pow(c, -1, p)
                pivots[t] = {a: (v[a] * s) % p for a in v}
                break
            for a, b in pivots[t].items():
                m = (v.get(a, 0) - c * b) % p
                if m:
                    v[a] = m
                elif a in v:
                    del v[a]
    return len(pivots)


def profile(X, n, p):
    names = {a: i for i, a in enumerate(X)}
    levels = defaultdict(list)
    for a, (q, m, t) in X.items():
        for U in range(8):
            if m & U == m:
                levels[U, q].append(a)

    @lru_cache(None)
    def rank(U, q, avoid):
        return rank_sparse(
            (
                [
                    (names[b], c)
                    for b, c in X[a][2]
                    if avoid < 0 or X[b][1] & avoid != X[b][1]
                ]
                for a in levels[U, q]
            ),
            p,
        )

    ans = Counter()
    for A in range(8):
        for B in range(8):
            if A & B != A:
                continue
            for q in range((3 * n) // 2 + 1):
                ans[A, B, q] = (
                    len(levels[A, q])
                    - rank(A, q, -1)
                    - rank(B, q + 1, -1)
                    + rank(B, q + 1, A)
                )
    return ans


def test_grids():
    for n in range(1, 6):
        A = actual(n)
        B = listed(n)
        for p in [2, 3]:
            x = profile(A, n, p)
            y = profile(B, n, p)
            same((n, p), x, y)
        print(
            f"n={n} direct cells {len(A)}, listed cells {len(B)}, all 27 sublevel pairs agree modulo 2 and 3"
        )
    for n in range(11):
        r = Counter()
        for st, d, b in grids[n]:
            if st.startswith(("A", "B")):
                r[d + 1] += (2 * int(st[1:]) + 2) // 3 + 1
            elif st in ("J3", "J7", "E"):
                r[d] += 1
            elif st == "G":
                r[d + 1] += 1
        if n < 10:
            assert set(r) == {n}
        else:
            assert r == {10: 273, 11: 2}
    print(
        "Degrees of listed terminal ranks agree through n=10, including 273 and 2 in sizes 10 and 11."
    )


if __name__ == "__main__":
    test_tables()
    test_grids()

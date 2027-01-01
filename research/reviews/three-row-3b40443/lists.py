"""Reconstruct the two variable-entry tables of §9.7 from original states."""

from collections import Counter

from complexes import check, reduce
from families import artstate


def plus(*terms):
    """Sum named basis vectors or sparse combinations. A leading minus negates a name."""
    d = Counter()
    for v in terms:
        if isinstance(v, str):
            if v.startswith("-"):
                d[v[1:]] -= 1
            else:
                d[v] += 1
        else:
            d.update(v)
    return {x: y for (x, y) in d.items() if y}


def prod(s, d):
    return {x: s * y for (x, y) in d.items() if s * y}


def compose(x, P):
    return plus(*(prod(v, P[j]) for (j, v) in x.items()))


def elimgroup(cols, rows):
    """Find and verify an integral inverse of the proposed change of basis."""
    copies = {}
    rows = set(rows)
    assert len(cols) == len(rows)
    for j, col in enumerate(cols):
        col = col.copy()
        coef = Counter({j: 1})
        for r, (a, w) in copies.items():
            if r in col:
                g = -col[r]
                col = plus(col, prod(g, a))
                coef = plus(coef, prod(g, w))
        pivot = next(r for (r, b) in col.items() if abs(b) == 1 and r in rows)
        sig = col[pivot]
        col = prod(sig, col)
        coef = prod(sig, coef)
        copies[pivot] = (col, coef)
        rows.remove(pivot)
    assert not rows
    inverse = {}
    for r, (a, w) in reversed(list(copies.items())):
        inverse[r] = plus(w, *(prod(-n, inverse[v]) for (v, n) in a.items() if v != r))
    for i, col in enumerate(cols):
        assert compose(col, inverse) == {i: 1}
    return inverse


def quotient(X, k, m, S, U):
    """Return the surviving lists, the projection and the discarded generators."""
    D = []
    keep = {0: [], 1: [], 2: []}

    def out(*gen):
        D.extend(plus(g) for g in gen)

    l = int(k % 3 == 1)
    p = l + m
    I = list(range(0 if k == 2 else 1, p + 1))
    V = ["v%d" % i for i in range(l, p + 1)]
    V1 = ["v%d" % i for i in range(p + 1)]
    H = ["b%d" % i for i in I]
    G = ["g%d" % i for i in range(1, p + 1)] + ["nu"]
    T = ["g%d" % i for i in range(1 + l, p + 2)]
    T1 = ["g%d" % i for i in range(1, p + 2)]
    if X == "A":
        if S in (3, 7):
            for i in range(p + 1):
                out(plus("mu", *["-a%d" % j for j in range(i + 1, p + 1)]), "v%d" % i)
            if S == 7:
                for i in range(1, p + 1):
                    out("r%d" % i, U["r%d" % i][2])
        keep[0] = {0: V, 1: V, 2: V1, 4: V, 5: V, 6: V1}.get(S, [])
        keep[1] = {5: H, 6: G, 7: (["b0"] if k == 2 else []) + G}.get(S, [])
    if X == "B":
        for i in range(l, p + 1):
            if S & 1:
                out(plus(*["a%d" % j for j in range(l, i + 1)]))
            if S & 6 == 6:
                out(
                    plus(
                        "L",
                        *["b%d" % j for j in range(l + 1, i + 1)],
                        *["-g%d" % j for j in range(l + 1, i + 1)],
                    )
                )
            if S & 1 or S & 6 == 6:
                out("v%d" % i)
            if S == 7:
                out(plus("rL", *["r%d" % j for j in range(l + 1, i + 1)]))
        if S == 7:
            out("rR", U["rR"][2])
            if k == 1:
                out("r1", U["r1"][2])
        keep[0] = {0: V, 2: V, 4: V}.get(S, [])
        keep[1] = {
            2: H,
            3: H + ["R"],
            4: T,
            5: T1,
            6: (["b%d" % l] if k else []) + T,
            7: (["b0"] if k == 2 else []) + T1,
        }.get(S, [])
    if X == "C":
        if S == 7:
            out(*list(U))
        else:
            for i in range(k + 3 * m):
                if "v%d" % i not in U:
                    continue
                if "e%d" % i not in U:
                    keep[0].append("v%d" % i)
                else:
                    out("e%d" % i, U["e%d" % i][2])
    # The combined basis consists of retained cells followed by kernel vectors.
    # Express the differential on those kernel vectors and exhaust its unit pairs.
    retained = sum(keep.values(), [])
    W = [plus(s) for s in retained] + D
    inv = elimgroup(W, list(U))
    basis = retained + list(range(len(D)))
    P = {
        x: {basis[j]: a for (j, a) in d.items() if j < len(retained)}
        for (x, d) in inv.items()
    }
    bd = {x: d for (x, (q, s, d)) in U.items()}
    K = []
    for x in D:
        d = compose(compose(x, bd), inv)
        assert all(j >= len(retained) for j in d)
        K.append(
            (U[next(iter(x))][0], 0, {j - len(retained): a for (j, a) in d.items()})
        )
    check(K)
    assert reduce(K) == []
    return (keep, P, D)


def model(X, k, m):
    """Build the quotient in each of the eight allowed masks."""
    C = artstate(X, k if X != "C" else k + 3 * m, m)
    ret = {}
    for s in range(8):
        U = {x: (q, l, d) for (x, (q, l, d)) in C.items() if not l & ~s}
        ret[s] = quotient(X, k, m, s, U)
    return (C, ret)


def ext(X, k, m, side, C):
    """Original segment maps u and v before taking any quotient."""
    p = m + int(k == 1)
    l = int(k == 1)
    v = {x: plus(x) for x in C}
    if side == "v":
        if X == "A":
            v["mu"] = plus("mu", "-a%d" % (p + 1))
            v["nu"] = plus("g%d" % (p + 1))
        if X == "B":
            v["R"] = plus("b%d" % (p + 1), "-a%d" % (p + 1))
            v["rR"] = plus("r%d" % (p + 1))
        return v
    for x in C:
        if x[1:].isdigit():
            v[x] = plus(x[0] + str(int(x[1:]) + (3 if X == "C" else 1)))
    if X == "B":
        v["a%d" % l] = plus("a%d" % l, "a%d" % (l + 1))
        v["L"] = plus("L", "b%d" % (l + 1), "-g%d" % (l + 1))
        v["rL"] = plus("rL", "r%d" % (l + 1))
        if l:
            v["g1"] = plus("g2", "-a1")
    if X == "C":
        v["fill"] = plus("fill", "e1", "e2", "e3")
    return v


def analyze(X, k):
    """Verify the discarded subcomplexes, both shifts and all mask inclusions."""
    M = [model(X, k, m) for m in range(9)]
    result = set()
    for m in range(8):
        z = m + int(X != "C" and k != 0 or (X == "C" and k == 3))
        (C, r) = M[m]
        (C1, t) = M[m + 1]
        # Extend in both orders when all three segment lengths are available.
        if m + 2 < len(M):
            u, v = (ext(X, k, m, side, C) for side in ("u", "v"))
            u1, v1 = (ext(X, k, m + 1, side, C1) for side in ("u", "v"))
            for x in C:
                assert compose(u[x], v1) == compose(v[x], u1)
        for side in ("u", "v"):
            f = ext(X, k, m, side, C)
            d1 = {x: d for (x, (_, _, d)) in C1.items()}
            for x, (q, label, d) in C.items():
                assert all(not C1[a][1] & ~label for a in f[x])
                assert compose(f[x], d1) == compose(d, f), (X, k, m, side, x, f[x], d)
            for s, (L, P, D) in r.items():
                (L1, P1, D1) = t[s]
                for y in D:
                    assert not compose(compose(y, f), P1)
                for q, row in L.items():
                    for i, x in enumerate(row):
                        assert compose(f[x], P1) == {L1[q][i + (side == "u")]: 1}, (
                            X,
                            k,
                            m,
                            s,
                            q,
                            x,
                            side,
                        )
        for s, (L, P, D) in r.items():
            assert all(len(row) in (0, z, z + 1) for row in L.values())
            for t0, (J, Q, A) in r.items():
                if s & ~t0:
                    continue
                for y in D:
                    assert not compose(y, Q)
                if bin(s ^ t0).count("1") > 1 or z == 0:
                    continue
                for q, row in L.items():
                    if not row:
                        continue
                    dest = J[q - (s == t0)] if q or s != t0 else []
                    if not dest:
                        continue
                    out = [compose(C[x][2] if s == t0 else {x: 1}, Q) for x in row]
                    if not any(out):
                        continue
                    inc = len(dest) - len(row)
                    assert inc in (0, 1)
                    shifts = set()
                    for i, v in enumerate(out):
                        assert len(v) == 1 and next(iter(v.values())) == 1, (
                            X,
                            k,
                            m,
                            s,
                            t0,
                            q,
                            out,
                        )
                        shifts.add(dest.index(next(iter(v))) - i)
                    assert len(shifts) == 1 and shifts.issubset(range(1 + inc))
                    if inc:
                        result.add((s, t0, "u" if 1 in shifts else "v"))
    return sorted(result)


# The paper switches to occupied bits for C. Convert them back to allowed masks.
EXPECTED = {
    ("A", 0): [(5, 5, "u"), (5, 7, "v")],
    ("A", 1): [(0, 2, "u"), (4, 6, "u"), (5, 7, "v")],
    ("A", 2): [(5, 7, "v"), (6, 7, "u")],
    ("B", 0): [(2, 2, "u"), (2, 3, "v"), (2, 6, "v")],
    ("B", 1): [(2, 3, "v"), (2, 6, "v"), (4, 5, "u"), (4, 6, "u")],
    ("B", 2): [(2, 3, "v"), (2, 6, "v"), (4, 6, "u"), (5, 7, "u")],
    ("C", 1): [(1, 5, "v"), (2, 6, "u")],
    ("C", 2): [(4, 5, "u"), (4, 6, "v")],
    ("C", 3): [(1, 3, "u"), (2, 3, "v")],
}


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without optimization to enable checks")
    for (X, k), table in EXPECTED.items():
        actual = analyze(X, k)
        assert actual == table, (X, k, table, actual)
        print(X, k, "allowed-mask arrows", actual)

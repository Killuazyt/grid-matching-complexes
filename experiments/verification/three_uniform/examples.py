"""Finite comparisons of the uniform witnesses with concrete labelled chains.

The unbounded proof in check.py never calls these routines. The six exceptional
rows are separately verified by the finite checker in the parent directory.
"""
import sys
from collections import Counter
from functools import lru_cache
from pathlib import Path

from blocks import Audit
from horizontal import horizontal
from states import models
from vertical import cones, extend, vertical
from words import require

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import check_transitions as ref


@lru_cache(maxsize=8192)
def entries(w, n):
    values = []
    for i in range(n):
        for j in range(n):
            v = w.entry(n, i, j)
            if v:
                require(int(v) == v, "nonintegral entry", v)
                values.append((i, j, int(v)))
    return values


def cells(C, n):
    ans = {}
    for t, indicators in C.mask.items():
        for m, series in indicators.items():
            for i, j, v in entries(series, n):
                require(i == j and v == 1 and (t, i) not in ans)
                ans[t, i] = ref.Cell(C.degree[t], m, {})
    for (t, u), series in C.d.items():
        for i, j, v in entries(series, n):
            require((t, i) in ans and (u, j) in ans)
            ans[u, j].boundary[t, i] = v
    ref.check_complex(ans)
    return ans


def name(pair):
    t, i = pair
    if t in ("v", "r", "a", "b", "e"):
        return f"{t}{i}"
    if t == "g":
        return f"g{i+1}"
    if t == "z":
        return "r"
    return t


def raw_name(pair):
    t, i = pair
    if isinstance(t[1], tuple):
        V, (H, old) = t
    else:
        H, old = t
        V = 0
    return H, V, name((old, i))


def rename(C, f):
    reindexed = {f(x): ref.Cell(q, m, {f(t): a for t, a in d.items()})
                 for x, (q, m, d) in C.items()}
    require(len(reindexed) == len(C))
    return reindexed


def matrix(M, n, source, target, degree):
    out = {t: {} for t in source}
    for (t, u), series in M.items():
        for i, j, v in entries(series, n):
            require((t, i) in target)
            out[u, j][t, i] = v
    ref.check_map(source, target, out, degree)
    return out


def instance(family, k, symbolic):
    X, T, B, main, F, G, L = symbolic
    n = k+1 if family == "C" else (2*k+1)//3+2
    x, t, b = [cells(Z, n) for Z in (X, T, B)]
    concrete = ref.model(family, k)
    require(rename(x, name) == concrete, family, k, "old")
    require(rename(t, raw_name) == ref.transferred(concrete), family, k, "raw")
    principal = {j: g for j, g in b.items() if j[0] in main.degree}
    require(rename(principal, name) == ref.shifted(family, k+1, 1), "principal")
    extras = {j: g for j, g in b.items() if j not in principal}
    s = (2*k+2)//3
    expected = Counter({(2, 3): s, (2, 6): s}) if s else Counter()
    if family == "B" and s:
        expected[3, 7] = 2*s
    if family == "C":
        c = 2*k//3
        expected = Counter({(2, 7): c}) if c else Counter()
    require(Counter((q, m) for q, m, d in extras.values()) == expected)
    for (typ, i), (q, m, d) in extras.items():
        want = {(("y", typ[1]), i): 1} if q == 3 else {}
        require(d == want)
    f = matrix(F, n, b, t, 0)
    g = matrix(G, n, t, b, 0)
    h = matrix(L, n, t, t, 1)
    d, e = ref.differential(t), ref.differential(b)
    for y in b:
        require(ref.apply(d, f[y]) == ref.apply(f, e[y]), "section")
        require(ref.apply(g, f[y]) == {y: 1}, "projection-section")
    for y in t:
        require(ref.apply(g, d[y]) == ref.apply(e, g[y]), "projection")
        rem = ref.subtract({y: 1}, ref.apply(f, g[y]))
        rem = ref.subtract(rem, ref.apply(d, h[y]))
        require(rem == ref.apply(h, d[y]), "homotopy")
    return len(t)


def witnesses(state, r):
    a = Audit("comparisons", 2, 3, (r+1) % 3) if state == "C" else Audit(
        "comparisons", 2+int(bool(r)))
    X, Z, full = models(state, r)
    Y, J, Q, K = horizontal(a, state, r, X, Z)
    W, B, M, inv = vertical(a, state, r, Z, full)
    T = cones(Y)
    return (X, T, B, full, extend(J, T, W) @ M,
            inv @ extend(Q, W, T), extend(K, T, T, -1))


if __name__ == "__main__":
    for state in ("C", "D", "E", "G", "J3", "J7"):
        ref.verify(state, 0)
    print("Verified the six exceptional inputs as individual integral equivalences.")
    total = tests = 0
    for state in "ABC":
        for r in range(3):
            symbolic = witnesses(state, r)
            for k in range(r, 13, 3):
                if not k and state == "C":
                    continue
                total += instance(state, k, symbolic)
                tests += 1
    print(f"Compared {tests} instances ({total} raw cells) with direct matching chains.")

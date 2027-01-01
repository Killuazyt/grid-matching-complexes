"""Independently construct the three segment families and all eight restrictions."""

from exact import diag
from itertools import product
from collections import Counter, namedtuple


def C(*args):
    return dict(zip(args[::2], args[1::2]))


def lin(f, v):
    out = Counter()
    for k, c in v.items():
        for j, x in f[k].items():
            out[j] += c * x
    return {k: x for k, x in out.items() if x}


def state(F, res, m):
    # Keys are cell names. Components are chain degree, mask, old boundary,
    # and images by the left and right inclusions.
    X = {}

    def add(key, h, label, d=None, u=None, v=None):
        X[key] = (
            h,
            label,
            d or {},
            u if u is not None else {key: 1},
            v if v is not None else {key: 1},
        )

    l = int(res == 1)
    p = l + m
    if F == "A":
        for i in range(p + 1):
            add(f"v{i}", 0, 2 if i == 0 and l else 0, u={f"v{i + 1}": 1})
        for i in range(1, p + 1):
            add(f"a{i}", 1, 3, C(f"v{i}", 1, f"v{i - 1}", -1), {f"a{i + 1}": 1})
            add(f"g{i}", 1, 6, {f"v{i - 1}": 1}, {f"g{i + 1}": 1})
            add(f"r{i}", 2, 7, C(f"a{i}", 1, f"b{i}", -1, f"g{i}", 1), {f"r{i + 1}": 1})
        for i in range(int(res != 2), p + 1):
            add(f"b{i}", 1, 5, {f"v{i}": 1}, {f"b{i + 1}": 1})
        add("mu", 1, 3, {f"v{p}": 1}, v=C("mu", 1, f"a{p + 1}", -1))
        add("nu", 1, 6, {f"v{p}": 1}, v={f"g{p + 1}": 1})
    elif F == "B":
        for i in range(l, p + 1):
            add(f"v{i}", 0, 0, u={f"v{i + 1}": 1})
            add(
                f"a{i}",
                1,
                1,
                C(f"v{i}", 1, f"v{i - 1}", -1) if i > l else {f"v{i}": 1},
                {f"a{i + 1}": 1} if i > l else C(f"a{i}", 1, f"a{i + 1}", 1),
            )
        for i in range(int(res != 2), p + 1):
            add(f"b{i}", 1, 2, {f"v{i}": 1}, {f"b{i + 1}": 1})
        for i in range(1, p + 2):
            special = i == l
            add(
                f"g{i}",
                1,
                5 if special else 4,
                {} if special else {f"v{i - 1}": 1},
                C(f"g{i + 1}", 1, "a1", -1) if special else {f"g{i + 1}": 1},
            )
        for i in range(1, p + 1):
            add(f"r{i}", 2, 7, C(f"a{i}", 1, f"b{i}", -1, f"g{i}", 1), {f"r{i + 1}": 1})
        add("L", 1, 6, {f"v{l}": 1}, C("L", 1, f"b{l + 1}", 1, f"g{l + 1}", -1))
        add("rL", 2, 7, C(f"a{l}", 1, "L", -1), C("rL", 1, f"r{l + 1}", 1))
        add("R", 1, 3, {f"v{p}": 1}, v=C(f"b{p + 1}", 1, f"a{p + 1}", -1))
        add("rR", 2, 7, C(f"g{p + 1}", 1, "R", -1), v={f"r{p + 1}": 1})
    else:
        k = res + 1 + 3 * m
        mask = [(1, 2, 4)[(res + 2 + i) % 3] for i in range(k)]
        for i in range(k):
            add(f"v{i}", 0, mask[i], u={f"v{i + 3}": 1})
            if i:
                add(
                    f"e{i}",
                    1,
                    mask[i] | mask[i - 1],
                    C(f"v{i}", 1, f"v{i - 1}", -1),
                    {f"e{i + 3}": 1},
                )
        add("f", 1, 7, {"v0": 1}, C("f", 1, "e1", 1, "e2", 1, "e3", 1))
    return X


def which(X, q, mask):
    return [k for k, v in X.items() if v[0] == q and not v[1] & ~mask]


def checks(F, res):
    seq = [state(F, res, j) for j in range(8)]
    for m, X in enumerate(seq[:-2]):
        Y = seq[m + 1]
        d, u, v = ({k: x[h] for k, x in X.items()} for h in (2, 3, 4))
        dy, uy, vy = ({k: x[h] for k, x in Y.items()} for h in (2, 3, 4))
        for k, (q, mask, D, U, V) in X.items():
            assert lin(d, D) == {}
            assert lin(dy, U) == lin(u, D)
            assert lin(dy, V) == lin(v, D)
            assert lin(uy, V) == lin(vy, U)
            assert len(D) <= 3 and len(U) <= 4 and len(V) <= 4
            for Z, h, coefs in ((X, q - 1, D), (Y, q, U), (Y, q, V)):
                for x, c in coefs.items():
                    assert c in (-1, 1) and Z[x][0] == h and not Z[x][1] & ~mask
        for mask, q in product(range(8), range(3)):
            dom = which(X, q, mask)
            rng = which(Y, q, mask)
            V = [[v[j].get(i, 0) for j in dom] for i in rng]
            ds = diag(V, len(dom))[0]
            assert ds == [1] * len(dom)
            if m:
                pre = which(seq[m - 1], q, mask)
                assert len(pre) + len(rng) == 2 * len(dom)
                A = [
                    [u[j].get(i, 0) for j in dom] + [v[j].get(i, 0) for j in dom]
                    for i in rng
                ]
                assert diag(A, 2 * len(dom))[0] == [1] * len(rng)
                # A single cell of the identical label suffices in every position.
                for key in rng:
                    assert any(
                        g[x] == {key: 1} and X[x][1] == Y[key][1]
                        for g in (u, v)
                        for x in dom
                    )
    counts = [
        tuple(sum(v[0] == q for v in X.values()) for q in range(3)) for X in seq[:2]
    ]
    return counts


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without optimization to enable checks")
    for F in "ABC":
        totals = [(8, 13), (10, 15), (6, 12)]["ABC".index(F)]
        per_degree = 3 if F == "C" else 6
        for i in range(3):
            a, b = checks(F, i)
            print(F, i if F != "C" else i + 1, a, b, "total", sum(a), sum(b))
            assert sum(a) <= totals[0] and sum(b) <= totals[1]
            assert max(a) <= per_degree
    print(
        "chain/commutation checks: 9 families x 6 steps; restricted split-injection checks:",
        9 * 6 * 24,
    )
    print("restricted coverage/rank checks:", 9 * 5 * 24)

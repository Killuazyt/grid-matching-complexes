"""Synthetic-state and extension checks for the two integral variables.

Run with Python 3.9+. No project code or input tables are imported.
"""

from collections import Counter
from itertools import combinations


def unit(key):
    return {key: 1}


def combine(terms):
    acc = {}
    for coefficient, vector in terms:
        for k, v in vector.items():
            acc[k] = acc.get(k, 0) + coefficient * v
    return {k: v for k, v in acc.items() if v}


def apply(matrix, vector):
    return combine((v, matrix[k]) for k, v in vector.items())


def reflect(mask):
    return ((mask & 1) << 2) + (mask & 2) + ((mask & 4) >> 2)


def family(tag, residue, m, mirror=False):
    # Order zero for the starting module, including virtual m=0 states.
    metadata, differential = {}, {}

    def new(key, degree, bitmask, terms=None):
        assert key not in metadata
        metadata[key] = degree, reflect(bitmask) if mirror else bitmask
        differential[key] = {} if terms is None else terms

    l = int(residue == 1)
    p = l + m
    if tag == "C":
        k = (3, 1, 2)[residue] + 3 * m
        # Start at colour 2,4,1 in the three residues.
        colours = [1 << ((i + 1 + residue) % 3) for i in range(k)]
        for i, c in enumerate(colours):
            new(("v", i), 0, c)
            if i:
                new(("d", i), 1, c | colours[i - 1], {("v", i): 1, ("v", i - 1): -1})
        new("F", 1, 7, unit(("v", 0)))
        return metadata, differential
    is_a = tag == "A"
    for i in range(0 if is_a else l, p + 1):
        new(("v", i), 0, 2 if is_a and l and not i else 0)
    for i in range(1, p + 1):
        special = not is_a and i == l
        edge = unit(("v", i))
        if not special:
            edge[("v", i - 1)] = -1
        new(("a", i), 1, 3 if is_a else 1, edge)
        new(("b", i), 1, 5 if is_a else 2, unit(("v", i)))
        new(
            ("g", i),
            1,
            6 if is_a else (5 if special else 4),
            {} if special else unit(("v", i - 1)),
        )
        new(("r", i), 2, 7, {("a", i): 1, ("b", i): -1, ("g", i): 1})
    if residue == 2:
        new(("b", 0), 1, 5 if is_a else 2, unit(("v", 0)))
    if is_a:
        new("M", 1, 3, unit(("v", p)))
        new("N", 1, 6, unit(("v", p)))
    else:
        if l == 0:
            new(("a", 0), 1, 1, unit(("v", 0)))
        new(("g", p + 1), 1, 4, unit(("v", p)))
        new("L", 1, 6, unit(("v", l)))
        new("R", 1, 3, unit(("v", p)))
        new("l", 2, 7, {("a", l): 1, "L": -1})
        new("r", 2, 7, {("g", p + 1): 1, "R": -1})
    return metadata, differential


def grow(X, tag, residue, m):
    l, p = int(residue == 1), int(residue == 1) + m
    u, v = {}, {}
    for key in X[0]:
        u[key] = v[key] = unit(key)
        if isinstance(key, tuple):
            kind, old = key
            u[key] = unit((kind, old + (3 if tag == "C" else 1)))
    if tag == "A":
        v["M"] = {"M": 1, ("a", p + 1): -1}
        v["N"] = unit(("g", p + 1))
    if tag == "B":
        v["R"] = {("b", p + 1): 1, ("a", p + 1): -1}
        v["r"] = unit(("r", p + 1))
        u["L"] = {"L": 1, ("b", l + 1): 1, ("g", l + 1): -1}
        u["l"] = {"l": 1, ("r", l + 1): 1}
        u["a", l] = {("a", l): 1, ("a", l + 1): 1}
        if l:
            u["g", 1] = {("g", 2): 1, ("a", 1): -1}
    if tag == "C":
        u["F"] = {"F": 1, ("d", 1): 1, ("d", 2): 1, ("d", 3): 1}
    return u, v


def exterior_options(edges):
    options = {}
    for k in range(len(edges) + 1):
        for sigma in combinations(edges, k):
            endpoints = {j for edge in sigma for j in edge}
            if len(endpoints) == 2 * k:
                options[sigma] = 7 - sum(endpoints & {1, 2, 4})
    return options


large = [
    (10, 11),
    (11, 12),
    (12, 13),
    (13, 10),
    (10, 12),
    (1, 10),
    (2, 11),
    (4, 12),
    (1, 13),
    (2, 12),
    (4, 10),
]
small = [large[i] for i in (0, 2, 3, 5, 6, 7)]
full_opts, sub_opts = exterior_options(large), exterior_options(small)
rel_opts = {s: l for s, l in full_opts.items() if s not in sub_opts}


def extend(X, opts):
    cells, d = X
    out, differential = {}, {}
    for s, allowed in opts.items():
        deletions = [(s[:i] + s[i + 1 :], (-1) ** i) for i in range(len(s))]
        for x, (degree, mask) in cells.items():
            if mask & ~allowed:
                continue
            out[x, s] = degree + len(s), mask
            w = {(y, s): (-1) ** len(s) * a for y, a in d[x].items()}
            w.update({(x, t): a for t, a in deletions if t in opts})
            differential[x, s] = w
    return out, differential


def extend_map(E, f):
    return {(x, s): {(z, s): a for z, a in f[x].items()} for x, s in E[0]}


def connection(A, B, C):
    res = {}
    assert set(B[0]) == set(A[0]) | set(C[0])
    assert set(A[0]).isdisjoint(C[0])
    for key in C[0]:
        cross = {k: a for k, a in B[1][key].items() if k in A[0]}
        assert all(k[0] == key[0] for k in cross)
        res[key] = cross
    for key, w in res.items():
        assert combine([(1, apply(A[1], w)), (1, apply(res, C[1][key]))]) == {}
    return res


def verify_complex(X):
    for key, (degree, mask) in X[0].items():
        for target in X[1][key]:
            j, label = X[0][target]
            assert j == degree - 1 and not (label & ~mask)
        assert not apply(X[1], X[1][key])


def verify_map(X, Y, f):
    assert set(f) == set(X[0])
    for key, (degree, mask) in X[0].items():
        for target in f[key]:
            j, label = Y[0][target]
            assert j == degree and not (label & ~mask)
        assert apply(Y[1], f[key]) == apply(f, X[1][key])


def verify_growth(X, Y, u, v, m):
    verify_map(X, Y, u)
    verify_map(X, Y, v)
    # Each old generator has a unit entry in a row absent from other columns.
    uses = Counter(k for col in v.values() for k in col)
    assert all(
        any(abs(a) == 1 and uses[k] == 1 for k, a in w.items()) for w in v.values()
    )
    if m:
        covered = {
            k
            for f in (u, v)
            for x, w in f.items()
            for k, a in w.items()
            if a == 1 and len(w) == 1 and X[0][x] == Y[0][k]
        }
        assert covered == set(Y[0])


def verify_commute(first, second):
    u, v = first
    U, V = second
    for x in u:
        assert apply(U, v[x]) == apply(V, u[x])


def main():
    combinations_checked = 0
    extended_columns = 0
    for tag in "ABC":
        for residue in range(3):
            for mirror in (False, True):
                prior = None
                for m in range(7):
                    X = family(tag, residue, m, mirror)
                    Y = family(tag, residue, m + 1, mirror)
                    verify_complex(X)
                    u, v = grow(X, tag, residue, m)
                    verify_growth(X, Y, u, v, m)
                    E = [extend(X, opts) for opts in (sub_opts, full_opts, rel_opts)]
                    G = [extend(Y, opts) for opts in (sub_opts, full_opts, rel_opts)]
                    delta, Delta = connection(*E), connection(*G)
                    growth = []
                    for i, (ex, ey) in enumerate(zip(E, G)):
                        verify_complex(ex)
                        eu, ev = extend_map(ex, u), extend_map(ex, v)
                        verify_growth(ex, ey, eu, ev, m)
                        if prior:
                            verify_commute(prior[i], (eu, ev))
                        growth.append((eu, ev))
                        extended_columns += 2 * len(eu)
                    for j in range(2):
                        a, b, c = [f[j] for f in growth]
                        assert {**a, **c} == b
                        for x in c:
                            assert apply(Delta, c[x]) == apply(a, delta[x])
                    if m:
                        assert increments == [
                            Counter(g[0].values()) - Counter(e[0].values())
                            for e, g in zip(E, G)
                        ]
                    increments = [
                        Counter(g[0].values()) - Counter(e[0].values())
                        for e, g in zip(E, G)
                    ]
                    prior = growth
                    combinations_checked += 1
    print(
        "Exterior matching counts (small, large, quotient)",
        len(sub_opts),
        len(full_opts),
        len(rel_opts),
    )
    print("State-growth cases", combinations_checked)
    print("Columns of the two growth maps after extension", extended_columns)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without optimization to enable checks")
    main()

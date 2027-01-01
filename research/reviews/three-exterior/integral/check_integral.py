"""Independent finite checks for the end maps in integral.tex. Python 3.9+.

Run with python3 check_integral.py [maximum_m], with assertions enabled.
No manuscript sources, external libraries or working files are needed.
Matrices are represented by their sparse columns over the integers.
"""
from collections import Counter
from itertools import product
from sys import argv


def unit(key, sign=1):
    return {key: sign}


def add(*vectors):
    out = {}
    for vec in vectors:
        for key, coefficient in vec.items():
            out[key] = out.get(key, 0) + coefficient
    return {key: n for key, n in out.items() if n}


def apply(matrix, column):
    return add(*({k: n * a for k, a in matrix[key].items()}
                 for key, n in column.items()))


def reflect(mask):
    return ((mask & 1) << 2) | (mask & 2) | ((mask & 4) >> 2)


def cells(family, residue, m, mirrored=False):
    """A state, including the formal m=0 states in residue 2.

    For family C the initial vertex counts at residues 0,1,2 are 3,1,2.
    A key comprises a generator name and an index, except for end cells.
    """
    assert m >= 0
    degree, label, boundary = {}, {}, {}

    def put(name, d, mask, *terms):
        assert name not in degree
        degree[name] = d
        label[name] = reflect(mask) if mirrored else mask
        boundary[name] = add(*(unit(key, sign) for sign, key in terms))

    if family == "C":
        k = (3, 1, 2)[residue] + 3*m
        word = [(1, 2, 4)[(j + 1 + residue) % 3] for j in range(k)]
        for j, color in enumerate(word):
            put(("v", j), 0, color)
            if j:
                put(("e", j), 1, color | word[j-1],
                    (+1, ("v", j)), (-1, ("v", j-1)))
        put("h", 1, 7, (+1, ("v", 0)))
        return degree, label, boundary

    ell = int(residue == 1)
    p = ell + m
    is_a = family == "A"
    for j in range(0 if is_a else ell, p+1):
        put(("v", j), 0, 2 if is_a and ell and not j else 0)
    if residue == 2:
        put(("b", 0), 1, 5 if is_a else 2, (+1, ("v", 0)))
    for j in range(1, p+1):
        exceptional = not is_a and ell == j
        prev = [] if exceptional else [(-1, ("v", j-1))]
        put(("a", j), 1, 3 if is_a else 1, (+1, ("v", j)), *prev)
        put(("b", j), 1, 5 if is_a else 2, (+1, ("v", j)))
        put(("g", j), 1, 6 if is_a else (5 if exceptional else 4),
            *((-s, key) for s, key in prev))
        put(("r", j), 2, 7, (+1, ("a", j)), (-1, ("b", j)), (+1, ("g", j)))
    if is_a:
        put("mu", 1, 3, (+1, ("v", p)))
        put("nu", 1, 6, (+1, ("v", p)))
    else:
        if not ell:
            put(("a", 0), 1, 1, (+1, ("v", 0)))
        put(("g", p+1), 1, 4, (+1, ("v", p)))
        put("L", 1, 6, (+1, ("v", ell)))
        put("R", 1, 3, (+1, ("v", p)))
        put("rL", 2, 7, (+1, ("a", ell)), (-1, "L"))
        put("rR", 2, 7, (+1, ("g", p+1)), (-1, "R"))
    return degree, label, boundary


def maps(family, residue, m, state):
    """The two proposed actions on the full free chain groups."""
    keys = state[0]
    step = 3 if family == "C" else 1
    u = {k: unit((k[0], k[1]+step) if isinstance(k, tuple) else k) for k in keys}
    v = {k: unit(k) for k in keys}
    ell = int(residue == 1)
    i = ell + m + 1
    if family == "A":
        v["mu"] = {"mu": 1, ("a", i): -1}
        v["nu"] = unit(("g", i))
    elif family == "B":
        v["R"] = {("b", i): 1, ("a", i): -1}
        v["rR"] = unit(("r", i))
        u[("a", ell)] = {("a", ell): 1, ("a", ell+1): 1}
        u["L"] = {"L": 1, ("b", ell+1): 1, ("g", ell+1): -1}
        u["rL"] = {"rL": 1, ("r", ell+1): 1}
        if ell:
            u[("g", 1)] = {("g", 2): 1, ("a", 1): -1}
    else:
        u["h"] = {"h": 1, ("e", 1): 1, ("e", 2): 1, ("e", 3): 1}
    return u, v


def check_map(source, target, matrix):
    d0, l0, b0 = source
    d1, l1, b1 = target
    assert matrix.keys() == d0.keys()
    for key in d0:
        for dest in matrix[key]:
            assert d1[dest] == d0[key] and l1[dest] | l0[key] == l0[key], (key, dest)
        assert apply(b1, matrix[key]) == apply(matrix, b0[key]), key


def check_complex(state):
    degree, label, boundary = state
    for key in degree:
        for dest in boundary[key]:
            assert degree[dest] + 1 == degree[key] and label[dest] | label[key] == label[key]
        assert not apply(boundary, boundary[key])


def common_interior(family, q, residue, mirrored):
    """Relabel a common subcomplex at k=3q+residue, q>=1."""
    if family == "C":
        m = q - int(not residue)
        offset = (1, 0, 2)[residue]
        last = 3*q - 2
        names = "e"
    else:
        m = 2*q + int(residue == 2)
        offset = int(residue == 1)
        last = 2*q
        names = "abgr"
    state = cells(family, residue, m, mirrored)
    rename = {("v", j+offset): ("v", j) for j in range(last+1)}
    rename.update({(name, j+offset): (name, j)
                   for name in names for j in range(1, last+1)})
    d, mask, bd = state
    extras = {"A": (2, 7, 8), "B": (6, 9, 12), "C": (3, 5, 7)}
    assert len(d) - len(rename) == extras[family][residue]
    return {rename[key]: (d[key], mask[key], {rename[k]: c for k, c in bd[key].items()})
            for key in rename}


def main(limit):
    assert limit >= 2
    diagrams = chain_columns = commuting_columns = generated_cells = interiors = 0
    restricted_checks = 0
    for family, residue, mirrored in product("ABC", range(3), (False, True)):
        for m in range(limit+1):
            s, t, r = [cells(family, residue, m+j, mirrored) for j in range(3)]
            u, v = maps(family, residue, m, s)
            U, V = maps(family, residue, m+1, t)
            for state in (s, t, r):
                check_complex(state)
            for a, b, f in ((s, t, u), (s, t, v), (t, r, U), (t, r, V)):
                check_map(a, b, f)
                chain_columns += len(a[0])
            for key in s[0]:
                assert apply(U, v[key]) == apply(V, u[key]), (family, residue, m, key)
                commuting_columns += 1
            # Additional finite-presentation check at every permitted mask.
            for allowed in range(8):
                def restricted_keys(state):
                    return {k for k, label in state[1].items() if label | allowed == allowed}
                ranks = [Counter(x[0][k] for k in restricted_keys(x)) for x in (s, t, r)]
                assert ranks[0] + ranks[2] == ranks[1] + ranks[1]
                used = Counter(dest for key in restricted_keys(s) for dest in v[key])
                for key in restricted_keys(s):
                    assert any(abs(c) == 1 and used[dest] == 1 for dest, c in v[key].items())
                restricted_checks += 1
            if m >= 1:
                cover = {dest for f in (u, v) for key, col in f.items()
                         for dest in col if col == unit(dest) and s[1][key] == t[1][dest]}
                assert cover == t[0].keys(), (family, residue, m, t[0].keys()-cover)
                generated_cells += len(cover)
            diagrams += 1
    for family, q, mirrored in product("ABC", range(1, limit+1), (False, True)):
        a, b, c = [common_interior(family, q, j, mirrored) for j in range(3)]
        assert a == b == c, (family, q, mirrored)
        interiors += 1
    print(f"PASS: m=0..{limit}, q=1..{limit}, both orientations")
    print(f"{diagrams} diagrams, {chain_columns} chain-map column tests (including repeats),")
    print(f"{commuting_columns} commutation tests, {generated_cells} cells with a")
    print(f"same-label single-cell preimage, {interiors} common-interior triples.")
    print(f"{restricted_checks} restricted affine-rank and split-injection checks.")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("This test requires Python assertions. Remove -O.")
    main(int(argv[1]) if len(argv) > 1 else 12)

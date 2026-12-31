"""Finite proof check of the three parametric rows of Proposition 4.1.

No word automata or other project modules are imported. Run python3 check.py.
The general bound for these quadratic identities is proved in MarkedGap.lean.
"""
from collections import defaultdict
from pathlib import Path


def require(expr, *details):
    if not expr:
        raise ValueError(details)


def state(family, r, p):
    """Build one state on positions 0,...,p, including both endpoints."""
    A = {}
    def add(t, i, q, label, *terms):
        require((t, i) not in A and len({(s, j) for s, j, x in terms}) == len(terms))
        A[t, i] = q, label, {(s, j): x for s, j, x in terms}

    if family == "C":
        colour = [1 << ((r+i+1) % 3) for i in range(p+1)]
        for i, m in enumerate(colour):
            add("v", i, 0, m)
            if i:
                add("e", i, 1, m | colour[i-1], ("v", i, 1), ("v", i-1, -1))
        a = next(i for i, m in enumerate(colour) if m != 2)
        add("z", a, 1, 7, ("v", a, 1))
        return A

    aa = family == "A"
    low = int(r == 1)
    for i in range(p+1):
        if aa or i >= low:
            add("v", i, 0, 2 if i < low else 0)
        if i or r == 2:
            add("b", i, 1, 5 if aa else 2, ("v", i, 1))
        if i or (not aa and not low):
            terms = [("v", i, 1)]
            if i > (0 if aa else low):
                terms.append(("v", i-1, -1))
            add("a", i, 1, 3 if aa else 1, *terms)
        # The position of gamma_(i+1) is i.
        if aa and i < p:
            add("g", i, 1, 6, ("v", i, 1))
        if not aa:
            if i < low:
                add("g", i, 1, 5)
            else:
                add("g", i, 1, 4, ("v", i, 1))
        if i:
            add("r", i, 2, 7, ("a", i, 1), ("b", i, -1), ("g", i-1, 1))
    if aa:
        add("mu", p, 1, 3, ("v", p, 1))
        add("nu", p, 1, 6, ("v", p, 1))
    else:
        add("L", low, 1, 6, ("v", low, 1))
        add("R", p, 1, 3, ("v", p, 1))
        add("rL", low, 2, 7, ("a", low, 1), ("L", low, -1))
        add("rR", p, 2, 7, ("g", p, 1), ("R", p, -1))
    return A


def column(family, residue, n):
    p = n-1 if family == "C" or residue != 1 else n-2
    X = state(family, residue, n-2)
    principal = state(family, (residue+1) % 3, p)
    B = {x: (q+1, m, v) for x, (q, m, v) in principal.items()}
    omit = {"mu", "nu", "L", "R", "rL", "rR", "z"}
    Z = {x: data for x, data in B.items() if x[0] not in omit}
    # The extras are the isolated cells or pairs in the small model.
    if family == "C":
        for i in range(p+1):
            if Z["v", i][1] != 2 and ("z", i) not in B:
                B["extra", i] = 2, 7, {}
    else:
        for V in (3, 6):
            end = int(residue == 0) if V == 6 and family == "B" else p
            for i in range(int(residue == 0), p+1):
                if i == end:
                    continue
                y = f"y.{V}", i
                B[y] = 2, V, {}
                if family == "B":
                    B[f"u.{V}", i] = 3, 7, {y: 1}
    # Y, raw horizontal chains with old generator before new horizontals.
    Y = {}
    for H in range(8):
        bits = [e for e in (1, 2, 4) if H & e]
        for (t, i), (q, m, v) in X.items():
            if H & m:
                continue
            w = {(f"{H}.{s}", j): a for (s, j), a in v.items()}
            for k, e in enumerate(bits):
                w[f"{H-e}.{t}", i] = (-1)**(q+k)
            Y[f"{H}.{t}", i] = q+len(bits), H, w
    # W, the two vertical cones on the reduced horizontal complex.
    W = Z.copy()
    for V in (3, 6):
        for (t, i), (q, m, v) in Z.items():
            if V & m:
                continue
            w = {(f"{V}.{s}", j): -a for (s, j), a in v.items()}
            w[t, i] = 1
            W[f"{V}.{t}", i] = q+1, V | m, w
    return X, Y, Z, W, B


def cap(d, n):
    return n if n < 2 else 2+(n-2) % d


def pattern(d, n, i, j):
    a, b = min(i, j), max(i, j)
    l, r = cap(d, a), cap(d, n-1-b)
    if i == j:
        return f"={l}{r}"
    return ("<" if i < j else ">") + f"{l}{cap(d, b-a-1)}{r}"


def tables(path):
    result = defaultdict(list)
    for line in path.read_text().splitlines():
        tag, letter, row, col, value, *words = line.split()
        require(letter in ("J", "Q", "K", "M", "I") and words and value in ("1", "-1"))
        for word in words:
            result[tag, letter].append((row, col, int(value), word))
    return result


def load(table, positions, source, target, shift, used):
    columns = {k: {} for k in source}
    for row, col, value, word in table:
        for i, j in positions.get(word, ()):
            x, y = (row, i), (col, j)
            require(y in source and x in target, "outside", word, x, y)
            require(x not in columns[y], "duplicate", word, x, y)
            columns[y][x] = value
            used.add((row, col, value, word))
    check_columns(columns, source, target, shift)
    return columns


def check_columns(M, source, target, shift):
    for x, v in M.items():
        q, m, _ = source[x]
        for y in v:
            r, u, _ = target[y]
            require(r == q+shift and not u & ~m, "type", x, y)


def apply(M, v):
    out = defaultdict(int)
    for y, a in v.items():
        for x, b in M[y].items():
            out[x] += a*b
    return {x: a for x, a in out.items() if a}


def equal_one(x, *vectors):
    v = defaultdict(int)
    for w in vectors:
        for y, a in w.items():
            v[y] += a
    require({k: b for k, b in v.items() if b} == {x: 1}, "identity", x)


def differential(C):
    d = {x: data[2] for x, data in C.items()}
    check_columns(d, C, C, -1)
    for v in d.values():
        require(not apply(d, v), "square")
    return d


def equations(family, r, n, catalog, used):
    positions = defaultdict(list)
    for i in range(n):
        for j in range(n):
            positions[pattern(3 if family == "C" else 1, n, i, j)].append((i, j))
    X, Y, Z, W, B = column(family, r, n)
    def matrix(name, dom, cod, shift=0):
        key = family+str(r), name
        return load(catalog[key], positions, dom, cod, shift, used[key])
    J = matrix("J", Z, Y)
    Q = matrix("Q", Y, Z)
    K = matrix("K", Y, Y, 1)
    M = matrix("M", B, W)
    I = matrix("I", W, B)
    _, y, z, w, b = map(differential, (X, Y, Z, W, B))
    for x in Z:
        require(apply(y, J[x]) == apply(J, z[x]), "dJ", x)
        equal_one(x, apply(Q, J[x]))
        require(not apply(K, J[x]), "KJ", x)
    for x in Y:
        require(apply(z, Q[x]) == apply(Q, y[x]), "dQ", x)
        equal_one(x, apply(J, Q[x]), apply(y, K[x]), apply(K, y[x]))
        require(not apply(Q, K[x]) and not apply(K, K[x]), "QK or KK", x)
    for x in B:
        require(apply(w, M[x]) == apply(M, b[x]), "dM", x)
        equal_one(x, apply(I, M[x]))
    for x in W:
        require(apply(b, I[x]) == apply(I, w[x]), "dI", x)
        equal_one(x, apply(M, I[x]))
    return sum(map(len, (X, Y, Z, W, B)))


def check(catalog):
    seen = defaultdict(set)
    tests = cells = 0
    for family in "ABC":
        for r in range(3):
            count = 0
            for n in range(2, (29 if family == "C" else 17)+1):
                if family == "C" and (n-1) % 3 != r:
                    continue
                if family != "C" and r and n == 2:
                    continue
                cells += equations(family, r, n, catalog, seen)
                count += 1
            tests += count
            print(f"{family} residue {r}: {count} admissible sizes")
    require(set(catalog) == set(seen))
    for key, entries in catalog.items():
        require(len(seen[key]) == len(entries), "unused or repeated pattern", key)
    print(f"Checked {tests} sizes and {cells} cells in the five models.")
    print(f"Used all {sum(map(len, seen.values()))} nonzero table entries.")


if __name__ == "__main__":
    check(tables(Path(__file__).with_name("maps.txt")))

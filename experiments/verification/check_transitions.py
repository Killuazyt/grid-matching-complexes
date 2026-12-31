"""Check labelled integral chain equivalences for the transitions in graded-series.md.

The left side is built from all compatible new-edge choices with their full
boundary. The right side is specified separately. For each transition a basis
change in the left side exhibits contractible pairs and the required quotient.
The program checks integral invertibility, the quotient map on every generator,
labels in both directions, and every coefficient of the quotient differential.

Only the Python 3.9+ standard library is needed. This is a finite audit of a
uniform proof, not an inference from Betti numbers or a test modulo a prime.
"""
import argparse
from collections import Counter
from typing import NamedTuple


class Cell(NamedTuple):
    degree: int
    label: int
    boundary: dict


def require(condition, *details):
    if not condition:
        raise ArithmeticError(details)


def unit(key, sign=1):
    return {key: sign}


def subtract(a, b):
    z = dict(a)
    add_multiple(z, -1, b)
    return z


def add_multiple(out, coefficient, vector):
    for key, n in vector.items():
        value = out.get(key, 0) + coefficient*n
        if value:
            out[key] = value
        elif key in out:
            del out[key]


def apply(matrix, vector):
    out = {}
    for key, n in vector.items():
        add_multiple(out, n, matrix[key])
    return out


def names(*terms):
    """A signed sum of named model cells."""
    out = {}
    for s in terms:
        name = s.lstrip("-")
        if name:
            add_multiple(out, -1 if s.startswith("-") else 1, unit(name))
    return out


def differential(X):
    return {key: cell.boundary for key, cell in X.items()}


def check_map(X, Y, matrix, degree=0, strict=False):
    require(matrix.keys() == X.keys(), "missing column")
    for key, col in matrix.items():
        for target, a in col.items():
            source, image = X[key], Y[target]
            require(type(a) is int and a, "coefficient", a)
            require(image.degree == source.degree+degree, "degree", key, target)
            require(image.label & source.label == image.label, "label", key, target)
            if strict:
                require(image.label != source.label, "not minimal", key, target)


def check_complex(X, minimal=False):
    d = differential(X)
    check_map(X, X, d, degree=-1, strict=minimal)
    for key, col in d.items():
        require(not apply(d, col), "nonzero boundary squared", key)


def projection(ambient, columns):
    """Invert a square labelled integral basis change, dropping marked pairs.

    A column is (degree, label, ambient vector, requested coordinate vector).
    During elimination retain each pivot equation Q(vector) = coordinate.
    A unit pivot in the source label proves integral invertibility. The final
    substitution gives Q on ambient generators. It is checked again directly.
    """
    require(len(columns) == len(ambient), "non-square basis", len(columns), len(ambient))
    pivots = {}
    for degree, label, vector, coordinate in sorted(columns, key=lambda a: a[:2]):
        for j, n in vector.items():
            g = ambient[j]
            require(g.degree == degree and g.label & label == g.label,
                    "basis degree or label", j, degree, label)
            require(type(n) is int and n, "basis coefficient", n)
        x, y = dict(vector), dict(coordinate)
        for j, (v, w) in pivots.items():
            if j in x:
                n = -x[j]
                add_multiple(x, n, v)
                add_multiple(y, n, w)
        p = next((j for j, n in x.items() if abs(n) == 1 and
                  ambient[j].label == label), None)
        require(p is not None, "missing unit pivot", degree, label, x)
        if x[p] < 0:
            x = {j: -n for j, n in x.items()}
            y = {j: -n for j, n in y.items()}
        pivots[p] = x, y
    out = {}
    for p in reversed(pivots):
        x, y = pivots[p]
        v = y.copy()
        for j, n in x.items():
            if j != p:
                add_multiple(v, -n, out[j])
        out[p] = v
    for _, _, vector, coordinate in columns:
        require(apply(out, vector) == coordinate, "wrong projected basis", vector)
    return out


def parameters(k):
    p = (2*k+1)//3
    l = int(k % 3 == 1)
    return p, l, range(int(k % 3 != 2), p+1)


def path_word(k):
    return [(1, 2, 4)[(k+1+j) % 3] for j in range(k)]


def model(state, k=0):
    """The unshifted source and target models, with their actual integer signs."""
    X = {}

    def cell(key, degree, label, *terms):
        require(key not in X, "duplicate model generator", key)
        X[key] = Cell(degree, label, names(*terms))

    if state in ("J3", "J7"):
        cell("x", 0, int(state[1]))
    elif state == "D":
        cell("x", 0, 0)
        cell("e4", 1, 4, "x")
        cell("e3", 1, 3, "x")
        cell("r", 2, 7, "e4", "-e3")
    elif state == "E":
        cell("x5", 0, 5)
        cell("x6", 0, 6)
        cell("r", 1, 7, "x6", "-x5")
    elif state == "G":
        cell("x", 0, 0)
        for j in (1, 2, 6):
            cell(f"e{j}", 1, j, "x")
        cell("r", 2, 7, "e1", "-e6")
    elif state == "C" and k == 0:
        cell("x", 0, 3)
        cell("r", 1, 7, "x")
    elif state == "C":
        word = path_word(k)
        for i, q in enumerate(word):
            cell(f"v{i}", 0, q)
            if i:
                cell(f"e{i}", 1, q | word[i-1], f"v{i}", f"-v{i-1}")
        anchor = next(i for i, q in enumerate(word) if q != 2)
        cell("r", 1, 7, f"v{anchor}")
    elif state in ("A", "B"):
        p, l, indices = parameters(k)
        first = 0 if state == "A" else l
        for i in range(first, p+1):
            cell(f"v{i}", 0, 2 if state == "A" and l and not i else 0)
        for i in indices:
            cell(f"b{i}", 1, 5 if state == "A" else 2, f"v{i}")
        for i in range(1, p+1):
            previous = f"v{i-1}" if i > first else ""
            cell(f"a{i}", 1, 3 if state == "A" else 1, f"v{i}", "-"+previous)
            cell(f"g{i}", 1, 6 if state == "A" else (4 if previous else 5), previous)
            cell(f"r{i}", 2, 7, f"a{i}", f"-b{i}", f"g{i}")
        if state == "A":
            cell("mu", 1, 3, f"v{p}")
            cell("nu", 1, 6, f"v{p}")
        else:
            if not l:
                cell("a0", 1, 1, "v0")
            cell(f"g{p+1}", 1, 4, f"v{p}")
            cell("L", 1, 6, f"v{l}")
            cell("R", 1, 3, f"v{p}")
            cell("rL", 2, 7, f"a{l}", "-L")
            cell("rR", 2, 7, f"g{p+1}", "-R")
    else:
        raise ValueError(state)
    check_complex(X, minimal=True)
    return X


def transferred(X):
    """Full T(X), keyed by (horizontal mask, vertical mask, old key)."""
    T = {}
    for H in range(8):
        bits = [b for b in (1, 2, 4) if b & H]
        for V in (0, 3, 6):
            if H & V:
                continue
            for j, g in X.items():
                if g.label & H:
                    continue
                sign = -1 if V else 1
                boundary = {(H, V, i): n*sign for i, n in g.boundary.items()}
                for r, bit in enumerate(bits):
                    boundary[H-bit, V, j] = sign*(-1)**(g.degree+r)
                if V:
                    boundary[H, 0, j] = 1
                T[H, V, j] = Cell(g.degree+len(bits)+int(bool(V)), H | V, boundary)
    check_complex(T)
    return T


def lifts(state, k, X, S):
    """Chosen old generators whose differentials give the old boundaries at S."""
    if state in ("J3", "J7"):
        return []
    if state == "D":
        return {7: ["e4", "r"], 3: ["e3"], 4: ["e4"],
                5: ["e4"], 6: ["e4"]}.get(S, [])
    if state == "G":
        return {7: ["e1", "r"], 1: ["e1"], 2: ["e2"], 3: ["e1"],
                5: ["e1"], 6: ["e6"]}.get(S, [])
    if state in ("E", "C"):
        return [j for j, g in X.items() if g.degree == 1 and g.label & S == g.label]
    p, l, indices = parameters(k)
    top = [j for j, g in X.items() if g.degree == 2 and S == 7]
    if state == "A":
        if S in (3, 7):
            return top + ["mu"] + [f"a{i}" for i in range(1, p+1)]
        if S == 6:
            return ["nu"] + [f"g{i}" for i in range(1, p+1)]
        return [f"b{i}" for i in indices] if S == 5 else []
    if S & 1:
        return top + [f"a{i}" for i in range(l, p+1)]
    if S in (4, 6):
        return ["L" if S == 6 and k % 3 == 0 and i == 0 else f"g{i+1}"
                for i in range(l, p+1)]
    return [f"b{i}" for i in indices] if S == 2 else []


def pairs(state, k, X, T):
    """Columns for all pairs (lift, full boundary of lift), including vertical copies."""
    columns = []
    for H in range(8):
        for V in (0, 3, 6):
            if H & V:
                continue
            for j in lifts(state, k, X, 7-H):
                key = H, V, j
                g = T[key]
                columns.append((g.degree, g.label, unit(key), {}))
                columns.append((g.degree-1, g.label, g.boundary, {}))
    return columns


def raw(H, V, old, sign=1):
    if isinstance(old, str):
        old = unit(old)
    return {(H, V, j): sign*n for j, n in old.items()}


def vertical(V, vector, sign=1):
    require(all(not v and not H & V for H, v, j in vector), "forbidden vertical")
    return {(H, V, j): sign*n for (H, v, j), n in vector.items()}


def shifted(state, k, offset):
    return {j: Cell(g.degree+offset, g.label, g.boundary)
            for j, g in model(state, k).items()}


def isolated(Z, images, label, degree, vector):
    key = f"isolated{len(Z)}"
    Z[key] = Cell(degree, label, {})
    images[key] = vector


def added_pair(Z, images, label, y, u):
    j = len(Z)
    Z[f"y{j}"] = Cell(2, label, {})
    Z[f"u{j}"] = Cell(3, 7, unit(f"y{j}"))
    images[f"y{j}"] = y
    images[f"u{j}"] = u


def finite(state):
    if state == "J7":
        return shifted("A", 0, 0), {
            "v0": raw(0, 0, "x"), "mu": raw(0, 3, "x"), "nu": raw(0, 6, "x")}
    if state == "J3":
        Z = shifted("D", 0, 0)
        images = {"x": raw(0, 0, "x"), "e4": raw(4, 0, "x"),
                  "e3": raw(0, 3, "x"), "r": raw(4, 3, "x")}
        isolated(Z, images, 6, 1, subtract(raw(0, 6, "x"), images["e4"]))
        return Z, images
    if state == "D":
        return shifted("E", 0, 2), {
            "x5": raw(5, 0, "x"), "x6": raw(6, 0, "x"), "r": raw(7, 0, "x")}
    if state == "E":
        Z = shifted("G", 0, 0)
        images = {"x": raw(0, 0, "x5"), "e1": raw(1, 0, "x6"),
                  "e2": raw(2, 0, "x5"), "e6": raw(0, 6, "x5"),
                  "r": raw(1, 6, "x6")}
        isolated(Z, images, 3, 1, subtract(raw(0, 3, "x5"), images["e1"]))
        return Z, images
    if state == "G":
        Z = shifted("B", 0, 1)
        w = names("e1", "-e2")
        images = {"v0": raw(0, 0, w), "a0": raw(1, 0, names("e6", "-e2"), -1),
                  "g1": raw(4, 0, w, -1), "L": raw(0, 6, w), "R": raw(0, 3, w)}
        images["rL"] = vertical(6, images["a0"])
        images["rR"] = vertical(3, images["g1"])
        added_pair(Z, images, 3, raw(3, 0, "x"), raw(7, 0, "x"))
        return Z, images
    raise ValueError(state)


def A(k):
    p, l, _ = parameters(k)
    delta = 1-l
    Z = shifted("A", k+1, 1)
    images = {}
    if k % 3 == 0:
        images["v0"] = raw(2, 0, "v0")

    def a(j, last):
        return names("mu", *(f"-a{i}" for i in range(j+1, last+1)))

    def g(j, last):
        return unit("nu" if j == last else f"g{j+1}")

    for i in range(-int(k % 3 == 2), p+1):
        w = subtract(g(i, p) if i >= 0 else unit("b0"), a(max(i, 0), p))
        images[f"v{i+delta}"] = raw(0, 0, w)
    for i in range(p+1):
        images[f"b{i+delta}"] = raw(5, 0, f"v{i}", -1)
        if i >= l:
            for name, H in [("a", 3), ("g", 6), ("r", 7)]:
                images[f"{name}{i+delta}"] = raw(H, 0, f"v{i}", -1)
    last = p+delta
    images["mu"] = vertical(3, images[f"v{last}"])
    images["nu"] = vertical(6, images[f"v{last}"])
    for j in range(int(k % 3 == 0), last):
        for V, fill in [(3, a), (6, g)]:
            v = vertical(V, images[f"v{j}"])
            isolated(Z, images, V, 2, subtract(v, apply(images, fill(j, last))))
    return Z, images


def B(k):
    p, l, indices = parameters(k)
    start, delta = -int(k % 3 == 2), 1-l
    Z = shifted("B", k+1, 1)

    def a(j):
        return names(*(f"a{i}" for i in range(l, j+1)))

    def g(j):
        return unit(f"g{j+1}")

    # Choose representatives of w_i in the old restrictions 6, 5 and 3.
    in6 = {l: subtract(g(l), unit("L"))}
    for i in range(l, start, -1):
        in6[i-1] = subtract(in6[i], subtract(g(i), unit(f"b{i}")))
    for i in range(l+1, p+1):
        in6[i] = subtract(in6[i-1], subtract(unit(f"b{i}"), g(i)))
    in5 = {i: subtract(g(i), a(i)) for i in range(p+1)}
    in3 = {i-1: subtract(unit(f"b{i}"), a(i)) for i in indices}
    in3[p] = subtract(unit("R"), a(p))
    images = {}
    for i in range(start, p+1):
        w = in5[i] if i >= 0 else subtract(unit("b0"), a(0))
        j = i+delta
        images[f"v{j}"] = raw(0, 0, w)
        alpha = in6[i] if i == start else subtract(in6[i], in6[i-1])
        images[f"a{j}"] = raw(1, 0, alpha, -1)
        images[f"g{j+1}"] = raw(4, 0, in3[i], -1)
        if i >= 0:
            images[f"b{j}"] = raw(2, 0, in5[i], -1)
    if k % 3 == 0:
        images["g1"] = raw(5, 0, "v0", -1)
    for i in range(l, p+1):
        images[f"r{i+delta}"] = raw(7, 0, f"v{i}")
    for i in range(start, p+1):
        for V, kept, endpoint, e in [(6, start, "L", raw(1, 0, in6[i], -1)),
                                      (3, p, "R", raw(4, 0, in3[i], -1))]:
            y, u = vertical(V, images[f"v{i+delta}"]), vertical(V, e)
            if i == kept:
                images[endpoint] = y
                images[f"r{endpoint}"] = u
            else:
                added_pair(Z, images, V, y, vertical(V, e, -1))
    return Z, images


def C(k):
    Z = shifted("C", k+1, 1)
    if k == 0:
        return Z, {"v0": raw(4, 0, "x"), "r": raw(4, 3, "x")}
    word = path_word(k+1)
    images = {}
    for j, bit in enumerate(word):
        images[f"v{j}"] = raw(bit, 0, f"v{min(j, k-1)}")
        if j:
            H = bit | word[j-1]
            sign = 1 if word[j-1] < bit else -1
            images[f"e{j}"] = raw(H, 0, f"v{j-1}", sign)
    anchor = next(j for j, bit in enumerate(word) if bit != 2)
    images["r"] = vertical(7-word[anchor], images[f"v{anchor}"])
    for j in range(anchor+1, k+1):
        if word[j] != 2:
            y = vertical(7-word[j], images[f"v{j}"])
            fill = names("r", *(f"e{i}" for i in range(anchor+1, j+1)))
            isolated(Z, images, 7, 2, subtract(y, apply(images, fill)))
    return Z, images


def quotient(T, killed, Z, images):
    check_map(Z, T, images)
    columns = killed + [(g.degree, g.label, images[j], unit(j)) for j, g in Z.items()]
    project = projection(T, columns)
    check_map(T, Z, project)
    d = differential(T)
    result = {j: apply(project, apply(d, v)) for j, v in images.items()}
    for j, v in project.items():
        require(apply(result, v) == apply(project, d[j]), "quotient fails chain map", j)
    return result


def separate(Z, images, current):
    """Implement the pair separation using the acyclic quotient B / B(S).

    For a surplus pair du=y+z, choose a correction w in the base top degree
    whose boundary agrees with z on all labels outside S. Then u-w and
    y+z-dw give the two required basis vectors, with labels 7 and S.
    """
    base = {j: g for j, g in Z.items() if not j.startswith(("y", "u"))}
    d = differential(base)
    require(all(current[j] == d[j] for j in base), "base is not retained")
    inverses = {}
    for j in Z:
        if not j.startswith("u"):
            continue
        y = "y"+j[1:]
        S = Z[y].label
        z = subtract(current[j], unit(y))
        require(z.keys() <= base.keys() and current[y].keys() <= base.keys(),
                "pairs are coupled", j, y)
        if S not in inverses:
            # Drop the original labels for this single unfiltered inverse.
            rows = {r: Cell(0, 0, {}) for r, g in base.items() if g.label & S != g.label
                    and g.degree == 2}
            cols = [(0, 0, {r: n for r, n in d[t].items() if r in rows}, unit(t))
                    for t, g in base.items() if g.degree == 3]
            inverses[S] = projection(rows, cols)
        inv = inverses[S]
        w = apply(inv, {r: n for r, n in z.items() if r in inv})
        adjustment = subtract(z, apply(d, w))
        require(all(base[r].label & S == base[r].label for r in adjustment),
                "correction has a forbidden label", j)
        images[j] = subtract(images[j], apply(images, w))
        add_multiple(images[y], 1, apply(images, adjustment))


def check_width(Z):
    """Verify the width, maximal-label and bottom-vanishing hypotheses."""
    bottom = min(g.degree for g in Z.values())
    top = max(g.degree for g in Z.values())
    require(top <= bottom+2, "width", bottom, top)
    if top == bottom+2:
        require(all(g.label == 7 for g in Z.values() if g.degree == top),
                "top label")
        pivots = {}
        for g in Z.values():
            if g.degree != bottom+1:
                continue
            v = g.boundary.copy()
            for j, basis in pivots.items():
                if j in v:
                    add_multiple(v, -v[j], basis)
            if v:
                p = next((j for j, n in v.items() if abs(n) == 1), None)
                require(p is not None, "no bottom unit", v)
                pivots[p] = {j: n*v[p] for j, n in v.items()}
        require(set(pivots) == {j for j, g in Z.items() if g.degree == bottom},
                "bottom homology not proved zero")


def verify(state, k=0):
    X = model(state, k)
    T = transferred(X)
    killed = pairs(state, k, X, T)
    families = {"A": A, "B": B, "C": C}
    Z, images = families[state](k) if state in families else finite(state)
    expected = ((2*k+2)//3*2 if state in ("A", "B") else
                (2*k)//3 if state == "C" else int(state in ("J3", "E", "G")))
    require(sum(j.startswith(("isolated", "y")) for j in Z) == expected,
            "extra multiplicity", state, k)
    check_complex(Z, minimal=True)
    current = quotient(T, killed, Z, images)
    if any(j.startswith("u") for j in Z):
        separate(Z, images, current)
        current = quotient(T, killed, Z, images)
    for j, g in Z.items():
        require(g.boundary == current[j], "differential", state, k, j,
                g.boundary, current[j])

    # The basis test above proves that each lift and its old boundary split
    # off at horizontal mask zero. Check the claimed terminal multiplicity.
    groups = Counter(g.degree for g in X.values())
    for j in lifts(state, k, X, 7):
        i = X[j].degree
        groups[i] -= 1
        groups[i-1] -= 1
    terminal = {i: n for i, n in groups.items() if n}
    if state in ("A", "B"):
        wanted = {1: 1+(2*k+2)//3}
    elif state == "G":
        wanted = {1: 1}
    elif state in ("D", "C"):
        wanted = {}
    else:
        wanted = {0: 1}
    require(terminal == wanted, "terminal ranks", state, k, terminal)
    check_width(X)
    check_width(Z)
    return len(T)


def check(limit):
    total = count = 0
    for name in ("J7", "J3", "D", "E", "G"):
        total += verify(name)
        count += 1
    for k in range(limit+1):
        for name in ("A", "B", "C"):
            total += verify(name, k)
            count += 1
    print(f"OK. Verified {count} integral labelled transitions on {total} raw cells,"
          f" including all three families for k=0..{limit}.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--through", type=int, default=18)
    args = parser.parse_args()
    if args.through < 0:
        parser.error("nonnegative last index required")
    check(args.through)

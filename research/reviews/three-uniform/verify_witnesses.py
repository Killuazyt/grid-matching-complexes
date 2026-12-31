"""Compare the chosen fillings, representatives and signed basis changes.

For this list of matrices only, the blank-letter matrices obey D^3=D^(3+d)
where d=1 for A,B and d=3 for C. Shortening any long blank run by d preserves
the reference formulas too. At most three runs and two markers suffice, hence
the finite bounds 11 and 17 in this file cover the entire parameter domains.
"""
from collections import Counter
from functools import lru_cache

from reader_common import insist
from verify_models import describe, states, vertical
from verify_words import read

stats = Counter()


@lru_cache(None)
def stabilize(w, period):
    a = read(w)
    n = len(a.initial)
    D = [[0]*n for _ in range(n)]
    for i, l, j, x in a.arcs:
        if l == 0:
            D[i][j] += x
    powers = [[[int(i == j) for j in range(n)] for i in range(n)]]
    for _ in range(3+period):
        powers.append([[sum(a*b for a, b in zip(row, col)) for col in zip(*D)]
                       for row in powers[-1]])
    insist(powers[3] == powers[-1], "blank action failed to stabilize", period)
    stats["blank_power_tests"] += 1


@lru_cache(None)
def entries(w, n):
    """Evaluate by pulling suffix values to the left along all arcs."""
    a = read(w)
    answer = []
    for i in range(n):
        for j in range(n):
            col = a.final
            for p in reversed(range(n)):
                code = int(p == i)*2 + int(p == j)
                nxt = [0]*len(col)
                for row, letter, k, c in a.arcs:
                    if code == letter:
                        nxt[row] += c*col[k]
                col = nxt
            x = sum(s*v for s, v in zip(a.initial, col))
            insist(x.denominator == 1, "nonintegral value")
            if x:
                answer.append((i, j, x))
    return answer


def compare(fam, n, matrix, expected, name):
    got = {}
    for (u, v), a in matrix.items():
        stabilize(a, 3 if fam == "C" else 1)
        for i, j, value in entries(a, n):
            got[(u, i), (v, j)] = value
    if expected != got:
        diff = list(expected.items() ^ got.items())
        raise AssertionError((fam, n, name, diff[:5]))
    stats["matrix_tests"] += 1
    stats["nonzero_coefficients"] += len(got)


def live(desc, n, allowed=7, exact=None):
    return {(t, j): label(j, n-1-j, j % 3)
            for t, label in desc.labels.items() for j in range(n)
            if label(j, n-1-j, j % 3) is not None
            and (label(j, n-1-j, j % 3) | allowed) == allowed
            and (exact is None or label(j, n-1-j, j % 3) == exact)}


def walking(j, anchor):
    return [(("e", i), 1 if j > anchor else -1)
            for i in range(min(j, anchor)+1, max(j, anchor)+1)]


def restriction(fam, r, n, H, old, new):
    p, l, delta = n-2, int(r == 1), int(r != 1)
    U = 7 ^ H
    allowed = live(old, n, U)
    mid = live(new, n, exact=H)
    h, inc, left = {}, {}, {}

    def alpha(t):
        if fam == "A":
            return [(("mu", p), 1)] + [(("a", i), -1) for i in range(t+1, p+1)]
        return [(("a", i), 1) for i in range(l, t+1)]

    def gamma(t):
        return ("nu", t) if fam == "A" and t == p else ("g", t)

    for cell in allowed:
        tag, j = cell
        if tag == "v":
            if fam == "C":
                if U == 7:
                    anchor = int(r == 0)
                    h[("z", anchor), cell] = 1
                    for dest, s in walking(j, anchor):
                        h[dest, cell] = s
                elif ("e", j) in allowed:
                    h[("e", j), cell] = 1
            elif ((fam == "A" and U in (3, 7)) or
                  (fam == "B" and (U & 1))):
                for dest, s in alpha(j):
                    h[dest, cell] = s
            elif U == 6 or (fam == "B" and U == 4):
                if fam == "B" and U == 6 and r == j == 0:
                    h[("L", 0), cell] = 1
                else:
                    h[gamma(j), cell] = 1
            elif ("b", j) in allowed:
                h[("b", j), cell] = 1
        elif U == 7 and tag == "b" and j:
            h[("r", j), cell] = -1
        elif U == 7 and tag in ("L", "R"):
            h[("r"+tag, j), cell] = -1

    for cell in mid:
        tag, j = cell
        t = j-delta

        def term(key, coefficient, pivot=False):
            insist(key in allowed, "representative outside old restriction", H, cell, key)
            inc[key, cell] = coefficient
            if pivot:
                left[cell, key] = coefficient

        if fam == "C":
            term(("v", max(0, j-1)), -1 if H == 5 else 1, True)
        elif H == 0 or (fam == "B" and H == 2):
            sign = -1 if H else 1
            term(("b", 0) if t == -1 else gamma(t), sign, True)
            for dest, s in alpha(max(0, t)):
                term(dest, -s*sign)
        elif fam == "A":
            if H == 2:
                term(("v", 0), 1, True)
            else:
                term(("v", t+int(H == 6)), -1, True)
        elif H == 7:
            term(("v", t), 1, True)
        elif H == 5:
            term(("v", 0), -1, True)
        elif H == 4:
            term(("b", t+1) if t < p else ("R", p), -1, True)
            for dest, s in alpha(min(p, t+1)):
                term(dest, s)
        elif H == 1 and j == int(r == 0):
            term(("L", l), 1, True)
            term(("g", 0) if r == 0 else ("b", l), -1)
        elif H == 1:
            term(("b", t), 1)
            term(gamma(t), -1, True)
        else:
            raise AssertionError((H, cell))
    return h, inc, left


def basis(fam, r, n, mid, direct, cones):
    M, P = {}, {}
    keep = live(mid, n)
    target = live(cones, n)
    source = live(direct, n)
    p = n-1-int(r == 1)
    l = int(r == 0)

    for cell in source:
        tag, j = cell

        def term(dest, s, pivot=False):
            insist(dest in target, "missing cone term", cell, dest)
            M[dest, cell] = s
            if pivot:
                P[dest, cell] = s

        if cell in keep:
            term(cell, 1, True)
        elif fam == "C":
            anchor = int(r == 2)
            term(((7 ^ source["v", j], "v"), j), 1, True)
            if tag == "extra":
                term(((7 ^ source["v", anchor], "v"), anchor), -1)
                for dest, s in walking(j, anchor):
                    term(dest, -s)
        elif tag in ("mu", "nu", "L", "R"):
            term(((source[cell], "v"), j), 1, True)
        elif tag in ("rL", "rR"):
            term(((6, "a") if tag == "rL" else (3, "g"), j), 1, True)
        elif fam == "A":
            term(((tag[1], "v"), j), 1, True)
            if tag[1] == 3:
                term(((3, "v"), p), -1)
                for i in range(j+1, p+1):
                    term(("a", i), 1)
            else:
                term(("g", j), -1)
        elif tag == ("y", 3):
            term(((3, "v"), j), 1, True)
            term(("b", j+1), -1)
            term(("a", j+1), 1)
        elif tag == ("u", 3):
            term(((3, "g"), j), -1, True)
            term(("r", j+1), 1)
        elif tag == ("y", 6):
            term(((6, "v"), j), 1, True)
            term(((6, "v"), l), -1)
            for i in range(l+1, j+1):
                term(("b", i), -1)
                term(("g", i-1), 1)
        elif tag == ("u", 6):
            for i in range(l+1, j+1):
                term(("r", i), 1)
                term(((6, "a"), i), -1, i == j)
        else:
            raise AssertionError((tag, j))
    return M, P


def run(family, r):
    X, Z, Y = states.models(family, r)
    W = vertical.cones(Z)
    _, M, P = vertical.basis(family, Z, Y, W)
    old, mid, direct, cones = (describe(family, r, s) for s in
                               ("input", "horizontal", "sum", "cones"))
    data = [(states.homotopy(family, r, X, 7-H),
             *states.representatives(family, r, X, Z, H)) for H in range(8)]
    path = family == "C"
    for n in range(2, (17 if path else 11)+1):
        if ((path and (n-1) % 3 != r) or (not path and r != 0 and n < 3)):
            continue
        stats["parameter_cases"] += 1
        for H in range(8):
            refs = restriction(family, r, n, H, old, mid)
            for name, mat, ref in zip(("h", "i", "b"), data[H], refs):
                compare(family, n, mat, ref, (name, r, H))
        m, p = basis(family, r, n, mid, direct, cones)
        compare(family, n, M, m, ("M", r))
        compare(family, n, P, p, ("P", r))


if __name__ == "__main__":
    for f in "ABC":
        for residue in range(3):
            run(f, residue)
    print(dict(sorted(stats.items())))

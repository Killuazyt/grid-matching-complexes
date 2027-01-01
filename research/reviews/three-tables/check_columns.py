#!/usr/bin/env python3
"""Independent check of the public column tables (Python 3.9+, standard library).

Run with the directory containing ThreeColumnData.lean and maps.txt.
All models below use zero-based positions and the grading by size.
"""
from collections import Counter, defaultdict, deque
from pathlib import Path
import re
import sys

if not __debug__:
    raise SystemExit("Run without -O to enable the checks.")

OBJECTS = "XYZWB"
# Row object, column object, degree change
ROLES = {a: (a, a, -1) for a in OBJECTS}
ROLES.update(J=("Y", "Z", 0), Q=("Z", "Y", 0), K=("Y", "Y", 1),
             M=("W", "B", 0), I=("B", "W", 0))


def read_lean(source):
    """Read the restricted literal grammar, including every branch of each book."""
    source = re.sub(r"/-!.*?-/", "", source, flags=re.S)
    toks = deque(re.findall(r"[A-Za-z0-9]+|:=|=>|==|\S", re.sub(r"--[^\n]*", "", source)))

    def take(expected):
        for t in expected.split():
            got = toks.popleft()
            assert got == t, (got, t)

    def series(item):
        take("[")
        out = []
        if toks[0] != "]":
            out.append(item())
            while toks[0] == ",":
                take(",")
                out.append(item())
        take("]")
        return out

    def number():
        t = toks.popleft()
        assert t.isdecimal()
        return int(t)

    def arrow():
        take("⟨ .")
        a = toks.popleft()
        assert a in ROLES
        take(",")
        r = number()
        take(",")
        c = number()
        take(",")
        s = {"true": -1, "false": 1}[toks.popleft()]
        take("⟩")
        return a, r, c, s

    def tree(possible):
        if toks[0] == "⟨":
            take("⟨ [ ] , [ ] ⟩")
            return {}
        if toks[0].startswith("p"):
            ref = toks.popleft()
            assert ref in layers
            return {i: ref for i in possible}
        take("if c")
        op = toks.popleft()
        assert op in ("<", "==")
        m = number()
        yes = {i for i in possible if (i < m if op == "<" else i == m)}
        take("then")
        ans = tree(yes)
        take("else")
        ans.update(tree(possible - yes))
        return ans

    take("import ColumnTables namespace ThreeColumnData open ColumnTables")
    books = {}
    while toks[0] == "namespace":
        take("namespace")
        tag = toks.popleft()
        assert tag not in books
        layers = {}
        while toks[1] != "book":
            take("def")
            name = toks.popleft()
            assert re.fullmatch(r"p[0-9]+", name) and name not in layers
            take(": Layer := ⟨")
            arrows = series(arrow)
            take(",")
            cells = series(number)
            take("⟩")
            layers[name] = arrows, cells
        take("def book : Book := fun c =>")
        refs = tree(set(range(375)))
        assert refs == {int(ref[1:]): ref for ref in layers}, tag
        books[tag] = {i: layers[ref] for i, ref in refs.items()}
        take("end " + tag)
    take("end ThreeColumnData")
    assert not toks
    return books


# A complex maps (type name, position) to (degree, mask, boundary).
# A boundary lists triples (integer, target type name, target position).
def ab(f, r, p, ends=True):
    a = f == "A"
    first = int(r == 1 and not a)
    x = {}
    for i in range(first, p + 1):
        x["v", i] = (0, 2 if a and i == 0 and r == 1 else 0, [])
        if i > 0 or not a:
            dx = [(1, "v", i)] + ([(-1, "v", i-1)] if i > first else [])
            x["a", i] = (1, 3 if a else 1, dx)
        if i > 0 or r == 2:
            x["b", i] = (1, 5 if a else 2, [(1, "v", i)])
        if i > 0:
            x["r", i] = (2, 7, [(1, "a", i), (-1, "b", i), (1, "g", i-1)])
    for i in range(p if a else p + 1):  # gamma_(i+1)
        x["g", i] = (1, 5, []) if i < first else (1, 6 if a else 4, [(1, "v", i)])
    if ends and a:
        x["mu", p] = (1, 3, [(1, "v", p)])
        x["nu", p] = (1, 6, [(1, "v", p)])
    if ends and not a:
        x["L", first] = (1, 6, [(1, "v", first)])
        x["R", p] = (1, 3, [(1, "v", p)])
        x["rL", first] = (2, 7, [(1, "a", first), (-1, "L", first)])
        x["rR", p] = (2, 7, [(1, "g", p), (-1, "R", p)])
    return x


def path(k, end=True):
    assert k >= 1
    start = {1: 4, 2: 1, 0: 2}[k % 3]
    w = [start]
    while len(w) < k:
        w.append({1: 2, 2: 4, 4: 1}[w[-1]])
    x = {("v", i): (0, s, []) for i, s in enumerate(w)}
    for i in range(1, k):
        x["e", i] = (1, w[i-1] | w[i], [(1, "v", i), (-1, "v", i-1)])
    if end:
        i = next(i for i, s in enumerate(w) if s != 2)
        x["z", i] = (1, 7, [(1, "v", i)])
    return x


def shift(x, h):
    return {u: (q+h, s, dx) for u, (q, s, dx) in x.items()}


def horizontal(x):
    y = {}
    for (a, i), (q, s, dx) in x.items():
        for h in range(8):
            if s & h:
                continue
            bits = [b for b in (1, 2, 4) if b & h]
            dy = [(c, f"{h}.{u}", j) for c, u, j in dx]
            dy += [((-1)**(q+t), f"{h-b}.{a}", i) for t, b in enumerate(bits)]
            y[f"{h}.{a}", i] = (q + len(bits), h, dy)
    return y


def vertical(y):
    w = y.copy()
    for v in (3, 6):
        for (a, i), (q, s, dy) in y.items():
            if (v & s) == 0:
                dw = [(1, a, i)] + [(-c, f"{v}.{u}", j) for c, u, j in dy]
                w[f"{v}.{a}", i] = (q+1, v | s, dw)
    return w


def singles():
    def hub(masks, i, j):
        x = {("p", 0): (0, 0, []), ("r", 0): (2, 7, [(1, i, 0), (-1, j, 0)])}
        x.update({(a, 0): (1, int(a), [(1, "p", 0)]) for a in masks})
        return x

    d, g = hub("43", "4", "3"), hub("126", "1", "6")
    e = {("5", 0): (0, 5, []), ("6", 0): (0, 6, []),
         ("e", 0): (1, 7, [(1, "6", 0), (-1, "5", 0)])}
    c = {("p", 0): (0, 3, []), ("z", 0): (1, 7, [(1, "p", 0)])}
    c2 = {("y", 0): (2, 3, []), ("u", 0): (3, 7, [(1, "y", 0)])}
    return {
        "SingleJ7": ({("p", 0): (0, 7, [])}, ab("A", 0, 0)),
        "SingleJ3": ({("p", 0): (0, 3, [])}, d | {("extra", 0): (1, 6, [])}),
        "SingleD": (d, shift(e, 2)),
        "SingleE": (e, g | {("extra", 0): (1, 3, [])}),
        "SingleG": (g, shift(ab("B", 0, 0), 1) | c2),
        "SingleC0": (c, shift(path(1), 1)),
    }


def family(tag, n):
    f, r = tag[0], int(tag[1])
    if f == "C":
        k = n-1
        assert k % 3 == r and k > 0
        x, z, b = path(k), shift(path(k+1, False), 1), shift(path(k+1), 1)
        eligible = [i for (a, i), (_, s, _) in z.items() if a == "v" and s != 2]
        assert len(eligible) - 1 == (2*k)//3
        for i in eligible[1:]:
            b["extra", i] = (2, 7, [])
    else:
        p = n-2
        r1, p1 = (r+1) % 3, p + (r != 1)
        x = ab(f, r, p)
        z = shift(ab(f, r1, p1, False), 1)
        b = shift(ab(f, r1, p1), 1)
        eligible = [i for (a, i), (_, s, _) in z.items() if a == "v" and s == 0]
        assert len(eligible) - 1 == p + (r == 2)
        for v in (3, 6):
            positions = eligible[:-1] if f == "A" or v == 3 else eligible[1:]
            for i in positions:
                b[f"y.{v}", i] = (2, v, [])
                if f == "B":
                    b[f"u.{v}", i] = (3, 7, [(1, f"y.{v}", i)])
    return x, horizontal(x), z, vertical(z), b


def pattern(n, i, j, d):
    def cap(g):
        return g if g < 2 else 2 + (g-2) % d

    left, right = cap(min(i, j)), cap(n-1-max(i, j))
    mid = cap(abs(i-j)-1) if i != j else 0
    order = 0 if i == j else (1 if i < j else 2)
    mark = f"={left}{right}" if i == j else "=<>"[order] + f"{left}{mid}{right}"
    return order*125 + left*25 + mid*5 + right, mark


def require_same(got, want, key):
    if got != want:
        raise AssertionError((key, "unexpected", list(got-want)[:3],
                              "missing", list(want-got)[:3]))


def equations(m, cells, where):
    """Sparse integer multiplication via a column index, with exact equality."""
    def mul(a, b):
        by_col = defaultdict(list)
        for (i, k), c in m[a].items():
            by_col[k].append((i, c))
        out = defaultdict(int)
        for (k, j), e in m[b].items():
            for i, c in by_col[k]:
                out[i, j] += c*e
        return {ij: c for ij, c in out.items() if c}

    def identity(obj):
        return {(u, u): 1 for u in cells if OBJECTS[u[1]//10000] == obj}

    for obj in OBJECTS:
        assert not mul(obj, obj), (where, obj)
    assert mul("Y", "J") == mul("J", "Z"), (where, "dJ")
    assert mul("Z", "Q") == mul("Q", "Y"), (where, "dQ")
    assert mul("Q", "J") == identity("Z"), (where, "idZ")
    assert not mul("K", "J"), (where, "kj")
    total = Counter(mul("J", "Q"))
    total.update(mul("Y", "K"))
    total.update(mul("K", "Y"))
    assert {u: v for u, v in total.items() if v} == identity("Y"), (where, "idY")
    assert not mul("Q", "K"), (where, "qk")
    assert not mul("K", "K"), (where, "kk")
    assert mul("W", "M") == mul("M", "B"), (where, "dM")
    assert mul("I", "M") == identity("B"), (where, "idB")
    assert mul("B", "I") == mul("I", "W"), (where, "dI")
    assert mul("M", "I") == identity("W"), (where, "idW")


def check(tag, cases, book, d, witness, source):
    # Type order derived from the models. Independently check the printed legends.
    types = [sorted({a for case in cases.values() for a, i in case[t]})
             for t in range(len(next(iter(cases.values()))))]
    block = source.split("namespace " + tag + "\n")[1].split("end " + tag + "\n")[0]
    header = block.split("def p")[0]
    captions = re.findall(r"^-- ([=<>][0-4]+)\ndef p([0-9]+) :", block, re.M)
    prefixes = {int(code): mark for mark, code in captions}
    assert len(prefixes) == len(captions) == len(book)
    labels = re.findall(r"-- (\w) in order starting at type 1\n((?:--   [^\n]*\n)+)", header)
    legends = [(obj, text.replace("--", "").split()) for obj, text in labels]
    assert legends == list(zip(OBJECTS, types)), tag
    used, ncells, ndiff = set(), 0, 0
    for n, case in cases.items():
        where = (tag, n)
        expected, diff = set(), set()
        for t, model in enumerate(case):
            def key(a, i):
                q, s, _ = model[a, i]
                assert 0 <= i < n and 0 <= q < 4 and 0 <= s < 8
                return i, 10000*t + 100*(1+types[t].index(a)) + 10*q + s

            for (a, i), (_, _, dx) in model.items():
                col = key(a, i)
                assert col not in expected
                expected.add(col)
                for c, u, j in dx:
                    entry = OBJECTS[t], key(u, j), col, c
                    assert entry not in diff and abs(c) == 1
                    diff.add(entry)
        cells, arrows = set(), set()
        matrices = {role: {} for role in ROLES}
        for i in range(n):
            for j in range(n):
                code, mark = pattern(n, i, j, d)
                assert prefixes[code] == mark, (tag, code, mark)
                layer, live = book[code]
                assert i == j or not live
                assert all(a//100 < b//100 for a, b in zip(live, live[1:]))
                cells.update((i, x) for x in live)
                for role, r, c, sign in layer:
                    row, col = (i, r), (j, c)
                    assert (row, col) not in matrices[role], (where, role, row, col)
                    matrices[role][row, col] = sign
                    if role in OBJECTS:
                        arrows.add((role, row, col, sign))
                    elif code not in used and not tag.startswith("Single"):
                        def name(x):
                            t = x//100 % 100
                            assert t > 0
                            return types[x//10000][t-1]
                        witness[tag, role, name(r), name(c), sign, mark] += 1
                used.add(code)
        require_same(cells, expected, (where, "cells"))
        require_same(arrows, diff, (where, "differentials"))
        for role, matrix in matrices.items():
            for row, col in matrix:
                assert row in cells and col in cells, (where, role, row, col)
                r, c = row[1], col[1]
                assert ((r % 10) & (c % 10)) == r % 10, (where, role, row, col)
                shape = OBJECTS[r//10000], OBJECTS[c//10000], r//10 % 10 - c//10 % 10
                assert shape == ROLES[role], (where, role, row, col)
        equations(matrices, cells, where)
        ncells += len(cells)
        ndiff += len(arrows)
    require_same(used, set(book), (tag, "pattern coverage"))
    stats = (len(cases), sum(n*n for n in cases), len(used), ncells, ndiff)
    print(f"{tag:10}", *stats)
    return stats


def main(directory):
    source = (directory / "ThreeColumnData.lean").read_text(encoding="utf8")
    books = read_lean(source)
    witness, rows = Counter(), []
    print("case        sizes slots patterns cells differential_entries")
    for tag, (x, z) in singles().items():
        case = {1: (x, vertical(horizontal(x)), z)}
        rows.append(check(tag, case, books.pop(tag), 1, witness, source))
    for f in "ABC":
        for r in range(3):
            tag = f + str(r)
            if f == "C":
                d, sizes = 3, [n for n in range(2, 30) if (n-1) % 3 == r]
            else:
                d, sizes = 1, range(2 + (r != 0), 18)
            cases = {n: family(tag, n) for n in sizes}
            rows.append(check(tag, cases, books.pop(tag), d, witness, source))
    assert not books
    listed = Counter()
    lines = (directory / "maps.txt").read_text(encoding="utf8").splitlines()
    for line in lines:
        tag, role, a, b, s, *marks = line.split()
        assert marks and s in ("1", "-1")
        for mark in marks:
            listed[tag, role, a, b, int(s), mark] += 1
    require_same(listed, witness, "maps.txt")
    print(f"{'total':10}", *map(sum, zip(*rows)))
    print(f"All checks passed, including {len(lines)} lines and {sum(listed.values())} witness entries.")


if __name__ == "__main__":
    main(Path(sys.argv[1] if len(sys.argv) > 1 else "."))

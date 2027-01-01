"""Emit the complete data, not proof terms, for Lean's column check.

Python is not used by the Lean proof to decide an equality of matrices.
The checked-in Lean file lets a reader inspect exactly which arrays are
being tested. This generator is provided as a link to the paper's models.
"""
from collections import defaultdict
from functools import lru_cache
from itertools import product
from pathlib import Path
import sys

from check import column, pattern, require, tables

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[2] / "research" / "reviews" / "three-cutoff"))
from audit import constant, constant_maps


# Role, source object, target object.
OBJECTS = "XYZWB"
MAPS = [(s, s, s) for s in OBJECTS] + [
    ("J", "Z", "Y"), ("Q", "Y", "Z"), ("K", "Y", "Y"),
    ("M", "B", "W"), ("I", "W", "B")
]


def key(w):
    a = {"=": 0, "<": 1, ">": 2}[w[0]]
    b = 0 if w[0] == "=" else int(w[2])
    return 125*a + 25*int(w[1]) + 5*b + int(w[-1])


def representatives(f, r):
    """Shortest representative of each marked pattern."""
    d = 3 if f == "C" else 1
    for n in range(2, 2+3*(d+1)+1):
        if f == "C" and (n-1) % 3 != r or f != "C" and r and n == 2:
            continue
        for i, j in product(range(n), repeat=2):
            word = pattern(d, n, i, j)
            if sum(map(int, word[1:])) + (1 if i == j else 2) == n:
                yield word, n, i, j


def case(f, r, signs):
    @lru_cache(maxsize=None)
    def models(n):
        return dict(zip(OBJECTS, column(f, r, n)))

    data = {}
    for w, n, i, j in representatives(f, r):
        left, right, arrows = {}, {}, []
        for s, C in models(n).items():
            for (name, pos), (q, m, v) in C.items():
                if pos == i:
                    left[s, name] = q, m
                if pos == j:
                    right[s, name] = q, m
                    for (u, p), a in v.items():
                        if p == i:
                            arrows.append((s, u, name, a))
        require(w not in data)
        data[w] = left, right, arrows
    for role in "JQKMI":
        for u, v, a, w in signs[f+str(r), role]:
            data[w][2].append((role, u, v, a))
    return data


def special(tag):
    """Put the entire raw column in Y and its output in Z at one site."""
    Y, Z, j, q, k = constant_maps(tag)
    X = constant(tag)
    diag, arrows = {}, []
    for s, t in zip("XYZ", (X, Y, Z)):
        for (u, i), desc in t.cells.items():
            require(i == 0)
            diag[s, u] = desc
    for role, g in zip("XYZJQK", (X.d, Y.d, Z.d, j, q, k)):
        for ((u, i), (v, a)), sign in g.items():
            require(i == a == 0)
            arrows.append((role, u, v, sign))
    return {"=00": (diag, diag, arrows)}


def branch(keys, level=2):
    """Balanced lookup on numeric codes, defaulting to the zero layer."""
    if len(keys) == 1:
        return f"if c == {keys[0]} then p{keys[0]} else ⟨[], []⟩"
    m = len(keys)//2
    line = "\n" + " "*level
    return (f"if c < {keys[m]} then"+line+"  "+branch(keys[:m], level+2) +
            line+"else"+line+"  "+branch(keys[m:], level+2))


def list_text(items):
    """Use short lines even for the diagonal layers."""
    if len(items) <= 3:
        return "["+", ".join(items)+"]"
    return "[\n    " + ",\n    ".join(
        ", ".join(items[k:k+3]) for k in range(0, len(items), 3)) + "]"


def emit(name, data):
    kinds = defaultdict(set)
    for w, (l, r, _) in data.items():
        for s, t in set(l) | set(r):
            kinds[s].add(t)
    number = {(s, t): 10000*q + 100*i for q, s in enumerate(OBJECTS)
              for i, t in enumerate(sorted(kinds[s]), 1)}
    require(max(map(len, kinds.values())) < 100)

    def cell(obj, label, cells):
        deg, mask = cells[obj, label]
        require(0 <= deg <= 3 and 0 <= mask <= 7)
        return number[obj, label] + 10*deg + mask

    print(f"\nnamespace {name}\n")
    for s in OBJECTS:
        if kinds[s]:
            print("-- "+s+" in order starting at type 1")
            names = sorted(kinds[s])
            for i in range(0, len(names), 10):
                print("--   " + " ".join(names[i:i+10]))

    endpoints = {m: (dst, src) for m, src, dst in MAPS}
    seen = set()
    for w in sorted(data, key=key):
        left, right, arrows = data[w]
        code = key(w)
        require(code not in seen and 0 <= code < 375)
        seen.add(code)
        live = [] if w[0] != "=" else sorted(cell(x, y, left) for x, y in left)
        entries = []
        for role, u, v, a in sorted(arrows):
            dst, src = endpoints[role]
            x = cell(dst, u, left)
            y = cell(src, v, right)
            require(a in (1, -1))
            entries.append(f"⟨.{role}, {x}, {y}, {str(a < 0).lower()}⟩")
        print(f"\n-- {w}\ndef p{code} : Layer :=")
        print("  ⟨" + list_text(entries) + ",\n   " + list_text(list(map(str, live))) + "⟩")

    print("\ndef book : Book := fun c =>\n  " + branch(sorted(seen)))
    print(f"\nend {name}")


def main():
    print("import ColumnTables\n")
    print("/-! Generated from the marked patterns and six separate finite models.")
    print("See experiments/verification/three_cutoff/lean_data.py.")
    print("A0..C2 suffixes are residues of k modulo three.")
    print("The single input C_0 has the separate name SingleC0.")
    print("The sign flag is true for negative entries. -/\n")
    print("namespace ThreeColumnData\nopen ColumnTables")
    signs = tables(HERE / "maps.txt")
    for f in "ABC":
        for r in range(3):
            emit(f+str(r), case(f, r, signs))
    for tag in ("J7", "J3", "D", "E", "G", "C0"):
        emit("Single"+tag, special(tag))
    print("\nend ThreeColumnData")


if __name__ == "__main__":
    main()

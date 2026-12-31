"""Independent upper truncation and ordinary rank tests on four rows.

This imports only the other two independent checkers and the three prose notes.
The terminal bound check (--bases) works on entire augmented face sets.
The automaton uses a transfer with different pivot choices and a different
cube insertion convention. Its initial state is obtained from all faces of
the actual four-column strip with the two patterns removed.
"""

from collections import Counter
from functools import lru_cache
from itertools import product
from pathlib import Path
import re
import runpy
import sys

if not __debug__:
    raise RuntimeError("Do not disable assertions")
here = Path(__file__).resolve().parent
only_bases = "--bases" in sys.argv
sys.argv = sys.argv[:1]
first = runpy.run_path(str(here / "four_checker.py"))
second = runpy.run_path(str(here / "four_bottom.py"))
word_path = here / "../proofs/four-row-odd.md"
table = (
    word_path.read_text()
    .split(r"B=\begin{pmatrix}", 1)[1]
    .split(r"\end{pmatrix}", 1)[0]
)
B = {
    "".join(w): int(v)
    for w, v in zip(product("RDP", repeat=4), re.findall(r"-?\d+", table), strict=True)
}
assert len(B) == 81 and B["RRRR"] == -1
Complex, components = second["Complex"], second["components"]
restore, transfer, fiber = second["restore"], second["transfer"], second["fiber"]
make_grid, mask_of = first["make_grid"], first["mask_of"]
make_faces, boundary = first["matching_masks"], first["boundary"]
raw = first["raw_morse"]


def block(n, word="RRRR"):
    graph = make_grid(n, word)
    patterns = [
        mask_of(list(graph), p)
        for p in [first["A"], first["B"]]
        if set(p) <= graph.keys()
    ]
    return list(graph.values()), patterns


def test_bound():
    # The word is on the right and the forbidden patterns are on the left.
    first["optimum"].__wrapped__.__globals__["U"] = B
    first["optimum"].cache_clear()
    totals = Counter()
    for word, u in B.items():
        col = tuple("DRP".index(i) - 1 for i in word)
        rows = tuple(i for i in range(4) if col[i] >= 0)
        score = first["optimum"](col, "RRRR", rows, "upper")
        assert score <= u
        totals["transfer steps"] += 1
        for n in [5, 4] if "P" not in word else [5]:
            edges, forbidden = block(n, word)
            h, (f, p, c, q) = raw(edges, forbidden)
            assert all(2 * k - 3 * n <= u for k in h)
            totals[f"base {n}"] += 1
            totals.update({"faces": f, "pairs": p, "critical": c, "units": q})
    print("Raw terminal tests", dict(totals))


def initial():
    edges, patterns = block(4)
    X = Complex()
    for f in make_faces(edges):
        if any(f & p == p for p in patterns):
            continue
        occupied = sum(
            1 << i
            for b in first["lowbits"](f)
            for q, i in edges[b.bit_length() - 1]
            if q == 4
        )
        X.cell(f, f.bit_count(), occupied, dict(boundary(f)))
    X.check()
    count = len(X.d)
    X.n = max(X.d) + 1
    X.simplify()
    print("Initial Y4", count, "faces,", len(X.d), "after cancellation")
    return X


def word(S):
    return "".join("R" if S & (1 << i) else "D" for i in range(4))


@lru_cache(None)
def ordinary(m, S):
    edges, _ = block(m, word(S))
    return raw(edges)[0]


def trim(X, u, r=None):
    for S in range(16):
        limit = (
            B[word(S)]
            if r is None
            else max((2 * k - 3 * r for k in ordinary(r, S)), default=None)
        )

        def wanted(d):
            return limit is None or limit + 2 * (4 - S.bit_count() + d) < u

        fiber(X, S, u, wanted)
    return X


def size(X, u):
    X.retire(15)
    X.simplify()
    assert not any(X.d.values())
    return sum(2 * d == u for d in X.dim.values())


def ordinary_output(key, u, r):
    X = restore(key)
    while r:
        X = transfer(trim(X, u, r))
        r -= 1
        u += 3
    return size(X, u)


def build():
    states, lookup, edges, outputs = [], {}, [], []

    def decompose(X, u):
        row = Counter()
        for state in components(trim(X, u), u, -2):
            if state not in lookup:
                lookup[state] = len(states)
                states.append(state)
            row[lookup[state]] += 1
        return row

    v = decompose(initial(), 11)
    for i, (u, key) in enumerate(states):
        if len(states) > 200 or len(key) > 1500:
            raise ArithmeticError(("unexpected closure", i, len(states), len(key)))
        if u % 2:
            h = 0
        else:
            a, b, c = [ordinary_output(key, u, r) for r in (4, 2, 0)]
            h = a - b - c
        assert h >= 0
        outputs.append(h)
        edges.append(decompose(transfer(restore(key)), u + 3))
    print("States", len(states), "largest", max(len(key) for u, key in states))
    print("Maps", dict(second["stats"]))
    return v, edges, outputs


def prove(v, A, c):
    def act(w):
        return tuple(sum(x * w[j] for j, x in row.items()) for row in A)

    columns = [tuple(c)]
    for _ in range(8):
        columns.append(act(columns[-1]))
    data = [sum(c[i] * x for i, x in v.items()) for c in columns]
    print("Initial double remainders", data)
    assert data == [0, 82, 0, 82, 0, 80, 0, 82, 0]
    support = [sum(x != y for x, y in zip(a, b)) for a, b in zip(columns, columns[4:])]
    print("A^j(A^4-I)w nonzero entries", support)
    assert not any(support[2:])


def initial_top():
    X = restore(((0, 15, ()),))
    top = []
    for n in range(1, 10):
        X = transfer(X)
        if n % 2:
            h = sum(size(restore(key), t) for t, key in components(X, 3 * n - 1, -2))
            top.append(h)
    print("Initial odd top ranks", top)
    assert top == [1, 9, 41, 160, 424]


if __name__ == "__main__":
    if only_bases:
        test_bound()
    else:
        prove(*build())
        initial_top()
    print("Checks passed.")

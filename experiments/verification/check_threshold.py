"""Deletion and link certificate for the open 3 by n grid, 1 <= n <= 10.

Run with --lean to have Lean 4 check all derivations. No imported project
calculation or archive data. See research/proofs/ten-column-witness.md.
"""
import argparse
from collections import Counter
from functools import lru_cache
from itertools import combinations
from pathlib import Path
import re
import subprocess
import tempfile


ROOT = Path(__file__).resolve().parents[2]
WITNESS = ROOT / "formalization/lean/StripWitness.lean"
# Edges are indexed once in the ten-column grid. Shorter strips use
# those edges with both endpoints below 3*n, preserving their indices.
EDGES = [
    (3 * j + r, 3 * j + r + d)
    for j in range(10)
    for r, d in ((0, 1), (0, 3), (2, 3), (1, 1), (1, 3))
    if d == 1 or j < 9
]
CLOSED = [
    sum(1 << k for k, e in enumerate(EDGES) if set(f).intersection(e))
    for f in EDGES
]

# At these four subproblems make a single split instead of the default
# group of deletions. These are choices of edges, not values of cells.
CHOICE = {
    0x7FFFFF398000: 38,
    0x7F12FF398000: 26,
    0x7FFFFFCE0000: 35,
    0x7F237FCE0000: 27,
}
# The independent target types for the concluding Lean declarations.
EXPECTED = {
    1: {1: 1}, 2: {2: 2}, 3: {3: 5}, 4: {4: 9}, 5: {5: 16},
    6: {6: 31}, 7: {7: 55}, 8: {8: 94}, 9: {9: 163},
    10: {10: 273, 11: 2},
}


def require(test, description):
    if not test:
        raise ValueError(description)


def indices(mask):
    while mask:
        bit = mask & -mask
        yield bit.bit_length() - 1
        mask -= bit


def grid(n):
    expected = {
        (i, j) for i, j in combinations(range(3 * n), 2)
        if abs(i // 3 - j // 3) + abs(i % 3 - j % 3) == 1
    }
    s = sum(1 << i for i, (a, b) in enumerate(EDGES) if a < 3 * n and b < 3 * n)
    require({EDGES[i] for i in indices(s)} == expected, "wrong grid")
    require(len(list(indices(s))) == 5 * n - 3, "wrong grid size")
    return s


def coeffs(p):
    """Serialize the nonnegative polynomial constant term first."""
    return str([p.get(i, 0) for i in range(max(p, default=-1) + 1)])


def build():
    steps = []
    used = set()
    stats = Counter()

    def emit(s, poly, term):
        name = f"step_{len(steps)}"
        steps.append(f"private theorem {name} : Cells {s:#x} {coeffs(poly)} :=\n  {term}\n")
        return poly, name

    def split(s, i, deletion, link):
        require(s != 1 << i and (s >> i) & 1, "invalid split")
        d, left = deletion
        l, right = link
        poly = d + Counter({k + 1: v for k, v in l.items()})
        stats["split"] += 1
        return emit(s, poly, f"Cells.split {s:#x} {i} (by decide +kernel) {left} {right}")

    @lru_cache(None)
    def visit(s):
        if not s:
            return Counter({0: 1}), "Cells.empty"
        if s in CHOICE:
            used.add(s)
            i = CHOICE[s]
            return split(s, i, visit(s ^ (1 << i)), visit(s & ~CLOSED[i]))

        def degree(i):
            return bin(s & CLOSED[i]).count("1")

        p = min(indices(s), key=degree)
        # The order uses degrees in the original state. Indices are an
        # increasing tie-break. Each link is taken after earlier deletions.
        order = sorted(indices((s & CLOSED[p]) ^ (1 << p)), key=degree, reverse=True)
        pending = []
        for i in order:
            pending.append((s, i, visit(s & ~CLOSED[i])))
            s ^= 1 << i
        require(s & CLOSED[p] == 1 << p, "pivot is not isolated")
        stats["cone"] += 1
        out = emit(s, Counter(), f"Cells.cone {s:#x} {p} (by decide +kernel)")
        for old, i, link in reversed(pending):
            out = split(old, i, out, link)
        return out

    # Visit the largest root before adding the shorter lengths so its
    # memory count is independent of any overlap with other roots.
    visit(grid(10))
    grouped = visit.cache_info().misses
    conclusions = []
    for n, target in EXPECTED.items():
        actual, name = visit(grid(n))
        require(dict(actual) == target, (n, actual, target))
        conclusions.append(
            f"theorem length_{n} : Cells (grid {n}) {coeffs(target)} := {name}\n"
            f"#print axioms length_{n}\n"
        )
        print(f"n={n:2d}  size -> cells  {dict(sorted(actual.items()))}")
    require(used == set(CHOICE), "some choices were never used")
    print(f"{len(steps)} steps, {stats['split']} splits, {stats['cone']} cones")
    print(f"Distinct grouped inputs at n=10, including empty: {grouped}")
    return "\n".join(["namespace ThreeStripTree"] + steps + conclusions
                     + ["end ThreeStripTree", ""])


def lean_check(declarations):
    text = WITNESS.read_text(encoding="utf-8") + "\n" + declarations
    with tempfile.TemporaryDirectory() as folder:
        file = Path(folder) / "CheckedStrip.lean"
        file.write_text(text, encoding="utf-8")
        run = subprocess.run(
            ["lean", "-DwarningAsError=true", str(file)], text=True,
            stdout=subprocess.PIPE, stderr=subprocess.STDOUT
        )
    print(run.stdout, end="")
    run.check_returncode()
    allowed = {"Classical.choice", "propext", "Quot.sound"}
    seen = set()
    for name, names in re.findall(r"'([^']+)' depends on axioms: \[([^]]+)\]", run.stdout):
        used = {a.strip() for a in names.split(",") if a.strip()}
        require(used <= allowed, (name, "unexpected dependencies", used - allowed))
        seen.add(name)
    required = {f"ThreeStripTree.length_{n}" for n in range(1, 11)}
    required.add("ThreeStripTree.grid_spec")
    required.add("ThreeStripTree.Cells.valid_mask")
    for thm in ("two_maximal", "alternating_cocycles", "pairing_matrix", "independent"):
        required.add("StripWitness." + thm)
    require(required <= seen, ("missing theorem reports", required - seen))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--lean", action="store_true", help="run the Lean kernel check")
    parser.add_argument("--emit", type=Path, help="write the combined Lean proof to a new file")
    options = parser.parse_args()
    declarations = build()
    if options.emit:
        with options.emit.open("x", encoding="utf-8") as f:
            f.write(WITNESS.read_text(encoding="utf-8") + "\n" + declarations)
    if options.lean:
        lean_check(declarations)


if __name__ == "__main__":
    main()

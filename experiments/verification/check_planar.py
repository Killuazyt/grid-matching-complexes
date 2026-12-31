"""Ordinary matching homology for four small planar graphs.

No graph generator is needed. Use Python 3.9+ with the standard library.
Optionally pass the compiled planar_scan executable for a second calculation.
"""

from collections import Counter, defaultdict
from itertools import combinations
import json
from pathlib import Path
import subprocess
import sys

from plane_faces import homology, reduced

CERT = Path(__file__).resolve().parents[1] / "certificates" / "plane-graphs.json"
# Order, degree, facial lengths, free ranks, torsion, in the size grading
TESTS = {
    "I": (12, 5, {3: 20}, {4: 64}, {4: (3,)}),
    "D": (16, 3, {3: 4, 6: 6}, {5: 3, 6: 3}, {5: (2,)}),
    "Q2": (18, 4, {3: 8, 4: 12}, {6: 94, 7: 17}, {6: (2,)}),
    "Q3": (18, 4, {3: 8, 4: 12}, {6: 144, 7: 14}, {6: (3,)}),
}


def require(claim, *explanation):
    if not claim:
        raise ValueError(explanation)


def graph6(n, edges):
    bits = [int((i, j) in edges) for j in range(n) for i in range(j)]
    bits += [0] * (-len(bits) % 6)
    return chr(n + 63) + "".join(
        chr(63 + sum(b << (5 - i) for i, b in enumerate(bits[j : j + 6])))
        for j in range(0, len(bits), 6)
    )


def check_graph(rec, n, k, facial, connectivity=None):
    rotation = rec["rotation"]
    require(len(rotation) == n, "order")
    for i, row in enumerate(rotation):
        require(len(set(row)) == len(row) == k and i not in row, "regular")
        require(all(0 <= j < n and i in rotation[j] for j in row), "symmetric")
    darts = {(i, j) for i, row in enumerate(rotation) for j in row}
    edges = sorted((i, j) for i, j in darts if i < j)
    require(graph6(n, edges) == rec["graph6"], "graph6")
    lengths = Counter()
    while darts:
        start = next(iter(darts))
        i, j = start
        length = 0
        while True:
            darts.remove((i, j))
            length += 1
            i, j = j, rotation[j][(rotation[j].index(i) + 1) % k]
            if (i, j) == start:
                break
        lengths[length] += 1
    require(
        lengths == facial and n - len(edges) + sum(lengths.values()) == 2, "surface"
    )
    for t in range(k if connectivity is None else connectivity):
        for delete in combinations(range(n), t):
            left = set(range(n)) - set(delete)
            q = [left.pop()]
            while q:
                for j in rotation[q.pop()]:
                    if j in left:
                        left.remove(j)
                        q.append(j)
            require(not left, "connectivity", delete)
    for s in combinations(range(n), n - 8):
        require(any(j in rotation[i] for i, j in combinations(s, 2)), "independence")
    return edges


def decode(row):
    g6code, *columns = row.split()
    return g6code, unpack(columns)


def unpack(columns):
    sizes = []
    bd = []
    for c in columns:
        size, *vs = c.split(",")
        sizes.append(int(size))
        col = {}
        for e in vs:
            i, a = map(int, e.split(":"))
            require(i not in col and a != 0, "incidence")
            col[i] = a
        bd.append(col)
    ds = defaultdict(list)
    for k, col in zip(sizes, bd):
        two = Counter()
        for i, a in col.items():
            require(0 <= i < len(sizes) and sizes[i] == k - 1, "grading")
            for j, b in bd[i].items():
                two[j] += a * b
        require(not any(two.values()), "square zero")
        ds[k].append(col)
    return ds


def check_with_scan(program, mode, expected):
    run = subprocess.run(
        [program, mode],
        input="\n".join(expected) + "\n",
        capture_output=True,
        text=True,
        check=True,
    )
    rows = run.stdout.splitlines()
    require(len(rows) == len(expected), "scan count")
    for g, row in zip(expected, rows):
        g6code, ds = decode(row)
        require(
            g == g6code and homology(ds) == expected[g], "second calculation", mode, g
        )


def verify(program=None):
    cases = json.loads(CERT.read_text(encoding="utf-8"))
    expected = {}
    for name, (n, k, faces, free, tors) in TESTS.items():
        rec = cases[name]
        es = check_graph(rec, n, k, faces)
        expected[rec["graph6"]] = (free, tors)
        for edges in (es, es[::-1]):
            counts, ds = reduced(edges)
            print(
                name,
                sorted(counts.items()),
                "critical",
                sorted((s, len(c)) for s, c in ds.items()),
                flush=True,
            )
            require(homology(ds, True) == (free, tors), "homology", name)
    if program:
        for mode in ("greedy", "forward", "backward"):
            check_with_scan(program, mode, expected)
    print("All plane embeddings, degrees, connectivities and groups verified.")


if __name__ == "__main__":
    verify(sys.argv[1] if len(sys.argv) > 1 else None)

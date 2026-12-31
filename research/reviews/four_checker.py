"""Independent checks for the four-row support, top-rank and splitting arguments.

Requires only Python 3.10+ and the three Markdown notes. The project
verification modules are not imported. Run this file with no arguments from
any working directory, or give paths of support, top, and splitting notes.

Every homology calculation enumerates the entire matching face set under
consideration. The largest case is a 4 by 5 rectangle with two forbidden
patterns. No calculation of a homology group of a longer strip is used.
"""
from collections import Counter
from functools import lru_cache
from itertools import product, combinations
from pathlib import Path
import re
import sys

PARENT = Path(__file__).resolve().parent
PROOFS = PARENT.parent / "proofs"
PATHS = [PROOFS / ("four-row-"+p+".md") for p in ("support", "top")]
PATHS.append(PROOFS / "four-row-splitting.md")
if len(sys.argv) == 4:
    PATHS = list(map(Path, sys.argv[1:]))
SUPPORT, TOP, SPLITTING = (p.read_text() for p in PATHS)


def ensure(test, *condition):
    if not test:
        raise AssertionError(condition)


def lowbits(z):
    while z:
        e = z & -z
        z ^= e
        yield e


def matching_masks(edges):
    """Enumerate all matchings by the status of a vertex, including empty."""
    incidence = Counter()
    for i, (v, w) in enumerate(edges):
        ensure(v != w, "loop")
        incidence[v] |= 1 << i
        incidence[w] |= 1 << i
    ensure(len({frozenset(e) for e in edges}) == len(edges), "repeated edge")
    kill = {1 << i: incidence[v] | incidence[w]
            for i, (v, w) in enumerate(edges)}
    one = {1 << i: incidence[v] for i, (v, w) in enumerate(edges)}

    def visit(free, chosen):
        if not free:
            yield chosen
            return
        neighborhood = one[free & -free] & free
        yield from visit(free ^ neighborhood, chosen)
        for bit in lowbits(neighborhood):
            yield from visit(free & ~kill[bit], chosen | bit)
    return visit((1 << len(edges)) - 1, 0)


def mask_of(edges, names):
    return sum(1 << edges.index(e) for e in names)


def boundary(mask):
    sign = 1
    for e in lowbits(mask):
        yield mask ^ e, sign
        sign = -sign


def add(col, other, scale=1):
    for row, val in other.items():
        a = col.get(row, 0) + scale*val
        if a:
            col[row] = a
        else:
            col.pop(row, None)


def image(matrix, column):
    out = {}
    for key, val in column.items():
        add(out, matrix[key], val)
    return out


def reduce_units(matrix):
    """Cancel elementary integral pairs in one finite square differential."""
    for v, col in matrix.items():
        ensure(not image(matrix, col), "d^2", v, col)
    pivots = 0
    while True:
        unit = next(((s, t, c) for s, col in matrix.items()
                     for t, c in col.items() if abs(c) == 1), None)
        if unit is None:
            break
        s, t, c = unit
        relation = matrix.pop(s)
        matrix.pop(t)
        for col in matrix.values():
            col.pop(s, None)
            if t in col:
                add(col, relation, -c*col[t])
        pivots += 1
    ensure(not any(matrix.values()), "nonzero residual differential", matrix)
    return dict(sorted(Counter(v.bit_count() for v in matrix).items())), pivots


def raw_morse(edges, patterns=()):
    """Check an integral contraction on the literal face set, then unit pivots.

    Each edge is toggled in all remaining pairs, once, in reverse edge order.
    For l < u paired, projection kills u and solves the relation d(u) for l.
    Every dependency in this triangular system is traversed, with cycle
    detection. The chain identity is then tested again on every face.
    """
    faces = {f for f in matching_masks(edges) if all(f & p != p for p in patterns)}
    critical = set(faces)
    upper, low = set(), {}
    for i in reversed(range(len(edges))):
        b = 1 << i
        paired = {u for u in critical if b & u and (u ^ b) in critical}
        critical -= paired
        critical -= {u ^ b for u in paired}
        upper |= paired
        low.update((u ^ b, u) for u in paired)

    ensure(len(faces) == len(critical)+2*len(low), "pair count")
    zero = {}
    proj = {v: zero for v in upper}
    proj.update((v, {v: 1}) for v in critical)
    active = set()

    def project(v):
        if v in proj:
            return proj[v]
        ensure(v not in active, "cycle in pivot dependencies", v)
        active.add(v)
        u = low[v]
        coeff = (-1)**((u & ((u ^ v)-1)).bit_count())
        out = {}
        for t, sign in boundary(u):
            if t != v:
                add(out, project(t), -sign*coeff)
        ensure(all(key.bit_count() == v.bit_count() for key in out), "degree")
        active.remove(v)
        proj[v] = out if out else zero
        return proj[v]

    for v in low:
        project(v)
    ensure(len(proj) == len(faces), "projection size")
    small = {v: image(proj, dict(boundary(v))) for v in sorted(critical)}
    for v in faces:
        ensure(image(proj, dict(boundary(v))) == image(small, proj[v]),
               "chain equation", v)
    ranks, units = reduce_units(small)
    return ranks, (len(faces), len(low), len(critical), units)


# The support certificate. A left row encodes absence by -1 and otherwise
# contains the number (0..2) of leaves. All local forest complexes are
# enumerated and reduced over Z, with no invocation of a leaf recurrence.
def read_matrix(letter):
    s = SUPPORT.split(letter + r"=\begin{pmatrix}", 1)[1].split(r"\end{pmatrix}", 1)[0]
    rows = [[int(a) for a in r.split("&")] for r in s.strip().split(r"\\")]
    ensure(len(rows) == 9 and all(len(a) == 9 for a in rows), "matrix", letter)
    return {"".join(w): rows[i//9][i%9] for i, w in enumerate(product("RDP", repeat=4))}


U, V = map(read_matrix, "UV")
ensure(U["RRRR"] == 0 and V["RRRR"] == 1, "initial weights")
# Vertex labels 0..3 for a column, 4..11 for leaves, 12..15 for seam ends.
def local_edges(col):
    ans = []
    for i, k in enumerate(col):
        if k >= 0:
            if i and col[i-1] >= 0:
                ans.append((i-1, i))
            ans += [(i, 4+2*i+j) for j in range(k)]
    return ans


def local_support(col):
    edges = local_edges(col)
    faces = list(matching_masks(edges))
    raw = {v: dict(boundary(v)) for v in faces}
    groups, _ = reduce_units(raw)
    return tuple(groups)


FORESTS = {col: local_support(col) for col in product((-1, 0, 1, 2), repeat=4)}
MINUS_INF = -10**6
MOVES = (
    ((0, "R", 0), (-1, "D", 1)),
    ((-1, "P", 0), (1, "R", 0)),
)


def edit(col, i, v):
    return col[:i]+(v,)+col[i+1:]


@lru_cache(None)
def optimum(col, right, unused, mode):
    """Minimise the worst real deficit at leaves, independently of any budget."""
    if not unused:
        q = FORESTS[col]
        if not q:
            return MINUS_INF
        if mode == "upper":
            return 2*max(q)-3+U[right]
        return 4-3*min(q)+V[right]
    alternatives = []
    for i in unused:
        others = tuple(j for j in unused if j != i)
        for move in MOVES:
            children = []
            for local_change, suffix, shift in move:
                value = -1 if local_change == -1 else col[i]+local_change
                dst = right[:i]+suffix+right[i+1:]
                cost = optimum(edit(col, i, value), dst, others, mode)
                if cost > MINUS_INF:
                    cost += shift*(2 if mode == "upper" else -3)
                children.append(cost)
            alternatives.append(max(children))
    return min(alternatives)


def check_induction():
    counts, exact = Counter(), Counter()

    def check(name, required, available):
        ensure(required <= available, name, required, available)
        counts[name] += 1
        exact[name] += required == available

    for word, ub in U.items():
        col = tuple({"R": 0, "D": -1, "P": 1}[x] for x in word)
        scores = [2*k-3 for k in FORESTS[col]]
        check("upper base", max(scores, default=MINUS_INF), ub)
        rows = tuple(i for i, k in enumerate(col) if k >= 0)
        check("upper step", optimum(col, "RRRR", rows, "upper"), ub)
        edges = local_edges(col)+[(i, i+12) for i in rows]
        for f in matching_masks(edges):
            used = {v for b in lowbits(f) for v in edges[b.bit_length()-1]}
            left = tuple(-1 if i in used else k for i, k in enumerate(col))
            right = "".join("D" if i+12 in used else "R" for i in range(4))
            unused = tuple(i for i in rows if left[i] >= 0)
            if right == "RRRR":
                base = [4-3*(k+f.bit_count()) for k in FORESTS[left]]
                check("link base", max(base, default=MINUS_INF), V[word])
            val = optimum(left, right, unused, "link")
            check("link step", val-3*f.bit_count(), V[word])
    print("Local literal forests", len(FORESTS), "minimax states", optimum.cache_info().currsize)
    print("Certificate counts", dict(counts), "attained bounds", dict(exact))
    ensure(tuple(counts.values()) == (81,81,464,1744), "case count", counts)


# Full small-block data. Use labels (column,row), with rows 0..3.
def make_grid(n, word="RRRR", first_leaves=()):
    G = {}
    for j in range(1, n+1):
        for i in range(4):
            if i < 3:
                G["LMN"[i]+str(j)] = ((j, i), (j, i+1))
            if j < n:
                G["ABCD"[i]+str(j)] = ((j, i), (j+1, i))
    removed = {(n, i) for i, c in enumerate(word) if c == "D"}
    for i, c in enumerate(word):
        if c == "P":
            G["p"+str(i)] = ((n, i), (n+1, i))
    for i in first_leaves:
        G["q"+str(i)] = ((1, i), (0, i))
    return {s: e for s, e in G.items() if removed.isdisjoint(e)}


A = ("M1", "L2", "N2")
B = ("L4", "N4", "A1", "C1", "B2", "D2")
Z2LABELS = "L1 M1 N1 L2 M2 N2 A1 D1".split()
TRI = [(1, f) for f in "025 156 135 246 147 037".split()]
TRI += [(-1, f) for f in "256 035 024 146 047 137".split()]
for _, t in TRI:
    ensure(t in SUPPORT, "triangle appears in support proof", t)
ensure("025+156+135+246+147+037\n-256-035-024-146-047-137" in SUPPORT, "cycle signs")


def surface_data():
    facets = {f for _, f in TRI}
    disks = {}
    for line in SPLITTING.splitlines():
        if line.startswith("| $135$") or line.startswith("| $047$"):
            delete, attachment = line.split("|")[1:3]
            p = delete.strip(" $")
            seen, used, verts = set(), Counter(), set()
            for f, edges in re.findall(r"(\d{3})(?:\(([\d,]+)\))?", attachment):
                triangle = {"".join(e) for e in combinations(f, 2)}
                actual = triangle.intersection(used)
                given = set(edges.split(",")) if edges else set()
                ensure(f not in seen and f in facets, "repeated triangle", f)
                ensure(actual == given, "attachment", f, actual, given)
                ensure(not seen or len(actual) in (1,2), "non-disc intersection", p, f)
                ensure(all(used[e] == 1 for e in actual), "non-boundary attachment")
                ensure(verts.intersection(f) == set("".join(actual)), "extra intersection")
                seen.add(f)
                used.update(triangle)
                verts.update(f)
            ensure(seen == facets-{p}, "missing triangle", p)
            ensure(set(e for e in used if used[e]==1) == {"".join(e) for e in combinations(p,2)},
                   "remaining boundary", p)
            disks[p] = len(seen)
    ensure(disks == {"135":11, "047":11}, "disc order", disks)
    print("Triangulated discs", disks)


def oriented(names, ordering):
    positions = [ordering.index(a) for a in names]
    bitset = sum(1 << i for i in positions)
    ensure(len(set(positions)) == len(positions), "repeated edge", names)
    return bitset, (-1)**sum(i > j for i, j in combinations(positions, 2))


def verify_pairing(G, cycles, cochains, k, expected):
    # Orient by the order induced by this graph, independently of the paper.
    names = list(G)
    faces = set(matching_masks(list(G.values())))
    z, phi = {}, {}
    for scalar, face in cycles:
        f, sign = oriented(face, names)
        ensure(f in faces and f.bit_count() == k, "invalid cycle face", face)
        ensure(all(s[0] in "LMNABCD" for s in face), "pendant in cycle")
        add(z, {f: sign}, scalar)
    for face in cochains:
        f, sign = oriented(face, names)
        ensure(f in faces and f.bit_count() == k, "invalid cochain face")
        add(phi, {f: sign})
    dz = {}
    for f, sign in z.items():
        add(dz, dict(boundary(f)), sign)
    ensure(not dz, "nonzero boundary", dz)
    for f in faces:
        if f.bit_count() == k+1:
            ensure(sum(sign*phi.get(t, 0) for t, sign in boundary(f)) == 0,
                   "nonzero coboundary", f)
    pairing = sum(c*phi.get(t, 0) for t, c in z.items())
    ensure(pairing == expected, "pairing", pairing)
    print("Size", k, "cycle terms", len(z), "cochain terms", len(phi), "pairing", pairing)


def labelled_triangles(labels):
    return [(sign, tuple(labels[int(i)] for i in f)) for sign, f in TRI]


def check_cycles():
    surface_data()
    verify_pairing(make_grid(1, "RPPR"), [(1, ("M1",)), (-1, ("L1",))], [("M1",)], 1, 1)
    two = labelled_triangles(Z2LABELS)
    verify_pairing(make_grid(2, "PPPP"), two, [A], 3, 1)
    polygon = "L1 C1 A1 M1 L2 L1".split()
    three = [(c*d, (i, j, r, s)) for i, j in zip(polygon, polygon[1:])
             for c, r in ((1, "M3"), (-1, "L3")) for d, s in ((1, "D2"), (-1, "D1"))]
    verify_pairing(make_grid(3, "RPPR", (0, 3)), three,
                   [("M1", "M3", "A1", "D1"), ("M2", "M3", "A1", "D1")], 4, -1)
    north = labelled_triangles("A1 A2 A3 B1 B2 B3 L1 L4".split())
    south = labelled_triangles("C1 C2 C3 D1 D2 D3 N1 N4".split())
    four = [(c*d, a+b) for c,a in north for d,b in south]
    verify_pairing(make_grid(4, "PPPP"), four, [B], 6, -1)
    ensure(all("M1" not in t for _, t in four) and "M1" in A, "forbidden cross term")
    ensure("B2" in B and "D2" in B, "required cut edges")


def tree_leaves():
    tokens = iter(TOP.split("~~~text\n", 1)[1].split("~~~", 1)[0].split())
    cases = []

    def visit(L, R, f):
        if "." not in L:
            cases.append((L, R, f))
            return
        entry = next(tokens)
        i = "ABCD".index(entry[0])
        ensure(L[i] == "." and R[i] == "." and entry[1] in "01", "bad tree entry")
        for delta, right, h in MOVES[int(entry[1])]:
            visit(L[:i]+{-1:"D",0:"R",1:"P"}[delta]+L[i+1:],
                  R[:i]+right+R[i+1:], f+h)
    visit("....", "....", 0)
    ensure(next(tokens, None) is None and len(cases) == 16, "tree size")
    return cases


def raw_rank(n, word, forbid):
    G = make_grid(n, word)
    banned = [mask_of(list(G), p) for p in [A,B]] if forbid else []
    return raw_morse(list(G.values()), banned)


def check_top():
    print("Raw faces, gradient pairs, critical faces, residual unit pivots")
    for n, exclude, wanted in [(2,False,{3:1}), (4,False,{5:6,6:2}), (4,True,{5:6})]:
        groups, details = raw_rank(n, "RRRR", exclude)
        print(("Y" if exclude else "X")+str(n), details, groups)
        ensure(groups == wanted, "base rank", n, groups)
    leaves = tree_leaves()
    rows = [s for s in TOP.splitlines() if re.match(r"^\| [RDP]{4} \|", s)]
    ensure(len(rows) == len(leaves), "tree and table sizes", len(rows))
    total = Counter()
    for (left, right, h), line in zip(leaves, rows):
        w, z, shift, p, weight, bound = [s.strip(" $") for s in line.split("|")[1:-1]]
        ensure((left, right, h) == (w,z,int(shift)), "tree traversal")
        expected = {}
        for term in p.split("+"):
            c, k = term.split("t^")
            expected[int(k)] = int(c or "1")
        groups, details = raw_rank(5, left, True)
        total.update(dict(enumerate(details)))
        score = 2*(max(groups)+h)-15+U[right]
        print("Y5", left, right, h, details, groups, score)
        ensure(groups == expected, "remainder polynomial", groups, expected)
        ensure(U[right] == int(weight) and score == int(bound) < 0, "leaf bound")
    print("Total Y5", tuple(total[i] for i in range(4)))


if __name__ == "__main__":
    check_induction()
    check_cycles()
    check_top()
    print("All independent checks passed.")

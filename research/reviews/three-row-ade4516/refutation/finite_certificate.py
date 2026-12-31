#!/usr/bin/env python3
"""Independent finite checks for the Cartesian 3 by n strip.

Run with assertions enabled. Python 3.9+, standard library, no project imports.
The explicit sphere check uses no Morse matching. The second calculation uses
only the conflict graph, and does not use the labelled transition formulas.
"""

from collections import Counter, defaultdict, deque
from functools import lru_cache
from itertools import combinations, product


def pop(z):
    return bin(z).count("1")


def bits(z):
    while z:
        b = z & -z
        z -= b
        yield b


def sign(z, bit):
    return (-1) ** pop(z & (bit - 1))


def add(chain, f, coeff):
    value = chain.get(f, 0) + coeff
    if not value:
        chain.pop(f, None)
    else:
        chain[f] = value


def grid(n):
    # Column-major, rows 0,1,2. Edge order within a column is significant.
    order = [(0, 1), (0, 3), (2, 3), (1, 1), (1, 3)]
    return [(3 * i + j, 3 * i + j + h) for i in range(n)
            for j, h in order if h == 1 or i + 1 < n]


def boundary(chain):
    out = {}
    for f, c in chain.items():
        for b in bits(f):
            add(out, f ^ b, c * sign(f, b))
    return out


def oriented_antiprism():
    # Vertices = consecutive edges of an abstract 8-cycle.
    facets = [tuple(sorted((i, (i + 2) % 8, (i + 5) % 8))) for i in range(8)]
    facets += [(j, j+2, j+4) for j in [0, 1]]
    facets += [(j, j+4, j+6) for j in [0, 1]]
    around = defaultdict(list)
    for f in facets:
        for i in range(3):
            around[f[:i] + f[i+1:]].append((f, (-1)**i))
    assert len(around) == 18 and all(len(v) == 2 for v in around.values())
    signs = {facets[0]: 1}
    queue = deque([facets[0]])
    while queue:
        f = queue.popleft()
        for i in range(3):
            for g, c in around[f[:i] + f[i+1:]]:
                if g == f:
                    continue
                value = -signs[f] * (-1)**i * c
                if g not in signs:
                    queue.append(g)
                    signs[g] = value
                assert signs[g] == value
    assert len(signs) == 12
    return list(signs.items())


def explicit_check():
    def row_col(symbol):
        return (int(symbol[1:]) - 1) * 3 + "abc".index(symbol[0])

    def word(s):
        return list(map(row_col, s.split()))

    def reflect(v):
        return 3 * (v // 3) + 2 - v % 3

    edges = grid(10)
    index = {e: 1 << i for i, e in enumerate(edges)}

    def edge(v, w):
        return index[tuple(sorted((v, w)))]

    words = [word(s) for s in [
        "a1 a2 a3 b3 b2 c2 c1 b1",
        "a4 a5 a6 a7 b7 b6 b5 b4",
        "a8 a9 a10 b10 c10 c9 b9 b8",
        "c3 c4 c5", "c6 c7 c8"]]
    assert sorted(sum(words, [])) == list(range(30))
    template = [oriented_antiprism()] * 3 + [[((0,), 1), ((1,), -1)]] * 2
    zlist = []
    facets = []
    for perm in [lambda v: v, reflect]:
        parts = [[perm(u) for u in w] for w in words]
        tiling = [[edge(u, v) for u, v in zip(w, w[1:] + w[:int(i < 3)])]
                  for i, w in enumerate(parts)]
        F = sum(tiling[j][(t + shift) % 8]
                for j, t in enumerate((3, 3, 1)) for shift in (0, 2, 5))
        F += tiling[3][1] + tiling[4][1]
        chosen = [e for i, e in enumerate(edges) if F & (1 << i)]
        unused = set(range(30)) - set(sum(chosen, ()))
        assert unused == {perm(v) for v in word("a3 a6 a8 b1 b4 c3 c6 c9")}
        assert not (unused & {27, 28, 29})
        assert all(v not in unused or w not in unused for v, w in edges)
        facets.append(F)
        z = {}
        for faces in product(*template):
            f, c = 0, 1
            for seg, (triangle, orientation) in zip(tiling, faces):
                c *= orientation
                for i in triangle:
                    b = seg[i]
                    assert not (f & b)
                    c *= (-1) ** pop(f // b)
                    f |= b
            assert pop(f) == 11 and f not in z
            assert len({v for b in bits(f) for v in edges[b.bit_length()-1]}) == 22
            z[f] = c
        assert len(z) == 6912 and not boundary(z)
        assert abs(z[F]) == 1
        zlist.append({x: v * z[F] for x, v in z.items()})
    pairing = [[z.get(F, 0) for z in zlist] for F in facets]
    assert pairing == [[1, 0], [0, 1]]
    print("Explicit S^10 checks: supports", [len(z) for z in zlist],
          "pairings", pairing, "zero boundaries, full last column")


class FaceTree:
    def __init__(self, edges):
        self.edges = edges
        self.closed = {1 << i: sum(1 << j for j, f in enumerate(edges)
                                   if set(e).intersection(f))
                       for i, e in enumerate(edges)}
        self.whole = sum(self.closed)
        self.nodes = {}

    def step(self, mask):
        if mask in self.nodes:
            return self.nodes[mask]
        def deg(b):
            return pop(self.closed[b] & mask)
        pivot = min(bits(mask), key=deg)
        neighbors = sorted(bits((mask & self.closed[pivot]) ^ pivot),
                           key=deg, reverse=True)
        live = mask
        branches = []
        for w in neighbors:
            branches.append((w, live & ~self.closed[w]))
            live ^= w
        self.nodes[mask] = (pivot, branches)
        return self.nodes[mask]

    def critical(self):
        def visit(mask, face):
            if mask == 0:
                yield face
            else:
                for w, rest in self.step(mask)[1]:
                    yield from visit(rest, face | w)
        return sorted(visit(self.whole, 0))

    def mate(self, f):
        m = self.whole
        while m:
            p, branches = self.step(m)
            for w, submask in branches:
                if f & w:
                    m = submask
                    break
            else:
                return f ^ p
        return f

    def differential(self, generators):
        @lru_cache(maxsize=32768)
        def quotient(f):
            g = self.mate(f)
            if g == f:
                return {f: 1}
            if g < f:
                return {}
            out = {}
            for b in bits(f):
                coeff = -sign(g, b) * sign(g, f ^ g)
                for x, a in quotient(g ^ b).items():
                    add(out, x, coeff * a)
            return out
        columns = []
        for x in generators:
            out = {}
            for b in bits(x):
                for y, a in quotient(x ^ b).items():
                    add(out, y, sign(x, b) * a)
            columns.append(out)
        print("Projection cache", quotient.cache_info())
        quotient.cache_clear()
        return columns


def small_lengths():
    counts = (0, 1, 2, 5, 9, 16, 31, 55, 94, 163)
    for n in range(1, 11):
        tree = FaceTree(grid(n))
        critical = tree.critical()
        hist = Counter(map(pop, critical))
        print("Length", n, "critical supports by size", dict(hist))
        if n <= 9:
            assert hist == {n: counts[n]}
            continue
        assert hist == {10: 275, 11: 4}
        rows = [x for x in critical if pop(x) == 10]
        cols = [x for x in critical if pop(x) == 11]
        columns = tree.differential(cols)
        print("Critical size 11 in bit notation", cols)
        proof = [{rows.index(k) + 1: v for k, v in sorted(z.items())}
                 for z in columns]
        print("Boundary columns, 1-based rows sorted by integer mask", proof)
        lhs, empty1, empty2, rhs = columns
        assert not empty1 and not empty2
        assert lhs and rhs and not (set(lhs) & set(rhs))
        assert set(map(abs, lhs.values())) == set(map(abs, rhs.values())) == {1}
        print("Integral quotient ranks in dimensions 9,10", len(rows)-2, len(cols)-2)


def connectivity_table():
    previous = ["47", "89", "12", "56"]
    expected = ["89 56", "47 89 56 14", "47 89 14", "47 89 12 14 25",
                "89 12 23 36", "47 12 14 23 36", "47 12 14 23 25 45 58",
                "12 56 14 23 25 36 45 69"]
    for x, row in zip("14 23 25 36 45 58 69 78".split(), expected):
        vertices = [s for s in previous if not (set(s) & set(x))]
        assert vertices == row.split()
        reachable = {vertices[0]}
        for _ in vertices:
            reachable |= {v for v in vertices if any(not (set(v) & set(w))
                                                   for w in reachable)}
        assert set(vertices) == reachable
        previous.append(x)
    assert set(previous) == {f"{v+1}{w+1}" for v,w in grid(3)}
    print("All 8 link lists agree and are connected")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled")
    explicit_check()
    small_lengths()
    connectivity_table()

#!/usr/bin/env python3
"""Check finite diagrams of actual matching complexes with integral arithmetic.

Run with Python 3.9 or later, without -O. No input files or packages are needed.
All graph vertices have distinct bits. A graph edge is its two-bit endpoint
mask. Matching orientations use the same ambient edge order at every node.

The calculation does not use column states or any predicted homology groups.
It allows arbitrary additive homomorphisms on the coefficient group D.
"""

from itertools import combinations
from math import gcd


def add(vector, scalar, other):
    """Update a sparse integral vector in place."""
    for key, entry in other.items():
        value = vector.get(key, 0) + scalar * entry
        if value:
            vector[key] = value
        else:
            vector.pop(key, None)


def scale(vector, multiplier):
    return {key: val * multiplier for key, val in vector.items()}


class Elimination:
    """Incremental elimination, accepting only unit pivots over the integers.

    Each stored column has a positive pivot and vanishes on all earlier
    pivots. An optional companion column goes through the same operations.
    """

    def __init__(self):
        self.pivots = {}

    def reduce(self, col, aux=None):
        while True:
            # Eliminate the earliest surviving pivot so none can recur.
            key = min(
                (k for k in col if k in self.pivots),
                key=lambda k: self.pivots[k][0],
                default=None,
            )
            if key is None:
                return
            _, vec, companion = self.pivots[key]
            coefficient = col[key]
            add(col, -coefficient, vec)
            if aux is not None:
                add(aux, -coefficient, companion)

    def insert(self, col, aux=None):
        if aux is None:
            aux = {}
        self.reduce(col, aux)
        if not col:
            return False
        key = next((k for k, a in col.items() if abs(a) == 1), None)
        if key is None:
            raise ArithmeticError("No integral unit pivot available")
        if col[key] == -1:
            col, aux = scale(col, -1), scale(aux, -1)
        self.pivots[key] = len(self.pivots), col, aux
        return True


def matchings(edges, size):
    def visit(prefix, used, start, left):
        if left == 0:
            yield prefix
            return
        for i in range(start, len(edges) - left + 1):
            e = edges[i]
            if not e & used:
                yield from visit(prefix + (e,), used | e, i + 1, left - 1)

    yield from visit((), 0, 0, size)


def boundary(face):
    # A singleton maps to the empty matching, so dimension zero is reduced.
    return {face[:i] + face[i + 1 :]: (-1) ** i for i in range(len(face))}


class Homology:
    """Integral cycle representatives and coordinates in one dimension."""

    def __init__(self, edges, dimension):
        edges = sorted(edges)
        size = dimension + 1
        lower = Elimination()
        cycles = {}
        for face in matchings(edges, size):
            companion = {face: 1}
            if not lower.insert(boundary(face), companion):
                cycles[face] = companion
        # Each nonpivot column of the lower differential contributes one
        # cycle with its own unique nonpivot face. Restricting to those
        # faces therefore computes coordinates of any cycle.
        self.nonpivots = set(cycles)
        del lower
        self.upper = Elimination()
        for face in matchings(edges, size + 1):
            self.upper.insert(self.restrict(boundary(face)))
        self.index = {}
        self.basis = []
        for face, cycle in cycles.items():
            if face not in self.upper.pivots:
                self.index[face] = len(self.basis)
                self.basis.append(cycle)
        self.rank = len(self.basis)
        for j, cycle in enumerate(self.basis):
            check = {}
            for face, value in cycle.items():
                add(check, value, boundary(face))
            assert not check and self.project(cycle) == {j: 1}

    def restrict(self, cycle):
        return {f: a for f, a in cycle.items() if f in self.nonpivots}

    def project(self, cycle):
        col = self.restrict(cycle)
        self.upper.reduce(col)
        return {self.index[f]: a for f, a in col.items()}


def apply(columns, vector):
    out = {}
    for key, val in vector.items():
        add(out, val, columns[key])
    return out


class Node:
    def __init__(self, name, old, target):
        self.name = name
        self.target = target
        image = Elimination()
        for cycle in old.basis:
            image.insert(target.project(cycle))
        self.pivots = list(image.pivots)
        self.cols = [image.pivots[k][1] for k in self.pivots]
        self.rank = len(self.cols)

    def coordinates(self, vector):
        answer = {}
        for j, (k, col) in enumerate(zip(self.pivots, self.cols)):
            if k in vector:
                answer[j] = vector[k]
                add(vector, -vector[k], col)
        assert not vector
        return answer


class Diagram:
    """Equations in the underlying abelian group End(D).

    A retraction matrix R has one unknown endomorphism of D per entry.
    The right hand side of an equation denotes a multiple of id_D.
    All pivots are units. Hence the gcd of the remaining constants is
    exactly the integer that must annihilate D, with zero unrestricted.
    """

    def __init__(self, n, dimension):
        def edge(a, b):
            assert a != b
            return (1 << a) | (1 << b)

        self.join = lambda bit, x: edge(
            3 * (n - 1) + {1: 0, 2: 1, 4: 2}[bit], 3 * n + x
        )
        self.tail = lambda x, y: edge(3 * n + x, 3 * n + y)
        self.grid = {edge(3 * c + i, 3 * c + i + 1) for c in range(n) for i in range(2)}
        self.grid |= {edge(i, i + 3) for i in range(3 * (n - 1))}
        self.dimension = dimension
        self.groups = {}
        self.nodes = []
        self.edges = {}
        self.relations = Elimination()
        self.obstruction = 0
        self.arrow_count = 0

    def homology(self, exterior):
        key = frozenset(exterior)
        if key not in self.groups:
            self.groups[key] = Homology(self.grid | key, self.dimension)
        return self.groups[key]

    def equation(self, coeffs, rhs):
        rhs = {0: rhs} if rhs else {}
        if not self.relations.insert(coeffs, rhs):
            self.obstruction = gcd(self.obstruction, rhs.get(0, 0))

    def node(self, tail, joins):
        old = self.homology(tail)
        target = self.homology(tail | joins)
        node = Node(len(self.nodes), old, target)
        self.nodes.append(node)
        self.edges[node] = tail | joins
        # R at each node must act as identity on the actual old image.
        for i in range(node.rank):
            for j, col in enumerate(node.cols):
                self.equation(
                    {(node.name, i, k): a for k, a in col.items()}, int(i == j)
                )
        return node

    def arrow(self, src, dst):
        assert self.edges[src] < self.edges[dst]
        self.arrow_count += 1
        T = [dst.target.project(cycle) for cycle in src.target.basis]
        Q = [dst.coordinates(apply(T, c)) for c in src.cols]
        # Naturality says R_dst T = Q R_src, where Q is T on actual images.
        for i in range(dst.rank):
            for j, col in enumerate(T):
                row = {(dst.name, i, k): a for k, a in col.items()}
                for k, q in enumerate(Q):
                    if q.get(i):
                        row[src.name, k, j] = -q[i]
                self.equation(row, 0)

    def check(self, title, expected):
        signature = " ".join(f"{a.rank}/{a.target.rank}" for a in self.nodes)
        print(
            f"{title} | {len(self.nodes)} nodes, {self.arrow_count} arrows"
            f" | gcd {self.obstruction}"
            + (f" | image/target ranks {signature}" if len(self.nodes) <= 7 else ""),
            flush=True,
        )
        assert self.obstruction == expected


def square(n):
    d = Diagram(n, n)
    H = {d.tail(i, j) for i in range(2) for j in (2, 3)}
    g = {d.join(2, 0)}
    start = d.node(H, g)
    for a, b in [(4, 1), (1, 4)]:
        pair = g | {d.join(a, 1)}
        middle = d.node(H, pair)
        d.arrow(start, middle)
        for t in [2, 3]:
            end = d.node(H, pair | {d.join(b, t)})
            d.arrow(middle, end)
        if a == 4:
            d.check(f"C4, n={n}, one fork", 0 if n == 1 else 1)
            if n > 1:
                break
        else:
            d.check("C4, n=1, both forks", 3)


def change_tail(n):
    d = Diagram(n, n)
    H = {d.tail(0, 1), d.tail(0, 2)}
    F = {d.join(1, 3), d.join(4, 0)}
    start = d.node(H, F)
    for x in [2, 1]:
        end = d.node(H | {d.tail(x, 4)}, F)
        d.arrow(start, end)
    d.check(f"Changing tail, n={n}", 1)


def boards(n, columns):
    d = Diagram(n, n - 1)
    joins = sorted(d.join(bit, i) for i in range(columns) for bit in (1, 2, 4))
    nodes = {}
    for size in range(len(joins) + 1):
        for z in combinations(joins, size):
            F = frozenset(z)
            cur = nodes[F] = d.node(set(), F)
            # Covers generate the whole inclusion diagram.
            for e in z:
                d.arrow(nodes[F - {e}], cur)
    d.check(f"Independent, n={n}, {columns} columns", int(n == 1))


def square_lattices():
    """Compute H_1 and locate the old generator on all 4096 one-column boards.

    Some larger boards have torsion. They are not inputs to the unit-only
    retraction solver. We instead compute presentations after cancelling
    all unit pivots and explicitly inspect every remaining relation.
    """
    d = Diagram(1, 1)
    H = {d.tail(i, j) for i in range(2) for j in (2, 3)}
    joins = sorted(d.join(i, j) for i in (1, 2, 4) for j in range(4))
    (old,) = d.homology(H).basis
    counts = []
    for size in range(13):
        torsion_boards = 0
        for F in combinations(joins, size):
            edges = sorted(d.grid | H | set(F))
            lower, upper = Elimination(), Elimination()
            free = {e for e in matchings(edges, 2) if not lower.insert(boundary(e))}

            def restrict(col):
                return {e: v for e, v in col.items() if e in free}

            pending = [restrict(boundary(f)) for f in matchings(edges, 3)]
            while pending:
                start = len(upper.pivots)
                delayed = []
                for column in pending:
                    try:
                        upper.insert(column)
                    except ArithmeticError:
                        delayed.append(column)
                pending = delayed
                if len(upper.pivots) == start:
                    break
            vector = restrict(old)
            upper.reduce(vector)
            if not pending:
                # The image is a primitive cyclic summand.
                assert gcd(*vector.values()) == 1 and size < 12
                continue
            torsion_boards += 1
            # All remaining relations are +/- 3 times a primitive vector.
            axis = {k: v // 3 for k, v in pending[0].items()}
            assert gcd(*axis.values()) == 1
            assert all(
                rel == scale(axis, 3) or rel == scale(axis, -3) for rel in pending
            )
            assert any(vector == scale(axis, k) for k in (-2, -1, 1, 2))
            if size == 12:
                assert len(free) == 61 and len(upper.pivots) == 60
                print("C4, n=1, full board | H_1 = Z/3, generated by old cycle")
        counts.append(torsion_boards)
    assert counts == [0] * 7 + [12, 56, 96, 54, 12, 1]
    print("C4, n=1, all 4096 boards | torsion by board size", counts)


def full_board_cochain():
    d = Diagram(1, 1)
    mu, nu = sorted(d.grid)
    phi = {mu: 0, nu: 1}
    ends = {}
    signs = {d.tail(i, j): (-1) ** (i + j) for i in range(2) for j in (2, 3)}
    for bit, val in [(1, 1), (2, -1), (4, 0)]:
        for i in range(4):
            f = d.join(bit, i)
            phi[f] = val
            ends[f] = i

    def cochain(a, b):
        if a in signs:
            return signs[a] * phi.get(b, 0)
        if b in signs:
            return -cochain(b, a)
        if a in ends and b in ends:
            return signs.get(d.tail(ends[a], ends[b]), 0) * (phi[b] - phi[a])
        return 0

    coboundaries = []
    for tri in matchings(sorted(set(phi) | set(signs)), 3):
        total = sum(a * cochain(*e) for e, a in boundary(tri).items())
        coboundaries.append(total)
    assert all(x % 3 == 0 for x in coboundaries)
    a, b = d.tail(1, 3), d.tail(1, 2)
    pairing = cochain(a, nu) - cochain(a, mu) - cochain(b, nu) + cochain(b, mu)
    assert pairing == 2
    print(
        f"C4, n=1, full board | {len(coboundaries)} triangles"
        f" | integral coboundary values {sorted(set(coboundaries))}"
        f" | pairing {pairing}"
    )


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without optimization to enable checks")
    full_board_cochain()
    square_lattices()
    for length in (1, 2, 3, 4, 5):
        square(length)
        change_tail(length)
    for length, width in [(1, 2), (2, 3), (3, 3), (4, 2)]:
        boards(length, width)

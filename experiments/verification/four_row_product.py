"""Integral path and coefficient tests for a disjoint-label product.

The inputs are lists of labelled chain blocks with absolute chain degrees.
Identical copies of a block need be supplied only once, as in the proof.
See research/lemmas/product-obstructions.md.
"""

from collections import Counter, defaultdict

from check_four_row_pairs import eliminate, glue, ranks, require


def combinations(values, terms):
    """Combine sparse integer rows of the basis matrix."""
    out = Counter()
    for j, a in terms:
        for i, b in values.get(j, {}).items():
            out[i] += a * b
    return {i: b for i, b in out.items() if b}


def pair_basis(left, right, k):
    """Lift integral k-cycles and (k-2)-cocycles through the same contractions."""
    pairs = [
        (i, j)
        for i, x in enumerate(left)
        for j, y in enumerate(right)
        if not x.used & y.used
    ]
    cells = glue(left, right)
    require(len(cells) == len(pairs), "product size")
    alive = bytearray([1]) * len(cells)
    upper, lower = [], []

    def pivot(i, j, unit, rest, incident):
        alive[i] = alive[j] = 0
        if cells[j].size == k:
            upper.append(
                (j, [(v, -unit * cells[v].boundary[i]) for v in incident if v != j])
            )
        if cells[i].size == k - 2:
            lower.append((i, [(v, -unit * a) for v, a in rest.items()]))

    h = ranks(eliminate(cells, 0, on_signed_pivot=pivot), 0)
    require(all(q + 1 >= k - 2 for q in h), "homology below tested interval")

    def lift(log, degree):
        ids = [i for i, a in enumerate(alive) if a and cells[i].size == degree]
        require(len(ids) == h.get(degree - 1, 0), "rank", degree)
        basis = {i: {j: 1} for j, i in enumerate(ids)}
        for i, terms in reversed(log):
            values = combinations(basis, terms)
            if values:
                basis[i] = values
        return {pairs[i]: values for i, values in basis.items()}

    z, c = lift(upper, k), lift(lower, k - 2)

    # Check the lifted rows directly on the unreduced product differential.
    def boundary(i, j):
        x, y = left[i], right[j]
        sign = -1 if x.size % 2 else 1
        for t, a in x.boundary.items():
            yield (t, j), a
        for t, a in y.boundary.items():
            yield (i, t), sign * a

    dz = defaultdict(Counter)
    for (i, j), row in z.items():
        require(left[i].size + right[j].size == k, "cycle degree")
        for t, a in boundary(i, j):
            for r, v in row.items():
                dz[t][r] += a * v
    require(all(not any(row.values()) for row in dz.values()), "cycle")
    for i, j in c:
        require(left[i].size + right[j].size == k - 2, "cocycle degree")
    for i, j in pairs:
        if left[i].size + right[j].size == k - 1:
            require(not combinations(c, boundary(i, j)), "cocycle")

    return z, c, len(pairs)


def no_paths(left, right, z, c):
    """Test chains of two nonzero incidences, including both orders in a square."""
    for i, j in z:
        for u in left[i].boundary:
            require(all((t, j) not in c for t in left[u].boundary), "left path")
            require(all((u, v) not in c for v in right[j].boundary), "mixed path")
        for v in right[j].boundary:
            require(all((i, t) not in c for t in right[v].boundary), "right path")


def coefficients(upper, lower, z, c):
    """Hold the second factor fixed, varying the first within or across blocks."""
    table = defaultdict(dict)
    for (u, j), row in c.items():
        table[j][u] = row
    data = defaultdict(Counter)
    for (i, j), top in z.items():
        for u, bottom in table[j].items():
            if lower[u].used & ~upper[i].used:
                continue
            require(upper[i].size == lower[u].size + 2, "two-degree condition")
            for r, a in top.items():
                for s, b in bottom.items():
                    data[i, u][r, s] += a * b
    require(all(not any(col.values()) for col in data.values()), "pair coefficients")
    return len(data)


def swap(values):
    return {(j, i): v for (i, j), v in values.items()}


def check_product(left, right, k):
    """Apply the two-degree obstruction lemma to all block pairs at once."""
    cycles, cocycles = {}, {}
    maximum = tests = 0
    for i, x in enumerate(left):
        for j, y in enumerate(right):
            z, c, n = pair_basis(x, y, k)
            maximum = max(maximum, n)
            no_paths(x, y, z, c)
            if z:
                cycles[i, j] = z
            if c:
                cocycles[i, j] = c
    for (i, j), z in cycles.items():
        for (u, v), c in cocycles.items():
            if j == v:
                tests += coefficients(left[i], left[u], z, c)
            if i == u:
                tests += coefficients(right[j], right[v], swap(z), swap(c))
    return maximum, tests

"""Verify the all-length four-row recurrence through the second even layer.

Run from the repository root with Python 3.9+ and the standard library.
See research/proofs/four-row-even-second.md.
"""

from collections import Counter
from functools import lru_cache
from itertools import combinations_with_replacement, permutations

from check_four_row_bottom import BITS, SIZE
from check_four_row_odd import BOUND
from check_four_row_pairs import (
    Cell,
    Pairings,
    attach,
    check,
    copy,
    eliminate,
    glue,
    ranks,
    require,
    seam,
    transfer,
    verify_certificate,
)
from check_four_row_support import SPLITS, UPPER, WORDS, column, replace, support
from check_four_row_top_spheres import degree_ranks


ROOTS = (0, 10, 11, 34, 35)
DISCS = (10, 11)
POTENTIAL = {0: 0, 10: 2, 11: 2, 34: 2, 35: 2}
WIDTH = {0: 10, 10: 6, 11: 6, 34: 4, 35: 4}
LENGTH = {i: WIDTH[i] + (i in DISCS) for i in ROOTS}
J_EXCEPTION = (121, 132)
D_EXCEPTION = {10: 134, 11: 136}
# Each seam rule can be used from either end.
RULES = SPLITS + [(("P", "D", 0), ("R", "P", 0))]


def extend(cells):
    """One column with low-fill integral cancellations."""
    out = seam(cells)
    for edge in (3, 6, 12):
        attach(out, edge, 0)
        out = eliminate(out, 15)
    return out


def exact_sizes(cells):
    check(cells)
    return {k + 1: v for k, v in ranks(eliminate(cells, 0), 0).items()}


def profile(cells, offset):
    """Largest 2k+offset at all 81 terminal words, omitting zero groups."""
    end = seam(cells)
    out = {}
    for word in WORDS:
        d = sum(b for b, letter in zip(BITS, word) if letter == "D")
        p = sum(b for b, letter in zip(BITS, word) if letter == "P")
        selected = [
            j for j, g in enumerate(end) if g.used & d == d and not g.used & ~(p | d)
        ]
        index = {j: i for i, j in enumerate(selected)}
        part = [
            Cell(
                end[j].size - SIZE[d],
                0,
                {index[t]: a for t, a in end[j].boundary.items() if t in index},
            )
            for j in selected
        ]
        h = exact_sizes(part)
        if h:
            out[word] = 2 * max(h) + offset
    return out


def below(left, right):
    return all(w in right and v <= right[w] for w, v in left.items())


def join_bound(left, right, bound, active=(0, 1, 2, 3)):
    """Existential choice of a cut, requiring both branches at each step."""

    @lru_cache(None)
    def accepts(u, v, free, budget):
        if not free:
            return u not in left or v not in right or left[u] + right[v] <= budget
        for b in free:
            rest = tuple(x for x in free if x != b)
            for rule in RULES:
                if all(
                    accepts(replace(u, b, a), replace(v, b, c), rest, budget - 2 * s)
                    for a, c, s in rule
                ):
                    return True
        return False

    result = accepts("RRRR", "RRRR", active, bound)
    accepts.cache_clear()
    return result


def verify_future(table):
    """Check closure under appending one column for an arbitrary starting end."""
    for word in WORDS:
        local = {}
        for v in WORDS:
            sizes = support(column(word, v))
            if sizes:
                local[v] = 2 * max(sizes) - 3
        free = tuple(i for i, c in enumerate(word) if c != "D")
        require(join_bound(local, table, table[word], free), "column bound", word)


class Verification:
    def __init__(self):
        self.states, self.transitions = verify_certificate()
        self.pairs = Pairings(self.states)
        self.extra = {}
        self.returns = {}
        self.short_proofs = Counter()
        require(self.transitions[0] == [(0, 1)], "state 1 must model T J")
        for i, a, b in [(34, 7, 11), (35, 13, 14)]:
            x, y, z = self.states[i]
            require(
                (x.used, y.used, z.used) == (a, b, 15)
                and (x.size, y.size, z.size) == (0, 0, 1)
                and z.boundary == {0: -1, 1: 1},
                "two connected low cells",
                i,
            )
        for i in ROOTS:
            for g in self.states[i]:
                self.cell_test(i, 0, i, 0, g)

    @lru_cache(None)
    def paths(self, i, h):
        if not h:
            return Counter({(0, i): 1})
        blocks = Counter()
        for (s, j), v in self.paths(i, h - 1).items():
            for t, k in self.transitions[j]:
                blocks[s + t, k] += v
        return blocks

    @lru_cache(None)
    def low(self, j, mask):
        return min(degree_ranks(self.states[j], mask), default=None)

    def cell_test(self, i, h, j, s, g):
        for t, u in self.paths(i, h):
            b = self.low(u, g.used)
            require(
                b is None or b + t >= g.size + s - 1,
                "sublevel",
                i,
                h,
                j,
                s,
                g.used,
                g.size,
                b,
                t,
            )

    @lru_cache(None)
    def branches(self, i, length):
        """Stop at first hit of a root, or of state 1 after at least two steps."""
        last = Counter({(0, i): 1})
        accepted = Counter()
        for h in range(1, length + 1):
            new = Counter()
            for (t, u), v in last.items():
                for r, j in self.transitions[u]:
                    s = t + r
                    if j in ROOTS or j == 1 and h > 1:
                        for g in self.states[j]:
                            self.cell_test(i, h, j, s, g)
                        if j == 1:
                            accepted[h - 1, s, 0] += v
                        else:
                            accepted[h, s, j] += v
                    else:
                        new[s, j] += v
            last = new
        return accepted, last

    def add_disc_return(self, i):
        """Separate one extra full-label cycle at width seven in a disc input."""
        j = D_EXCEPTION[i]
        cells = transfer(copy(self.states[j]))
        pivot = {10: 49, 11: 52}[i]
        require(max(g.size for g in cells) == 3, "extra top degree", i)
        require((cells[pivot].size, cells[pivot].used) == (3, 15), "extra label", i)
        require(exact_sizes(copy(cells)) == {2: 5, 3: 1}, "extra homology", i)
        del cells[pivot]
        for g in cells:
            require(pivot not in g.boundary, "removed generator in differential")
            g.boundary = {k - (k > pivot): v for k, v in g.boundary.items()}
        require(exact_sizes(copy(cells)) == {2: 5}, "extra kernel", i)
        self.extra[j] = cells
        h = self.grid(i, 0, 7)
        require(min(h) >= 10, "extra sphere outside Hurewicz range", i, h)
        self.returns[i][7, 11, 0] += 1

    def verify_residuals(self):
        u = {w: UPPER[w] - 1 for w in WORDS}
        v = {w: BOUND[w] - 1 for w in WORDS}
        verify_future(u)
        verify_future(v)
        require(join_bound(u, u, -2), "coarse residual bound")
        special = {}
        normal = 0
        for i in ROOTS:
            stops, rest = self.branches(i, WIDTH[i])
            self.returns[i] = stops.copy()
            if i in DISCS:
                require(rest[8, D_EXCEPTION[i]] == 1, "extra disc branch", i)
                self.add_disc_return(i)
            for h, s, j in self.returns[i]:
                require(
                    0 < h <= LENGTH[i] and 2 * s - 3 * h <= POTENTIAL[i] - POTENTIAL[j],
                    "return weight",
                    i,
                    j,
                    h,
                    s,
                )
            for s, j in rest:
                cells = self.states[j]
                offset = 2 * s - 3 * WIDTH[i] - POTENTIAL[i]
                if j in D_EXCEPTION.values():
                    require(j == D_EXCEPTION.get(i) and s == 8, "disc exception", i, j)
                    cells = self.extra[j]
                    offset -= 3
                if j in J_EXCEPTION:
                    require(i == 0 and s == 12, "ordinary exception", i, j)
                x = profile(cells, offset)
                require(below(x, u), "residual profile", i, j, s)
                if j in J_EXCEPTION or j in D_EXCEPTION.values():
                    require(j not in special and rest[s, j] == 1, "multiplicity", j)
                    special[j] = x
                else:
                    require(join_bound(x, u, -3), "residual seam", i, j, s)
                    normal += 1
        require(
            set(special) == set(J_EXCEPTION) | set(D_EXCEPTION.values()),
            "special states",
        )
        for j in J_EXCEPTION:
            require(
                below(profile(extend(self.states[j]), -9), v),
                "delayed ordinary profile",
                j,
            )
        for j in D_EXCEPTION.values():
            x = profile(extend(self.extra[j]), -10)
            require(join_bound(x, u, -3), "delayed disc seam", j)
        for j, x in special.items():
            require(join_bound(x, v, -3), "delayed ordinary seam", j)
        # Empty gap between exceptional endpoints of equal kind.
        for i, j in combinations_with_replacement(J_EXCEPTION, 2):
            h = self.pairs.pair(i, j)
            require(all(2 * (k + 1) - 12 <= -3 for k in h), "ordinary gap zero", i, j)
        for i, j in combinations_with_replacement(D_EXCEPTION.values(), 2):
            h = exact_sizes(glue(seam(self.extra[i]), self.extra[j]))
            require(all(2 * k - 14 <= -3 for k in h), "disc gap zero", i, j)
        require(normal == 95, "ordinary residual types", normal)
        print(f"OK. {normal} ordinary residual types and {len(special)} exceptions.")

    @lru_cache(None)
    def gap_pair(self, i, j):
        return exact_sizes(glue(seam(extend(self.states[i])), self.states[j]))

    @lru_cache(None)
    def grid(self, i, j, h):
        """Exact free integral sizes. One central column for the 13-disc base."""
        if i > j:
            return self.grid(j, i, h)
        if h == 13 and i in DISCS and j in DISCS:
            out = Counter()
            for (s, a), v in self.paths(i, 6).items():
                for (t, b), w in self.paths(j, 6).items():
                    for k, r in self.gap_pair(*sorted((a, b))).items():
                        out[k + s + t] += v * w * r
            return dict(out)
        m = min(h, WIDTH[i])
        require(h - m <= WIDTH[j], "outside base", i, j, h)
        return {
            k + 1: v
            for k, v in self.pairs.combine(
                self.paths(i, m), self.paths(j, h - m)
            ).items()
        }

    @lru_cache(None)
    def spherical(self, i, j, h, k):
        """Induction on gap length for the finite bases."""
        if i > j:
            return self.spherical(j, i, h, k)
        groups = self.grid(i, j, h)
        if k not in groups:
            return True
        if min(groups) >= k - 1:
            self.short_proofs["Hurewicz"] += 1
            return True
        if i == j == 0 and 1 <= h <= 20:
            self.short_proofs["ordinary grid"] += 1
            return True
        lo, hi = max(0, h - WIDTH[j]), min(h, WIDTH[i])
        for m in sorted(range(lo, hi + 1), key=lambda r: abs(2 * r - h)):
            left, p = self.branches(i, m)
            right, q = self.branches(j, h - m)
            if self.pairs.combine(p, q).get(k - 1):
                continue
            if all(self.spherical(a, j, h - r, k - s) for r, s, a in left) and all(
                self.spherical(i, b, h - r, k - s) for r, s, b in right
            ):
                self.short_proofs["end maps"] += 1
                return True
        return False

    def verify_bases(self):
        count = 0
        for i, j in combinations_with_replacement(ROOTS, 2):
            for h in range(LENGTH[i] + LENGTH[j]):
                count += 1
                for k in self.grid(i, j, h):
                    d = POTENTIAL[i] + POTENTIAL[j] + 3 * h - 2 * k
                    require(d >= 0, "negative deficit", i, j, h, k)
                    if d <= 2:
                        require(self.spherical(i, j, h, k), "sphere", i, j, h, k)
        require(count == 192, "base count", count)
        print(f"OK. {count} initial pairs. Sphere arguments", dict(self.short_proofs))


def terms(verification, i):
    """Terms (x-degree, deficit, target, coefficient) of row i of I-R."""
    yield 0, 0, i, 1
    for (h, s, j), v in verification.returns[i].items():
        yield h, POTENTIAL[i] - POTENTIAL[j] + 3 * h - 2 * s, j, -v


def matrices(verification):
    """Compute A and C = A F A^t. Only gap lengths below 20 can enter C."""
    a, c = {}, {}
    f = Counter()
    for i in ROOTS:
        for h, d, j, v in terms(verification, i):
            if d <= 2:
                a.setdefault((i, j), Counter())[h, d] += v
    for h in range(2 * max(LENGTH.values())):
        for i, j in combinations_with_replacement(ROOTS, 2):
            short = h < LENGTH[i] + LENGTH[j]
            if short:
                groups = verification.grid(i, j, h)
            for d in range(3):
                if (d + h) % 2:
                    continue
                # Contributions other than the identity on both sides.
                cross = 0
                for l, u, r, v in terms(verification, i):
                    if d < u or h < l:
                        continue
                    for b, w, t, z in terms(verification, j):
                        if 0 < l + b <= h and u + w <= d:
                            cross += v * z * f[r, t, h - l - b, d - u - w]
                k = (3 * h + POTENTIAL[i] + POTENTIAL[j] - d) // 2
                value = groups.get(k, 0) if short else -cross
                require(value >= 0, "negative series coefficient", i, j, h, d)
                f[i, j, h, d] = f[j, i, h, d] = value
                if value + cross:
                    c.setdefault((i, j), {})[h, d] = value + cross
                    c.setdefault((j, i), {})[h, d] = value + cross
    return a, c


# Sparse polynomials in x and y, reduced modulo y^3.
def add(items):
    out = Counter()
    for factor, poly in items:
        for monomial, x in poly.items():
            out[monomial] += factor * x
    return {k: v for k, v in out.items() if v}


def multiply(*args):
    result = {(0, 0): 1}
    for poly in args:
        current = Counter()
        for (x, y), v in result.items():
            for (a, b), w in poly.items():
                if y + b <= 2:
                    current[x + a, y + b] += v * w
        result = {k: v for k, v in current.items() if v}
    return result


def determinant(matrix, rows, cols):
    items = []
    for order in permutations(cols):
        sign = (-1) ** sum(u > v for l, u in enumerate(order) for v in order[l + 1 :])
        factors = (matrix.get((r, c), {}) for r, c in zip(rows, order))
        items.append((sign, multiply(*factors)))
    return add(items)


def coefficient(poly, degree):
    return {(h, 0): t for (h, d), t in poly.items() if d == degree}


def z_poly(values):
    """Substitute z = x^2, with coefficients in increasing degree."""
    return {(2 * i, 0): v for i, v in enumerate(values) if v}


def verify_series(verification):
    a, c = matrices(verification)
    delta = determinant(a, ROOTS, ROOTS)
    row = {}
    for r, i in enumerate(ROOTS):
        minor = determinant(a, tuple(j for j in ROOTS if j != i), ROOTS[1:])
        row[i] = add([((-1) ** r, minor)])
    b = add((1, multiply(row[i], entry, row[j])) for (i, j), entry in c.items())
    d0, d1, d2 = [coefficient(delta, i) for i in range(3)]
    b0, b1, b2 = [coefficient(b, i) for i in range(3)]
    require(
        d0 == multiply(*([z_poly([1, 0, -1])] * 3), z_poly([1, -1, -1])),
        "constant-deficit determinant",
    )
    top = add(
        [
            (1, multiply(b2, d0, d0)),
            (-2, multiply(b1, d1, d0)),
            (3, multiply(b0, d1, d1)),
            (-2, multiply(b0, d2, d0)),
        ]
    )
    # fmt: off
    numerator = z_poly([0, 0, 6, 58, 306, 1380, 3839, 4259, -3772, -8986,
                        -2017, 2265, 246, -282, 80, 26])
    # fmt: on
    minus, plus, fib = [z_poly(v) for v in ([1, -1], [1, 1], [1, -1, -1])]
    denominator = multiply(minus, minus, minus, plus, plus, fib, fib, fib)
    require(
        multiply(top, denominator) == multiply(numerator, d0, d0, d0, d0),
        "series polynomial identity",
    )
    print("OK. Exact rational series in deficit two.")


def main():
    verification = Verification()
    verification.verify_residuals()
    verification.verify_bases()
    verify_series(verification)


if __name__ == "__main__":
    main()

"""All-length four-row Betti numbers at deficit three over every field.

Run with Python 3.9+ from the repository root. Only the standard library
and the shared four-row scripts and pair certificate are used.
See research/proofs/four-row-odd-second.md.
"""

from collections import Counter
from functools import lru_cache
from itertools import combinations_with_replacement

from check_four_row_bottom import SIZE, apply, cube_fiber, restore, split
from check_four_row_even_second import (
    BOUND,
    D_EXCEPTION,
    LENGTH,
    POTENTIAL,
    ROOTS,
    WIDTH,
    Cell,
    Verification,
    copy,
    degree_ranks,
    eliminate,
    extend,
    profile,
    ranks,
    require,
    seam,
    terms,
)
from check_four_row_odd import MASK_WORD


def trim(cells, target):
    for m, word in enumerate(MASK_WORD):
        selected = [
            i
            for i, g in enumerate(cells)
            if g.used == m and BOUND[word] + 2 * (4 - SIZE[m] + g.size) < target
        ]
        cells = cube_fiber(cells, m, selected)
    return cells


def pair_size(a, b, k):
    """Cell count in one degree of a disjoint-label tensor product."""
    return sum(
        v * w
        for (m, d), v in a.items()
        for (n, e), w in b.items()
        if d + e == k and not (m & n)
    )


def boundary_rank(a, b, k):
    """Use a two-term complex consisting only of the differential at size k.

    Return the common rank of that matrix over all fields and the
    alternating count of all disjoint cell pairs of sizes at least k.
    """
    by_degree = {}
    for j, g in enumerate(b):
        by_degree.setdefault(g.size, []).append((j, g))
    cells, rows = [], {}

    def row(i, j):
        if (i, j) not in rows:
            rows[i, j] = len(cells)
            cells.append(Cell(0, 0, {}))
        return rows[i, j]

    count = 0
    for i, x in enumerate(a):
        sign = -1 if x.size % 2 else 1
        for size, part in by_degree.items():
            if size + x.size < k:
                continue
            for j, y in part:
                if x.used & y.used:
                    continue
                count += -1 if (size + x.size - k) % 2 else 1
                if size + x.size == k:
                    d = {row(t, j): v for t, v in x.boundary.items()}
                    d.update({row(i, t): sign * v for t, v in y.boundary.items()})
                    if d:
                        cells.append(Cell(1, 0, d))
    del rows
    n = len(cells)
    reduced = eliminate(cells, 0)
    ranks(reduced, 0)  # Reject any nonzero differential.
    return (n - len(reduced)) // 2, count


class End:
    def __init__(self, cells):
        self.cells = cells
        self.seam = seam(cells)
        self.sizes = Counter((g.used, g.size) for g in cells)
        self.after = Counter((g.used, g.size) for g in self.seam)


class Residuals:
    def __init__(self, verification):
        self.blocks = {i: Counter() for i in ROOTS}
        self.c = {}
        self.base = {}
        self.wait = {}
        self.short = {}
        self.right = {}
        self.peak = self.noutput = 0
        for i in ROOTS:
            for (s, j), v in verification.branches(i, WIDTH[i])[1].items():
                c = 2 * s - 3 * WIDTH[i] - POTENTIAL[i]
                if j in D_EXCEPTION.values():
                    # Negative indices refer to the kernels at width seven.
                    j, c = -j, c - 3
                require(self.c.setdefault(j, c) == c, "ambiguous offset", j)
                self.blocks[i][j] += v
                if j not in self.base:
                    cells = verification.states[j] if j >= 0 else verification.extra[-j]
                    self.base[j] = End(cells)
                    self.prepare_right(j, cells)
        self.automaton()
        self.evaluate()

    def prepare_right(self, j, cells):
        # All 81 words win by step three. Only the 16 deletion words
        # are needed in the intervening steps, allowing smaller delays.
        c, delay = self.c[j], 0
        for r in range(3):
            for m, word in enumerate(MASK_WORD):
                if any(
                    2 * k + c - 3 * r >= BOUND[word] for k in degree_ranks(cells, m)
                ):
                    delay = r + 1
            if all(v < BOUND[w] for w, v in profile(cells, c - 3 * r).items()):
                break
            cells = extend(cells)
        else:
            require(
                all(v < BOUND[w] for w, v in profile(cells, c - 9).items()),
                "late profile",
                j,
            )
        require(delay <= 2, "delay", j, delay)
        self.wait[j] = delay
        cells = self.base[j].cells
        for r in range(delay):
            self.short[j, r] = End(cells)
            cells = extend(cells)
        self.right[j] = End(cells)

    def automaton(self):
        self.states, self.edges = [], []
        self.start, lookup = {}, {}

        def put(cells, target):
            row = Counter()
            for shift3, key in split(trim(cells, target), 0):
                state = target - 2 * (shift3 // 3), key
                if state not in lookup:
                    lookup[state] = len(self.states)
                    self.states.append(state)
                row[lookup[state]] += 1
            return row

        for j, end in self.base.items():
            self.start[j] = put(copy(end.cells), -2 - self.c[j])
        for t, key in self.states:
            require(len(self.states) < 500, "closure")
            self.edges.append(put(extend(restore(key)), t + 3))
        peak = max(len(key) for _, key in self.states)
        require(
            (len(self.states), peak) == (331, 1070), "size of the residual transfer"
        )
        require(Counter(self.wait.values()) == {0: 63, 1: 4, 2: 5}, "right delays")
        print(f"OK. {len(self.states)} states, at most {peak} cells.")
        print("Right delays", dict(Counter(self.wait.values())))

    def output(self, left, right, twice):
        if twice % 2:
            return 0
        self.noutput += 1
        k = twice // 2
        n = pair_size(left.after, right.sizes, k)
        m = pair_size(right.after, left.sizes, k)
        self.peak = max(self.peak, min(n, m))
        if n > m:
            left, right = right, left
        rank, count = boundary_rank(left.seam, right.cells, k)
        require(count >= rank, "negative top rank")
        return count - rank

    def evaluate(self):
        self.cols = {j: [[]] for j in self.base}
        for t, key in self.states:
            left = End(restore(key))
            for j, right in self.right.items():
                twice = t - 1 - self.c[j] + 3 * self.wait[j]
                self.cols[j][0].append(self.output(left, right, twice))
        for j, w in self.cols.items():
            for _ in range(7):
                w.append(apply(self.edges, w[-1]))
            require(w[3] == w[7], "period identity", j)
        answers = sum(sum(bool(v) for v in w[0]) for w in self.cols.values())
        require(
            (self.noutput, answers) == (10926, 2444),
            "output counts",
            self.noutput,
            answers,
        )
        print(f"OK. {self.noutput} output matrices, {answers} nonzero answers.")
        self.noutput = 0

    @lru_cache(None)
    def rank(self, left, right, gap):
        require(gap >= 0, "negative gap")
        delay = self.wait[right]
        if gap < delay:
            twice = -3 - self.c[left] - self.c[right] + 3 * gap
            return self.output(self.base[left], self.short[right, gap], twice)
        h = gap - delay
        w = self.cols[right][h if h < 3 else 3 + (h - 3) % 4]
        return sum(v * w[i] for i, v in self.start[left].items())

    def forcing(self, i, j, h):
        a = h - WIDTH[i] - WIDTH[j]
        return sum(
            v * w * self.rank(l, r, a - (l < 0) - (r < 0))
            for l, v in self.blocks[i].items()
            for r, w in self.blocks[j].items()
        )


def recurrence(verification, rest):
    """F coefficients through x^212 via A F A^t and the periodic right side."""
    weights = {}
    for i, j in combinations_with_replacement(ROOTS, 2):
        data = Counter()
        for a, u, r, v in terms(verification, i):
            for b, w, t, z in terms(verification, j):
                if a + b > 0 and u + w <= 3:
                    data[a + b, u + w, r, t] += v * z
        weights[i, j] = data

    f = Counter()
    forcing = Counter()
    for h in range(213):
        for i, j in combinations_with_replacement(ROOTS, 2):
            short = h < LENGTH[i] + LENGTH[j]
            if short:
                groups = verification.grid(i, j, h)
            for d in range(h % 2, 4, 2):
                if short:
                    k = (3 * h + POTENTIAL[i] + POTENTIAL[j] - d) // 2
                    value = groups.get(k, 0)
                else:
                    c = 0
                    if d == 3:
                        if h < 29:
                            c = rest.forcing(i, j, h)
                            require(c == rest.forcing(j, i, h), "symmetry", i, j, h)
                        else:
                            c = forcing[i, j, h - 4]
                        forcing[i, j, h] = c
                    cross = sum(
                        v * f[r, t, h - l, d - u]
                        for (l, u, r, t), v in weights[i, j].items()
                        if l <= h and u <= d
                    )
                    value = c - cross
                require(value >= 0, "negative series term", h, i, j, d)
                f[i, j, h, d] = f[j, i, h, d] = value
    require(
        (rest.noutput, rest.peak) == (336, 32589),
        "short gaps or matrix size",
        rest.noutput,
        rest.peak,
    )
    print(f"OK. {rest.noutput} short-gap matrices, peak {rest.peak} columns overall.")
    return [f[0, 0, h, 3] for h in range(1, 213, 2)]


def check_series(values):
    # fmt: off
    p = [0, 0, 0, 15, 286, 3180, 18783, 78932, 228006, 286136, -365644,
         -1306171, -427737, 1361180, 850292, -530050, -331574, 163360,
         53070, -40390, -4653, 4408, 163, -120]
    # fmt: on
    q = [1]
    for factor in [[1, -1]] * 5 + [[1, 1]] * 3 + [[1, -1, -1]] * 4:
        new = [0] * (len(q) + len(factor) - 1)
        for i, a in enumerate(q):
            for j, b in enumerate(factor):
                new[i + j] += a * b
        q = new
    require(len(values) == 106, "verification length")
    for i in range(len(values)):
        term = sum(a * values[i - j] for j, a in enumerate(q) if j <= i)
        require(term == (p[i] if i < len(p) else 0), "series identity", i)
    print("OK. Exact rational series in deficit three. First twelve ranks", values[:12])


def main():
    v = Verification()
    v.verify_residuals()
    v.verify_bases()
    check_series(recurrence(v, Residuals(v)))


if __name__ == "__main__":
    main()

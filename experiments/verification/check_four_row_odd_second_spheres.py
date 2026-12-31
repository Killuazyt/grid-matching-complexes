"""Sphere representatives at deficit three in every four-row strip.

Run from the repository root with Python 3.9+ and the standard library.
See research/proofs/four-row-odd-second-spheres.md and the product lemma.
"""

# A single verification uses one cache for its full lifetime.
# ruff: noqa: B019
from collections import Counter
from functools import lru_cache
from itertools import combinations_with_replacement

from check_four_row_even_second import (
    LENGTH,
    POTENTIAL,
    ROOTS,
    WIDTH,
    Cell,
    Verification,
    copy,
    degree_ranks,
    eliminate,
    exact_sizes,
    extend,
    glue,
    ranks,
    require,
    seam,
)
from check_four_row_odd_second import End, Residuals
from check_four_row_top_spheres import DISKS
from four_row_product import check_product

GROUP = 97


def matrix_rank(columns):
    """Rank over every field, certified using integral units only."""
    matrix = []
    row = {}
    for column in columns:
        if not column:
            continue
        d = {}
        for i, a in column.items():
            if i not in row:
                row[i] = len(matrix)
                matrix.append(Cell(0, 0, {}))
            d[row[i]] = a
        matrix.append(Cell(1, 0, d))
    n = len(matrix)
    reduced = eliminate(matrix, 0)
    ranks(reduced, 0)
    return (n - len(reduced)) // 2


def disc_multiplicity(cells, d, mask):
    """Compute the rank of the pairing of maps from and to the labelled disc."""
    first, second, together = [], [], []
    n = len(cells)
    for x in cells:
        if x.size != d + 1:
            continue
        first.append({i: a for i, a in x.boundary.items() if cells[i].used & ~mask})
        together.append(
            {
                i: a
                for i, a in x.boundary.items()
                if cells[i].used & ~mask or cells[i].used == mask
            }
        )
        if x.used != 15:
            second.append(
                {i: a for i, a in x.boundary.items() if cells[i].used & mask == mask}
            )
    for col in second:
        together.append(
            {(i if cells[i].used == mask else i + n): a for i, a in col.items()}
        )
    value = matrix_rank(together) - matrix_rank(first) - matrix_rank(second)
    require(value >= 0, "negative disc multiplicity")
    return value


def check_initial(v):
    """Use the existing short-gap induction also on deficit three."""
    for i, j in combinations_with_replacement(ROOTS, 2):
        for h in range(LENGTH[i] + LENGTH[j]):
            for k in v.grid(i, j, h):
                d = POTENTIAL[i] + POTENTIAL[j] + 3 * h - 2 * k
                if d <= 3:
                    require(v.spherical(i, j, h, k), "initial sphere", i, j, h, k)
    require(
        v.short_proofs == {"Hurewicz": 174, "ordinary grid": 12, "end maps": 20},
        "initial counts",
    )
    print("OK. Initial sphere proofs", dict(v.short_proofs))


class Geometry:
    def __init__(self, v, rest):
        self.v, self.rest = v, rest
        self.c = rest.c.copy()
        self.steps = set()
        self.groups = {}
        self.geometry()
        self.discs = {}
        self.find_discs()

    def step(self, i, h):
        """Check a full labelled basis decomposition on spaces."""
        if (i, h) in self.steps:
            return
        target = self.v.paths(i, h)
        for m in range(16):
            high = max(
                (
                    s + g.size
                    for s, j in target
                    for g in self.v.states[j]
                    if g.used == m
                ),
                default=None,
            )
            if high is not None:
                for t, u in target:
                    b = self.v.low(u, m)
                    require(b is None or b + t >= high - 1, "step", i, h, m)
        self.steps.add((i, h))

    def geometry(self):
        # The branch entering state 31 makes a two-column step on spaces.
        # At 97 use a single geometric object for all nonreturning outputs.
        for root in ROOTS:
            active = Counter({(0, root): 1})
            for h in range(1, WIDTH[root] + 1):
                new = Counter()
                for (s, i), a in active.items():
                    if i == 31:
                        require(h < WIDTH[root], "short cut at 31")
                        self.step(31, 2)
                    elif i == GROUP:
                        require((root, h, s, a) == (0, 10, 11, 1), "unexpected group")
                    else:
                        self.step(i, 1)
                    for t, j in self.v.transitions[i]:
                        if j not in ROOTS and (j != 1 or h == 1):
                            new[s + t, j] += a
                active = new
            require(active == self.v.branches(root, WIDTH[root])[1], "wrong branches")
        data = Counter()
        for s, j in self.v.transitions[GROUP]:
            for g in self.v.states[j]:
                require(g.size + s <= 3 + (g.used == 15), "projection range")
            if j in ROOTS:
                require((s, j) in [(3, 0), (2, 10), (2, 11)], "group return")
            else:
                require(j != 1, "unrecorded group return")
                data[s, j] += 1
        require(GROUP not in self.c, "reserved group index")
        self.c[GROUP] = -8
        self.groups[GROUP] = tuple(sorted(data))
        other = sum((c for c in self.rest.blocks.values()), Counter())
        for (s, j), a in data.items():
            require(self.c[j] == self.c[GROUP] + 2 * s, "group offset", j)
            other[j] -= a
        require(all(a >= 0 for a in other.values()), "missing group component")
        for j, a in other.items():
            if a:
                self.groups[j] = ((0, j),)
        require((len(self.steps), len(self.groups)) == (120, 71), "geometric steps")
        print(f"OK. {len(self.steps)} geometric steps, {len(self.groups)} end types.")

    @lru_cache(None)
    def cells(self, j, h):
        if h == 0:
            return self.rest.base[j].cells
        return extend(self.cells(j, h - 1))

    @lru_cache(None)
    def disc_descendants(self, i, h):
        a = self.v.states[i]
        for _ in range(h):
            a = extend(a)
        require(h in (2, 4), "disc step")
        values = {j: disc_multiplicity(a, 3 * h // 2, m) for j, m in DISKS.items()}
        require(
            values == {j: int(i == j and h == 4) for j in DISKS}, "disc descendants"
        )
        return values

    def find_discs(self):
        counts = Counter()
        for i in self.rest.base:
            c = self.c[i]
            returns = []
            for h in range(5):
                if (3 * h - c - 3) % 2:
                    continue
                d = (3 * h - c - 3) // 2
                a = self.cells(i, h)
                for j, m in DISKS.items():
                    v = disc_multiplicity(a, d, m)
                    for r, b, x in returns:
                        if r < h:
                            v -= x * self.disc_descendants(b, h - r)[j]
                    require(v >= 0, "negative new disc", i, h, j)
                    if v:
                        returns.append((h, j, v))
                        counts[h] += v
            self.discs[i] = returns
        special = []
        for i, parts in self.groups.items():
            for h, j in {(h, j) for _, r in parts for h, j, _ in self.discs[r]}:
                d = (3 * h - self.c[i] - 3) // 2
                whole = set()
                for s, r in parts:
                    target = self.cells(r, h)
                    local = degree_ranks(target, DISKS[j])
                    require(
                        all(s + k >= d - 1 for k in local), "disc sublevel", i, h, j
                    )
                    whole.update(s + k for k in degree_ranks(target))
                if any(k < d for k in whole):
                    require(h > 0 and d + 1 not in whole, "disc extension", i, h, j)
                    special.append((i, h, j))
        require(set(special) == {(GROUP, 3, j) for j in DISKS}, "disc exceptions")
        require(counts == {0: 14, 1: 82, 2: 28, 3: 52, 4: 8}, "disc counts")
        print("OK. New disc counts by age", dict(sorted(counts.items())))

    def long(self):
        # These are primitive summands obtained from the two geometric loops.
        count = 0
        for i, j in combinations_with_replacement(self.rest.base, 2):
            for gap in range(8, 12):
                expected = sum(
                    x * y
                    for h, a, x in self.discs[i]
                    for r, b, y in self.discs[j]
                    if a != b and (gap - h - r) % 4 == 3
                )
                require(self.rest.rank(i, j, gap) == expected, "long cover", i, j, gap)
                count += 1
        require(count == 10512, "long comparisons")
        print(f"OK. {count} periodic comparisons.")

    @lru_cache(None)
    def mixed_block(self, i, j, extra, k):
        return self.rest.output(self.disc_end(i), self.pair_end(j, extra), 2 * k)

    @lru_cache(None)
    def disc_end(self, i):
        return End(self.v.states[i])

    @lru_cache(None)
    def mixed(self, a, j, gap):
        twice = 3 * gap - self.c[j]
        if twice % 2:
            return 0
        length = min(6, gap)
        return sum(
            v * self.mixed_block(i, j, gap - length, twice // 2 - s)
            for (s, i), v in self.v.paths(a, length).items()
        )

    @lru_cache(None)
    def covered(self, i, j, gap):
        rank = self.rest.rank(i, j, gap)
        if not rank:
            return True
        for split in range(gap + 1):
            left = [p for p in self.discs[i] if p[0] <= split]
            right = [p for p in self.discs[j] if p[0] <= gap - split]
            a = sum(x * self.mixed(b, j, gap - h) for h, b, x in left)
            b = sum(y * self.mixed(t, i, gap - r) for r, t, y in right)
            both = 0
            for h, u, x in left:
                for r, t, y in right:
                    m = gap - h - r
                    if m % 2:
                        both += x * y * self.v.grid(u, t, m).get((3 * m + 3) // 2, 0)
            require(a + b - both <= rank, "overcount", i, j, gap)
            if a + b - both == rank:
                return True
        return False

    @lru_cache(None)
    def pair_end(self, i, h):
        return End(self.cells(i, h))

    @lru_cache(None)
    def narrow(self, i, j, gap):
        k = (3 * gap - 3 - self.c[i] - self.c[j]) // 2
        n = gap // 2
        x, y = self.pair_end(i, n), self.pair_end(j, gap - n)
        h = exact_sizes(glue(x.seam, y.cells))
        return all(q >= k - 1 for q in h)

    def product(self, i, j, gap):
        """Put one column and the seam at the first end."""
        require(gap >= 1, "positive gap for product test")
        if j == GROUP or i != GROUP and i > j:
            i, j = j, i
        k = (3 * gap - 3 - self.c[i] - self.c[j]) // 2

        def blocks(index, n, left):
            out = []
            for s, a in self.groups[index]:
                cells = copy(self.cells(a, n))
                if left:
                    cells = seam(cells)
                for g in cells:
                    g.size += s
                out.append(cells)
            return out

        return check_product(blocks(i, 1, True), blocks(j, gap - 1, False), k)

    def short(self):
        counts = Counter()
        wide = []
        for i, j in combinations_with_replacement(self.groups, 2):
            for h in range(8):
                pairs = {(a, b) for _, a in self.groups[i] for _, b in self.groups[j]}
                if all(self.covered(a, b, h) for a, b in pairs):
                    counts["disc or zero"] += 1
                elif all(self.narrow(a, b, h) for a, b in pairs):
                    counts["Hurewicz"] += 1
                else:
                    wide.append((i, j, h))
        require(
            counts == {"disc or zero": 20131, "Hurewicz": 303} and len(wide) == 14,
            "short counts",
        )
        print("Short-gap tests", dict(counts), "product", len(wide))
        print("Product cases", sorted(wide))
        peak = tests = 0
        for i, j, h in wide:
            size, count = self.product(i, j, h)
            peak = max(peak, size)
            tests += count
        require((peak, tests) == (158424, 1192), "product counts", peak, tests)
        print(f"OK. Product peak {peak} cells, {tests} coefficient tests.")


def main():
    v = Verification()
    v.verify_residuals()
    check_initial(v)
    geometry = Geometry(v, Residuals(v))
    geometry.long()
    geometry.short()


if __name__ == "__main__":
    main()

"""Finite checks for the first loss in four-row strips, at deficit two.

Python 3.9+, only standard-library and project modules. Run after
check_four_row_even_second.py, check_four_row_boundary.py and
check_four_row_partial_seams.py. The profile offsets here use the
older weights 0, 2, 2 on J, D, E.
"""

from collections import Counter
from functools import lru_cache
from itertools import combinations, permutations

from check_four_row_boundary import keep, losses
from check_four_row_closures import homology
from check_four_row_cyclic_bottom import transfer
from check_four_row_uniform import two_columns
from check_four_row_even_second import (
    BOUND,
    Cell,
    check,
    D_EXCEPTION,
    POTENTIAL,
    WIDTH,
    UPPER,
    Verification,
    below,
    copy,
    exact_sizes,
    eliminate,
    extend,
    profile,
    require,
    verify_future,
)
from check_four_row_partial_seams import ROWS, loss

DISCS = (10, 11)
ENDS = (34, 35)
LIMITS = {w: b - 1 for w, b in BOUND.items()}


def verify_profile():
    """Bounds for the four-set cover of the deficient union."""
    verify_future(LIMITS)
    for w, b in LIMITS.items():
        d = w.count("D")
        p = w.count("P")
        if not p and d:
            require(b <= (-5 if d == 4 else -3), "deletion profile", w, b)
        if d == 2 and p == 1:
            require(b <= -3, "injectivity profile", w, b)
        if d == p == 2 and "DD" not in w:
            require(b <= -3, "independence profile", w, b)


def simultaneous_leaves():
    """Full coverage at both ends is stronger than either single test."""
    cells = two_columns()
    for n in range(2, 7):
        if n > 2:
            cells = transfer(cells)
        if n % 2 == 0:
            p, u = homology(eliminate(keep(cells, lambda m: m != 255), 0))
            q, t = homology(eliminate(keep(cells, lambda m: m == 255), 0))
            k = 3 * n // 2
            require(not u and not t, "both ends, torsion", n)
            require(
                (p.get(k, 0), q.get(k + 1, 0))
                == {2: (6, 5), 4: (18, 16), 6: (98, 96)}[n],
                "both ends",
                n,
            )
    print("Both-end leaf losses in lengths 2, 4, 6 checked.")


def odd_upper(v):
    """Critical deletions at the odd open top, in a selected disc pair."""
    expected = {
        10: [{10: 3}, {24: 5}, {}, {63: 5}, {10: 3}, {24: 5}, {}],
        11: [{11: 3}, {25: 5}, {}, {65: 5}, {11: 3}, {25: 5}, {}],
    }
    for i in DISCS:
        for h in range(7):
            found = {}
            for (s, j) in v.paths(i, h):
                t = 3 + 6 * h - 4 * s
                for mask in range(1, 15):
                    target = 2 * bin(mask).count("1") - 1
                    if (t - target) % 4:
                        continue
                    a = keep(v.states[j], lambda m: not m & mask)
                    if exact_sizes(a).get((t - target) // 4, 0):
                        require(j not in found or found[j] == t, "disc offset", i, j)
                        found[j] = t
            require(found == expected[i][h], "critical deletions", i, h, found)

    def window(i, j, k, seam):
        a, b = v.states[i], v.states[j]
        cells, pos = [], {}
        for p, x in enumerate(a):
            for q, y in enumerate(b):
                if abs(x.size + y.size - k) > 1:
                    continue
                if any(
                    not (x.used & (1 << (r - 1)) or y.used & (1 << (s - 1)))
                    for r, s in seam
                ):
                    pos[p, q] = len(cells)
                    cells.append(Cell(x.size + y.size, 0, {}))
        for (p, q), u in pos.items():
            x, y = a[p], b[q]
            d = cells[u].boundary
            d.update(
                {pos[z, q]: t for z, t in x.boundary.items() if (z, q) in pos}
            )
            d.update(
                {pos[p, z]: (-1) ** x.size * t for z, t in y.boundary.items()
                 if (p, z) in pos}
            )
        check(cells)
        reduced = eliminate(cells, 0)
        require(not any(g.size == k for g in reduced), "odd upper", i, j, seam)

    count = 0
    for i, j, k in [(10, 11, 1), (24, 25, 2), (24, 65, 2), (63, 25, 2), (63, 65, 2)]:
        for size in range(1, 5):
            for u in combinations(ROWS, size):
                for w in permutations(ROWS, size):
                    window(i, j, k, tuple(zip(u, w)))
                    count += 1
    require(count == 1040, "odd upper total")
    print(count, "odd critical deficient-subcomplex windows checked.")


def verify():
    simultaneous_leaves()
    verify_profile()
    v = Verification()
    verify_future(UPPER)
    for i, p in [(0, 0), (2, 4), (10, 2), (11, 2), (34, 1), (35, 1)]:
        require(below(profile(v.states[i], -p), UPPER), "initial deletion profile", i)
    for w, b in UPPER.items():
        if "P" not in w:
            require(b == -min(3, w.count("D")), "upper deletion bound", w)
    print("Six initial profiles and the deletion-weight propagation checked.")

    @lru_cache(None)
    def at(i):
        return losses(v.states[i])

    def top(cells, a):
        require(max(exact_sizes(copy(cells)), default=-1) <= a, "terminal top", a)

    def quiet(cells, a):
        return below(profile(cells, -2 * a - 2), LIMITS)

    def terminal(i, h, d):
        k = (POTENTIAL[i] + 3 * h - d) // 2
        types = Counter()
        for (s, j), m in v.paths(i, h).items():
            top(v.states[j], k - s)
            if at(j)[k - s]:
                types[j, k - s] += m
        return types

    odd_upper(v)
    first = set()
    for i in DISCS:
        for h in (1, 3, 5):
            out = terminal(i, h, 1)
            for j, a in out:
                require(quiet(v.states[j], a), "disc profile", i, h, j)
                first.add((j, a))
            marked = Counter({p: m for p, m in out.items() if p[0] in (24, 25)})
            expect = {(i + 14, 1): 1} if h % 4 == 1 else {}
            require(marked == expect, "marked disc output", i, h)
    require(len(first) == 10, "disc type count")

    for i in ENDS:
        for h in (0, 2):
            out = terminal(i, h, 2)
            loud = {
                (j, a): m for (j, a), m in out.items() if not quiet(v.states[j], a)
            }
            require(loud == {(i if h == 0 else 69 - i, 0): 1}, "short E output", i, h)

    # Pairs of the first disc types with the short second disc outputs.
    # Any zero for all full seams gives zero also on every subset.
    @lru_cache(None)
    def selected(i, rows):
        return restrict(v.states[i], rows)

    def restrict(cells, rows):
        a = copy(cells)
        for g in a:
            g.used = sum(1 << j for j, r in enumerate(rows) if g.used >> (r - 1) & 1)
        return a

    pairs = 0

    def test_unmarked(cells, a, j):
        nonlocal pairs
        top(cells, a)
        for i, b in first:
            if j in (41, 43) and i in (24, 25):
                continue
            for p in permutations(ROWS):
                value = loss(cells, selected(i, p), 15, a + b)
                require(value == 0, "unmarked pair", i, j, p, value)
                pairs += 1

    seen = set()
    for i in DISCS:
        for h in (0, 2, 4, 6):
            out = terminal(i, h, 2)
            marked = Counter({p: m for p, m in out.items() if p[0] in (41, 43)})
            expect = {(2 * i + 21, 1): 1} if h % 4 == 2 else {}
            require(marked == expect, "second disc multiplicity", i, h)
            for j, a in out:
                if (j, a) not in seen and not quiet(v.states[j], a):
                    test_unmarked(v.states[j], a, j)
                seen.add((j, a))

    # First returns from E or D, including the exceptional 7-column branch.
    # Process the residuals until the stable bound is reached. Only even
    # total lengths in the indicated ranges can contribute.
    exceptions = []
    for i in ENDS + DISCS:
        stops, rest = v.branches(i, WIDTH[i])
        v.returns[i] = stops.copy()
        if i in DISCS:
            require(rest[8, D_EXCEPTION[i]] == 1, "extra input", i)
            v.add_disc_return(i)
        same = Counter()
        for (h, s, j), m in v.returns[i].items():
            d = POTENTIAL[j] - 3 * h + 2 * s
            if i in ENDS:
                allowed = [(35 if i == 34 else 34, 2), (0, 0), (10, 1), (11, 1)]
            else:
                allowed = [(i, 2), (0, 1), (0, 0), (10, 1), (11, 1), (34, 2), (35, 2)]
            require((j, d) in allowed, "return", i, h, j, d)
            if d == 2 and (i in ENDS or j in DISCS):
                same[h, s, j] += m
        expected = {(2, 3, 69 - i): 1} if i in ENDS else {(4, 6, i): 1}
        require(same == expected, "unique pure return", i)
        for s, j in rest:
            a = v.states[j]
            width = WIDTH[i]
            if j == D_EXCEPTION.get(i):
                a = v.extra[j]
                width += 1
            for g in range(4):
                h = width + g
                if below(profile(a, 2 * s - 3 * h - 2), LIMITS):
                    break
                if h % 2 == 0 and h >= (4 if i in ENDS else 8):
                    exceptions.append((i, j, h))
                    test_unmarked(a, 3 * h // 2 - s, j)
                a = extend(a)
            else:
                raise AssertionError(("profile delay", i, j))
    require(
        sorted(exceptions) == [(10, 38, 8), (10, 134, 8), (11, 39, 8), (11, 136, 8)],
        "exceptions",
        exceptions,
    )
    print("Profiles, pure returns and the four exceptional 8-column outputs checked.")
    print(pairs, "unmarked ordered tests, including residuals.")

    # The two diagonal entries also enter the highest unit poles at d >= 3.
    for i, j, positive in [
        (24, 41, ("1324", "3124")),
        (24, 43, ("2431", "4231")),
        (25, 41, ("4213", "4231")),
        (25, 43, ("1324", "1342")),
    ]:
        count = 0
        for size in range(1, 5):
            for u in combinations(ROWS, size):
                for w in permutations(ROWS, size):
                    q = loss(selected(i, u), selected(j, w), (1 << size) - 1, 2)
                    want = int("".join(map(str, w)) in positive)
                    require(q == want, "marked signs", i, j, u, w, q)
                    count += 1
        require(count == 208, "all seams")
        print("Ordered pair", (i, j), "all 208 partial matchings checked.")


if __name__ == "__main__":
    verify()

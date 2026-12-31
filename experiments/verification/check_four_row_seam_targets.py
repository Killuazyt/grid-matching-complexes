"""Near-top ranks after any partial closure of a four-row strip.

Python 3.9+, standard-library and project modules. Run after the four-row
pair, even-second and first-loss checks. All 208 nonempty partial seams
are tested individually by integral cancellations.
"""

from collections import Counter
from functools import lru_cache
from itertools import combinations, permutations

from check_four_row_boundary import keep
from check_four_row_even_second import (
    BOUND,
    D_EXCEPTION,
    LENGTH,
    ROOTS,
    SIZE,
    WIDTH,
    Cell,
    Verification,
    below,
    check,
    copy,
    eliminate,
    exact_sizes,
    extend,
    profile,
    require,
    verify_future,
)
from check_four_row_odd_second_spheres import matrix_rank

from check_four_row_partial_seams import ROWS, representative

WEIGHT = {0: 0, 10: 2, 11: 2, 34: 1, 35: 1}
STRICT = {w: b - 1 for w, b in BOUND.items()}
BITS = (1, 2, 4, 8)
TRIPLES = tuple(15 ^ i for i in BITS)
# On the left is t modulo four. The two indices on the right are
# respectively the numbers of deletions and pendant edges.
WEAK = {
    0: {(0, 0): 0, (1, 0): -1, (2, 0): -1, (3, 0): -3, (4, 0): -3, (1, 1): -1},
    2: {(0, 0): 0, (1, 0): 0, (2, 0): -2, (3, 0): -2, (4, 0): -4, (2, 1): -2},
}
ORDINARY = (0, 1, 2, 3)
# State indices of the marked terms, with the two input signs in each row.
DISC = (
    ((10,), (11,)),
    ((24,), (25,)),
    ((41,), (43,)),
    ((19, 63), (21, 65)),
)
INTERVAL = (((34,), (35,)), ((55,), (56,)))


def test_bounds():
    verify_future(BOUND)
    verify_future(STRICT)
    pairs = set()
    for w, b in BOUND.items():
        d, p = w.count("D"), w.count("P")
        for table in WEAK.values():
            if (d, p) in table:
                require(b <= table[d, p], "weak comparison", w)
        if not p:
            require(b <= (-1, -2, -2, -3, -4)[d], "deletions", w)
            if d == 2 and b == -2:
                pairs.add(tuple(i + 1 for i, a in enumerate(w) if a == "D"))
        if (d, p) in ((1, 2), (3, 1)):
            require(b <= -d, "independence or restoration", w)
        if d == p == 2 and "DD" not in w:
            require(b <= -2, "nonconsecutive pair", w)
    require(pairs == {(1, 2), (1, 4), (3, 4)}, "pair graph", pairs)


def joint_rank(a, masks, k):
    """The H_k rank of the sum of restoration maps, over every field.

    Use the cone, with a tag separating its shifted source from all
    targets. After within-tag unit cancellations only the induced map
    remains. The final two-term computation also uses only units.
    """
    cells = []
    source = {}
    for q, m in enumerate((15,) + tuple(masks)):
        chosen = [i for i, g in enumerate(a) if not g.used & m]
        ids = {i: len(cells) + j for j, i in enumerate(chosen)}
        if not q:
            source = ids
        for i in chosen:
            x = a[i]
            d = {ids[j]: z if q else -z for j, z in x.boundary.items()}
            cells.append(Cell(x.size + int(not q), int(not q), d))
            if q and i in source:
                cells[source[i]].boundary[ids[i]] = 1
    check(cells)
    reduced = eliminate(cells, 1)
    require(
        all(x.used != reduced[j].used for x in reduced for j in x.boundary),
        "internal differential",
    )
    return matrix_rank([x.boundary for x in reduced if x.used and x.size == k + 1])


def avoid(a, m):
    return exact_sizes(keep(a, lambda label: not (label & m)))


def discard(a, t):
    """Ordinary-end test, with exponent t-4k at unshifted size k."""
    for m in range(15):
        e = t - 2 * SIZE[m]
        if e % 4 == 0 and avoid(a, m).get(e // 4):
            return False
    sizes = avoid(a, 15)
    if t % 4 == 0:
        k = (t - 8) // 4
        return not sizes.get(k) or all(
            joint_rank(a, (m,), k) == sizes[k] for m in TRIPLES
        )
    k = (t - 10) // 4
    return not sizes.get(k + 1) and (
        not sizes.get(k) or joint_rank(a, TRIPLES, k) == sizes[k]
    )


def weak(a, t):
    for w, b in profile(a, -(t // 2)).items():
        c = WEAK[t % 4].get((w.count("D"), w.count("P")))
        if c is not None and b > c:
            return False
    if t % 4 == 0:
        k = (t - 8) // 4
        n = avoid(a, 15).get(k)
        if n and joint_rank(a, TRIPLES, k) != n:
            return False
    return True


def returns(v):
    """Check all five decompositions, including the separate disc kernel."""
    delays = Counter()
    for i in ROOTS:
        stops, rest = v.branches(i, WIDTH[i])
        v.returns[i] = stops.copy()
        if i in D_EXCEPTION:
            require(rest[8, D_EXCEPTION[i]] == 1, "extra input", i)
            v.add_disc_return(i)
        zero = Counter()
        for (h, s, j), m in v.returns[i].items():
            cost = 2 * (WEIGHT[i] - WEIGHT[j]) + 6 * h - 4 * s
            require(cost >= 0, "negative cost", i, j)
            if cost == 0:
                zero[h, s, j] += m
            if i in D_EXCEPTION and (h, s, j) != (4, 6, i):
                # Starting with weight one on the chosen disc.
                require(cost >= 2, "disc cost", i)
        if i == 0:
            wanted = {(2, 3, 0): 1, (4, 6, 0): 1}
            for j in D_EXCEPTION:
                wanted[4, 5, j] = 5
                wanted[6, 8, j] = 4
        elif i in D_EXCEPTION:
            wanted = {(4, 6, i): 1}
        else:
            wanted = {
                (2, 3, 69 - i): 1,
                (1, 1, i - 24): 1,
                (3, 4, 10): 1,
                (3, 4, 11): 1,
            }
        require(zero == wanted, "zero-cost returns", i, zero)
        for s, j in rest:
            width = WIDTH[i]
            a = v.states[j]
            if j == D_EXCEPTION.get(i):
                width += 1
                a = v.extra[j]
            for g in range(4):
                h = width + g
                t = 2 * WEIGHT[i] + 6 * h - 4 * s
                pr = profile(a, -(t // 2))
                # B-1 also implies B after lowering the disc weight by one.
                if below(pr, BOUND if i in (34, 35) else STRICT):
                    delays[i] = max(delays[i], g)
                    break
                if h >= LENGTH[i]:
                    if i in (34, 35):
                        raise AssertionError(("interval residual", i, j, h))
                    require(discard(a, t), "ordinary residual", i, j, h)
                    if i in D_EXCEPTION:
                        require(weak(a, t - 2), "disc residual", i, j, h)
                a = extend(a)
            else:
                raise AssertionError(("delay exceeds three", i, j))
    for i in D_EXCEPTION:
        require(below(profile(v.states[i], -2), BOUND), "disc bound", i)
    for i in ROOTS:
        require(below(profile(v.states[i], -WEIGHT[i] - 1), BOUND), "cost two", i)
    print("Returns and residuals checked. Maximum additional lengths", dict(delays))


def initial(v):
    """Find candidate types and verify the marked multiplicities."""
    plain, discs, intervals = set(), set(), set()
    disc_marks = {j for row in DISC for sign in row for j in sign}

    @lru_cache(None)
    def missed(j, t):
        return discard(v.states[j], t)

    @lru_cache(None)
    def mild(j, t):
        return weak(v.states[j], t)

    for i in ROOTS:
        for h in range(LENGTH[i]):
            marked = Counter()
            special = Counter()
            for (s, j), m in v.paths(i, h).items():
                t = 2 * WEIGHT[i] + 6 * h - 4 * s
                if i in (34, 35):
                    if not below(profile(v.states[j], -(t // 2)), BOUND):
                        require(mild(j, t), "interval weak", j, t)
                        intervals.add((j, t))
                        special[j, t] += m
                    continue
                if not missed(j, t):
                    plain.add((j, t))
                    if j in ORDINARY:
                        marked[j, t] += m
                if i in D_EXCEPTION and not mild(j, t - 2):
                    discs.add((j, t - 1))
                    if j in disc_marks:
                        special[j, t - 1] += m
            if i == 0:
                f = (0, 1, 1, 2, 3, 5)
                want = {(h % 2, 6 * (h % 2)): f[h // 2 + 1]}
                if h >= 2:
                    want[2 + h % 2, 8 - 2 * (h % 2)] = f[h // 2]
                require(marked == want, "ordinary marks", h)
            elif i in D_EXCEPTION:
                require(not marked, "disc at ordinary marks", h)
                t = (3, 5, 7, 5)[h % 4]
                want = {(j, t): 1 for j in DISC[h % 4][i - 10]}
                require(special == want, "disc marks", i, h, special)
            else:
                sign = (i - 34 + h // 2) % 2
                want = {(INTERVAL[h % 2][sign][0], 2 + 6 * (h % 2)): 1}
                require(special == want, "interval marks", i, h)
    require((len(plain), len(discs), len(intervals)) == (29, 25, 4), "counts")
    return plain, discs, intervals


def window(a, b, full, k):
    """The three-size window of Q_S, retaining fully covered seam rows."""
    cells = []
    pos = {}
    for p, x in enumerate(a):
        for q, y in enumerate(b):
            d = x.size + y.size
            if abs(d - k) <= 1 and x.used | y.used == full:
                pos[p, q] = len(cells)
                cells.append(Cell(d, 0, {}))
    for (p, q), j in pos.items():
        x, y = a[p], b[q]
        d = cells[j].boundary
        d.update({pos[r, q]: c for r, c in x.boundary.items() if (r, q) in pos})
        d.update(
            {
                pos[p, r]: (-1) ** x.size * c
                for r, c in y.boundary.items()
                if (p, r) in pos
            }
        )
    check(cells)
    reduced = eliminate(cells, 0)
    require(not any(x.boundary for x in reduced), "residual differential")
    return sum(g.size == k for g in reduced)


def signature(plain, discs, intervals):
    """Compress the three tables to abc and four pairs of traces."""
    ordinary = {(0, 0), (1, 1), (1, 3), (3, 1), (2, 2)}
    require(plain.keys() <= ordinary, "ordinary extra", plain)
    require(plain[0, 0] == 1 and plain[1, 3] == plain[3, 1], "ordinary entries")
    abc = (plain[1, 1], plain[1, 3], plain[2, 2])

    def traces(family, result, amount):
        out = [0, 0]
        for a, row in enumerate(family):
            b = amount - a
            if not 0 <= b < len(family):
                continue
            for p, left in enumerate(row):
                for q, right in enumerate(family[b]):
                    for i in left:
                        for j in right:
                            out[p ^ q] += result.pop((i, j), 0)
        return tuple(out)

    w1, w3 = (traces(DISC, discs, m) for m in (1, 3))
    v0, v1 = (traces(INTERVAL, intervals, m) for m in (0, 2))
    require(not discs and not intervals, "unmarked terms", discs, intervals)
    return abc, w1, w3, v0, v1


# A row lists abc, w1, w3, v0 and v1, followed by all representatives
# of that row. Each two-digit field gives the diagonal and off-diagonal
# traces in that order. The zero row is included for exhaustiveness.
TABLE = """
000 00 00 00 00 1-1 1-2 2-2 13-13 13-14 12-23 13-23 13-24 14-23 23-23 123-234
000 00 02 10 00 12-12 12-21 123-123 123-124 123-213 123-214
000 01 10 00 00 12-13 123-231
000 11 00 00 00 12-14 123-143
100 00 00 00 00 14-14
000 10 01 00 00 12-24
100 00 02 10 00 124-124 134-143
000 02 20 00 00 123-132
100 01 10 00 00 123-134
000 12 10 00 00 124-132
200 02 20 00 00 124-134
000 22 00 00 00 124-142
100 12 10 00 00 124-143
100 11 11 00 00 123-241
111 00 08 20 02 1234-1234 1234-1243
300 04 40 00 00 1234-1324
200 13 20 00 00 1234-1342
100 22 00 00 00 1234-1432
112 00 08 20 02 1234-2143
301 22 22 00 00 1234-2413
"""


def expected():
    table = {}
    for line in TABLE.strip().splitlines():
        items = line.split()
        abc, *p = [tuple(map(int, s)) for s in items[:5]]
        for label in items[5:]:
            u, w = label.split("-")
            seam = tuple(zip(map(int, u), map(int, w)))
            require(seam == representative(seam), "representative", label)
            for flip_left in (False, True):
                for flip_right in (False, True):
                    for exchange in (False, True):
                        edges = [
                            (5 - a if flip_left else a, 5 - b if flip_right else b)
                            for a, b in seam
                        ]
                        if exchange:
                            edges = [(b, a) for a, b in edges]
                        key = tuple(sorted(edges))
                        data = (abc,) + tuple(
                            y[::-1] if flip_left != flip_right else y for y in p
                        )
                        require(table.setdefault(key, data) == data, "ambiguity", label)
    require(len(table) == 208, "coverage")
    return table


def verify():
    test_bounds()
    v = Verification()
    returns(v)
    types = initial(v)
    table = expected()

    @lru_cache(None)
    def selected(i, rows):
        a = copy(v.states[i])
        for x in a:
            x.used = sum(1 << j for j, r in enumerate(rows) if x.used >> (r - 1) & 1)
        return a

    candidates = []
    for family in types:
        require(len(family) == len({i for i, _ in family}), "ambiguous type")
        pairs = [
            (i, j, (s + t) // 4)
            for i, s in sorted(family)
            for j, t in sorted(family)
            if not (s + t) % 4
        ]
        candidates.append(pairs)
    counts = [len(pairs) for pairs in candidates]
    require(counts == [445, 312, 8], "pair counts", counts)
    print(
        "Candidate types", [len(a) for a in types], "ordered pairs", counts, flush=True
    )

    for size in range(1, 5):
        total = 0
        for left in combinations(ROWS, size):
            for right in permutations(ROWS, size):
                seam = tuple(zip(left, right))
                data = []
                for pairs in candidates:
                    result = Counter()
                    for i, j, k in pairs:
                        value = window(
                            selected(i, left), selected(j, right), (1 << size) - 1, k
                        )
                        if value:
                            result[i, j] = value
                    data.append(result)
                answer = signature(*data)
                require(answer == table[seam], "seam", seam, answer, table[seam])
                total += 1
        print(size, "edges", total, "seams", total * sum(counts), "windows", flush=True)
    print(len(table) * sum(counts), "integral windows checked in total.")


if __name__ == "__main__":
    verify()

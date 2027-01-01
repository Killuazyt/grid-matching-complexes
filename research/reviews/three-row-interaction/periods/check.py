"""Independent checks of period cuts, ordered lists and the two counts.
Run with Python 3.9+ and assertions enabled. Uses no project modules.
"""

from itertools import product
from collections import Counter
from random import Random

stats = Counter()


def test_lists():
    # Sizes after disk cancellation, calculated from the index ranges.
    for k in range(30):
        p, r = (2 * k + 1) // 3, k % 3
        l = int(r == 1)
        w, w0, h, g, t = p + 1 - l, p + 1, p + int(r == 2), p + 1, p + 1 - l
        A = [
            (w, 0),
            (w, 0),
            (w0, 0),
            (0, 0),
            (w, 0),
            (w, h),
            (w0, g),
            (0, g + int(r == 2)),
        ]
        B = [
            (w, 0),
            (0, 0),
            (w, h),
            (0, h + 1),
            (w, t),
            (0, p + 1),
            (0, t + int(r != 0)),
            (0, p + 1 + int(r == 2)),
        ]
        z = (2 * k + 2) // 3
        # z=0 short lists are empty. Use a positive segment to test supports.
        for family, lists in [("A", A), ("B", B)]:
            assert all(v in (0, z, z + 1) for pair in lists for v in pair)
            if z == 0:
                continue
            present = {
                (m, j): n - z
                for m, pair in enumerate(lists)
                for j, n in enumerate(pair)
                if n
            }
            # Include every one-bit move preserving old degree and every old
            # boundary as possible, even if a particular coefficient vanishes.
            rows = {}
            for key in present:
                m, j = key
                possible = {key, (m, j - 1)} | {(m | bit, j) for bit in (1, 2, 4)}
                rows[key] = possible & present.keys()
            long = {key for key in present if present[key]}
            short = set(present) - long
            if r == 0:
                left = {
                    key
                    for key in long
                    if (key[0] == 5 if family == "A" else key[1] == 0)
                }
                right = long - left
                cross = {key for key in long if rows[key] & left and rows[key] & right}
                expected = {(1, 0), (4, 0)} if family == "A" else {(4, 1)}
                assert cross == expected
            elif family == "A" and r == 1:
                blocks = [{0, 4}, {5}, {2, 6}, {7}]
                assert sum(map(len, blocks)) == len(set.union(*blocks))
                pairs = {
                    (m, n)
                    for key in short
                    for m, _ in [key]
                    for n, _ in rows[key] & long
                }
                assert pairs == {(0, 2), (4, 6), (5, 7)}
            else:
                omit = {0, 4} if family == "A" else {0}
                assert all(sum(m == mask for m, j in short) == 1 for mask in omit)
                left = {1, 5} if family == "A" else {2}
                right = {m for m, j in short} - left - omit
                supports = [
                    {v for key in short if key[0] in side for v in rows[key] & short}
                    for side in (left, right)
                ]
                assert not (supports[0] & supports[1])
            stats["A/B partitions"] += 1


def test_word():
    # Row names are 0,1,2. A single position is recorded by an even type,
    # a double position by an odd type in the six-node cyclic order.
    for k in range(1, 500):
        old = [(k + 1 + i) % 3 for i in range(k)]
        singles = []
        for row in range(3):
            for pos, val in enumerate(old):
                if val != row and (not pos or old[pos - 1] == row):
                    singles.append((pos, row))
        assert len(singles) == k + 1
        node = [2 * ((old[0] + 1) % 3)]
        for val in old:
            node.extend([2 * ((val + 1) % 3) + 1, 2 * ((val + 2) % 3)])
        assert sorted(v // 2 for v in node[::2]) == sorted(row for _, row in singles)
        node = [(node[0] - 1) % 6] + node + [(node[-1] + 1) % 6]
        assert all((x + 1) % 6 == y for x, y in zip(node, node[1:]))
        c = Counter(node)
        assert sum(c[v] for v in (0, 2, 4)) == k + 1
        assert sum(c[v] for v in (1, 3, 5)) == k + 2
        for v in range(6):
            d = (v - node[0]) % 6
            assert c[v] - 1 == (2 * k + 2 - d) // 6
            assert c[v] == ((2 * k + 8 - d) // 6)
            if c[v]:
                assert node.index(v) == d
                assert node[::-1].index(v) == (len(node) - 1 - d) % 6
            stats["end fragments"] += 1


def test_graph():
    # Count contributions over one internal matching. A label is one of the
    # seven nonempty sets of eligible rows at an exterior vertex.
    for cells in product(range(5), repeat=7):

        def n(mask):
            return sum(c for i, c in enumerate(cells, 1) if i & mask == mask)

        a, b, c = sizes = [n(m) for m in (1, 2, 4)]
        ab, ac, bc = [n(m) for m in (3, 5, 6)]
        t = cells[-1]
        S = sum(sizes)
        P = D = 0
        for i, j, q in ((a, b, ab), (a, c, ac), (b, c, bc)):
            d = i * j - q
            pi = 0 if j == 0 else i - (q if j == 1 else 0)
            pj = 0 if i == 0 else j - (q if i == 1 else 0)
            assert pi + pj <= d + 2
            D += d
            P += pi + pj
        T = a * b * c - a * bc - b * ac - c * ab + 2 * t
        F = t * (t - 1)
        M = 1 + S + D + T
        assert 7 * P + 5 * (D - F) <= 8 * M and T >= 0
        slack = 8 * M - 7 * P - 5 * (D - F)
        if slack <= 6:
            if slack == 0:
                assert sum(cells) == t == 2 and (M, P, D - F) == (13, 12, 4)
            else:
                assert (
                    slack == 4
                    and sum(cells) == 2
                    and t == 1
                    and sorted(sizes) == [1, 2, 2]
                )
                assert (M, P, D - F) == (10, 8, 4)
            stats["local profiles with slack " + str(slack)] += 1
        stats["local profiles"] += 1


def finite_group(moduli):
    elt = list(product(*(range(n) for n in moduli)))
    at = {a: i for i, a in enumerate(elt)}
    add = [
        [at[tuple((x + y) % n for x, y, n in zip(a, b, moduli))] for b in elt]
        for a in elt
    ]
    return elt, add


def test_relations(moduli, p):
    elt, add = finite_group(moduli)
    A = set(range(len(elt)))
    product_A = set(product(A, repeat=2))
    zero = frozenset({(0, 0)})
    todo, seen = [zero], {zero}

    def d(H, K):
        pH = set()
        for x in H:
            y = 0
            for _ in range(p):
                y = add[x][y]
            pH.add(y)
        base = len({add[x][y] for x in K for y in pH})
        rank = 0
        while base < len(H):
            base *= p
            rank += 1
        assert base == len(H)
        return rank

    def reach(B):
        x = {0}
        while True:
            y = {b for a, b in B if a in x}
            if y == x:
                return x
            x = y

    while todo:
        B = todo.pop()
        # Visit one representative of each coset of B at most once.
        outside = product_A - B
        while outside:
            u, v = outside.pop()
            x, y = u, v
            larger = set(B)
            while (x, y) not in B:
                shift = {(add[x][a], add[y][b]) for a, b in B}
                outside -= shift
                larger |= shift
                x, y = add[x][u], add[y][v]
            larger = frozenset(larger)
            if larger not in seen:
                todo.append(larger)
                seen.add(larger)
        H = reach(B) & reach({(b, a) for a, b in B})
        BH = {(a, b) for a, b in B if a in H and b in H}
        W = {x for x, y in B if (y, x) in B}
        R = [{0}]
        while R[-1] != H or len(R) < 3:
            R.append({b for a, b in BH if a in R[-1]})
            assert len(R) <= len(A) + 3
        first = R.index(H)
        for h, sub in enumerate(R):
            assert first <= h + d(H, sub)
        assert d(H, R[2]) <= d(A, W)
        stats["relations on " + str(moduli)] += 1


def test_kernel_paths():
    # Arbitrary fixed homomorphisms at the six incidences over Z/2 x Z/4.
    # Each path is counted by a transfer calculation on *individual* steps.
    elt, add = finite_group((2, 4))
    A = list(range(len(elt)))
    rng = Random(1119)

    def hom():
        a = rng.choice([x for x in A if add[x][x] == 0])
        b = rng.choice(A)
        return [
            add[a if x else 0][[0, b, add[b][b], add[b][add[b][b]]][y]] for x, y in elt
        ]

    def compose(R, S):
        return [set().union(*(S[j] for j in outputs)) for outputs in R]

    def length(n):
        assert n > 0 and n & (n - 1) == 0
        return n.bit_length() - 1

    for _ in range(400):
        steps = []
        for i in range(6):
            f = hom()
            if i % 2:
                steps.append([{y} for y in f])
            else:
                steps.append([{j for j, y in enumerate(f) if y == x} for x in A])
        cut_depth = []
        for i in range(6):
            B = [{x} for x in A]
            for j in range(6):
                B = compose(B, steps[(i + j) % 6])
            R = [{x} for x in A]
            orbit = []
            for _ in range(9):
                orbit.append(R[0])
                R = compose(R, B)
            rev = [{j for j, row in enumerate(B) if x in row} for x in A]
            Y = [{x} for x in A]
            for _ in range(8):
                Y = compose(Y, rev)
            H = orbit[-1] & Y[0]
            cut_depth.append(next(j for j, row in enumerate(orbit) if H <= row))
        for start in (1, 3, 5):
            h = []
            vector = [1] + [0] * (len(A) - 1)
            for j in range(60):
                Q = steps[(start + j) % 6]
                out = [0] * len(A)
                for x, n in enumerate(vector):
                    for y in Q[x]:
                        out[y] += n
                vector = out
                if j % 2:
                    h.append(length(vector[0]))
            for k in range(1, len(h) - 6):
                for i, depth in enumerate(cut_depth):
                    n = (2 * k + 2 - ((i - start) % 6)) // 6
                    if n >= depth:
                        assert h[k] + h[k + 6] == 2 * h[k + 3]
                        stats["individual cut tests"] += 1
    # In these checks odd types are doubles and even types are singles.


def test_rounding():
    exceptional = []
    for n, m in product(range(3), range(2)):
        M, k = 13 * n + 10 * m, 6 * n + 4 * m - 1
        if 19 * k >= 8 * M and 4 * n + 4 * m >= k - 4:
            exceptional.append((M, k))
    assert exceptional == [(26, 11)]
    for M in range(1, 100001):
        sAB = (M + 1) // 4
        failAB = (3 * sAB - 3) // 2
        failC = max(
            3 * ((2 * M + 2) // 13) - 2,
            3 * (2 * M // 13) - 1,
            3 * ((2 * M + 7) // 13) - 3,
        )
        Kf = max(1, 6 * M // 13)
        Kp = 3 * ((8 * M + 30) // 57) + 2
        Kc = (8 * M + 6) // 19 + 1
        assert max(failAB, failC) < Kf
        Ks = (8 * M + 18) // 19
        assert failAB < Ks <= Kc <= Kp
        assert 19 * Kc - 6 > 8 * M
        assert 19 * (Ks - 1) < 8 * M <= 19 * Ks
        K0 = max(1, (M - 1) // 2)
        # Joint worst case over all A/B and C thresholds.
        assert min(Kf, Kc, K0) >= 1
        stats["rounding"] += 1


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without optimization to enable checks")
    assert __debug__
    test_lists()
    test_word()
    test_graph()
    test_rounding()
    test_kernel_paths()
    for moduli in [(2, 4), (2, 8), (4, 4), (2, 2, 4)]:
        test_relations(moduli, 2)
    for key, value in stats.items():
        print(key, value)

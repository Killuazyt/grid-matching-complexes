"""Self-contained arithmetic checks for the cyclic and valley arguments.

Run with Python 3.9+ and assertions on.  Presentations use signed integer
coefficients throughout.  The length routine takes an integral lattice index,
independently for each coefficient level.  There is no path computation.
"""

from itertools import product
from random import Random
from collections import Counter


def combine(x, c, y, d):
    """Return c*x+d*y on sparse integer vectors."""
    z = {i: c * t for i, t in x.items() if c * t}
    for i, t in y.items():
        n = z.get(i, 0) + d * t
        if n:
            z[i] = n
        else:
            z.pop(i, None)
    return z


def bezout(a, b):
    """Return coefficients of the positive gcd, allowing b < 0."""
    m, n = 1, 0
    r, s = 0, 1
    while b:
        q, t = divmod(a, b)
        a, b = b, t
        m, n = n, m - q * n
        r, s = s, r - q * s
    if a < 0:
        return -a, -m, -r
    return a, m, r


def index(p, moduli, vectors):
    """Log-p index of columns together with the diagonal in a free lattice.

    Keep a triangular basis for the current lattice.  On inserting a vector,
    transform it and each collided column by integer determinant-one pairs.
    The absolute product of the final pivots equals the lattice index.
    """
    basis = [{i: d} for i, d in enumerate(moduli)]
    for x in vectors:
        while x:
            i = min(x)
            y = basis[i]
            a, b = y[i], x[i]
            if b % a == 0:
                x = combine(x, 1, y, -(b // a))
            else:
                g, u, v = bezout(a, b)
                basis[i] = combine(y, u, x, v)
                x = combine(y, -(b // g), x, a // g)
                assert basis[i][i] == g
            assert i not in x
    result = 0
    for i, row in enumerate(basis):
        d = row[i]
        while d > 1 and d % p == 0:
            result += 1
            d //= p
        assert d == 1
    return result


class Presentation:
    def __init__(self, p, delay=0):
        self.p, self.delay, self.orders, self.edges, self.shifts = p, delay, [], [], 0

    def state(self, order, multiple=1):
        i = len(self.orders)
        self.orders.append(order + self.delay)
        return {i: multiple}

    def shift(self):
        self.shifts += 1
        return self.shifts - 1

    def edge(self, x, y, shift=None, magnitude=0):
        self.edges.append((x, y, shift, magnitude))

    def degree(self, m):
        # An unshifted row is (state, power of v), and a shifted row is
        # (shift, power of v) with total coefficient degree m-1.
        n = len(self.orders) * (m + 1)
        scale = self.p**self.delay
        result = []
        for x, y, shift, coeff in reversed(self.edges):
            for i in range(m):
                w = {h * (m + 1) + i: scale * t for h, t in x.items()}
                w.update({h * (m + 1) + i + 1: -scale * t for h, t in y.items()})
                if shift is not None:
                    w[n + shift * m + i] = scale * coeff
                result.append(w)
        return result

    def test(self, profiles):
        # A putative extra onset must be at most the number of rows in degree
        # zero. Also check one further second difference and the exponent.
        bound = len(self.orders) + 1
        E = len(profiles)
        lengths = [[] for _ in range(E + 1)]
        for m in range(bound + 2):
            vectors = self.degree(m)
            for j, f in enumerate(lengths, start=1):
                d = [self.p ** min(j, t) for t in self.orders for _ in range(m + 1)]
                d += [self.p**j] * (m * self.shifts)
                f.append(index(self.p, d, vectors))
        for f, wanted in zip(lengths, profiles + [profiles[-1]]):
            expected = Counter(wanted)
            for m in range(1, bound + 1):
                assert f[m - 1] + f[m + 1] - 2 * f[m] == expected[m], (f, m, expected)
        assert lengths[-2] == lengths[-1]
        prev = lengths[E - 2] if E > 1 else [0, 0]
        assert any(x > y for x, y in zip(lengths[E - 1][:2], prev[:2]))
        check_bounds(self, lengths)
        return lengths


def valley(p, a, S, r, k, rng):
    P = Presentation(p, a - 1)
    t = S - k
    parts = [min(r, t - i) for i in range(0, t, r)]
    g = max(0, len(parts) - k - 1)
    if not k:
        # Terminal shares a shifted row with the first split.
        B = [P.state(2) for _ in range(S)]
        for i in range(S):
            P.edge(B[i - 1] if i else {}, B[i])
        shifts = [P.shift() for _ in range(g)]
        for h, z in enumerate(shifts, 1):
            P.edge({h * r - 1: p}, {}, z, p**2)
        P.edge(B[-1], {}, shifts[0], p)
    else:
        # Distribute gaps at random among string boundaries, with all spare
        # inactive sites adjacent to a gap. Randomize the two special sites.
        gaps = [0] * len(parts)
        for i in rng.sample(range(len(parts)), min(k + 1, len(parts))):
            gaps[i] = 1
        if k + 1 > len(parts):
            gaps[rng.randrange(len(parts))] += k + 1 - len(parts)
        deck = ["first", "last"] + ["both"] * (k - 1)
        rng.shuffle(deck)
        sites = []
        splits = []
        for amount, gap in zip(parts, gaps):
            sites += [P.state(2) for _ in range(amount)]
            if not gap:
                splits.append(sites[-1])
            for _ in range(gap):
                tag = deck.pop()
                w = {}
                if tag != "first":
                    w.update(P.state(1))
                if tag != "last":
                    w.update(P.state(3, p))
                sites.append(w)
        assert not deck and len(sites) == S + 1
        for i in range(S + 1):
            P.edge(sites[i - 1], sites[i])
        for x in splits:
            P.edge({i: p * n for i, n in x.items()}, {}, P.shift(), p**2)
    assert (len(P.orders), P.shifts, len(P.edges)) == (S + k, g, S + 1 + g)
    return P.test([[]] * (a - 1) + [[S], parts, [S]])


def moving(s):
    """A queue of labelled sites, with oldest entries removed first."""
    K = max(s) + 1
    tail, active = 0, []
    masks = []
    for h in s:
        if h < len(active):
            del active[: len(active) - h]
        while len(active) < h:
            active.append(tail)
            tail = (tail + 1) % K
        masks.append(sum(1 << i for i in active))
    return masks


def history(K, masks):
    before, base = 0, 0
    d = [[0] for _ in range(K)]
    for active in masks:
        base += before > bin(active).count("1")
        for i in range(K):
            d[i].append(base + ((active >> i) & 1))
        before = bin(active).count("1")
    return d


def cyclic(p, s):
    E = max(i for i, (x, y) in enumerate(zip((0,) + s, s), 1) if x != y)
    K = 1 + max(s)
    P = Presentation(p)
    sites = []
    for row in history(K, moving(s)):
        site = {}
        for j in range(1, len(row)):
            if row[j] > row[j - 1] and (j + 1 == len(row) or row[j + 1] == row[j]):
                site.update(P.state(j, p ** (j - row[j])))
        sites.append(site)
    for i in range(K):
        P.edge(sites[i], sites[(i + 1) % K])
    P.test([[h] if h else [] for h in s[:E]])


def brute(K, T):
    """Enumerate labelled nested schedules, including disconnected sets."""
    all_sites = (1 << K) - 1
    masks = range(all_sites)
    sizes = [bin(mask).count("1") for mask in range(all_sites + 1)]
    neighbors = [[v for v in masks if u & v in (u, v)] for u in masks]
    minima = {}
    count = 0

    def visit(schedule, u, previous, total):
        nonlocal count
        if len(schedule) == T:
            if max(schedule) == K - 1:
                minima[schedule] = min(total, minima.get(schedule, total))
                count += 1
            return
        for v in neighbors[u]:
            gain = (v ^ u) if sizes[v] >= sizes[u] else (all_sites ^ (u ^ v))
            visit(schedule + (sizes[v],), v, gain, total + sizes[gain & ~previous])

    visit((), 0, 0, 0)
    assert len(minima) == K**T - (K - 1) ** T
    for s, optimal in minima.items():
        rows = history(K, moving(s))
        cost = sum(
            one > zero and one == two
            for d in rows
            for zero, one, two in zip(d, d[1:], d[2:] + [d[-1]])
        )
        assert cost == optimal, (s, optimal, cost)
    return count, len(minima)


def check_bounds(P, lengths):
    """Audit finite and infinite intervals directly against integer indices."""
    E = len(lengths) - 1
    size = len(lengths[0])
    f = [[0] * size] + lengths
    layer = [f[0]] + [[u - v for u, v in zip(x, y)] for x, y in zip(f[1:], f)]
    alpha = [row[-1] - row[-2] for row in layer]
    assert all(x >= y >= 0 for x, y in zip(alpha[1:], alpha[2:]))
    strings = []
    for row in f:
        mu = [x - 2 * y + z for x, y, z in zip(row, row[1:], row[2:])]
        assert min(mu) >= 0
        strings.append(
            [h for h, multiplicity in enumerate(mu, 1) for _ in range(multiplicity)]
        )
    B = list(map(sum, strings))
    r = list(map(len, strings))
    s = [max(w, default=0) for w in strings]
    if s[E]:
        assert len(P.edges) - P.shifts >= s[E] + 1
    starts = [j for j in range(1, E + 1) if B[j] and not B[j - 1]]
    later = 0
    for a in reversed(starts):
        z = next((j for j in range(a, E) if not B[j + 1]), None)
        for m in range(s[a]):
            needed, top = 0, 0
            for value in s[a : E + 1] + [0]:
                if value > m:
                    top = max(top, value - m)
                else:
                    needed, top = needed + top, 0
            capacity = (m + 1) * sum(t >= a for t in P.orders) + m * P.shifts
            cost = m * (B[a] + r[a]) - sum(max(m - h, 0) for h in strings[a])
            assert needed <= layer[a][m] <= capacity - cost
        if z is None:
            for j in range(a, E + 1):
                assert B[j] <= sum(max(0, min(n, j) - a + 1) for n in P.orders)
            continue
        tail = sum(n > z for n in P.orders)
        assert P.shifts + tail >= r[z] + alpha[z + 1] >= r[z] + later
        eta = 0
        for j in range(a, z + 1):

            def weight(n):
                return max(0, min(n - a + 1, j - a + 1, z + 1 - n, z + 1 - j))

            assert B[j] <= sum(weight(n) for n in P.orders)
            tau = min(j - a + 1, z + 1 - j)
            eta = max(eta, (r[j] + tau - 1) // tau)
            assert B[j] + r[j] <= tau * len(P.edges)
            for m in range(size):
                k = sum(max(m - h, 0) for h in strings[j])
                assert k <= sum(
                    weight(n) * (layer[n][m] - layer[n + 1][m]) for n in range(a, z + 1)
                )
                if j == z:
                    assert k + layer[z + 1][m] <= (m + 1) * tail + m * P.shifts
            assert r[j] <= sum(
                weight(n) * (alpha[n] - alpha[n + 1]) for n in range(a, z + 1)
            )
        assert eta <= alpha[a] - alpha[z + 1]
        later += eta


def intervals(p, runs, guards, rng):
    """Shuffle assignments while preserving all scheduling constraints."""
    P = Presentation(p)
    q = max(sum(h) + len(h) for _, _, h in runs)
    E = runs[-1][1] + 1 if runs[-1][1] else runs[-1][0]
    profile = [[] for _ in range(E)]
    slots = [({}, {}) for _ in range(q)]
    previous = [(-1, 0, 1)] * q
    waiting = set()
    for a, z, lengths in runs:
        for j in range(a, (z or E) + 1):
            profile[j - 1] = lengths
        first, incoming = [], []
        for h in lengths:
            states = [P.state(a) for _ in range(h)] + [{}]
            first.append((states[0], {}))
            incoming.extend(zip(states[1:], states[:-1]))
        free = [i for i in range(q) if i not in waiting]
        pending = sorted(waiting)
        for seq in (first, incoming, free, pending):
            rng.shuffle(seq)
        sequence = free[: len(first)] + pending + free[len(first) :]
        for i, (left, right) in zip(sequence, first + incoming):
            d0, n0, width = previous[i]
            d = d0 + width if right else a - 1 - n0
            previous[i] = (d, a - d, z - a + 1 if z else 0)
            waiting.discard(i)
            if not right and z:
                waiting.add(i)
            for v, w in zip(slots[i], [left, right]):
                v.update({index: coeff * p**d for index, coeff in w.items()})
    assert guards <= len(waiting)
    shifted = set(rng.sample(sorted(waiting), guards))
    for i, (x, y) in enumerate(slots):
        d, n, width = previous[i]
        if i in shifted:
            P.edge(x, y, P.shift(), p ** (d + width))
        else:
            if i in waiting:
                y.update(P.state(d + n + width, p ** (d + width)))
            P.edge(x, y)
    P.test(profile)
    return len(waiting)


def changing(p, profile):
    """Superpose isolated and terminal strings to test variable columns."""
    P = Presentation(p)
    for j, lengths in enumerate(profile, start=1):
        for h in lengths:
            x = [P.state(j, p ** (j - 1)) for _ in range(h)]
            y = P.state(j + 1, p**j) if j != len(profile) else {}
            for w in x + [{}]:
                P.edge(w, y)
                y = w
    P.test(profile)


def extra(rng):
    families = [
        [(1, 2, [1, 1, 2]), (4, 6, [1]), (8, None, [2])],
        [(2, 2, [2, 2, 3]), (5, 5, [1]), (7, 9, [1, 2]), (12, None, [1])],
        [(1, 1, [1, 1, 1, 1]), (3, 4, [1]), (7, 9, [1]), (11, 11, [1]), (13, 13, [2])],
        [(1, 3, [3]), (5, 8, [2, 1]), (11, 13, [1]), (15, None, [4])],
        [(3, 5, [2, 1, 1]), (7, 7, [2]), (9, 12, [1, 1, 2])],
    ]
    count = 0
    for p in (2, 3, 13):
        for family in families:
            left = intervals(p, family, 0, rng)
            for g in range(1, left + 1):
                intervals(p, family, g, rng)
            count += left + 1
        changing(p, [[1], [1, 2, 2], [1], [], [3, 2, 2], [3, 4], [2], [], [1], [2]])
        changing(p, [[], [1], [1, 1, 1, 1, 1], [1], [], [2], [3, 1], [1], []])
    print("Separated and variable interval tests", count, 6, flush=True)


def weights():
    count = 0
    for z in range(1, 25):
        for a in range(1, z + 1):
            for j in range(a, z + 1):
                for n in range(1, 29):
                    w = max(0, min(n - a + 1, j - a + 1, z + 1 - n, z + 1 - j))
                    # Count surviving p-adic layers separately in the common
                    # kernel and the quotient of torsion subgroups.
                    left = sum(
                        i >= a - 1 and i + z + 1 - j >= min(n, z + 1)
                        for i in range(min(n, j))
                    )
                    right = sum(
                        i >= n - j
                        and i < n - a + 1
                        and i < max(0, n - z - 1) + z + 1 - j
                        for i in range(n)
                    )
                    assert w == left == right
                    count += 1
    return count


if __name__ == "__main__":
    if not __debug__:
        raise ValueError("Assertions must be enabled")
    rng = Random(29047)
    print("Cyclic factor checks", weights(), flush=True)
    print("Minimal shared-row lengths", valley(2, 1, 2, 1, 0, rng), flush=True)
    print("Minimal unshifted lengths", valley(2, 1, 2, 1, 1, rng), flush=True)
    schedules, words = zip(*(brute(K, 5) for K in range(2, 6)))
    print("Nested schedules and nonzero words", sum(schedules), sum(words), flush=True)
    for i, s in enumerate(product(range(4), repeat=4)):
        if max(s):
            cyclic((2, 3, 11)[i % 3], s)
    print("Cyclic matrix tests", 4**4 - 1, flush=True)
    trials = 0
    for S in range(2, 13):
        for r in range(1, S):
            for k in range(S - r + 1):
                for p, a in [
                    (2, 1),
                    ((3, 5, 11, 101)[trials // 2 % 4], 2 + (r + S + k) % 7),
                ]:
                    valley(p, a, S, r, k, rng)
                    trials += 1
        print("Valley matrices through S", S, "cumulative", trials, flush=True)
    extra(rng)

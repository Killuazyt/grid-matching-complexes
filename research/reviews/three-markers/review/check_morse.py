#!/usr/bin/env python3
"""Verify a 13-column unit-pivot certificate by independent elimination.
No code from the producer is executed. The orientation is the increasing order
of the five edge positions, with the two verticals first in each column.
"""

from functools import lru_cache
from collections import Counter, defaultdict
from time import monotonic

if not __debug__:
    raise SystemExit("Use assertions.")


def bits(mask):
    while mask:
        b = mask & (-mask)
        mask ^= b
        yield b


def size(mask):
    return bin(mask).count("1")


def sign(mask, b):
    return (-1) ** size(mask & (b - 1))


class Elimination:
    def __init__(self, n):
        self.edges = {}
        for c in range(n):
            for k in range(5 if c + 1 < n else 2):
                x = 3 * c + (k if k < 2 else k - 2)
                y = x + (1 if k < 2 else 3)
                self.edges[1 << (5 * c + k)] = (1 << x) | (1 << y)
        self.full = sum(self.edges)
        self.disjoint = {
            e: sum(f for f, v in self.edges.items() if not u & v)
            for e, u in self.edges.items()
        }
        self.critical = defaultdict(list)
        self.build(self.full, 0)
        self.index = {m: i for i, m in enumerate(sorted(self.critical[14]))}
        self.calls = 0

    @lru_cache(None)
    def node(self, allowed):
        def quality(e):
            return (size(self.disjoint[e] & allowed), -e)

        pivot = max(bits(allowed), key=quality)
        adj = allowed & ~(self.disjoint[pivot] | pivot)
        # Descending residual conflict degree and then descending edge index.
        order = sorted(bits(adj), key=quality)
        children = []
        for f in order:
            children.append((f, allowed & self.disjoint[f]))
            allowed ^= f
        return pivot, adj, tuple(children)

    def build(self, available, selected):
        if not available:
            self.critical[size(selected)].append(selected)
            return
        for e, remaining in self.node(available)[2]:
            self.build(remaining, selected | e)

    def partner(self, m):
        available = self.full
        while available:
            pivot, adj, options = self.node(available)
            if m & pivot:
                return pivot
            if adj & m == 0:
                return None
            available = next(remaining for e, remaining in options if e & m)
        return 0

    def extensions(self, m):
        valid = self.full
        free = 0
        for e in bits(m):
            assert e & valid
            valid &= self.disjoint[e]
            free |= self.edges[e]
        return valid

    @lru_cache(220000)
    def projection(self, m):
        self.calls += 1
        e = self.partner(m)
        if e is None:
            return ()
        if e == 0:
            return ((self.index[m], 1),)
        return self.coboundary(m - e, omit=e, scale=-sign(m, e))

    def coboundary(self, m, omit=0, scale=1):
        out = {}
        for f in bits(self.extensions(m) & ~omit):
            c = scale * sign(m, f)
            for i, v in self.projection(m | f):
                out[i] = out.get(i, 0) + v * c
        return tuple((i, v) for i, v in out.items() if v)


class IntegerBasis:
    def __init__(self):
        self.piv = {}
        self.order = {}
        self.lengths = Counter()

    def reduce(self, v):
        w = dict(v)
        while True:
            first = min(
                (i for i in w if i in self.piv), key=self.order.get, default=None
            )
            if first is None:
                return w
            q = w.pop(first)
            for i, b in self.piv[first].items():
                a = w.get(i, 0) - q * b
                if a:
                    w[i] = a
                elif i in w:
                    del w[i]

    def include(self, v):
        w = self.reduce(v)
        self.lengths[len(w)] += 1
        if not w:
            return False
        ks = [i for i, v in w.items() if abs(v) == 1]
        assert ks, ("Unit pivot needed", w)
        i = min(ks)
        a = w.pop(i)
        self.order[i] = len(self.order)
        self.piv[i] = {j: t * a for j, t in w.items()}
        return True

    def __len__(self):
        return len(self.piv)


@lru_cache(None)
def profiles(n, incoming, previous, k):
    if n == 0:
        return ()
    out = []
    for free in (0, 1, 2, 4, 5):
        if free & (incoming | previous):
            continue
        for v in (0, 3, 6):
            if v & (incoming | free):
                continue
            outgoing = 7 - incoming - free - v
            if n == 1 and outgoing:
                continue
            new_k = k - size(outgoing) - int(bool(v))
            if new_k < 0 or new_k * 2 > 3 * (n - 1) - size(outgoing):
                continue
            if n == 1 and new_k == 0 or profiles(n - 1, outgoing, free, new_k):
                out.append((outgoing, free, new_k, (outgoing << 2) | (v // 3)))
    return out


def markers(n, k, p=0, a=0):
    if n == 0:
        assert p == k == 0
        yield 0
        return
    for h, z, t, col in profiles(n, p, a, k):
        for m in markers(n - 1, t, h, z):
            yield col | (m << 5)


# Positions in the deterministic zero-based generator below. They encode
# only the candidate 140 size-14 maximal simplices, with no Morse data.
WITNESSES = (
    10799,
    10798,
    10792,
    10791,
    10789,
    10787,
    10828,
    10072,
    10339,
    10338,
    10334,
    10696,
    9116,
    9111,
    9103,
    9102,
    9099,
    9098,
    9094,
    9088,
    9713,
    9711,
    9710,
    9430,
    4464,
    4472,
    4393,
    4390,
    4389,
    4385,
    4384,
    4382,
    4381,
    4380,
    4376,
    4374,
    4373,
    4371,
    4368,
    4431,
    4429,
    4428,
    4426,
    4424,
    4425,
    4423,
    4418,
    4415,
    4414,
    4410,
    4409,
    4405,
    4179,
    4171,
    4170,
    4166,
    4162,
    4161,
    4159,
    4160,
    4148,
    4147,
    4145,
    4144,
    4143,
    4131,
    4129,
    4126,
    4110,
    4109,
    4280,
    4275,
    4267,
    4266,
    4263,
    4262,
    4242,
    4234,
    4233,
    4230,
    7898,
    7897,
    7891,
    7890,
    7888,
    7886,
    7927,
    7924,
    7923,
    7919,
    7918,
    7912,
    7712,
    7707,
    7706,
    7703,
    7690,
    7689,
    7798,
    7797,
    7793,
    7768,
    5202,
    5197,
    5196,
    5193,
    5910,
    5831,
    5829,
    5828,
    5848,
    5847,
    5841,
    5695,
    5753,
    7469,
    7477,
    6256,
    6255,
    6251,
    6226,
    6652,
    6635,
    6629,
    6971,
    3882,
    3880,
    3879,
    3899,
    3898,
    3892,
    3746,
    3804,
    2034,
    2437,
    2445,
    3502,
    3496,
    2776,
    3400,
)


def check():
    start = monotonic()
    C = Elimination(13)
    print("Critical counts", {q: len(ms) for q, ms in C.critical.items()}, flush=True)
    assert {q: len(ms) for q, ms in C.critical.items()} == {13: 1518, 14: 525}
    B = IntegerBasis()
    for a in C.critical[13]:
        B.include(C.coboundary(a))
    assert len(B) == 381
    print(
        "All 1518 critical coboundaries give 381 integral pivots. Seconds",
        round(monotonic() - start, 2),
        flush=True,
    )
    seen = 0
    pool = list(markers(13, 14))
    assert len(pool) == len(set(pool)) == 11626
    assert len(WITNESSES) == len(set(WITNESSES)) == 140
    for index in WITNESSES:
        a = pool[index]
        seen += 1
        assert size(a) == 14 and not C.extensions(a)
        B.include(C.projection(a))
        assert len(B) == 381 + seen
    print(
        "Additional pivots",
        len(B) - 381,
        "remaining rank",
        len(C.index) - len(B),
        "examined",
        seen,
    )
    print("Signed elimination column supports", dict(B.lengths))
    print(
        "Recursive projections",
        C.projection.cache_info(),
        "seconds",
        round(monotonic() - start, 2),
    )
    assert len(B) == 521


if __name__ == "__main__":
    check()

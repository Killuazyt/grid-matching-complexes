#!/usr/bin/env python3
"""An independent width-12 enumeration via boundaries of unit cells.
Cycles are generated without a vertex-path search. We compute signed integral
pivots for the local boundary matrices and the marker pairing.
"""

from itertools import combinations, product
from collections import defaultdict, Counter
from functools import reduce, lru_cache
from operator import xor
from time import monotonic

if not __debug__:
    raise SystemExit("Use assertions.")


def pop(m):
    return bin(m).count("1")


def bits(m):
    while m:
        x = m & -m
        m -= x
        yield x


def vs(r, c):
    return 1 << (12 * r + c)


def point(i):
    return divmod(i.bit_length() - 1, 12)


def adj(i, j):
    a, b = point(i)
    c, d = point(j)
    return abs(a - c) + abs(b - d) == 1


full = (1 << 36) - 1
edges = [x | y for x, y in combinations(bits(full), 2) if adj(x, y)]
eset = {e: 1 << k for k, e in enumerate(edges)}
ev = {1 << k: e for k, e in enumerate(edges)}


def vertices(m):
    return reduce(int.__or__, [ev[e] for e in bits(m)], 0)


def square(r, c):
    a, b, d, e = vs(r, c), vs(r, c + 1), vs(r + 1, c), vs(r + 1, c + 1)
    return eset[a | b] | eset[b | e] | eset[e | d] | eset[d | a]


def cycles():
    found = set()
    # Each simple 8-cycle has horizontal span at most 3. The bounded
    # interior is a union of some cells of a two-by-three-cell window.
    for c in range(9):
        cells = [square(r, c + k) for r, k in product(range(2), range(3))]
        for n in range(1, 7):
            for subset in combinations(cells, n):
                mask = reduce(xor, subset)
                if pop(mask) != 8 or pop(vertices(mask)) != 8:
                    continue
                S = vertices(mask)
                if not all(
                    sum(bool(ev[e] & v) for e in bits(mask)) == 2 for v in bits(S)
                ):
                    continue
                W = S & -S
                for e in range(8):
                    W |= vertices(sum(k for k in bits(mask) if W & ev[k]))
                if W == S:
                    found.add(mask)
    return found


loops = cycles()
paths = {a | b for a, b in combinations(ev, 2) if ev[a] & ev[b]}
uses = {e: vertices(e) for e in paths | loops}


@lru_cache(None)
def remaining(U):
    if not U:
        return [()]
    last = 1 << (U.bit_length() - 1)
    return [
        (e,) + rest
        for e in paths
        if uses[e] & last and uses[e] & U == uses[e]
        for rest in remaining(U ^ uses[e])
    ]


def exact_covers():
    for a, b, c in combinations(sorted(loops), 3):
        U = uses[a] | uses[b] | uses[c]
        if pop(U) != 24:
            continue
        for rest in remaining(full ^ U):
            yield (a, b, c) + rest


def reverse_support(e, v, h):
    def reverse_point(x):
        r, c = point(x)
        return vs(2 - r if v else r, 11 - c if h else c)

    return sum(eset[sum(map(reverse_point, bits(ev[x])))] for x in bits(e))


def parse(s):
    u = [vs("abc".index(t[0]), int(t[1:]) - 1) for t in s.split()]
    if len(u) == 8:
        u.append(u[0])
    return sum(eset[a | b] for a, b in zip(u, u[1:]))


fixed = [
    parse(s)
    for s in (
        "b3 b2 c2 c1 b1 a1 a2 a3",
        "c3 c4 c5",
        "b4 b5 b6 b7 a7 a6 a5 a4",
        "c6 c7 c8",
    )
]


def rank2(V):
    piv = {}
    for x in V:
        while x:
            p = x & -x
            if p in piv:
                x ^= piv[p]
            else:
                piv[p] = x
                break
    return len(piv)


def rank_int(V):
    # A successful sequence of integer unit pivots gives the same rank over
    # every field, even before using any freeness theorem for the grid.
    order = {}
    piv = {}
    leftovers = []
    for w in V:
        x = dict(w)
        while x:
            p = min((i for i in x if i in piv), key=order.get, default=None)
            if p is None:
                break
            a = x.pop(p)
            for i, b in piv[p].items():
                v = x.get(i, 0) - a * b
                if v:
                    x[i] = v
                else:
                    x.pop(i, None)
        if not x:
            continue
        candidates = [i for i, u in x.items() if abs(u) == 1]
        if not candidates:
            leftovers.append(x)
            continue
        i = min(candidates)
        unit = x.pop(i)
        order[i] = len(order)
        piv[i] = {k: b * unit for k, b in x.items()}
    assert not leftovers, len(leftovers)
    return len(piv)


def local(U):
    E = [eset[e] for e in edges if e & U == e]
    L = [[0]]
    for k in range(1, 8):
        L.append([m | x for m in L[-1] for x in E if x > m and not vertices(m) & ev[x]])
    assert list(map(len, L)) == [1, 20, 149, 523, 901, 718, 219, 15]
    for k, r in [(5, 508), (6, 204)]:
        idx = {x: i for i, x in enumerate(L[k - 1])}
        assert rank2(sum(1 << idx[m ^ e] for e in bits(m)) for m in L[k]) == r
        assert (
            rank_int(
                {idx[m ^ e]: (-1) ** j for j, e in enumerate(bits(m))} for m in L[k]
            )
            == r
        )
        print("local signed unit pivots", k, r)


@lru_cache(None)
def choices(part):
    answer = []
    for xs in combinations(bits(part), 3 if part in loops else 1):
        m = sum(xs)
        V = vertices(m)
        if pop(V) != 2 * len(xs):
            continue
        if all(ev[x] & V for x in bits(part)):
            answer.append((m, uses[part] ^ V))
    assert len(answer) == (8 if part in loops else 2)
    return answer


def maximal(free):
    if free & (free >> 12):
        return False
    return not (free & (free >> 1) & ~(vs(0, 11) | vs(1, 11)))


def check():
    start = monotonic()
    covers = list(exact_covers())
    print("cycles, paths, coverings", len(loops), len(paths), len(covers))
    assert len(covers) == len({frozenset(t) for t in covers}) == 50
    covered = set()
    for v, h in product(range(2), repeat=2):
        group = {reverse_support(f, v, h) for f in fixed}
        indices = {j for j, t in enumerate(covers) if group <= set(t)}
        assert len(indices) == 8 and not indices & covered
        covered |= indices
    U = full ^ vertices(sum(fixed))
    assert pop(U) == 14
    local(U)
    hit = defaultdict(int)
    counts = Counter()
    for i, parts in enumerate(covers):
        for selection in product(*(choices(p) for p in parts)):
            free = sum(v for m, v in selection)
            counts[maximal(free)] += 1
            if not maximal(free):
                continue
            m = sum(q for q, v in selection)
            assert pop(m) == 13 and pop(vertices(m)) == 26
            hit[m] |= 1 << i
    print(
        "candidate unions",
        dict(counts),
        "markers",
        len(hit),
        "binary rank",
        rank2(hit.values()),
    )
    assert len(hit) == 2235 and rank2(hit.values()) == 42
    # Use the geometric subfamily, ordered by the original large letters,
    # to obtain a triangular minor on the exact covering incidence matrix.
    import check_words as W

    def vertex(x):
        c, r = divmod(x, 3)
        return vs(r, c)

    def convert(t):
        return sum(
            eset[
                sum(
                    vertex(j.bit_length() - 1)
                    for j in bits(W.endpoints(e.bit_length() - 1))
                )
            ]
            for e in bits(t)
        )

    lookup = {sum(t): i for i, t in enumerate(covers)}
    assert len(lookup) == 50
    rows = []
    for layer in W.library:
        for word in layer:
            if "Z" in word.upper():
                continue
            for f in (0, 1):
                t = W.make(W.parse(word, f), 1)
                tails = (
                    [W.unit]
                    if t.n == 12
                    else [W.run(1, False)]
                    if t.n == 11
                    else [W.run(2, q) for q in (0, 1)]
                )
                for tail in tails:
                    full_tile = W.glue(t, tail)
                    rows.append(
                        (
                            lookup[convert(full_tile.support)],
                            hit[convert(full_tile.marks)],
                        )
                    )
    assert len(rows) == len({p for p, w in rows}) == 42
    later = 0
    for i, w in reversed(rows):
        assert w >> i & 1 and not w & later
        later |= 1 << i
    print("triangular unit minor", len(rows), "seconds", round(monotonic() - start, 2))


if __name__ == "__main__":
    check()

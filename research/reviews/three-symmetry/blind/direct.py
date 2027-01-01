"""Independent integral checks on raw matching, fixed and orbit complexes. Standard library only."""

import argparse
from collections import Counter, defaultdict
from itertools import combinations
from time import perf_counter


def edges(n):
    for i in range(3 * n):
        if i % 3 < 2:
            yield i, i + 1
        if i + 3 < 3 * n:
            yield i, i + 3


def rs(n, action, top):
    def g(i):
        r, c = i % 3, i // 3
        if action in "rh":
            r = 2 - r
        if action in "kh":
            c = n - c - 1
        return 3 * c + r

    base = []
    seen = set()
    swap = 0
    splits = set()
    for a, b in edges(n):
        q, r = (1 << a) + (1 << b), (1 << g(a)) + (1 << g(b))
        if q in seen:
            continue
        seen.update([q, r])
        if q == r:
            base.append((q, 0))
        else:
            if top != "fixed":
                if q & r == 0:
                    splits.update(
                        ((len(base), len(base) + 2), (len(base) + 1, len(base) + 2))
                    )
                swap |= 1 << len(base)
                base.extend([(q, q | r), (r, q | r)])
            if q & r == 0:
                base.append((q | r, 0))
    adj = [0] * len(base)
    for i, j in combinations(range(len(base)), 2):
        a, w = base[i]
        b, z = base[j]
        if (a & b == 0 and (not w or w != z)) or (i, j) in splits:
            adj[i] |= 1 << j
    return adj, swap


def layers(adj, swap):
    allsets = defaultdict(list)

    def step(s, candidates, first, q):
        allsets[q].append(s)
        while candidates:
            b = candidates & -candidates
            candidates -= b
            if first and (swap << 1) & b:
                continue
            step(
                s | b,
                candidates & adj[b.bit_length() - 1],
                first and not (b & swap),
                q + 1,
            )

    step(0, (1 << len(adj)) - 1, True, 0)
    return allsets


def reps(s, swap):
    w = s & (swap | swap << 1)
    if not w or w & -w & swap:
        return s
    return (s ^ w) | ((w & swap) << 1) | ((w >> 1) & swap)


def signed(s, swap):
    ans = {}
    sign = 1
    r = s
    while r:
        k = r & -r
        r -= k
        x = reps(s ^ k, swap)
        assert x not in ans
        ans[x] = sign
        sign = -sign
    return ans


def smith_small(matrix):
    if not matrix:
        return []
    rr = list(set().union(*matrix))
    rr.sort()
    a = [[col.get(r, 0) for col in matrix] for r in rr]
    diag = []
    while a and a[0]:
        choices = [
            (abs(t), i, j) for i, row in enumerate(a) for j, t in enumerate(row) if t
        ]
        if not choices:
            break
        _, i, j = min(choices)
        a[0], a[i] = a[i], a[0]
        for row in a:
            row[0], row[j] = row[j], row[0]
        if a[0][0] < 0:
            a[0] = [-u for u in a[0]]
        p = a[0][0]
        for i in range(1, len(a)):
            q = a[i][0] // p
            if q:
                a[i] = [u - q * v for u, v in zip(a[i], a[0])]
        for j in range(1, len(a[0])):
            q = a[0][j] // p
            if q:
                for row in a:
                    row[j] -= q * row[0]
        if any(row[0] for row in a[1:]) or any(a[0][1:]):
            continue
        bad = next((i for i, row in enumerate(a) if any(u % p for u in row)), None)
        if bad is not None:
            a[0] = [u + v for u, v in zip(a[0], a[bad])]
        else:
            diag.append(p)
            a = [row[1:] for row in a[1:]]
    return diag


def addmul(a, b, c):
    for k, v in b.items():
        w = a.get(k, 0) + v * c
        if w:
            a[k] = w
        else:
            a.pop(k, None)


def smith(ss, swap):
    pivots = {}
    remaining = []

    def place(col):
        while col:
            k = max(col)
            if k not in pivots:
                break
            addmul(col, pivots[k], -col[k])
        if not col:
            return
        if abs(col[k]) == 1:
            if col[k] < 0:
                col = {i: -x for i, x in col.items()}
            pivots[k] = col
        else:
            remaining.append(col)

    for s in sorted(ss):
        place(signed(s, swap))
    if not remaining:
        return len(pivots), ()
    for col in remaining:
        stale = [k for k in col if k in pivots]
        while stale:
            k = max(stale)
            addmul(col, pivots[k], -col[k])
            stale = [k for k in col if k in pivots]
    k = len(pivots)
    small = smith_small([col for col in remaining if col])
    return k + len(small), tuple(v for v in small if v > 1)


def homology(n, action, top):
    adj, swap = rs(n, action, top)
    data = layers(adj, swap)
    cnt = sum(map(len, data.values()))
    ranks = Counter()
    torsion = defaultdict(tuple)
    for k in sorted(data):
        ranks[k - 1] += len(data[k])
        if k == 0:
            continue
        rank, divs = smith(data[k], swap)
        ranks[k - 1] -= rank
        ranks[k - 2] -= rank
        if divs:
            torsion[k - 2] = divs
    return cnt, {i: r for i, r in ranks.items() if r}, dict(torsion)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without optimization to enable checks")
    parser = argparse.ArgumentParser()
    parser.add_argument("--min", type=int, default=1)
    parser.add_argument("--max", type=int, default=7)
    parser.add_argument("--actions", default="rkh")
    parser.add_argument("--which", default="fixed,orbit")
    parser.add_argument("--counts", action="store_true")
    cfg = parser.parse_args()
    for n in range(cfg.min, cfg.max + 1):
        for t in cfg.which.split(","):
            for g in cfg.actions:
                start = perf_counter()
                if cfg.counts:
                    ans = sum(map(len, layers(*rs(n, g, t)).values()))
                else:
                    ans = homology(n, g, t)
                print(n, g, t, ans, round(perf_counter() - start, 3), flush=True)

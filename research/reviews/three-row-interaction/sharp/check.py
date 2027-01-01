"""Independent finite tests, Python 3.9+. No Smith reduction or external code.

An array column is represented by its sorted list of string lengths, with
repetition. A coefficient relation subgroup is a set of triples (x,y,z),
flattened to tuples of residues. The third block is the shifted coordinate.
"""

from collections import Counter, defaultdict
from itertools import combinations, product


def length(p, size):
    out = 0
    while size > 1 and size % p == 0:
        size //= p
        out += 1
    assert size == 1
    return out


def add(x, y, mod):
    return tuple((a + b) % n for a, b, n in zip(x, y, mod))


def reduce_to(x, mod):
    return tuple(a % n for a, n in zip(x, mod))


def span(vectors, mod):
    group = {(0,) * len(mod)}
    for v in vectors:
        w = v = reduce_to(v, mod)
        old = group.copy()
        while w not in old:
            group.update(add(x, w, mod) for x in old)
            assert len(group) <= 80000
            w = add(w, v, mod)
    return group


def subgroups(p, mod):
    """Adjoin every possible index-p extension. Each subgroup occurs once."""
    universe = list(product(*(range(n) for n in mod)))
    px = {x: tuple(p * a % n for a, n in zip(x, mod)) for x in universe}
    queue = [frozenset([universe[0]])]
    seen = set(queue)
    while queue:
        h = queue.pop()
        yield h
        covered = set(h)
        for x in universe:
            if x in covered or px[x] not in h:
                continue
            big, w = set(h), x
            for _ in range(p - 1):
                big.update(add(v, w, mod) for v in h)
                w = add(w, x, mod)
            assert len(big) == p * len(h)
            covered.update(big)
            key = frozenset(big)
            if key not in seen:
                seen.add(key)
                queue.append(key)


def paths(p, zero, edges, last):
    """All zero-return counts and the final reachable set by literal walks."""
    out = defaultdict(list)
    for x, y in edges:
        out[x].append(y)
    walks, counts = {zero: 1}, [0]
    for m in range(1, last + 1):
        nxt = Counter()
        for x, mult in walks.items():
            for y in out[x]:
                nxt[y] += mult
        assert walks.keys() <= nxt.keys() and len(set(nxt.values())) == 1
        counts.append(length(p, nxt[zero]))
        if walks.keys() == nxt.keys():
            # The path-count vector is now an eigenvector of the transition.
            slope = counts[-1] - counts[-2]
            base = counts[-1]
            counts.extend(base + t * slope for t in range(1, last - m + 1))
            return counts, set(nxt)
        walks = nxt
    raise AssertionError("Reachability should already be stationary")


def audit(p, e, b1, groups, want=None):
    """Check every maximal nonzero run, even if the array changes inside."""
    E, n, last = len(groups), len(e), sum(e) + 2
    f = [[0] * (last + 1)]
    kernels, data, column_rank = [None], [()], []
    for j, Q in enumerate(groups, 1):
        xm = tuple(p ** min(j, a) for a in e)
        ambient = xm * 2 + (p**j,) * b1
        R = [(v[:n], v[n : 2 * n]) for v in Q if not any(v[2 * n :])]
        zero = (0,) * n
        k, A = paths(p, zero, R, last)
        _, B = paths(p, zero, ((y, x) for x, y in R), last)
        C = A & B
        T = [(x, y) for x, y in R if x in C and y in C]
        # Form literal degree-two and degree-three images at small sizes.
        for m in (2, 3):
            if m > last or len(Q) ** m > 64:
                continue
            image = set()
            for seq in product(Q, repeat=m):
                middle = tuple(
                    (right[t] - left[n + t]) % xm[t]
                    for left, right in zip(seq, seq[1:])
                    for t in range(n)
                )
                image.add(
                    (
                        seq[0][:n],
                        middle,
                        seq[-1][n : 2 * n],
                        tuple(q[2 * n :] for q in seq),
                    )
                )
            assert len(image) * p ** k[m] == len(Q) ** m
        kernels.append(k)
        f.append(
            [
                (m + 1) * sum(min(a, j) for a in e)
                + m * (b1 * j - length(p, len(Q)))
                + k[m]
                for m in range(last + 1)
            ]
        )
        mu = [k[m - 1] - 2 * k[m] + k[m + 1] for m in range(1, last)]
        assert min(mu) >= 0
        strings = tuple(h for h, count in enumerate(mu, 1) for _ in range(count))
        data.append(strings)
        assert sum(strings) == length(p, len(C))
        assert sum(strings) + len(strings) == length(p, len(T))
        rank = length(
            p, sum(all(p * a % b == 0 for a, b in zip(v, ambient)) for v in Q)
        )
        column_rank.append(rank)
        assert not strings or rank >= max(strings) + 1
        if want is not None:
            assert strings == want[j - 1], (p, j, strings, want)
            assert all(p * a % b == 0 for x in C for a, b in zip(x, xm))
    assert all(a <= b for a, b in zip(column_rank, column_rank[1:]))
    layers = [[f[j][m] - f[j - 1][m] for m in range(last + 1)] for j in range(1, E + 1)]
    assert all(x >= y >= 0 for l, r in zip(layers, layers[1:]) for x, y in zip(l, r))
    starts = [j for j in range(1, E + 1) if data[j] and not data[j - 1]]
    rights = [j for j in range(1, E) if data[j] and not data[j + 1]]
    cost = {
        z: max(
            (len(data[j]) - 1) // min(j - a + 1, z - j + 1) + 1 for j in range(a, z + 1)
        )
        for a, z in zip(starts, rights)
    }
    for a, z in zip(starts, rights + [None]):
        eligible = [t for t in e if a <= t and (z is None or t <= z)]
        for j in range(a, (z or E) + 1):
            capacity = sum(
                min(t - a + 1, j - a + 1, z + 1 - t, z + 1 - j)
                if z is not None
                else min(t, j) - a + 1
                for t in eligible
            )
            assert sum(data[j]) <= capacity and max(data[j]) <= len(eligible)
            tau = j - a + 1 if z is None else min(j - a + 1, z + 1 - j)
            assert sum(data[j]) + len(data[j]) <= tau * column_rank[j - 1]
            if z is not None:
                for m, k in enumerate(kernels[j]):
                    assert k <= sum(
                        min(t - a + 1, j - a + 1, z + 1 - t, z + 1 - j)
                        * (layers[t - 1][m] - layers[t][m])
                        for t in range(a, z + 1)
                    )
        for j in (a, z or a):
            assert column_rank[j - 1] >= sum(data[j]) + len(data[j])
        if z is None:
            continue
        tail = sum(t > z for t in e)
        assert tail + b1 >= len(data[z]) + sum(cost[w] for w in rights if w > z)
        for m, k in enumerate(kernels[z]):
            assert layers[a - 1][m] - layers[z][m] >= k
            assert (m + 1) * tail + m * b1 >= layers[z][m] + k
            assert (m + 1) * tail + m * b1 >= sum(
                kernels[w][m] for w in rights if w >= z
            )
        slopes = [l[-1] - l[-2] for l in layers]
        assert slopes[a - 1] - slopes[z] >= cost[z]
    for a in starts:
        for m in range(max(data[a])):
            total = peak = 0
            for strings in data[a:] + [()]:
                value = max(strings, default=0) - m
                if value < 1:
                    total += peak
                    peak = 0
                else:
                    peak = max(peak, value)
            assert (
                total
                <= layers[a - 1][m]
                <= (m + 1) * n + m * b1 - m * (max(data[a]) + 1)
            )
    return (
        len(rights),
        len(set(data[1:])) > 1,
        any(x and y and x != y for x, y in zip(data, data[1:])),
    )


def exhaustive():
    # Every top subgroup lifts to a presentation by also imposing p^E L = 0.
    cases = [
        (2, e, 0, max(e))
        for e in [(1,), (2,), (3,), (1, 1), (2, 1), (3, 1), (2, 2), (1, 1, 1)]
    ]
    cases += [(3, e, 0, max(e)) for e in [(1,), (2,), (1, 1), (2, 1)]]
    cases += [
        (2, e, 1, E)
        for e, E in [((1,), 2), ((2,), 3), ((1, 1), 2), ((2, 1), 2), ((1, 1), 3)]
    ]
    totals = Counter()
    for p, e, b, E in cases:
        mod = [
            tuple(p ** min(t, j) for t in e) * 2 + (p**j,) * b for j in range(1, E + 1)
        ]
        for q in subgroups(p, mod[-1]):
            groups = [{reduce_to(v, m) for v in q} for m in mod[:-1]] + [q]
            runs, varies, adjacent = audit(p, e, b, groups)
            totals.update(
                total=1, shifted=b, finite_runs=runs, varying=varies, adjacent=adjacent
            )
    print("All subgroups in", len(cases), "ambient groups", dict(totals), flush=True)


def constructed(p, e, b, columns, want):
    # Sparse columns consist of lists of (block, index, p-adic valuation).
    n, vectors = len(e), []
    for c in columns:
        v = [0] * (2 * n + b)
        for block, index, power in c:
            v[block * n + index] += p**power
        vectors.append(v)
    groups = [
        span(vectors, tuple(p ** min(t, j) for t in e) * 2 + (p**j,) * b)
        for j in range(1, len(want) + 1)
    ]
    audit(p, e, b, groups, want)


def arbitrary(p, s):
    s = (0,) + s
    E, S = len(s) - 1, max(s)
    while E > 1 and s[E] == s[E - 1]:
        E -= 1
    e, cols = [], [[] for _ in range(S + 1 if S else 0)]
    for u in range(1, len(cols) + 1):
        d = [
            sum(s[j - 1] > s[j] for j in range(1, t + 1)) + int(S - s[t] < u <= S)
            for t in range(E + 1)
        ]
        for t in range(1, E + 1):
            if d[t] > d[t - 1] and (t == E or d[t] == d[t + 1]):
                idx = len(e)
                e.append(t)
                cols[u - 1].append((1, idx, t - d[t]))
                if u <= S:
                    cols[u].append((0, idx, t - d[t]))
    assert not S or max(e) == E
    want = [(h,) if h else () for h in s[1:]]
    constructed(p, e, 0, cols, want + [want[-1]])


def mobile(p, sequence):
    """Moving cyclic arc and a separate search over all nested sets."""
    s = (0,) + sequence
    K, baseline, left = 1 + max(s), 0, 0
    full = frozenset(range(K))
    dp = {(frozenset(), frozenset()): 0}
    d = [[0] for _ in range(K)]
    for before, now in zip(s, s[1:]):
        if now < before:
            left += before - now
            baseline += 1
        for k in range(K):
            d[k].append(baseline + int((k - left) % K < now))
        nxt = {}
        for (old, inc), value in dp.items():
            for subset in combinations(range(K), now):
                new = frozenset(subset)
                if not (old <= new or new <= old):
                    continue
                unit = new - old if before <= now else full - (old - new)
                cost = value + len(unit - inc)
                nxt[new, unit] = min(cost, nxt.get((new, unit), cost))
        dp = nxt
    e, cols = [], [[] for _ in range(K)]
    for k, row in enumerate(d):
        for t in range(1, len(row)):
            if row[t] > row[t - 1] and (t + 1 == len(row) or row[t + 1] == row[t]):
                v = (len(e), t - row[t])
                e.append(t)
                cols[k].append((1,) + v)
                cols[(k + 1) % K].append((0,) + v)
    assert len(e) == min(dp.values())
    if s == (0, 2, 1, 2):
        assert len(e) == 3
    want = [(h,) if h else () for h in sequence]
    constructed(p, e, 0, cols if max(s) else [], want + [want[-1]])


def intervals(p, runs):
    sizes = [sum(t) for _, _, t in runs]
    costs = [len(t) if z else 0 for _, z, t in runs]
    q = max(sum(t) + len(t) for _, _, t in runs)
    N = max(sum(sizes[: i + 1]) + sum(costs[i:]) for i in range(len(runs)))
    E = runs[-1][1] + 1 if runs[-1][1] else runs[-1][0]
    want = [
        next((t for a, z, t in runs if a <= j and (not z or j <= z)), ())
        for j in range(1, E + 2)
    ]
    e, cols, pending = [], [[] for _ in range(q)], set()
    prev = [(-1, 0, 1)] * q
    for a, z, strings in runs:
        first, incoming = [], []
        for h in strings:
            x = len(e)
            e.extend([a] * h)
            first.append((x, None))
            incoming.extend(
                (i + 1 if i + 1 < x + h else None, i) for i in range(x, x + h)
            )
        free = sorted(set(range(q)) - pending)
        slots = free[: len(first)] + sorted(pending) + free[len(first) :]
        assert len(free) >= len(first) and len(slots) >= len(first + incoming)
        for k, (x, y) in zip(slots, first + incoming):
            d0, n0, l0 = prev[k]
            d = a - 1 - n0 if y is None else d0 + l0
            assert d >= d0 + l0 and a - d > n0
            prev[k] = (d, a - d, z - a + 1 if z else 0)
            if x is not None:
                cols[k].append((0, x, d))
            if y is not None:
                cols[k].append((1, y, d))
                pending.discard(k)
            elif z:
                pending.add(k)
    assert len(pending) == N - sum(sizes)
    for g in range(len(pending) + 1):
        ec, cc = e.copy(), [c.copy() for c in cols]
        for i, k in enumerate(sorted(pending)):
            d, n, l = prev[k]
            if i < g:
                cc[k].append((2, i, d + l))
            else:
                cc[k].append((1, len(ec), d + l))
                ec.append(d + n + l)
        assert len(ec) + g == N and max(ec) <= E
        constructed(p, ec, g, cc, want)
    return len(pending) + 1


def examples():
    count = 0
    for p, depth, alphabet in [(2, 5, 4), (3, 4, 3), (5, 3, 3)]:
        for s in product(range(alphabet), repeat=depth):
            arbitrary(p, s)
            mobile(p, s)
            count += 1
    print("Scalar arrays per method (fixed and moving)", count, flush=True)
    count = 0
    for p in (2, 3):
        for a in (1, 2) if p == 2 else (1,):
            for width in (1, 2):
                z = a + width - 1
                for u in [(1,), (2,), (1, 1)] + ([(1, 2)] if p == 2 else []):
                    count += intervals(p, [(a, z, u)])
                    count += intervals(p, [(a, None, u)])
                    for t in [(1,), (2,)]:
                        for end in (None, z + 2):
                            count += intervals(p, [(a, z, u), (z + 2, end, t)])
    for runs in [
        [(1, 1, (1, 1, 1)), (3, None, (1,))],
        [(1, 2, (1, 1)), (4, 5, (1,)), (7, None, (1,))],
        [(1, 1, (1,)), (3, 4, (2,)), (6, 6, (1,))],
        [(2, 2, (1,)), (4, 4, (1,)), (6, 6, (1,))],
        [(1, 2, (1, 1)), (4, 4, (1, 1))],
        [(2, 3, (1, 1, 1))],
    ]:
        count += intervals(2, runs)
    print("Interval constructions including all shifted choices", count, flush=True)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    exhaustive()
    examples()
    print("All tests passed.")

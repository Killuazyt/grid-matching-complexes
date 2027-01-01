#!/usr/bin/env python3
"""Independent unfolded transfers, exact determinant and initial-word checks."""

from check_words import *
from itertools import combinations, product
from collections import deque


def rev(x):
    return (x & 2) | ((x & 1) << 2) | (x >> 2)


def fold(state):
    return min(state, tuple(map(rev, state)))


def potentials():
    rows = literals("maximal_count.py", ["TABLE"])[0].splitlines()
    return {
        tuple(map(int, m)): (s, int(t), u.replace("-", ""), v.replace("-", ""))
        for line in rows
        if line.strip()
        for s, m, t, u, v in [line.split()]
    }


table = potentials()


def nextcol(state, restricted):
    p, last, guard = state
    # Select the free vertices first. Everything remaining after assigning
    # the incoming edges and possible vertical must leave to the next column.
    for free in (0, 1, 2, 4, 5):
        if free & (p | last | guard):
            continue
        rem = 7 - p - free
        for vertical in (0, 3, 6):
            if (vertical | rem) != rem:
                continue
            h = rem - vertical
            if restricted and free == 0 and vertical:
                flag = (vertical & 5) & last
            else:
                flag = 0
            target = h, free, flag
            raw = pop(h) + int(bool(vertical)) - 1
            label = h | (8 if vertical == 3 else 16 if vertical == 6 else 0)
            yield target, raw, label


def transfer(restricted):
    start = 0, 0, 0
    todo = [start]
    arcs = {}
    while todo:
        v = todo.pop()
        if v in arcs:
            continue
        arcs[v] = list(nextcol(v, restricted))
        todo.extend(w for w, k, j in arcs[v])
    folded = {}
    for v, transitions in arcs.items():
        s, p, u, w = table[fold(v)]
        if not restricted:
            u, w = (m.replace("G", "F").replace("B", "A") for m in [u, w])
        actual = ["", ""]
        for y, k, j in transitions:
            t, b, _, _ = table[fold(y)]
            cost = k + p - b
            assert cost in (0, 1)
            actual[cost] += t
        assert all(sorted(r) == sorted(q) for r, q in zip([u, w], actual))
        folded[s] = (u, w, v[0] == 0)
    print("restricted", restricted, "unfolded", len(arcs), "folded", len(folded))
    return arcs, folded


def determinant(M):
    a = [x[:] for x in M]
    sign = 1
    denominator = 1
    for k in range(len(a) - 1):
        pivot = next((j for j in range(k, len(a)) if a[j][k]), None)
        if pivot is None:
            return 0
        if k != pivot:
            a[k], a[pivot] = a[pivot], a[k]
            sign = -sign
        for i in range(k + 1, len(a)):
            for j in range(k + 1, len(a)):
                y = a[k][k] * a[i][j] - a[k][j] * a[i][k]
                assert y % denominator == 0
                a[i][j] = y // denominator
        denominator = a[k][k]
    return sign * a[-1][-1]


def check_determinants(T, restricted):
    names = sorted(T)
    A = [[int(i == j) for j in names] for i in names]
    P = [[T[i][0].count(j) for j in names] for i in names]
    Q = [[T[i][1].count(j) for j in names] for i in names]

    def matrix(x):
        return [[a - x * b for a, b in zip(row, pr)] for row, pr in zip(A, P)]

    # Each determinant has degree at most the matrix size in x.
    for x in range(len(names) + 1):
        M = matrix(x)
        assert determinant(M) == (1 - x) * (1 - x**3) ** 3
        for row, key in zip(M, names):
            row[0] = int(T[key][2])
        assert determinant(M) == (1 - x**3) * (1 + x + x**4 - x**5 - x**6 + x**7)
    d = 0
    for i in range(len(names)):
        M = matrix(1)
        M[i] = [-x for x in Q[i]]
        d += determinant(M)
    assert d == (-16 if restricted else -36)
    print("D1(1)", d)


def count_cycles(T, restricted):
    reach = {v: {v} | set(t[0]) for v, t in T.items()}
    for mid in T:
        for v in T:
            if mid in reach[v]:
                reach[v] |= reach[mid]
    cyclic = {
        frozenset(w for w in reach[v] if v in reach[w])
        for v in T
        if any(v in reach[t] for t in T[v][0])
    }
    assert cyclic == {frozenset(y) for y in ["DLO", "C", "EPJ", "HKI"]}
    for component in cyclic:
        assert all(sum(w in component for w in T[v][0]) == 1 for v in component)
    starts = {v for v in T if "L" in reach[v]}

    def paths(src, seen=frozenset()):
        touched = sum(bool((seen | {src}) & c) for c in cyclic)
        if T[src][2]:
            yield touched, "accept"
        for e in T[src][1]:
            if e in starts:
                yield touched, e
        for t in T[src][0]:
            if t not in seen and t != src:
                yield from paths(t, seen | {src})

    for start in ("A", "O"):
        counts = Counter(paths(start))
        assert not counts[4, "accept"]
        assert counts[3, "accept"] == 2
        winning = {k: q for (r, k), q in counts.items() if r == 4}
        assert set(winning) == {"A", "O"}
        assert sum(winning.values()) == (16 if restricted else 36)
        print(
            start,
            "maximal positive stretches",
            winning,
            "maximal final",
            counts[3, "accept"],
        )


def by_raw_transfer(arcs, N):
    dp = {(0, 0, 0): Counter({0: 1})}
    total = {}
    for n in range(N + 1):
        out = defaultdict(Counter)
        for v, counts in dp.items():
            for j, count in counts.items():
                if v[0] == 0:
                    total[n, j] = total.get((n, j), 0) + count
                for y, cost, k in arcs[v]:
                    out[y][j + cost] += count
        dp = out
    return Counter(total)


def direct(n):
    full = (1 << (3 * n)) - 1
    adj = [0] * (3 * n)
    for i, j in combinations(range(3 * n), 2):
        if abs(i // 3 - j // 3) + abs(i % 3 - j % 3) == 1:
            adj[i] |= 1 << j
            adj[j] |= 1 << i
    counts = Counter()
    reduced = Counter()

    def dfs(rest, uncovered, pairs):
        if not rest:
            j = len(pairs) - n
            counts[j] += 1
            for a, b in pairs:
                if a // 3 != b // 3:
                    continue
                x = a if a % 3 != 1 else b
                y = 3 * (x // 3) + 2 - x % 3
                if (
                    x >= 3
                    and uncovered >> (x - 3) & 1
                    and uncovered >> (x + 3) & 1
                    and not uncovered >> y & 1
                ):
                    return
            reduced[j] += 1
            return
        x = rest.bit_length() - 1
        rest ^= 1 << x
        if not adj[x] & uncovered:
            dfs(rest, uncovered | (1 << x), pairs)
        ys = adj[x] & rest
        while ys:
            b = ys & -ys
            dfs(rest - b, uncovered, pairs + ((x, b.bit_length() - 1),))
            ys ^= b

    dfs(full, 0, ())
    return counts, reduced


def exact_zero_language(arcs, N):
    initial = (0, 0, 0)
    live = {v for v in arcs if v[0] == 0}

    def zero(v):
        return [
            (t, k) for t, c, k in arcs[v] if c + table[fold(v)][1] == table[fold(t)][1]
        ]

    while True:
        S = live | {v for v in arcs if any(t in live for t, k in zero(v))}
        if S == live:
            break
        live = S
    keep = {s: [(t, k) for t, k in zero(s) if t in live] for s in live}
    assert {table[fold(t)][0] for t, k in keep[initial]} == {"C", "L", "P"}
    assert {table[fold(t)][0] for t, k in keep[0, 2, 0]} == {"C", "L"}
    dp = {initial: [0]}
    for n in range(N + 1):
        out = defaultdict(list)
        found = []
        for s, words in dp.items():
            if s[0] == 0:
                found.extend(words)
            for t, k in keep[s]:
                out[t].extend(v | (k << (5 * n)) for v in words)
        terminal = []
        for a in range(n // 3 + 1):
            pref = power_a(G, a)
            if 3 * a == n:
                terminal.append(pref.marks)
            for b in range((n - 3 * a) // 3 + 1):
                m = n - 3 * a - 3 * b
                end = power_a(E, b)
                if m == 4:
                    terminal.append(glue(glue(pref, R), end).marks)
                if m:
                    for flip in [False, True]:
                        terminal.append(glue(glue(pref, run(m, flip)), end).marks)
        if n > 0 and n % 3 == 0:
            terminal.append(power_a(E, n // 3).marks)
        assert sorted(found) == sorted(terminal) == sorted(set(terminal)), n
        stats["bottom markers"] += len(terminal)
        dp = out


def formula(totals, N):
    C = {k: 1 for k in range(0, N + 1, 3)}

    def add(*series):
        q = Counter()
        for A in series:
            q.update(A)
        return q

    def mul(A, B):
        q = Counter()
        for i, a in A.items():
            for j, b in B.items():
                if i + j <= N:
                    q[i + j] += a * b
        return q

    W = mul({13: 2, 14: 4, 15: 2}, C)
    B = add(W, {10: 2, 11: 10, 12: 30})
    D = add(W, {10: 2, 11: 4, 12: 2})
    V = mul(C, add({4: 1}, {j: 1 if j == 1 else 2 for j in range(1, N + 1)}))
    V6 = {k: v for k, v in V.items() if k >= 6}
    T = mul(C, add({0: 1}, V))
    A = mul(C, add(B, mul(D, V6)))
    P = mul(C, {11: 6, 12: 20})
    extra = mul(C, {3: 1})
    current = {0: 1}
    prev = {}
    for j in range(N // 10 + 1):
        actual = add(mul(current, T), extra if j == 0 else mul(mul(prev, P), extra))
        for n in range(10 * j, N + 1):
            if n:
                assert totals.get((n, j), 0) == actual[n], (
                    n,
                    j,
                    actual[n],
                    totals.get((n, j), 0),
                )
        prev, current = current, mul(current, A)
    print("full-word series coefficients verified through", N)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without optimization to enable checks")
    start = monotonic()
    transfers = []
    for restricted in (False, True):
        arcs, T = transfer(restricted)
        check_determinants(T, restricted)
        count_cycles(T, restricted)
        if not restricted:
            exact_zero_language(arcs, 66)
        transfers.append(by_raw_transfer(arcs, 30))
    for n in range(10):
        for k, counts in enumerate(direct(n)):
            assert counts == Counter(
                {j: q for (m, j), q in transfers[k].items() if m == n}
            )
            stats["direct maximal examples"] += sum(counts.values())
    formula(ordered(letters(7)), 24)
    print(stats, "seconds", round(monotonic() - start, 3))

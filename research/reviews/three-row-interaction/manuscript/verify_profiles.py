"""Independent direct tests for Hilbert functions modulo powers of a prime.

Run with Python 3.9+ and assertions enabled. No external dependencies.
Each ordinary generator has an order exponent in X. A column stores the
three sparse vectors of u*x - v*y + z. Each shifted generator occurs
only in z. The verification uses actual homogeneous relations.
"""

from itertools import product
from random import Random
from collections import Counter

rnd = Random(12991)
counts = Counter()


def length(p, j, m, X, b, cols):
    """Compute the base-p logarithm of the degree-m cokernel order."""
    counts["lengths"] += 1
    M = p**j
    N = len(X)
    R = (m + 1) * N + m * b
    basis = []
    for t in range(m + 1):
        for i, n in enumerate(X):
            if n < j:
                basis.append({t * N + i: p**n})
    for t in range(m):
        for u, v, s in cols:
            a = {t * N + i: c % M for (i, c) in u.items() if c % M}
            a.update({(t + 1) * N + i: -c % M for (i, c) in v.items() if c % M})
            a.update({(m + 1) * N + t * b + i: c % M for (i, c) in s.items() if c % M})
            if a:
                basis.append(a)
    # Select a pivot of minimum valuation l and clear its row by column
    # operations. Its column has order p^(j-l), even in the pivot row.
    # Hence it splits off, contributing j-l to the length of the image.
    q = R * j
    for l in range(j):
        d = p**l
        while True:
            find = next(
                (
                    (i, r, x)
                    for (i, c) in enumerate(basis)
                    for (r, x) in c.items()
                    if x // d % p
                ),
                None,
            )
            if find is None:
                break
            (i, r, x) = find
            v = basis.pop(i)
            inv = pow(x // d, -1, M)
            q -= j - l
            for c in basis:
                if r in c:
                    mul = c[r] // d * inv % M
                    for k, t in v.items():
                        new = (c.get(k, 0) - t * mul) % M
                        if new:
                            c[k] = new
                        else:
                            c.pop(k, None)
    return q


def add(X, n):
    i = len(X)
    X.append(n)
    return i


def scale(x, c):
    return {i: z * c for (i, z) in x.items()}


def check(p, X, b, cols, J, H, expected, kind):
    # Test through one height beyond the predicted support.
    counts[kind] += 1
    for j in range(1, J + 1):
        vals = [length(p, j, m, X, b, cols) for m in range(H + 3)]
        mu = [vals[h - 1] - 2 * vals[h] + vals[h + 1] for h in range(1, H + 2)]
        wanted = Counter(expected(j))
        assert mu == [wanted[h] for h in range(1, H + 2)], (
            kind,
            p,
            j,
            X,
            b,
            cols,
            vals,
            mu,
            wanted,
        )


def drop(p, S, r, k, a):
    X = []
    g = max(0, (S - k + r - 1) // r - k - 1)
    t = S - k
    strings = [min(r, t - i) for i in range(0, t, r)]
    if not k:
        X = [2] * S
        cols = (
            [({}, {0: 1}, {})]
            + [({i: 1}, {i + 1: 1}, {}) for i in range(S - 1)]
            + [({S - 1: 1}, {}, {0: p})]
            + [({r * i - 1: p}, {}, {i - 1: p * p}) for i in range(1, g + 1)]
        )
    else:
        Y = []
        gaps = [0] * len(strings)
        for i in range(k + 1):
            gaps[i % len(gaps)] += 1
        ghost = list(range(k + 1))
        rnd.shuffle(ghost)
        cuts = []
        for t, z in zip(strings, gaps):
            for _ in range(t):
                Y.append({add(X, 2): 1})
            if not z:
                cuts.append(len(Y) - 1)
            for _ in range(z):
                m = ghost.pop()
                if m == 0:
                    Y.append({add(X, 3): p})
                elif m == 1:
                    Y.append({add(X, 1): 1})
                else:
                    Y.append({add(X, 1): 1, add(X, 3): p})
        cols = [(x, y, {}) for (x, y) in zip(Y, Y[1:] + Y[:1])] + [
            (scale(Y[i], p), {}, {n: p * p}) for (n, i) in enumerate(cuts)
        ]
    assert (len(X), len(cols)) == (S + k, S + 1 + g)
    check(
        p,
        [x + a - 1 for x in X],
        g,
        [[scale(v, p ** (a - 1)) for v in c] for c in cols],
        a + 3,
        S,
        lambda j: [] if j < a else strings if j == a + 1 else [S],
        "drop",
    )


def interval(p, s):
    # Each interval is (left, right or None, list of string lengths).
    X = []
    B = [sum(l) for (a, z, l) in s]
    r = [len(l) for (a, z, l) in s]
    rs = [len(l) if z else 0 for (a, z, l) in s]
    N = max((sum(B[: i + 1]) + sum(rs[i:]) for i in range(len(s))))
    H = max((max(l) for (a, z, l) in s))
    J = max((z or a for (a, z, l) in s)) + 2
    q = max((b + v for (b, v) in zip(B, r)))
    # Each column records valuation, order exponent, width, pending flag.
    states = [(-1, 0, 1, False)] * q
    cols = [[{}, {}, {}] for _ in range(q)]
    for a, z, l in s:
        F = []
        I = []
        for h in l:
            b = [add(X, a) for _ in range(h)]
            F.append(({b[0]: 1}, {}))
            I.extend([({b[i + 1]: 1}, {b[i]: 1}) for i in range(h - 1)])
            I.append(({}, {b[-1]: 1}))
        available = list(range(q))
        rnd.shuffle(available)
        available.sort(key=lambda i: states[i][3])
        Fs = available[: len(F)]
        Is = list(reversed(available[len(F) :]))[: len(I)]
        for isF, choices, pairs in [(True, Fs, F), (False, Is, I)]:
            rnd.shuffle(pairs)
            for c, (x, y) in zip(choices, pairs):
                (d0, n0, w0, pending) = states[c]
                d = a - n0 - 1 if isF else d0 + w0
                n = a - d
                assert n > n0 and d >= d0 + w0 and (not (pending and isF))
                states[c] = (d, n, (z or a) - a + 1, bool(isF and z))
                cols[c][0].update(scale(x, p**d))
                cols[c][1].update(scale(y, p**d))
    pend = [(c, d + w, n) for (c, (d, n, w, flag)) in enumerate(states) if flag]
    assert len(pend) == N - sum(B)
    for g in range(len(pend) + 1):
        Y = X.copy()
        C = [[x.copy() for x in col] for col in cols]
        for i, (c, t, n) in enumerate(pend):
            if i < g:
                C[c][2][i] = p**t
            else:
                C[c][1][add(Y, t + n)] = p**t
        assert len(Y) + g == N
        check(
            p,
            Y,
            g,
            C,
            J,
            H,
            lambda j: next((l for (a, z, l) in s if a <= j and (not z or j <= z)), []),
            "interval",
        )


def scalar(p, v):
    if max(v) == 0:
        return
    S = max(v)
    X = []
    c = 0
    start = 0
    last = 0
    # Track site orders, then use the ends of all increasing runs.
    ds = [[0] for _ in range(S + 1)]
    for s in v:
        if last > s:
            c += 1
            start += last - s
        for i in range(S + 1):
            ds[i].append(c + int((i - start) % (S + 1) < s))
        last = s
    Y = []
    for d in ds:
        d.append(d[-1])
        Y.append(
            {
                add(X, t): p ** (t - d[t])
                for t in range(1, len(v) + 1)
                if d[t] > d[t - 1] and d[t] == d[t + 1]
            }
        )
    E = max(
        (i for i in range(1, len(v) + 1) if v[i - 1] != (v[i - 2] if i >= 2 else 0))
    )
    assert max(X) == E
    check(
        p,
        X,
        0,
        [(x, y, {}) for (x, y) in zip(Y, Y[1:] + Y[:1])],
        len(v) + 1,
        S,
        lambda j: [v[min(len(v), j) - 1]],
        "scalar",
    )


def main():
    if not __debug__:
        raise RuntimeError("Use Python with assertions enabled.")
    print("Prime-power presentation checks, seed 12991")
    total = Counter()
    rnd.seed(12991)
    counts.clear()
    for p in [2, 3]:
        for S in range(2, 8):
            for r in range(1, S):
                for k in range(S - r + 1):
                    for a in [1, 3]:
                        drop(p, S, r, k, a)
    print(counts, flush=True)
    total.update(counts)
    rnd.seed(12991)
    counts.clear()
    for _ in range(100):
        s = []
        a = rnd.randint(1, 3)
        for m in range(rnd.randint(1, 4)):
            z = a + rnd.randint(0, 2)
            s.append((a, z, [rnd.randint(1, 3) for k in range(rnd.randint(1, 3))]))
            a = z + rnd.randint(2, 4)
        if rnd.randrange(2):
            s[-1] = (s[-1][0], None, s[-1][2])
        interval(rnd.choice([2, 3]), s)
    print(counts, flush=True)
    total.update(counts)
    rnd.seed(12991)
    counts.clear()
    for p in [2, 3]:
        for v in product(range(4), repeat=4):
            scalar(p, v)
    print(counts, flush=True)
    total.update(counts)
    print(
        "PASS",
        sum((total[k] for k in ["drop", "interval", "scalar"])),
        "presentations,",
        total["lengths"],
        "lengths",
    )


if __name__ == "__main__":
    main()

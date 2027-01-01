"""Independent endpoint recurrence for Lemma 9.8. See README.md for the proof."""

from collections import Counter
from itertools import combinations, product
from random import Random

R = Random(20270101)


def enumerate_subspaces(n):
    """Enumerate all binary subspaces via reduced row echelon bases."""
    for p in range(n + 1):
        for piv in combinations(range(n), p):
            free = [
                (i, j)
                for (i, t) in enumerate(piv)
                for j in range(t + 1, n)
                if j not in piv
            ]
            basis = [1 << k for k in piv]
            for f in range(1 << len(free)):
                rows = basis.copy()
                for i, (r, c) in enumerate(free):
                    if f & 1 << i:
                        rows[r] |= 1 << c
                B = [0]
                for x in rows:
                    B += [x ^ i for i in B]
                yield B


def allbinary(n):
    """Exhaust every relation B on an n-dimensional binary vector space."""
    H = Counter()
    size = 1 << n
    mask = size - 1
    for B in enumerate_subspaces(2 * n):
        P = set()
        Q = set()
        A = set()
        for edge in B:
            x = edge & mask
            y = edge >> n
            P.add(x)
            Q.add(y)
            if not y:
                A.add(x)
        a = len(P & Q).bit_length() - 1
        b = 1 + len(P).bit_length() - len(A).bit_length()
        cutoff = min(a, b)
        prev = {0}
        hist = []
        while True:
            hist.append(len(prev & A))
            curr = {edge >> n for edge in B if (edge & mask) in prev}
            if curr == prev:
                break
            prev = curr
        assert len(set(hist[cutoff:])) <= 1, (n, B, hist, a, b)
        start = hist.index(hist[-1])
        H[cutoff, start] += 1
    if n == 4:
        assert sum(H.values()) == 417199 and H[4, 4] == 20160
    print("F2 rank", n, sum(H.values()), sorted(H.items()), flush=True)


def mixed(p, mods, N=180):
    """Sample subgroups of the square of a finite abelian p-group."""
    X = list(product(*(range(t) for t in mods)))
    z = X[0]
    Z = (z, z)
    plus = {
        (x, y): tuple((i + j) % m for (m, i, j) in zip(mods, x, y))
        for x in X
        for y in X
    }
    neg = {x: tuple(-i % m for (m, i) in zip(mods, x)) for x in X}
    scale = {x: tuple(p * i % m for (m, i) in zip(mods, x)) for x in X}

    def d(T, A=frozenset([z])):
        """Minimum generator count of T/A."""
        ans = len(T) // len({plus[scale[x], y] for x in T for y in A})
        q = 0
        while ans > 1:
            assert ans % p == 0
            ans //= p
            q += 1
        return q

    H = Counter()
    for _ in range(N):
        B = {Z}
        for j in range(R.randint(1, len(mods) * 2 + 2)):
            (x, y) = (R.choice(X), R.choice(X))
            if R.random() < 0.25:
                x = z
            if R.random() < 0.25:
                y = z
            if (x, y) in B:
                continue
            (t, s) = (x, y)
            old = list(B)
            while (t, s) not in B:
                B.update((plus[t, i], plus[s, j]) for (i, j) in old)
                (t, s) = (plus[t, x], plus[s, y])
        P = {x for (x, y) in B}
        Q = {y for (x, y) in B}
        A = {x for (x, y) in B if y == z}
        # Projection to the first coordinate identifies J with P/A.
        a = d(P & Q)
        b = 1 + d(P, A)
        cutoff = min(a, b)
        prev = {z}
        hist = []
        while True:
            hist.append(len(prev & A))
            curr = {y for (x, y) in B if neg[x] in prev}
            if curr == prev:
                break
            assert curr >= prev
            prev = curr
        assert len(set(hist[cutoff:])) <= 1, (mods, B, hist, a, b)
        H[cutoff, hist.index(hist[-1])] += 1
    print("group", mods, sum(H.values()), "max cutoff/start", max(H), flush=True)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without optimization to enable checks")
    allbinary(4)
    for p, v in [
        (2, [4, 2]),
        (2, [8, 2]),
        (2, [16, 4]),
        (2, [4, 4]),
        (2, [8, 8]),
        (2, [4, 4, 4]),
        (2, [8, 2, 2, 2]),
        (2, [64]),
        (3, [9, 3]),
        (3, [9, 9]),
        (3, [27, 3]),
        (5, [25, 5]),
        (7, [49]),
    ]:
        mixed(p, v)

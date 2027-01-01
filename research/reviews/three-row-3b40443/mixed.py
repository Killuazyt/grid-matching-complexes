"""Direct mixed-coefficient homology checks for §§9.5 and 9.7."""

from collections import Counter, defaultdict
from itertools import combinations
from random import Random

from families import state


def matchings(F0, F1):
    """Enumerate exterior matchings, tagging membership in the smaller exterior."""
    M = [((), 0, True)]
    for e in F1:
        M += [(s + (e,), m | e, sm and e in F0) for (s, m, sm) in M if not m & e]
    return M


def lifted(X, k, F):
    """Use original states, with exterior deletions first in the differential."""
    W = state(X, k, 0)
    C = {}
    for sigma, m, old in F:
        n = len(sigma)
        for j, (q, mask, d) in enumerate(W):
            if mask & m:
                continue
            a = {(sigma[:i] + sigma[i + 1 :], j): (-1) ** i for i in range(n)}
            for z, v in d.items():
                a[sigma, z] = (-1) ** n * v
            C[sigma, j] = (q + n, old, a)
    return C


def loglen(p, N, cols):
    """Compute the base-p logarithm of the column image size modulo p**N."""
    tot = 0
    while cols and N:
        n = p**N
        piv = {}
        res = []

        def normal(c):
            while True:
                r = next((t for t in c if t in piv), None)
                if r is None:
                    return c
                a = c[r]
                for t, u in piv[r].items():
                    b = (c.get(t, 0) - u * a) % n
                    if b:
                        c[t] = b
                    else:
                        c.pop(t, None)

        for z in cols:
            c = normal({t: v % n for (t, v) in z.items() if v % n})
            if not c:
                continue
            r = next((t for (t, v) in c.items() if v % p), None)
            if r is None:
                res.append(c)
                continue
            a = pow(c[r], -1, n)
            piv[r] = {t: v * a % n for (t, v) in c.items()}
        tot += len(piv) * N
        cols = []
        # A nonunit column may meet pivots found after it was set aside.
        # Reduce it again before dividing the residual block by p.
        for c in res:
            c = normal(c)
            if not c:
                continue
            assert all(v % p == 0 for v in c.values())
            cols.append({t: v // p for (t, v) in c.items()})
        N -= 1
    return tot


def mixed(C, f, p, a, e):
    """Compute lengths for inclusion (0), projection (1), or signed connecting map (2)."""
    h = Counter()
    cols = defaultdict(list)

    def S(y):
        return (C[y][1], True, not C[y][1])[f]

    def T(y):
        return (True, not C[y][1], C[y][1])[f]

    # Y embeds in two copies over Z/p^(a+e) with first coordinate times p^e.
    # The incoming generators are (0,p^a*d_T y) and (p^e*d_S x,d_T f(x)).
    for x, (q, old, d) in C.items():
        if T(x):
            j = q + int(f == 2)
            h[j] += e
            col = {
                (1, y): b * p**a * (-1 if f == 2 else 1) for (y, b) in d.items() if T(y)
            }
            if col:
                cols[j].append(col)
        if S(x):
            h[q] += a
            col = {(0, y): b * p**e for (y, b) in d.items() if S(y)}
            z = Counter()
            if f in (0, 1):
                for y, b in d.items():
                    if T(y):
                        z[1, y] += b
            else:
                for y, b in d.items():
                    if T(y):
                        for t, v in C[y][2].items():
                            z[1, t] -= b * v
            for y, b in z.items():
                if b:
                    col[y] = b
            if col:
                cols[q].append(col)
    for q, v in cols.items():
        z = loglen(p, a + e, v)
        h[q] -= z
        h[q - 1] -= z
    assert min(h.values(), default=0) >= 0
    return h


def onecase(F0, F1, p, a, e):
    """Check the common three-step increment beginning at the stated cutoff."""
    F = matchings(F0, F1)
    M = len(F)
    K = max(1, (M - 1) // 2)
    counted = 0
    for X in "ABC":
        V = [{} for _ in range(3)]
        for k in range(max(0, K - 1), K + 10):
            C = lifted(X, k, F)
            for f in range(3):
                V[f][k] = mixed(C, f, p, a, e)
                counted += 1
        for f in range(3):
            indices = sorted({j for vector in V[f].values() for j in vector})

            def delta(i):
                return [V[f][i + 3][j] - V[f][i][j] for j in indices]

            for k in range(K + 1, K + 7):
                assert delta(k) == delta(K), (X, F0, F1, M, K, f, k, delta(k), delta(K))
    return (M, counted)


def go(trials):
    """Generate deterministic nested exterior samples."""
    R = Random(5921)
    total = 0
    report = []
    for i in range(trials):
        ext = [1 << j for j in range(3, 6 + i % 2)]
        E = [x + y for (x, y) in combinations(ext, 2)] + [
            x + y for x in (1, 2, 4) for y in ext
        ]
        F1 = tuple(R.sample(E, i % 7 + 2))
        F0 = tuple(R.sample(F1, R.randrange(len(F1))))
        (p, a, e) = [(2, 1, 2), (3, 2, 3), (5, 1, 1)][i % 3]
        (M, N) = onecase(F0, F1, p, a, e)
        total += N
        report.append(M)
        print("pair", i + 1, "M", M, "p,a,e", (p, a, e), "edge masks", F0, F1)
    print("mixed length vectors", total, "M range", min(report), max(report))
    assert total == 99 * trials


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without optimization to enable checks")
    go(30)

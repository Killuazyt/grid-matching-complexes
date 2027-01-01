"""Mixed length checks, with the suspension sign and relative exterior deletions."""

from collections import Counter, defaultdict
from itertools import product
from random import Random

from check_refinement import add, linear, model, state, test_pairs


def image_length(cols, p, h):
    # Eliminate unit entries over Z/p^h. If the remaining matrix has only
    # multiples of p, divide its entries and lower h by one.
    cols = [dict(col) for col in cols if col]
    answer = 0
    while cols and h > 0:
        N = p**h
        pivots = {}
        pending = []

        def clear(col):
            while True:
                j = next((i for i in col if i in pivots), None)
                if j is None:
                    return col
                add(col, pivots[j], -col[j], N)

        for col in cols:
            clear(col)
            j = next((i for i, v in col.items() if v % p), None)
            if j is None:
                if col:
                    pending.append(col)
            else:
                inv = pow(col[j], -1, N)
                pivots[j] = {i: (v * inv) % N for i, v in col.items() if v % N}
                answer += h
        cols = []
        for col in pending:
            clear(col)
            low = {i: (v % N) // p for i, v in col.items() if v % N}
            if low:
                cols.append(low)
        h -= 1
    return answer


def test_elimination():
    rng = Random(401)
    z = 0
    for p, h in [(2, 1), (2, 2), (2, 3), (3, 1), (3, 2)]:
        N = p**h
        for i in range(36):
            m = rng.randrange(1, 5)
            n = rng.randrange(1, 4)
            cols = [
                {k: rng.randrange(-3 * N, 3 * N + 1) for k in range(m)}
                for _ in range(n)
            ]
            count = len(
                {
                    tuple(sum(c[k] * t for c, t in zip(cols, w)) % N for k in range(m))
                    for w in product(range(N), repeat=n)
                }
            )
            assert p ** image_length(cols, p, h) == count
            z += 1
    print(z, "finite image computations agree with direct enumeration.", flush=True)


def extension(F, r, m, E, raw, shift=0):
    zeroAB = m < 0 and F in "AB"
    if zeroAB:
        assert r in (1, 2) and not raw and m == -1
    t = 0 if zeroAB else m
    A = state(F, r, t) if t >= 0 else {"virtual": (0, 3, {})}
    basis = defaultdict(list)
    d = {}
    for sig, U in E.items():
        lists, pi = model(F, r, t, U, raw)
        if zeroAB:
            lists = [row[:1] if len(row) == 2 else [] for row in lists]
        for i, row in enumerate(lists):
            for z in row:
                x = (sig, z)
                basis[len(sig) + i + shift].append(x)
                out = {}
                old = linear(pi.__getitem__, A[z][2])
                add(
                    out,
                    {(sig, j): v for j, v in old.items()},
                    (-1) ** (len(sig) + shift),
                )
                for j in range(len(sig)):
                    face = sig[:j] + sig[j + 1 :]
                    if face in E:
                        q = model(F, r, t, E[face], raw)[1].get(z, {})
                        add(
                            out,
                            {(face, y): v for y, v in q.items()},
                            (-1) ** (j + shift),
                        )
                d[x] = out
    for x, w in d.items():
        assert not linear(d.__getitem__, w)
    return basis, d


def mixed_map(F, r, m, P, Q, mode, raw):
    (a, d), (b, g) = P, Q
    h = {}
    for sig, z in d:
        x = (sig, z)
        out = {}
        if mode is None:
            if x in g:
                out[x] = 1
        else:
            for j in range(len(sig)):
                face = sig[:j] + sig[j + 1 :]
                if face in mode:
                    q = model(F, r, 0 if m < 0 and F in "AB" else m, mode[face], raw)[
                        1
                    ].get(z, {})
                    add(out, {(face, y): v for y, v in q.items()}, (-1) ** j)
        h[x] = out
    for i, row in a.items():
        for x in row:
            assert all(y in b.get(i, []) for y in h[x])
            assert linear(g.__getitem__, h[x]) == linear(h.__getitem__, d[x])
    return h


def lengths(P, Q, f, pae, omit=False):
    p, a, e = pae
    (s, d), (t, g) = P, Q
    lam = Counter()
    ch = Counter()

    def tag(out, side, k=1):
        return {(side, y): v * k for y, v in out.items()}

    for i in sorted(set(s) | set(t)):
        rows = len(s.get(i, [])) + len(t.get(i, []))
        ch[i] = a * len(s.get(i, [])) + e * len(t.get(i, []))
        cols = [tag(d[x], 0) for x in s.get(i + 1, [])]
        cols.extend(tag(g[y], 1) for y in t.get(i + 1, []) if not (omit and y in d))
        for x in s.get(i, []):
            col = tag(f[x], 1, -1)
            col[0, x] = p**a
            cols.append(col)
        cols.extend({(1, y): p**e} for y in t.get(i, []))
        lam[i] = rows * (a + e) - image_length(cols, p, a + e)
        assert 0 <= lam[i] <= ch[i], (lam, ch)
    H = Counter()
    for i in range(max(ch.keys(), default=0) + 2):
        H[i] = lam[i] + lam[i - 1] - ch[i - 1]
        assert H[i] >= 0
    return +H


def probe(F, r, m, pair, pae, raw=False):
    small, large, rel = pair
    S, B, C = [extension(F, r, m, E, raw) for E in pair]
    D = extension(F, r, m, small, raw, 1)
    res = Counter()
    for j, (P, Q, mode) in enumerate(((S, B, None), (B, C, None), (C, D, small))):
        f = mixed_map(F, r, m, P, Q, mode, raw)
        H = lengths(P, Q, f, pae)
        if j < 2 and not raw:
            assert lengths(P, Q, f, pae, True) == H
        res.update({(j, i): n for i, n in H.items()})
    return res


def check_mixed():
    compare = counter = affine = 0
    for num, pair in enumerate(test_pairs()):
        M = len(pair[1])
        for F in "ABC":
            for r in range(1, 4) if F == "C" else range(3):
                shift = int(F == "C" and r == 3)
                start = max(0, (M - 2) // 2) if F == "C" else M - 1
                pae = [(2, 1, 2), (3, 2, 1), (2, 2, 3)][(num + r) % 3]
                values = []
                for n in range(max(start + 4, 4)):
                    m = n - shift
                    res = probe(F, r, m, pair, pae)
                    counter += 3
                    if 0 <= m <= 2:
                        old = probe(F, r, m, pair, pae, True)
                        assert old == res, (num, F, r, m, pae, old, res)
                        compare += 3
                    values.append(res)
                for n in range(start, len(values) - 2):
                    a, b, c = values[n : n + 3]
                    for j in set(a) | set(b) | set(c):
                        assert a[j] + c[j] == 2 * b[j], (num, F, r, n, pae, j, a, b, c)
                    affine += 3
        print("Exterior", num + 1, "of size", M, "passed.", flush=True)
    print(
        compare,
        "raw/reduced comparisons,",
        counter,
        "refined mixed complexes,",
        affine,
        "second-difference checks.",
        flush=True,
    )


def check_power_maps():
    checks = 0
    for p in (2, 3):
        for a, e, h, j in product(range(1, 5), repeat=4):
            for k in range(max(0, h - j), h + 1):
                # Chain maps on two-term complexes with H_0 = Z/p^j, Z/p^h.
                P = ({0: ["x"], 1: ["z"]}, {"x": {}, "z": {"x": p**j}})
                Q = ({0: ["y"], 1: ["w"]}, {"y": {}, "w": {"y": p**h}})
                f = {"x": {"y": p**k}, "z": {"w": p ** (k + j - h)}}
                H = lengths(P, Q, f, (p, a, e))
                incoming = max(0, min(e, h) - k - max(0, j - a))
                expected = min(j, a) + min(h, e) - incoming
                assert (H[0], H[1]) == (expected, expected)
                checks += 1
    print(
        checks,
        "cyclic mixed-coefficient maps agree with direct connecting-image lengths.",
    )


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without optimization to enable checks")
    test_elimination()
    check_power_maps()
    check_mixed()

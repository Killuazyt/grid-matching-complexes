"""Direct seam chain matrices and involutions, transcribed from the mathematical state lists."""

import argparse
from collections import Counter, defaultdict
from functools import lru_cache
from itertools import combinations_with_replacement, product
from time import perf_counter

from character import W, index, p
from direct import addmul, smith_small
from morse import bits, size


def rev(mask):
    return (mask & 2) | ((mask & 1) << 2) | ((mask & 4) >> 2)


@lru_cache(None)
def state(i, k):
    records = []

    def add(q, r, bd=()):
        a = len(records)
        records.append((q, r, bd))
        return a

    def edge(a, r):
        return add(1, r, ((a, 1),))

    def diff(a, b, r, q=1):
        return add(q, r, ((a, 1), (b, -1)))

    if i == 0:
        add(0, 7)
    if i == 2:
        add(0, 3)
    if i == 3:
        x = add(0, 0)
        diff(edge(x, 4), edge(x, 3), 7, 2)
    if i == 4:
        diff(add(0, 6), add(0, 5), 7)
    if i == 5:
        x = add(0, 0)
        diff(edge(x, 1), edge(x, 6), 7, 2)
        edge(x, 2)
    if i == 7:
        if k == 0:
            edge(add(0, 3), 7)
        else:
            word = [1 << ((a + k + 1) % 3) for a in range(k)]
            v = [add(0, r) for r in word]
            for a in range(1, k):
                diff(v[a], v[a - 1], word[a] | word[a - 1])
            edge(v[-1], 7)
    if i in (1, 6):
        u = p(k)
        ell = int(k % 3 == 1)
        bb = 0 if k % 3 == 2 else 1
        if i == 1:
            v = {a: add(0, 2 if ell and a == 0 else 0) for a in range(u + 1)}
            alpha = {a: diff(v[a], v[a - 1], 3) for a in range(1, u + 1)}
            beta = {a: edge(v[a], 5) for a in range(bb, u + 1)}
            gamma = {a: edge(v[a - 1], 6) for a in range(1, u + 1)}
            edge(v[u], 3)
            edge(v[u], 6)
        else:
            v = {a: add(0, 0) for a in range(ell, u + 1)}
            alpha = {a: diff(v[a], v[a - 1], 1) for a in range(ell + 1, u + 1)}
            alpha[ell] = edge(v[ell], 1)
            beta = {a: edge(v[a], 2) for a in range(bb, u + 1)}
            gamma = {a: edge(v[a - 1], 4) for a in range(ell + 1, u + 2)}
            if ell:
                gamma[1] = add(1, 5)
            diff(alpha[ell], edge(v[ell], 6), 7, 2)
            diff(gamma[u + 1], edge(v[u], 3), 7, 2)
        for a in range(1, u + 1):
            add(2, 7, ((alpha[a], 1), (beta[a], -1), (gamma[a], 1)))
    return records


@lru_cache(None)
def centers(eps, refl, S, T):
    out = []
    if refl:
        T = rev(T)
    for V, H, K in product(
        (0, 1, 2) if eps else (0,), range(8), range(8) if eps else (0,)
    ):
        vert = (0, 3, 6)[V]
        if S & H or T & (K if eps else H):
            continue
        if H & K or vert & (H | K):
            continue
        z = V | (H << 2) | (K << 5)
        out.append(z)
    return out


@lru_cache(None)
def swap_center(z, eps, refl):
    targets = []
    for b in bits(z):
        i = b.bit_length() - 1
        if i < 2:
            j = 1 - i if refl else i
        else:
            r = (i - 2) % 3
            if refl:
                r = 2 - r
            j = 2 + r + 3 * int(eps and i < 5)
        targets.append(j)
    neg = sum(
        1 for a in range(len(targets)) for b in range(a) if targets[b] > targets[a]
    )
    return sum(1 << k for k in targets), (-1) ** neg


def rank(cols):
    piv = {}
    res = []
    for c in cols:
        c = dict(c)
        while c:
            k = max(c)
            if k not in piv:
                break
            addmul(c, piv[k], -c[k])
        if c and abs(c[k]) == 1:
            piv[k] = {r: u * c[k] for r, u in c.items()}
        elif c:
            res.append(c)
    for c in res:
        while True:
            k = max((r for r in c if r in piv), default=None)
            if k is None:
                break
            addmul(c, piv[k], -c[k])
    ds = smith_small([c for c in res if c])
    assert all(d == 1 for d in ds), ds
    return len(piv) + len(ds)


def insert(piv, x, v=0):
    while x:
        i = x.bit_length()
        if i not in piv:
            piv[i] = (x, v)
            return 0
        y, w = piv[i]
        x ^= y
        v ^= w
    return v


def mod2_delta(dq, dnext, trans):
    piv = {}
    bounds = {}
    ids = {a: 1 << i for i, a in enumerate(dq)}
    to = {a: 1 << i for i, a in enumerate({r for col in dq.values() for r in col})}
    images = {a: ids[a] ^ ids[trans[a][0]] for a in ids}
    for col in dnext.values():
        insert(bounds, sum(ids[a] for a in col))
    rank_initial = len(bounds)
    for a, col in dq.items():
        cy = insert(piv, sum(to[r] for r in col), images[a])
        if cy:
            insert(bounds, cy)
    return len(ids) - len(piv) - rank_initial - 2 * (len(bounds) - rank_initial)


@lru_cache(None)
def seam(X, Y, eps, refl):
    i, k = X
    j, l = Y
    XX = state(*X)
    YY = state(*Y)
    N = len(YY)
    diagonal = X == Y
    groups = defaultdict(dict)
    trans = {}
    for x, (u, S, dx) in enumerate(XX):
        for y, (v, T, dy) in enumerate(YY):
            for z in centers(eps, refl, S, T):
                q = size(z)
                a = ((x * N + y) << 8) + z
                bd = {a ^ b: (-1) ** h for h, b in enumerate(bits(z))}
                for r, val in dx:
                    bd[a + ((r - x) * N << 8)] = val * (-1) ** q
                for r, val in dy:
                    bd[a + ((r - y) << 8)] = val * (-1) ** (q + u)
                groups[u + v + q][a] = bd
                if diagonal:
                    Z, sgn = swap_center(z, eps, refl)
                    trans[a] = (((y * N + x) << 8) + Z, sgn * (-1) ** (u * v))
    exception = (i, j) in {(1, 6), (6, 1), (4, 4)}
    target = (
        index(i)
        + index(j)
        + (1 + int(i + j >= 7) - int(exception) if eps else (i + j) // 8)
    )
    betti = Counter({q: len(mat) for q, mat in groups.items()})
    alt = 0
    for q, cols in list(groups.items()):
        r = rank(cols.values())
        betti[q] -= r
        betti[q - 1] -= r
        for a, bd in cols.items():
            assert all(b in groups[q - 1] for b in bd)
            if diagonal:
                A, f = trans[a]
                assert trans[A] == (a, f)
                assert {
                    trans[b][0]: trans[b][1] * v * f for b, v in bd.items()
                } == cols[A]
                if A == a:
                    alt += (-1) ** q * f
    assert all(q == target or r == 0 for q, r in betti.items()), (
        X,
        Y,
        eps,
        refl,
        target,
        betti,
    )
    if diagonal:
        delta = mod2_delta(groups[target], groups[target + 1], trans)
        expect = W(i, k, eps, "h" if refl else "k")
        mu = int(i >= 4 + eps) if refl else int(eps or i != 0)
        assert delta == expect, (X, eps, refl, delta, expect)
        assert alt == (-1) ** (index(i) + mu) * expect, (X, eps, refl, alt, expect)
    return (
        sum(map(len, groups.values())),
        target,
        betti[target],
        delta if diagonal else 0,
        (-1) ** target * alt,
    )


def run(kmax=3, diag=False):
    states = [
        (i, k) for i in range(8) for k in range(kmax + 1 if i in (1, 6, 7) else 1)
    ]
    pairs = (
        [(a, a) for a in states]
        if diag
        else list(combinations_with_replacement(states, 2))
    )
    for eps, refl in product(range(2), repeat=2):
        t = perf_counter()
        count = sum(seam(a, b, eps, refl)[0] for a, b in pairs)
        print(
            "eps",
            eps,
            "reflection",
            refl,
            "pairs",
            len(pairs),
            "basis",
            count,
            "time",
            round(perf_counter() - t, 3),
            flush=True,
        )


def lift(n):
    from character import genpaths, ordinary

    m, e = divmod(n, 2)
    path = genpaths(n)
    D = ordinary(n, path)
    for flip in (0, 1):
        ranks = Counter()
        tau = Counter()
        delta = Counter()
        for (i, k, z), a in path[m].items():
            X = i, k
            _, q, b, d, t = seam(X, X, e, flip)
            if d:
                # Translating both states by z conjugates the swap to (-1)^z times the old one.
                delta[2 * z + q - 1] += a * d
                tau[2 * z + q - 1] += a * t * (-1) ** z
            for (j, l, u), c in path[m].items():
                Y = j, l
                # All oriented families are balanced, except A and the symmetric J7.
                # Simultaneous reflection does not change ranks.
                balanced = i >= 2 or j >= 2
                if balanced:
                    assert a * c % 2 == 0
                for r in (0, 1) if balanced else (flip,):
                    _, q, b, _, _ = seam(min(X, Y), max(X, Y), e, r)
                    if b:
                        ranks[z + u + q - 1] += a * c * b // (1 + balanced)
        assert ranks == D, (ranks, D)
        print(
            n,
            "eta" if flip else "kappa",
            "D",
            dict(ranks),
            "delta",
            dict(delta),
            "tau",
            dict(tau),
            flush=True,
        )


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without optimization to enable checks")
    arg = argparse.ArgumentParser()
    arg.add_argument("--max", type=int, default=3)
    arg.add_argument("--diagonal", action="store_true")
    arg.add_argument("--lift", type=int, default=0)
    cfg = arg.parse_args()
    if cfg.lift:
        lift(cfg.lift)
    else:
        run(cfg.max, cfg.diagonal)

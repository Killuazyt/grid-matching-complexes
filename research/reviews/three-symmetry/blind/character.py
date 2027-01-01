"""Orbit-graph Euler characteristic and transition tests, no calls to the manuscript's software."""

from collections import Counter
from functools import lru_cache

from direct import rs


def fold_euler(n, g):
    adj, _ = rs(n, g, "fixed")

    @lru_cache(None)
    def total(B):
        if not B:
            return 1
        v = B & -B
        r = B - v
        return total(r) - total(r & adj[v.bit_length() - 1])

    value = -total((1 << len(adj)) - 1)
    total.cache_clear()
    return value


def s(k):
    return (2 * k + 2) // 3


def c(k):
    return 2 * k // 3


def p(k):
    return (2 * k + 1) // 3


def rank(i, k):
    return (1, s(k) + 1, 1, 0, 1, 1, s(k) + 1, 0)[i]


def children(i, k):
    return (
        ((1, 0, 0, 1),),
        ((1, k + 1, 1, 1), (2, 0, 2, 2 * s(k))),
        ((3, 0, 0, 1), (2, 0, 1, 1)),
        ((4, 0, 2, 1),),
        ((5, 0, 0, 1), (2, 0, 1, 1)),
        ((6, 0, 1, 1), (7, 0, 2, 1)),
        ((6, k + 1, 1, 1), (7, 0, 2, 2 * s(k))),
        ((7, k + 1, 1, 1), (0, 0, 2, c(k))),
    )[i]


def genpaths(limit):
    states = Counter({(0, 0, 0): 1})
    result = [states]
    for n in range(1, limit + 1):
        after = Counter()
        for (i, k, d), u in states.items():
            for t, m, h, w in children(i, k):
                if w:
                    after[t, m, d + h] += u * w
        states = after
        result.append(states)
    return result


def index(i):
    return (0, 1, 0, 1, 0, 1, 1, 0)[i]


def W(i, k, eps, g):
    return [
        (1, 1, 1, 1),
        (p(k), p(k) + 2, s(k) + 1, s(k) + 1),
        (0, 1, 1, 0),
        (1, 0, 0, 0),
        (1, 0, 1, 0),
        (1, 0, 1, 1),
        (p(k) + 2, p(k), s(k) + 1, s(k) + 1),
        (1, s(k), 0, 1 + c(k)),
    ][i][2 * eps + (g == "h")]


def ordinary(n, path):
    result = Counter()
    for (i, k, d), w in path[n].items():
        if rank(i, k):
            result[d + index(i) - 1] += w * rank(i, k)
    return result


def spheres(n, g, path):
    res = Counter()
    if g == "r":
        if n % 3 != 2:
            res[n - 1, 2 * (n // 3) - 1] += 1
    else:
        m, eps = divmod(n, 2)
        for (i, k, z), w in path[m].items():
            lead = z + index(i)
            # From the assembly degree lemma for identical paths.
            deg = (
                2 * lead
                + (eps + int(2 * i >= 7) - int(i == 4) if eps else 2 * i // 8)
                - 1
            )
            fix = lead - 1
            if g == "k":
                if i or eps:
                    fix += 1
            elif i >= 4 + eps:
                fix += 1
            value = w * W(i, k, eps, g)
            if value:
                res[deg, fix] += value
    return res


def check(limit=150):
    path = genpaths(limit)
    for n in range(1, limit + 1):
        D = ordinary(n, path)
        assert sorted(D) == list(range(n - 1, n + n // 10))
        traces = {}
        fixed = {}
        lattice = {}
        for g in "rkh":
            Dlt = Counter()
            T = Counter()
            F = Counter()
            for (d, f), w in spheres(n, g, path).items():
                if n >= 2:
                    assert d > f >= 0, (n, g, d, f, w)
                Dlt[d] += w
                T[d] += w * (1 if (d - f) % 2 == 0 else -1)
                F[f] += w
            for d in set(D) | set(Dlt):
                e = d + 1 - n
                assert Dlt[d] <= D[d] and (D[d] - Dlt[d]) % 2 == 0
                assert (abs(T[d]) != Dlt[d]) == bool(
                    g == "k" and not n % 2 and e > 0 and not e % 2 and n >= 10 * e + 4
                )
            alt = sum((1 if d % 2 == 0 else -1) * t for d, t in T.items())
            assert alt == fold_euler(n, g), (n, g, alt, fold_euler(n, g))
            if n >= 2 and g != "r":
                m = n // 2
                start = 1 if g == "k" else 0
                stop = (
                    (m + (0 if n % 2 else -2)) // 10 + 1
                    if g == "k"
                    else (m + (4 if n % 2 else 2)) // 10
                )
                assert sorted(F) == [m - 1 + k for k in range(start, stop + 1)]
            traces[g] = T
            fixed[g] = F
            lattice[g] = Dlt
        for d, a in D.items():
            for i in (-1, 1):
                for j in (-1, 1):
                    b = (
                        a
                        + i * traces["r"][d]
                        + j * traces["k"][d]
                        + i * j * traces["h"][d]
                    )
                    assert b >= 0 and not b % 4
        if n in [10, 13, 16, 24]:
            print(
                n,
                "ordinary",
                dict(D),
                "tau",
                traces,
                "delta",
                lattice,
                "fixed",
                fixed,
                flush=True,
            )
    print("All comparisons succeeded through", limit)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without optimization to enable checks")
    check()

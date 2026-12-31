"""Finite checks for the 7-primary groups on 21 and 23 points.

Python 3.9+, standard library. No decomposition matrices or boundary matrices.
Use the ordinary chain characters in the paper. Multiplicities are retained
in every sum, including both endpoints of the paired tableau count.
"""

from collections import Counter, defaultdict
from functools import lru_cache
from itertools import product, groupby
from math import factorial, prod

P = 7

V, W, Y, U = WORDS = (
    "01260154326015432601560",
    "01260154323601254601560",
    "01236012546015432601560",
    "01236012543601254601560",
)


def partitions(n, maximum=None):
    if not n:
        yield ()
        return
    top = n if maximum is None else min(n, maximum)
    for a in range(top, 0, -1):
        for tail in partitions(n - a, a):
            yield (a,) + tail


def transpose(lam):
    return tuple(sum(a >= i for a in lam) for i in range(1, lam[0] + 1))


def degree(lam):
    cols = transpose(lam)
    return factorial(sum(lam)) // prod(
        a + cols[j] - i - j - 1 for i, a in enumerate(lam) for j in range(a)
    )


def almost(lam):
    cols = transpose(lam)
    return all(a == cols[i] + 1 for i, a in enumerate(lam) if a > i)


def horizontal(lam, mu):
    if len(lam) < len(mu):
        return False
    b = mu + (0,) * (len(lam) - len(mu))
    return all(x >= y >= z for x, y, z in zip(lam, b, lam[1:] + (0,)))


def moments(lam):
    c = [j - i for i, a in enumerate(lam) for j in range(a)]
    return sum(c), sum(x * x for x in c)


def chains(n, t):
    """Return four Counters of ordinary shapes passing both moment tests."""
    selected = {}
    for k in range(t - 1, t + 3):
        choices = [x for x in partitions(2 * k) if almost(x)]
        keep = Counter()
        total = 0
        for lam in partitions(n):
            m = sum(horizontal(lam, mu) for mu in choices)
            if not m:
                continue
            total += m * degree(lam)
            c, s = moments(lam)
            if k == t:
                assert c > 0  # rational homology vanishes here
            if c % P == 0 and (3 * s - n * (n - 1) // 2) % P == 0:
                keep[lam] = m
        assert total == factorial(n) // (factorial(n - 2 * k) * 2**k * factorial(k))
        selected[k] = keep
        print(
            "C", k, "filtered shapes, with multiplicity", len(keep), sum(keep.values())
        )
    return selected


@lru_cache(None)
def remove(lam):
    result = []
    for i, a in enumerate(lam):
        if i + 1 < len(lam) and a == lam[i + 1]:
            continue
        part = (a - 1,) if a > 1 else ()
        result.append(((a - 1 - i) % P, lam[:i] + part + lam[i + 1 :]))
    return tuple(result)


def contained(lam, mu):
    return len(lam) <= len(mu) and all(a <= b for a, b in zip(lam, mu))


def paired(n, endpoints):
    """At level k a state (a,b) has sizes k and n-k.

    The first tableau grows within an allowed shape. The second shrinks
    from an allowed shape and remembers its multiplicity. Read the second
    half backwards with the coordinates interchanged to count completions.
    """

    @lru_cache(None)
    def add(lam):
        result = []
        for i, a in enumerate(lam + (0,)):
            if i and lam[i - 1] == a:
                continue
            b = lam[:i] + (a + 1,) + lam[i + 1 :]
            if any(contained(b, mu) for mu in endpoints):
                result.append(((a - i) % P, b))
        return tuple(result)

    def steps(a, b):
        for (i, c), (j, d) in product(add(a), remove(b)):
            if (i + j) % P == 0:
                yield str(i), c, d

    h = n // 2
    tables = [Counter({((), mu): m for mu, m in endpoints.items()})]
    for _ in range(n):
        new = Counter()
        for (a, b), m in tables[-1].items():
            for _, c, d in steps(a, b):
                new[c, d] += m
        tables.append(new)
    # All possible splittings of a path give the same total.
    totals = {
        sum(m * tables[n - k][b, a] for (a, b), m in layer.items())
        for k, layer in enumerate(tables)
    }
    assert len(totals) == 1
    (total,) = totals
    print("Paired paths", total)
    print("States through midpoint", [len(x) for x in tables[: h + 2]])
    print("Midpoint survivors", sum((b, a) in tables[n - h] for a, b in tables[h]))
    return total, tables, steps


def dual(w):
    return "".join(str(-int(i) % P) for i in reversed(w))


def projections(w):
    return tuple("".join(i for i in w if int(i) in (a, (a + 1) % P)) for a in range(P))


@lru_cache(None)
def weight(lam, w):
    """Number of standard tableaux for (lam,w), by last letter."""
    if not w:
        return int(not lam)
    return sum(weight(b, w[:-1]) for i, b in remove(lam) if str(i) == w[-1])


def spectrum(chains, w):
    return {
        k: Counter(
            {lam: m * weight(lam, w) for lam, m in shapes.items() if weight(lam, w)}
        )
        for k, shapes in chains.items()
    }


def equal_pairs(w):
    return sum(len(list(run)) // 2 for _, run in groupby(w))


def ideals(w):
    """Class size by adding one admissible occurrence at each step."""
    prereq = [
        sum(
            1 << i
            for i, a in enumerate(w[:j])
            if (int(a) - int(b)) % P in (0, 1, P - 1)
        )
        for j, b in enumerate(w)
    ]
    states = Counter({0: 1})
    for _ in w:
        new = Counter()
        for mask, m in states.items():
            for j, need in enumerate(prereq):
                if not mask & (1 << j) and need & mask == need:
                    new[mask | (1 << j)] += m
        states = new
    assert len(states) == 1
    return states[(1 << len(w)) - 1]


def check21():
    n, t = 21, 8
    print("n =", n)
    C = chains(n, t)
    L = C[9]
    total, tables, steps = paired(n, L)
    assert total == 57344

    # Enumerate just the complete paired paths. The membership test below
    # discards a prefix only if its remaining number of completions is zero.
    occurrences = Counter()

    def visit(a, b, w, start):
        if not b:
            occurrences[w] += start * L[a]
            return
        for x, c, d in steps(a, b):
            if (d, c) in tables[n - len(w) - 1]:
                visit(c, d, w + x, start)

    for mu, m in L.items():
        visit((), mu, "", m)
    assert sum(occurrences.values()) == total
    classes = defaultdict(list)
    for w in occurrences:
        classes[projections(w)].append(w)
    assert len(classes) == 138 and len(occurrences) == 16121
    print("Classes", len(classes), "paired words", len(occurrences))

    rows = Counter()
    counts = Counter()
    for group in classes.values():
        w = max(group, key=equal_pairs)
        assert len(group) == ideals(w)
        S = spectrum(C, w)
        ranks = [sum(S[k].values()) for k in range(7, 11)]
        m = ranks[2]
        assert ranks == [5 * m, 4 * m, m, 0]
        assert m in (1, 2, 4) and 2 ** equal_pairs(w) % m == 0
        assert S[9] == {(8, 7, 2, 1, 1, 1, 1): m}
        assert all(moments(lam)[0] == 21 for lam in S[9])
        reverse = sum(a * weight(lam, dual(w)) for lam, a in L.items())
        assert all(occurrences[x] == m * reverse for x in group)
        rows[m] += 1
        counts[m] += len(group)
    assert rows == {1: 61, 2: 62, 4: 15}
    assert counts == {1: 7840, 2: 6916, 4: 1365}
    print("Classes and words by rank", sorted(rows.items()), sorted(counts.items()))


def check23():
    n, t = 23, 9
    print("n =", n)
    C = chains(n, t)
    total, _, _ = paired(n, C[10])
    assert total == 63993314
    ranks = {}
    sizes = {}
    signatures = {}
    for w in WORDS:
        signatures[w] = projections(w)
        s = signatures[w]
        assert s[:3] + s[4:] == (
            "010101010",
            "1212121",
            "23232",
            "54545",
            "6565656",
            "060606060",
        )
        S = spectrum(C, w)
        ranks[w] = tuple(sum(S[k].values()) for k in range(8, 12))
        sizes[w] = ideals(w)
        print(w, s[3], ranks[w], sizes[w])
        if w == V:
            assert S[9] == S[10] == {(8, 5, 5, 5): 1, (8, 4, 4, 4, 1, 1, 1): 1}
            assert sorted(moments(lam)[0] for lam in S[9]) == [7, 28]
        if w == U:
            assert S[10] == {(8, 4, 4, 4, 1, 1, 1): 1}
    assert [signatures[w][3] for w in WORDS] == ["4343", "4334", "3443", "3434"]
    assert list(ranks.values()) == [
        (0, 2, 2, 0),
        (0, 1, 2, 0),
        (2, 5, 4, 0),
        (1, 2, 1, 0),
    ]
    assert list(sizes.values()) == [3456026, 2919574, 2919574, 3456026]
    reverse = {V: V, W: Y, Y: W, U: U}
    assert all(projections(dual(w)) == signatures[reverse[w]] for w in WORDS)
    assert sum(sizes[w] * ranks[w][2] * ranks[reverse[w]][2] for w in WORDS) == total
    assert "323" in W
    col = "".join(
        str((j - i) % P) for j, h in enumerate((4,) * 5 + (1,) * 3) for i in range(h)
    )
    assert col == "06541065210632104321560" and projections(col) == signatures[V]
    twist = "".join(
        str((j - i) % P) for j, h in enumerate((3,) * 5 + (2,) * 4) for i in range(h)
    )
    assert twist == "06510621032143254650610" and projections(twist) == signatures[U]
    assert projections("".join(str(-int(i) % P) for i in V)) == signatures[U]


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled")
    check21()
    weight.cache_clear()
    check23()

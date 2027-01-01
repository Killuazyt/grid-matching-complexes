"""Direct arrow checks using the raw labelled grids from direct_grid.py."""

from direct_grid import add_tail, next_column, diagonal
from collections import defaultdict


def minus(a, b, c, p):
    for i, x in b.items():
        v = (a.get(i, 0) - c * x) % p
        if v:
            a[i] = v
        else:
            a.pop(i, None)


def scale(d, k, p):
    return {i: v * k % p for i, v in d.items() if v * k % p}


def present(m, F):
    return not m & ~F


def columns(Y, F, k):
    return [(i, d) for i, (q, m, d) in enumerate(Y) if q - 1 == k and present(m, F)]


def reduce(B, d, p):
    a = scale(d, 1, p)
    while a:
        i = max(a)
        if i not in B:
            B[i] = scale(a, pow(a[i], -1, p), p)
            return 1
        minus(a, B[i], a[i], p)
    return 0


def cycles(Y, F, k, p):
    """Kernel basis with explicit coordinates in the cells of the full board."""
    B = {}
    for j, d in columns(Y, F, k):
        a = scale(d, 1, p)
        c = {j: 1}
        while a:
            i = max(a)
            if i not in B:
                k0 = pow(a[i], -1, p)
                B[i] = (scale(a, k0, p), scale(c, k0, p))
                break
            u, v = B[i]
            val = a[i]
            minus(a, u, val, p)
            minus(c, v, val, p)
        else:
            yield c


def bockstein(Y, F, k):
    """Lift kernel relations modulo nine and return their divided boundaries."""
    S = {}
    for j, d in columns(Y, F, k + 1):
        a = scale(d, 1, 9)
        while True:
            i = max((i for i in a if a[i] % 3), default=None)
            if i is None:
                if a:
                    yield {h: v // 3 for h, v in a.items()}
                break
            if i not in S:
                S[i] = scale(a, pow(a[i], -1, 3), 9)
                break
            minus(a, S[i], a[i] % 3, 9)


def image(Y, F, G, k):
    assert present(F, G)
    B = {}
    for j, d in columns(Y, G, k + 1):
        reduce(B, d, 3)
    return sum(reduce(B, b, 3) for b in bockstein(Y, F, k))


def old_dim(Y, F, k, p, old):
    B = {}
    for j, d in columns(Y, F, k + 1):
        reduce(B, d, p)
    return sum(reduce(B, c, p) for c in old)


def colim(Y, family, k, p):
    """Each tested component has a constant old quotient.
    Compute its dimension and the rank retained in the colimit over F_p.
    """
    family = set(family)
    old = list(cycles(Y, 0, k, p))
    result = []
    while family:
        component = {min(family)}
        while True:
            extra = {
                G
                for G in family - component
                if any(present(G, F) or present(F, G) for F in component)
            }
            if not extra:
                break
            component.update(extra)
        family.difference_update(component)
        dims = {old_dim(Y, F, k, p, old) for F in component}
        assert len(dims) == 1
        oldrank = dims.pop()
        B = {}
        for F in sorted(component):
            for j, d in columns(Y, F, k + 1):
                reduce(B, {(F, i): v for i, v in d.items()}, p)
            links = [G for G in component if G != F and present(F, G)]
            if not links:
                continue
            for z in cycles(Y, F, k, p):
                for G in links:
                    a = {(F, i): v for i, v in z.items()}
                    a.update({(G, i): -v for i, v in z.items()})
                    reduce(B, a, p)
        F = min(component)
        retained = sum(reduce(B, {(F, i): v for i, v in z.items()}, p) for z in old)
        result.append((oldrank, retained))
    return result


def path_checks(C):
    Y = add_tail(C, "P")
    zigzag = [161, 33, 35, 34, 98]
    for p in [2, 3, 5]:
        for family in ([32, 98, 161], zigzag, [252, 253, 254]):
            ranks = colim(Y, family, 8, p)
            print("path colimit", p, family, ranks)
            assert len(ranks) == 1
            assert (ranks[0][0] == ranks[0][1]) == (p == 3 and family[0] == 252)
        for j in range(5):
            ranks = colim(Y, zigzag[:j] + zigzag[j + 1 :], 8, p)
            assert all(x == y for x, y in ranks)
    print("verified every one-object deletion of the zigzag")


def spatial_check(C, n):
    for mode in ["P", "K"]:
        Y = add_tail(C, mode)
        assert max(q - 1 for q, m, d in Y) == n + 1
        if mode == "P":
            F, G = 511 ^ 4, 511 ^ 32
        else:
            F, G = 511 ^ 1, 511 ^ 2
        H = F | G
        dims = (image(Y, F, H, n), image(Y, G, H, n), image(Y, F & G, H, n))
        print("top kernel overlap Bockstein ranks", n, mode, F, G, H, dims)
        assert dims[0] == dims[1] > 0 and dims[2] == 0
        if mode == "K" and n == 9:
            F, G = 511 ^ 1 ^ 16, 511 ^ 1 ^ 32
            H = F | G
            dims = (image(Y, F, H, n), image(Y, G, H, n), image(Y, F & G, H, n))
            print("three-triple overlap Bockstein ranks", n, mode, F, G, H, dims)
            assert dims[0] == dims[1] > 0 and dims[2] == 0


def run():
    C = [(0, 7, {})]
    for n in range(1, 12):
        C = next_column(C)
        if n == 8:
            path_checks(C)
        if n in (8, 9):
            spatial_check(C, n)
        if n >= 8:
            Y = add_tail(C, "mixed")
            ranks = []
            for F in [255, 479, 507, 511]:
                G = F | 512
                r = image(Y, F, F, n), image(Y, F, G, n), image(Y, G, G, n)
                assert r[0] == r[1] == r[2] and r[2] > 0
                ranks.append(r)
            assert len(set(ranks)) == 1
            print(
                "path-to-triangle torsion",
                n,
                "source/image/target",
                ranks[0],
                "on four boards",
            )
            for F in [495, 383]:
                assert image(Y, F, F, n) == 0 and image(Y, F | 512, F | 512, n) > 0
        if n == 11:
            for mode in ["K", "P"]:
                Y = add_tail(C, mode)
                counts = {}
                blocks = defaultdict(list)
                assert max(q - 1 for q, m, d in Y) == 13
                for q, m, d in Y:
                    col = {i: v for i, v in d.items() if Y[i][1] == m}
                    if col:
                        blocks[q, m].append(col)
                    if q - 1 == 13:
                        assert not col
                        counts[m] = counts.get(m, 0) + 1
                for cols in blocks.values():
                    assert all(x == 1 for x in diagonal(cols))
                print("degree 13 exact counts", mode, sorted(counts.items()))
                assert sorted(counts.values()) == [2] * 6


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without optimization to enable checks")
    run()

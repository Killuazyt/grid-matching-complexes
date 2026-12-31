"""Checks on the edge replacement, filler bands and square arrays. Python 3.9+."""

from collections import Counter
from itertools import combinations, product

from pentagon import require
from plane_faces import reduced, homology


def ranks(edges):
    betti, torsion = homology(reduced(edges)[1])
    require(not torsion, "unexpected torsion", edges)
    return Counter(betti)


def choose(edges):
    for k in range(len(edges) + 1):
        yield from combinations(edges, k)


def decorate(edges, B):
    new = list(set(edges) - set(B))
    for i, (u, v) in enumerate(B):
        a, b, c, d, e, f = range(4 + 6 * i, 10 + 6 * i)
        new.extend([(u, a), (a, b), (b, c), (c, v), (b, d), (d, e), (e, c), (e, f)])
    return new


def test_switch():
    count = 0
    for edges in choose(list(combinations(range(4), 2))):
        for B in choose(edges):
            if not 1 <= len(B) <= 2:
                continue
            expected = Counter()
            for T in choose(B):
                for k, v in ranks(sorted(set(edges) - set(B) | set(T))).items():
                    expected[k + 2 * len(B)] += v
            require(ranks(decorate(edges, B)) == expected, "switch", edges, B)
            count += 1
    print(count, "decorated four-vertex graphs checked")


def test_filler():
    for n in (4, 6, 7, 8, 10):
        E = [(i, n + i) for i in range(0, n, 2)]
        E += [(x + i, x + i + 1) for i in range(n - 1) for x in (0, n)]
        value = ranks(E)
        if n == 6:
            require(value == {3: 1, 4: 2}, "T_6")
        if n == 10:
            require(value[7] >= 1, "T_10")
        print("T", n, "ranks by size", dict(sorted(value.items())))


def add(v, i, t):
    return v[:i] + (v[i] + t,) + v[i + 1 :]


def near(v):
    for i in range(len(v)):
        yield add(v, i, 1)
        yield add(v, i, -1)


def check_tile(dim, dirs, bypass=False):
    origin = (4,) * dim
    sites = set(product(range(9), repeat=dim))
    used = {origin}
    pairs = []
    for v in sites:
        nonzero = [i for i, x in enumerate(v) if x != 4]
        if not nonzero:
            continue
        i = nonzero[0]
        if len(nonzero) == 1 and (i, (1 if v[i] > 4 else -1)) in dirs:
            used.add(v)
        elif v[i] in (0, 2, 5, 7):
            pairs.append((v, add(v, i, 1)))
    if bypass:
        pairs = [(a, b) for a, b in pairs if a[2:] != origin[2:]]

        def p(x, y):
            return (x, y) + origin[2:]

        for x in (2, 3):
            used.remove(p(x, 4))
        used.update(p(x, 3) for x in range(1, 5))
        pairs.append((p(2, 4), p(3, 4)))
        for x in range(9):
            rows = (5, 7) if 1 <= x <= 4 else (0, 2, 5, 7)
            for y in rows:
                pairs.append((p(x, y), p(x, y + 1)))
        for y in range(3):
            for x in (1, 3):
                pairs.append((p(x, y), p(x + 1, y)))
        if dim == 2:
            for x, y in product((1, 7), repeat=2):
                require((x, y) not in used, "unused level")
    ports = {add(origin, i, sign * 4) for i, sign in dirs}
    require({v for v in used if 0 in v or 8 in v} == ports, "ports")
    require(all(b in near(a) for a, b in pairs), "domino")
    require(used | {a for pair in pairs for a in pair} == sites, "coverage")
    require(len(used) + 2 * len(pairs) == 9**dim, "overlap")
    for v in used:
        degree = len(used.intersection(near(v)))
        expected = 1 if v in ports else (len(dirs) if v == origin else 2)
        require(degree == expected, "induced", v)
    todo = [origin]
    seen = {origin}
    while todo:
        for v in near(todo.pop()):
            if v in used - seen:
                todo.append(v)
                seen.add(v)
    require(used == seen, "disconnected")
    require(len(used) == 1 + 4 * len(dirs) + 2 * bypass, "length")


def tiles():
    for dim in (2, 3):
        for dirs in choose(list(product(range(dim), (-1, 1)))):
            check_tile(dim, dirs)
        check_tile(dim, [(0, -1), (0, 1)], True)
        print(2 ** (2 * dim) + 1, "arrays in dimension", dim, "checked")


if __name__ == "__main__":
    test_switch()
    test_filler()
    tiles()

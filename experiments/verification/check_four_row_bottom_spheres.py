"""Check the three local spherical pairings and their triangular zeros."""

from itertools import product

from check_four_row_cycles import graph, require, verify


def reflect(terms):
    reflection = dict(zip("LMNABCD", "NMLDCBA"))
    return [(s, tuple(reflection[e[0]] + e[1] for e in f)) for s, f in terms]


def pairing(terms, cochain):
    order = {e: i for i, e in enumerate(graph(3, [], []))}
    total = 0
    for s, f in terms:
        if tuple(sorted(f, key=order.get)) in cochain:
            inv = sum(order[x] > order[y] for j, x in enumerate(f) for y in f[j + 1 :])
            total += s * (-1) ** inv
    return total


def local(left, right, terms, faces):
    verify(3, left, right, terms, faces)
    e = graph(3, left, right)
    common = set(faces[0]) & set(faces[1])
    optional = set(faces[0]) ^ set(faces[1])
    require(len(common) == 3 and len(optional) == 2, "common face")
    used = {v for x in common for v in e[x]}
    link = {x for x, ends in e.items() if used.isdisjoint(ends)}
    for x in optional:
        neighbours = {y for y in link if set(e[y]).isdisjoint(e[x])}
        require(neighbours == optional - {x}, "link component", x, neighbours)
    require(link > optional, "empty other side")


def check():
    pentagon = "L1 C1 A1 M1 L2".split()
    zero = [
        (
            (-1) ** (j + h),
            (pentagon[i], pentagon[(i + 1) % 5], ("M3", "L3")[j], ("D2", "D1")[h]),
        )
        for i, j, h in product(range(5), range(2), range(2))
    ]
    pairs = [("L1", "A1"), ("N1", "C1"), ("L3", "B2"), ("N3", "D2")]
    plus = [
        ((-1) ** sum(choice), tuple(p[i] for p, i in zip(pairs, choice)))
        for choice in product(range(2), repeat=4)
    ]
    minus = reflect(plus)
    c0 = [("M1", "M3", "A1", "D1"), ("M2", "M3", "A1", "D1")]
    cp = [("N1", "N2", "A1", "B2"), ("N1", "N3", "A1", "B2")]
    cm = [("L1", "L2", "D1", "C2"), ("L1", "L3", "D1", "C2")]
    local([0, 3], [1, 2], zero, c0)
    local([0, 2, 3], [1], plus, cp)
    local([0, 1, 3], [2], minus, cm)
    require(all("M3" not in f for _, f in plus + minus), "extreme middle vertical")
    matrix = [[pairing(z, c) for z in (zero, plus, minus)] for c in (c0, cp, cm)]
    require(matrix == [[-1, 0, 0], [0, -1, 0], [0, 0, -1]], "pairing matrix", matrix)
    print("OK. Ordered pairings", matrix)


if __name__ == "__main__":
    check()

"""Verify the three short integral cycle and cocycle pairings for four rows."""
from collections import Counter
from itertools import product


def require(condition, *details):
    if not condition:
        raise ArithmeticError(details)


def graph(n, left, right):
    edges = {}
    for j in range(1, n+1):
        for i, name in enumerate("LMN"):
            edges[name+str(j)] = ((i, j), (i+1, j))
    for j in range(1, n):
        for i, name in enumerate("ABCD"):
            edges[name+str(j)] = ((i, j), (i, j+1))
    for j, rows, side in [(1, left, "l"), (n, right, "r")]:
        for i in rows:
            edges[side+str(i)] = ((i, j), (side, i))
    return edges


def verify(n, left, right, terms, cochain):
    edges = graph(n, left, right)
    index = {name: i for i, name in enumerate(edges)}
    k = len(cochain[0])

    def oriented(face):
        require(len({v for e in face for v in edges[e]}) == 2*len(face), "matching", face)
        inv = sum(index[e] > index[f] for j, e in enumerate(face) for f in face[j+1:])
        return tuple(sorted(face, key=index.get)), (-1)**inv

    boundary = Counter()
    pairing = 0
    for signed, face in terms:
        require(len(face) == k and all(e[0].isupper() for e in face), "cycle", face)
        ordered, sign = oriented(face)
        for j in range(k):
            boundary[ordered[:j]+ordered[j+1:]] += signed*sign*(-1)**j
        if ordered in cochain:
            pairing += signed*sign
    require(not any(boundary.values()), "boundary", n)
    coboundary = Counter()
    for face in cochain:
        require(face == oriented(face)[0] and len(face) == k, "orientation", face)
        used = {v for e in face for v in edges[e]}
        for name, e in edges.items():
            if used.isdisjoint(e):
                # Put the added edge first, then sort to obtain the incidence sign.
                larger, sign = oriented((name,)+face)
                coboundary[larger] += sign
    require(not any(coboundary.values()), "coboundary", n)
    require(abs(pairing) == 1, "pairing", n, pairing)
    print(f"OK. n={n}, terms={len(terms)}, cochain support={len(cochain)}, pairing={pairing}.")


def check():
    verify(1, [], [1, 2], [(1, ("M1",)), (-1, ("L1",))], [("M1",)])
    labels = "L1 M1 N1 L2 M2 N2 A1 D1".split()
    terms = []
    for sign, row in [(1, "025 156 135 246 147 037"), (-1, "256 035 024 146 047 137")]:
        for s in row.split():
            terms.append((sign, tuple(labels[int(i)] for i in s)))
    verify(2, [], range(4), terms, [("M1", "L2", "N2")])
    pentagon = "L1 C1 A1 M1 L2".split()
    terms = []
    for i, j, h in product(range(5), range(2), range(2)):
        pair = pentagon[i], pentagon[(i+1) % 5]
        terms.append(((-1)**(j+h), pair+(("M3", "L3")[j], ("D2", "D1")[h])))
    verify(3, [0, 3], [1, 2], terms,
           [("M1", "M3", "A1", "D1"), ("M2", "M3", "A1", "D1")])


if __name__ == "__main__":
    check()

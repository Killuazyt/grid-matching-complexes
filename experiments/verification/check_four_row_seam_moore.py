"""Maximal matchings at both ends and the four-row Moore space inputs.

Python 3.9+, standard-library and project modules. The seven-column
graphs are computed directly from graph edges in two sweep orders.
The calculation is independent of the labelled pair certificate.
"""

from collections import Counter
from itertools import permutations, product

from check_four_row_closures import attach, eliminate, homology
from check_four_row_pairs import Cell, require

TERMS = (("025 156 135 246 147 037", 1), ("256 035 024 146 047 137", -1))
CODES = {
    "A": ("024", 0, 9),
    "B": ("047", 4, 1),
    "C": ("156", 8, 2),
    "D": ("135", 9, 0),
    "E": ("246", 2, 8),
    "F": ("156/156", 0, 5),
    "G": ("246/246", 0, 10),
    "H": ("047/047", 10, 0),
    "I": ("246/137", 4, 2),
}
PREFIXES = {
    "2222": "ABCD",
    "224": "ABH",
    "242": "AID",
    "422": "FCD",
    "44": "FH",
    "2224": "AEBH",
    "244": "AFH",
    "424": "GBH",
}
# The two free ranks in sizes 9 and 10, and multiplicity of order three.
RANKS = {
    "1234": (15, 160, 0),
    "1243": (12, 159, 1),
    "1324": (11, 172, 1),
    "1342": (11, 166, 1),
    "1432": (13, 160, 0),
    "2143": (16, 157, 0),
    "2413": (14, 171, 1),
}


def rectangle(n):
    edges = {}
    for i in range(n):
        for r, name in enumerate("LMN"):
            edges[name + str(i + 1)] = (4 * i + r, 4 * i + r + 1)
        if i + 1 < n:
            for r, name in enumerate("ABCD"):
                edges[name + str(i + 1)] = (4 * i + r, 4 * i + r + 4)
    return edges


def patterns():
    def cycle(names):
        names = names.split()
        return {
            triple: (tuple(names[int(i)] for i in triple), sign)
            for group, sign in TERMS
            for triple in group.split()
        }

    two = cycle("L1 M1 N1 L2 M2 N2 A1 D1")
    top = cycle("A1 A2 A3 B1 B2 B3 L1 L4")
    bottom = cycle("C1 C2 C3 D1 D2 D3 N1 N4")
    four = {
        i + "/" + j: (p + q, a * b)
        for (i, (p, a)), (j, (q, b)) in product(top.items(), bottom.items())
    }
    for n, z in ((2, two), (4, four)):
        edges = rectangle(n)
        boundary = Counter()
        faces = set()
        for f, sign in z.values():
            require(len({v for e in f for v in edges[e]}) == 3 * n, "matching")
            faces.add(frozenset(f))
            for i in range(len(f)):
                boundary[f[:i] + f[i + 1 :]] += (-1) ** i * sign
        require(len(z) == len(faces), "duplicate pattern")
        require(not any(boundary.values()), "cycle")
        for code, (digits, left, right) in CODES.items():
            if digits not in z:
                continue
            f, _ = z[digits]
            used = {v for e in f for v in edges[e]}
            require(
                all(not used.isdisjoint(e) for e in edges.values()), "maximal", code
            )
            free = sum(1 << v for v in set(range(4 * n)) - used)
            require((free & 15, free >> (4 * n - 4)) == (left, right), "masks", code)
            if n == 2:
                require(bool(set(f) & {"M1", "M2"}), "middle edge", code)
            else:
                require(bool(set(f) & {"A2", "B2", "C2", "D2"}), "crossing", code)
    require(all(not any(a[0] == "M" for a in f) for f, s in four.values()), "four")
    pending = {""}
    found = set()
    while pending:
        p = pending.pop()
        if sum(map(int, p)) >= 8:
            found.add(p)
        else:
            pending.update((p + "2", p + "4"))
    require(found == PREFIXES.keys(), "prefix list")
    for word, names in PREFIXES.items():
        require(len(word) == len(names), "code length")
        last = 15
        for width, code in zip(word, names):
            digits, left, right = CODES[code]
            require(digits in (two if width == "2" else four), "code width")
            require(not (left & last), "free crossing", word)
            last = right
        require(not last, "right end", word)
    require(CODES["D"][2] == CODES["H"][2] == 0, "extension")
    print("Two cycles, nine maximal matchings and eight prefixes checked.")


def compute(sigma, reverse):
    """The third cut, between columns three and four, has type sigma."""
    edges = []
    for j in range(7):
        if j:
            perm = sigma if j == 3 else range(4)
            for r, row in enumerate(perm):
                edges.append((4 * j - 4 + r, 4 * j + row))
        edges.extend((4 * j + i, 4 * j + i + 1) for i in range(3))
    require(len(edges) == len(set(edges)) == 45, "edge count")
    if reverse:
        edges.reverse()
    active = Counter(v for e in edges for v in e)
    cells = [Cell(0, 0, {})]
    for i, j in edges:
        attach(cells, (1 << i) | (1 << j), 0)
        active[i] -= 1
        active[j] -= 1
        mask = sum(1 << v for v, val in active.items() if val)
        cells = eliminate(cells, mask)
    return homology(cells)


def orbit(sigma):
    vals = []
    for p in (sigma, tuple(sigma.index(i) for i in range(4))):
        for q in (p, p[::-1]):
            vals.append(q)
            vals.append(tuple(3 - i for i in q))
    return "".join(str(r + 1) for r in min(vals))


def verify():
    patterns()
    total = Counter()
    for sigma in permutations(range(4)):
        rep = orbit(sigma)
        a, b, t = RANKS[rep]
        expected = ({9: a, 10: b}, {9: (3,)} if t else {})
        for reverse in (False, True):
            answer = compute(sigma, reverse)
            require(answer == expected, "ranks", sigma, reverse, answer)
        total[rep] += 1
    require(sum(n * RANKS[p][2] for p, n in total.items()) == 16, "torsion cases")
    print("All 24 permutations verified in both orders. Orbit sizes", dict(total))


if __name__ == "__main__":
    verify()

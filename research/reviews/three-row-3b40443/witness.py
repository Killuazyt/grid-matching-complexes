"""Facet, seam, integral cycle and three-column link checks for §§2, 6, 7."""

from collections import Counter, defaultdict
from itertools import combinations, product

a, b, c = range(3)
TEN = [
    [(b, 3), (b, 2), (a, 2), (a, 1), (b, 1), (c, 1), (c, 2), (c, 3)],
    [(b, 6), (b, 5), (b, 4), (c, 4), (c, 5), (c, 6), (c, 7), (b, 7)],
    [(c, 9), (c, 10), (b, 10), (a, 10), (a, 9), (b, 9), (b, 8), (c, 8)],
    [(a, 3), (a, 4), (a, 5)],
    [(a, 6), (a, 7), (a, 8)],
]
TWELVE = [
    [(a, i + j) for i in (1, 2, 3, 4)] + [(b, i + j) for i in (4, 3, 2, 1)]
    for j in (0, 4, 8)
] + [[(c, i + j) for i in (1, 2, 3)] for j in (0, 3, 6, 9)]


def edge(x, y):
    return tuple(sorted((x, y)))


def adjacent(pair):
    return sum(abs(x - y) for x, y in zip(*pair)) == 1


def edges(chain, reflected):
    if reflected:
        chain = [(2 - r, j) for r, j in chain]
    after = chain[1:] + ([chain[0]] if len(chain) == 8 else [])
    return [edge(x, y) for x, y in zip(chain, after)]


def sphere():
    triangles = [tuple(sorted((i, (i + 2) % 8, (i + 5) % 8))) for i in range(8)]
    triangles += [(0, 2, 4), (0, 4, 6), (1, 3, 5), (1, 5, 7)]
    sides = defaultdict(list)
    for tri in triangles:
        for i in range(3):
            sides[tri[:i] + tri[i + 1 :]].append((tri, (-1) ** i))
    assert len(sides) == 18 and all(len(x) == 2 for x in sides.values())
    for v in range(8):
        link = [set(t) - {v} for t in triangles if v in t]
        seen = {next(iter(link[0]))}
        for _ in range(8):
            for pair in link:
                if pair & seen:
                    seen.update(pair)
        assert len(seen) == len(link)
    signs = {(0, 2, 4): 1}
    for _ in range(12):
        for (t, i), (u, j) in sides.values():
            if t in signs:
                signs[u] = -i * j * signs[t]
            if u in signs:
                signs[t] = -i * j * signs[u]
    assert len(signs) == 12 and signs[0, 2, 4] == 1
    for (t, i), (u, j) in sides.values():
        assert i * signs[t] + j * signs[u] == 0
    print("Oriented antiprism", sorted(signs.items()))
    return signs


def layout(letter, signs):
    if letter == "I":
        return 1, {edge((a, 1), (b, 1)), edge((b, 1), (c, 1))}, {edge((b, 1), (c, 1))}
    if letter.startswith("H"):
        width, blocks = 12, TWELVE
        marks = ["257", "136", "136"] + ["0"] * 4
    else:
        width, blocks = 10, TEN
        marks = ["025"] * 3 + ["1"] * 2
    used, support, facet = set(), set(), set()
    for chain, mark in zip(blocks, marks):
        part = edges(chain, letter.endswith("-"))
        vertices = {v for pair in part for v in pair}
        assert used.isdisjoint(vertices)
        used.update(vertices)
        assert all(map(adjacent, part))
        support.update(part)
        if len(chain) == 8:
            assert tuple(map(int, mark)) in signs
        facet.update(part[int(t)] for t in mark)
    covered = {v for pair in facet for v in pair}
    assert len(facet) == width + 1 and len(covered) == 2 * len(facet)
    assert used == set(product(range(3), range(1, width + 1)))
    free = used - covered
    assert not any(map(adjacent, combinations(free, 2)))
    print(letter, "uncovered", sorted(free))
    return width, support, facet


def words(signs):
    letters = ["H+", "H-", "+", "-", "I"]
    models = {t: layout(t, signs) for t in letters}
    for x, y in combinations(letters, 2):
        i, _, facet = models[x]
        j, other, _ = models[y]
        # Find a private edge internal to the common prefix or crossing its cut.
        assert i >= j and any(
            e not in other and min(v for _, v in e) <= j for e in facet
        )
    for x, y in product(letters, repeat=2):
        k, _, F = models[x]
        _, _, G = models[y]
        left = set(range(3)) - {r for e in F for r, j in e if j == k}
        right = set(range(3)) - {r for e in G for r, j in e if j == 1}
        left_options = [{a}, {c}] if x == "I" else [left]
        for previous in left_options:
            if y == "I":
                assert {a, c} - previous
            else:
                assert previous.isdisjoint(right)
    print("All ten ordered private-edge comparisons and every seam passed.")
    return models


def check_sign(sign, signs, models):
    chain = {(): 1}
    for block in TEN:
        e = edges(block, sign == "-")
        local = signs if len(block) == 8 else {(0,): 1, (1,): -1}
        chain = {
            x + tuple(e[i] for i in sub): z * y
            for x, z in chain.items()
            for sub, y in local.items()
        }
    assert len(chain) == len({frozenset(x) for x in chain}) == 6912
    boundary = Counter()
    for x, z in chain.items():
        assert len({v for pair in x for v in pair}) == 22
        assert all(map(adjacent, x))
        for i in range(11):
            boundary[x[:i] + x[i + 1 :]] += (-1) ** i * z
    assert not any(boundary.values())
    for other in ("+", "-"):
        marker = models[other][2]
        hits = [z for x, z in chain.items() if set(x) == marker]
        assert (len(hits) == 1 and abs(hits[0]) == 1) if sign == other else not hits
    covered = {v for pair in models[sign][2] for v in pair}
    vertices = list(product(range(3), range(1, 11)))
    assert not any(
        adjacent(e) and not covered.intersection(e) for e in combinations(vertices, 2)
    )
    # Last-column coverage excludes every possible join in one step.
    assert all((r, 10) in covered for r in range(3))
    print(
        "Marker",
        sign,
        len(chain),
        "terms, zero boundary, unit pairing, last column covered",
    )


def link_test():
    initial = ["47", "89", "12", "56"]
    prescribed = {
        "14": "89 56",
        "23": "47 89 56 14",
        "25": "47 89 14",
        "36": "47 89 12 14 25",
        "45": "89 12 23 36",
        "58": "47 12 14 23 36",
        "69": "47 12 14 23 25 45 58",
        "78": "12 56 14 23 25 36 45 69",
    }
    points = {str(i + 1): divmod(i, 3) for i in range(9)}
    actual = {
        i + j for i, j in combinations(points, 2) if adjacent((points[i], points[j]))
    }
    assert actual == set(initial) | set(prescribed)
    assert len(set("".join(initial))) == 8
    for new, expected in prescribed.items():
        link = [x for x in initial if set(new).isdisjoint(x)]
        assert link == expected.split()
        seen = {link[0]}
        for _ in range(len(link)):
            seen |= {j for i in seen for j in link if set(i).isdisjoint(j)}
        assert len(seen) == len(link)
        initial.append(new)
    print("All eight three-column links agree and are connected.")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without optimization to enable checks")
    cycle = sphere()
    layouts = words(cycle)
    for orientation in ("+", "-"):
        check_sign(orientation, cycle, layouts)
    link_test()

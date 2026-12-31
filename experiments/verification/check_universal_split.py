"""Check the five-cycle gadget and integral homology of small test hosts.

The argument for all hosts is in research/proofs/pentagon-splitting.md. These finite tests
do not establish the general homotopy equivalence.
"""

import sys
from collections import Counter
from itertools import combinations, combinations_with_replacement, permutations, product
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from edge_cones import Cell, compute, contract, ranks

EDGES = dict(
    zip("abcdefghij", ["01", "12", "23", "34", "40", "05", "16", "26", "37", "47"])
)
PORTS = (5, 6, 7)


def match(words):
    return len(set("".join(EDGES[x] for x in words))) == 2 * len(words)


def used(words):
    return {int(y) for x in words for y in EDGES[x] if int(y) in PORTS}


def local():
    faces = {"".join(m) for k in range(6) for m in combinations(EDGES, k) if match(m)}
    assert Counter(map(len, faces)) == {0: 1, 1: 10, 2: 28, 3: 20, 4: 1}
    for v, wanted in [("a", "cj dh hi hj"), ("e", "bi cg gi hi")]:
        link = {x.replace(v, "") for x in faces if v in x}
        assert max(map(len, link)) == 2
        assert set(wanted.split()) == {x for x in link if len(x) == 2}
    assert all(
        "f" in x or match(x + "f") for x in faces if "a" not in x and "e" not in x
    )
    c = {"be": -1, "bi": -1, "fi": -1}

    def w(x, y):
        return c.get(x + y, 0) - c.get(y + x, 0)

    assert all(
        w(x, y) + w(y, z) + w(z, x) == 0
        for f in faces
        if len(f) == 3 and len(used(f)) < 3
        for x, y, z in [f]
    )
    assert sum(w(x, y) for x, y in zip("acebd", "cebda")) == 1
    middle = dict(zip("fghij", "cdeab"))
    pairs = {}
    for u, central in middle.items():
        choices = [x for x in "abcde" if match(x + u)]
        assert len(choices) == 3
        choices.remove(central)
        assert match(choices + [u])
    for u, v in combinations(middle, 2):
        if not match(u + v):
            assert used(u) == used(v)
            continue
        choices = "".join(x for x in "abcde" if match(x + u + v))
        if len(choices) == 2:
            assert set(choices) == {middle[u], middle[v]}
        pairs[u + v] = choices
    assert pairs == dict(
        zip(
            ["fg", "fh", "fi", "fj", "gi", "gj", "hi", "hj"],
            ["cd", "d", "b", "bc", "e", "c", "ae", "a"],
        )
    )


def host_graph(n, edges):
    out = []
    for v in range(n):
        out.extend((8 * v + int(p), 8 * v + int(q)) for p, q in EDGES.values())
        for j, (a, s, b, t) in enumerate(edges):
            k = 8 * n + 2 * j
            if a == v:
                out.extend([(8 * v + s, k), (k, k + 1)])
            if b == v:
                out.append((k + 1, 8 * v + t))
    return out


def sector(labels, edges):
    vertices = []
    pairs = []
    blocks = {}
    for v, a in enumerate(labels):
        c = 5 * v
        vertices.append(c)
        for s in PORTS:
            blocks[v, s] = [c]
        if a == "E":
            continue
        vertices.append(c + 1)
        for s in (6, 7) if a == "S" else PORTS:
            y = c + s - 3
            vertices.append(y)
            pairs.append((c + 1, y))
            blocks[v, s].append(y)
        if a == "L":
            pairs.append((c + 3, c + 4))
    for v, s, w, t in edges:
        pairs.extend(product(blocks[v, s], blocks[w, t]))
    return vertices, pairs


def independence(vs, edges):
    """Enumerate all independent sets and their integer simplicial boundaries."""
    neighbours = {v: set() for v in vs}
    for i, j in edges:
        neighbours[i].add(j)
        neighbours[j].add(i)
    if not all(neighbours.values()):
        return {}
    index = {(): 0}
    cells = [Cell(0, 0, {})]
    for v in vs:
        for face in tuple(index):
            if neighbours[v].isdisjoint(face):
                f = face + (v,)
                b = {index[f[:j] + f[j + 1 :]]: (-1) ** j for j in range(len(f))}
                index[f] = len(cells)
                cells.append(Cell(len(f), 0, b))
    return ranks(contract(cells, 0), 0)


def check_host(n, edges):
    actual = compute(host_graph(n, edges))
    predicted = Counter()
    main = {}
    for labels in product("ESL", repeat=n):
        offset = n + len(edges) + labels.count("E")
        b = independence(*sector(labels, edges))
        if labels.count("E") == n:
            main = b
        predicted.update({k + offset: v for k, v in b.items()})
    assert actual.total == predicted, (n, edges, actual, predicted)
    return main, actual.total, actual.peak_cells


def examples():
    yield 1, []
    for a, b in combinations_with_replacement(PORTS, 2):
        yield 2, [(0, a, 1, b)]
    for a, b in permutations(PORTS, 2):
        yield 3, [(0, 6, 1, a), (1, b, 2, 5)]
    yield 3, [(0, 5, 1, 6), (1, 7, 2, 7), (0, 6, 2, 5)]
    yield 3, [(0, 5, 1, 5), (1, 6, 2, 5), (2, 6, 0, 6)]
    yield 4, [(0, 5, 1, 5), (0, 6, 2, 5), (0, 7, 3, 5)]
    yield (
        4,
        [
            (0, 5, 1, 5),
            (0, 6, 2, 5),
            (0, 7, 3, 5),
            (1, 6, 2, 6),
            (1, 7, 3, 6),
            (2, 7, 3, 7),
        ],
    )


def main():
    if not __debug__:
        raise RuntimeError("Enable assertions")
    local()
    for n, edges in examples():
        print(n, edges, *check_host(n, edges), flush=True)


if __name__ == "__main__":
    main()

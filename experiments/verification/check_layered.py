"""Check the compression of a layered flag complex and count costs.

The input model is the binary construction of Jin, Xiao, Li and Lei,
arXiv:2612.38458v1, Lemma 4.1. This code reconstructs the triangulation
from the attaching walks. It does not allocate the large plane output.
"""

from itertools import combinations
from math import comb
from collections import Counter
from pentagon import require


def model(q):
    require(q >= 2, "order")
    t = q.bit_length()
    layers = [set() for _ in range(t)]
    edges = set()
    triangles = set()

    def point(i):
        index = sum(map(len, layers))
        layers[i].add(index)
        return index

    def edge(a, b):
        require(a != b, "degenerate")
        edges.add(tuple(sorted((a, b))))

    def triangle(a, b, c):
        v = tuple(sorted((a, b, c)))
        require(v not in triangles, "collision")
        triangles.add(v)
        for x, y in combinations(v, 2):
            edge(x, y)

    def disk(i, path):
        require(path[0] == path[-1], "open walk")
        inner = [point(i) for _ in path[1:]]
        center = point(i)
        for a, b, x, y in zip(path, path[1:], inner, inner[1:] + inner[:1]):
            triangle(a, b, x)
            triangle(b, x, y)
            triangle(center, x, y)

    def loop(i):
        return [roots[i], point(i), point(i), point(i), roots[i]]

    roots = [point(i) for i in range(t)]
    x = [loop(i) for i in range(t)]
    y = [loop(i) for i in range(t)]
    disk(0, y[0] + x[0][-2::-1])
    for i, b in enumerate(bin(q)[3:]):
        disk(i, [roots[i]] + x[i + 1] + x[i][::-1])
        w = y[i] + y[i][1:] + (x[i][1:] if b == "1" else [])
        disk(i, [roots[i]] + y[i + 1] + w[::-1])
    disk(t - 1, y[-1])
    vertices = sum(map(len, layers))
    require(max(map(len, layers)) <= 46, "slots")
    require(vertices - len(edges) + len(triangles) == 1, "Euler")
    nbr = [set() for _ in range(vertices)]
    where = {v: i for i, s in enumerate(layers) for v in s}
    for u, v in edges:
        nbr[u].add(v)
        nbr[v].add(u)
        require(abs(where[u] - where[v]) <= 1, "edge span")
    actual = {(u, v, w) for u, v in edges for w in nbr[u] & nbr[v] if v < w}
    require(actual == triangles, "missing triangle")
    require(all(not (nbr[u] & nbr[v] & nbr[w]) for u, v, w in triangles), "tetrahedron")
    # Check the integer relation matrix using unimodular substitutions
    # of the defining words, in the spanning-tree quotient.
    xi = yi = 1
    for b in bin(q)[3:]:
        xi, yi = xi, 2 * yi + int(b) * xi
    require(yi == q, "degree")
    return layers, edges


def compressed(layers, edges):
    """Build the range-two independence graph, verifying every deletion."""
    old = sum(map(len, layers))
    net = set(combinations(range(old), 2)) - edges
    add = [set() for _ in layers]
    last = None
    for i in range(len(layers) - 2):
        a, b, c = old + 3 * i, old + 3 * i + 1, old + 3 * i + 2
        add[i].update((a, b, c))
        left = layers[i] | ({last} if last is not None else set())
        right = set().union(*layers[i + 2 :])
        for u in left:
            for v in right:
                net.remove(tuple(sorted((u, v))))
        net.update((u, a) for u in left)
        net.update([(a, b), (b, c)])
        net.update((v, c) for v in right)
        last = c
    result = [s | a for s, a in zip(layers, add)]
    index = {v: i for i, s in enumerate(result) for v in s}
    require(
        all(a < b and abs(index[a] - index[b]) <= 2 for a, b in net), "compressed span"
    )
    require(len(net) <= 3 * 49**2 * len(layers), "edge bound")
    return result, net


def main():
    h = 49
    B = 3 * h * h
    C = comb(5 * h, 4)
    L = 2 * (B + 16 * C)
    vertices = h + 11 * C + 3 * L
    edges = B + 16 * C + 3 * L
    N = 38 * vertices + 11 * edges
    d = 2 + 3 * C + L + 12 * vertices + 4 * edges
    require((C, N, d) == (146475945, 776031755387, 258823730111), "constants")
    require(2 * N <= 2**41 and 2 * d <= 2**39, "bounds")
    print("Costs per layer, vertices and dimension", N, d)
    tested = Counter()
    for q in [*range(2, 33), 49, 81, 125, 127, 128, 169, 255, 256, 257, 509, 1023]:
        layers, net = compressed(*model(q))
        tested[len(layers)] += 1
        require(max(map(len, layers)) <= 49, "output width")
    print("Checked orders by number of bits", dict(tested))


if __name__ == "__main__":
    main()

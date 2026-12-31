"""Finite verifications for the three-row cylinder cone, Sections 3 and 5."""

from itertools import product, combinations


def signs():
    for x, y, z, k, p, t in product(range(2), repeat=6):
        m = x + y + z
        n = m + t
        j = k - t
        first = x * y + x * z + y * z + x * (y + z + k) + z * k + (z + n - m) * x
        second = p * (n - 1) + m * k + (p - x) * (n - 1) + y * (n - y + j)
        if (first - second) % 2:
            raise ArithmeticError("degree conversion")
    print("All 64 parity assignments passed.")


def small():
    graph = [frozenset(((r, (c - 1) % 3), (r, c))) for r in range(3) for c in range(3)]
    graph += [frozenset(((r, c), (r + 1, c))) for c in range(3) for r in range(2)]

    def faces(size):
        for f in combinations(range(15), size):
            if len(set().union(*(graph[i] for i in f))) == 2 * size:
                if len({i % 3 for i in f if i < 9}) < 3:
                    yield f

    edges = set(faces(2))
    triangles = list(faces(3))
    tree = {(0, i) for i in (3, 4, 5, 6, 7, 8, 10, 11, 12, 14)}
    tree.update(((1, 3), (1, 13), (2, 3), (2, 9)))
    reached = {0}
    for _ in range(15):
        reached.update(
            v for i, j in tree if i in reached or j in reached for v in (i, j)
        )
    if not tree <= edges or len(reached) != 15 or len(tree) != 14:
        raise ArithmeticError("spanning tree")
    trivial = set(tree)
    sizes = [len(tree)]
    while True:
        new = set()
        for f in triangles:
            missing = set(combinations(f, 2)) - trivial
            if len(missing) == 1:
                new.update(missing)
        if not new:
            break
        trivial.update(new)
        sizes.append(len(trivial))
    print(len(edges), len(triangles), sizes)
    if trivial != edges or sizes != [14, 36, 42, 54, 65, 69] or len(triangles) != 101:
        raise ArithmeticError("small case")


if __name__ == "__main__":
    signs()
    small()

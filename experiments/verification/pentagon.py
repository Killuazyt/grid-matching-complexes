"""Replace each vertex of a subcubic graph by a fixed eight-vertex graph.

All input and output vertices are consecutive integers starting at zero.
Choose the ports at each vertex explicitly, or let the order of the input
edges choose 5, then 6, then 7. The two endpoint choices are independent.
"""

from itertools import chain

F = [(0, 1), (1, 2), (2, 3), (3, 4), (4, 0), (0, 5), (1, 6), (2, 6), (3, 7), (4, 7)]


def require(ok, *details):
    if not ok:
        raise ValueError(details)


def replace(n, edges, assignment=None):
    """Return order, edges, suspension count relative to I(H)."""
    require(n >= 1, "empty input")
    seen = set()
    used = [set() for _ in range(n)]
    block = [[(8 * v + a, 8 * v + b) for a, b in F] for v in range(n)]
    for j, (x, y) in enumerate(edges):
        key = tuple(sorted((x, y)))
        require(key not in seen and 0 <= key[0] < key[1] < n, "invalid edge", x, y)
        seen.add(key)
        ends = []
        for v, w in ((x, y), (y, x)):
            port = 5 + len(used[v]) if assignment is None else assignment[v, w]
            require(port in (5, 6, 7) and port not in used[v], "port", port, v, w)
            used[v].add(port)
            ends.append(8 * v + port)
        a = 8 * n + 2 * j
        block[max(x, y)].extend([(ends[0], a), (a, a + 1), (a + 1, ends[1])])
    m = len(seen)
    return 8 * n + 2 * m, list(chain.from_iterable(block)), 2 * n + m

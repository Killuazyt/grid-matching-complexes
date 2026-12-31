"""Check grid face counts and the ten partial-closure connectivity bounds."""

from functools import lru_cache
from itertools import combinations


def product(rows, columns, close=False):
    if rows < 2 or columns < (3 if close else 2):
        raise ValueError("the periodic side must have at least three vertices")
    vertices = list(range(rows * columns))
    edges = []
    for u in vertices:
        column = u % columns
        if column + 1 < columns:
            edges.append((u, u + 1))
        elif close:
            edges.append((u - columns + 1, u))
        if u + columns < rows * columns:
            edges.append((u, u + columns))
    return edges


def counts(rows, columns, close=False):
    edges = product(rows, columns, close)
    return tuple(
        sum(
            len({x for edge in f for x in edge}) == 2 * size
            for f in combinations(edges, size)
        )
        for size in range(1, rows * columns // 2 + 1)
    )


def check_counts():
    cases = [
        (2, 2, False, (4, 2)),
        (2, 3, False, (7, 11, 3)),
        (2, 3, True, (9, 18, 4)),
        (2, 4, False, (10, 29, 26, 5)),
        (2, 4, True, (12, 42, 44, 9)),
    ]
    for rows, columns, close, expected in cases:
        actual = counts(rows, columns, close)
        if actual != expected:
            raise AssertionError((rows, columns, close, actual, expected))
        print(f"P{rows} x {'C' if close else 'P'}{columns}", actual)


def partial_graph(rows, columns, selected):
    edges = product(rows, columns)
    edges.extend((i * columns, (i + 1) * columns - 1) for i in selected)
    return frozenset((1 << u) | (1 << v) for u, v in edges)


@lru_cache(maxsize=None)
def connected_at_least(graph, degree):
    """A sufficient lower bound via edge deletion and the link."""
    if degree <= -2:
        return True
    if not graph:
        return False
    if degree == -1:
        return True
    if degree == 0:
        reached = {min(graph)}
        while reached != graph:
            more = {e for e in graph if any(not e & f for f in reached)}
            if not more - reached:
                return False
            reached.update(more)
        return True

    degree_in_line_graph = {e: sum(bool(e & f) for f in graph) - 1 for e in graph}
    if min(degree_in_line_graph.values()) == 0:
        return True
    for e in sorted(graph, key=lambda x: (-degree_in_line_graph[x], x)):
        link = frozenset(f for f in graph if not f & e)
        if connected_at_least(link, degree - 1) and connected_at_least(
            graph - {e}, degree
        ):
            return True
    return False


def check_partial():
    for rows, columns, degree in [(2, 4, 1), (2, 5, 1), (4, 4, 2)]:
        count = 0
        for selected in combinations(range(rows), rows // 2):
            graph = partial_graph(rows, columns, selected)
            if not connected_at_least(graph, degree):
                raise AssertionError((rows, columns, selected, degree))
            count += 1
        print(rows, columns, count, "partial closures, connectivity >=", degree)
    print(connected_at_least.cache_info().currsize, "distinct recursive calls")


if __name__ == "__main__":
    check_counts()
    check_partial()

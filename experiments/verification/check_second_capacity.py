"""Two finite checks for H_2 of the degree-two graph complex.

Python 3.9+, standard library. The only operations on the integer
boundary are quotienting a row by a unit relation and deleting
zero columns. Loop positions are encoded by a vertex bit mask.
"""

from collections import Counter
from itertools import combinations


def support(face):
    degree = Counter(v for edge in face for v in edge)
    if max(degree.values()) > 2:
        return 0
    return sum(1 << v for v in degree)


def ordinary_boundary(edges):
    triples = {}
    for face in combinations(edges, 3):
        mask = support(face)
        if mask:
            triples[face] = mask
    columns = []
    for face in combinations(edges, 4):
        if support(face):
            columns.append({face[:i] + face[i + 1 :]: (-1) ** i for i in range(4)})
    return triples, columns


def unit_reduction(columns):
    # For each solved generator, store its expression in later generators.
    # Dictionary order is the elimination order. Newly inserted terms can
    # therefore be reduced by the remaining entries in this same pass.
    solved = {}
    while columns:
        pending = []
        for col in columns:
            for row, terms in solved.items():
                if row in col:
                    factor = col.pop(row)
                    for key, value in terms.items():
                        col[key] = col.get(key, 0) + factor * value
                        if col[key] == 0:
                            del col[key]
            if not col:
                continue
            unit = next((row for row, a in col.items() if abs(a) == 1), None)
            if unit is None:
                pending.append(col)
            else:
                sign = col.pop(unit)
                solved[unit] = {row: -sign * a for row, a in col.items()}
        if len(pending) == len(columns):
            return False
        columns = pending
    return True


def run(n, edges):
    triples, columns = ordinary_boundary(edges)
    checked = 0
    for loops in range(1 << n):
        if not any(m & loops == loops for m in triples.values()):
            continue
        relative = [
            {r: a for r, a in col.items() if triples[r] & loops == loops}
            for col in columns
        ]
        if not unit_reduction(relative):
            raise ArithmeticError(("nonunit residual", edges, loops))
        checked += 1
    return checked


def main():
    possible = list(combinations(range(5), 2))
    small = 0
    for mask in range(1 << len(possible)):
        edges = [e for i, e in enumerate(possible) if mask & (1 << i)]
        small += run(5, edges)
    triangle = 0
    for t in range(6):
        for mask in range(8):
            edges = [(1, 2), (1, 3), (2, 3)]
            edges.extend((0, i + 1) for i in range(3) if mask & (1 << i))
            edges.extend((0, 4 + i) for i in range(t))
            triangle += run(4 + t, edges)
    if (small, triangle) != (27216, 4920):
        raise ArithmeticError(("case counts", small, triangle))
    print("Five vertices, tests with a surviving triple", small)
    print("Triangle and leaves, tests with a surviving triple", triangle)
    print("All residual columns vanish over the integers.")


if __name__ == "__main__":
    main()

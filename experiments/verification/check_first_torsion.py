"""First homology of ordinary matching complexes in the two finite ranges.

This generates all isomorphism types on seven vertices without a catalogue.
Integer contraction and a separate triangle presentation must agree.
Requires Python 3.9+, standard library.
"""

from collections import Counter
from itertools import combinations, combinations_with_replacement, permutations, product
from math import factorial, gcd

from plane_faces import reduced, homology
from pentagon import require

CORE = tuple((i, j) for i in range(3) for j in range(3, 6)) + (
    (0, 6),
    (1, 6),
    (3, 6),
    (4, 6),
)


def labels(n, edges):
    # Labellings ordered by degree. The permutations within blocks include
    # all possible identifications under degree-preserving isomorphisms.
    deg = Counter(x for e in edges for x in e)
    blocks = {}
    for i in range(n):
        blocks.setdefault(deg[i], []).append(i)
    start = 0
    source = []
    choices = []
    for k in sorted(blocks):
        block = blocks[k]
        source += block
        choices.append(tuple(permutations(range(start, start + len(block)))))
        start += len(block)
    for parts in product(*choices):
        d = dict(zip(source, sum(parts, ())))
        yield tuple(map(d.get, range(n)))


def relabel(edges, f):
    return tuple(sorted((min(f[i], f[j]), max(f[i], f[j])) for i, j in edges))


def generate():
    old = {()}
    for n in range(1, 8):
        new = set()
        for edges in old:
            for mask in range(1 << (n - 1)):
                extended = edges + tuple(
                    (i, n - 1) for i in range(n - 1) if mask & (1 << i)
                )
                new.add(min(relabel(extended, f) for f in labels(n, extended)))
        # A second coverage check by the orbit-stabilizer formula.
        total = 0
        for edges in new:
            aut = sum(relabel(edges, f) == edges for f in labels(n, edges))
            require(aut > 0 and factorial(n) % aut == 0, "automorphisms")
            total += factorial(n) // aut
        require(total == 1 << (n * (n - 1) // 2), "orbits", n, total)
        print(n, "vertices,", len(new), "isomorphism types,", total, "labelled")
        old = new
    return sorted(old)


def presentation(edges):
    # Write the full triangle boundary on oriented matching pairs. Contract
    # units until only zero columns or one nonzero entry remains here.
    m = len(edges)
    masks = [(1 << i) | (1 << j) for i, j in reversed(edges)]
    compatible = {
        (i, j) for i, j in combinations(range(m), 2) if masks[i] & masks[j] == 0
    }
    columns = [
        {(i, j): 1, (i, k): -1, (j, k): 1}
        for i, j, k in combinations(range(m), 3)
        if (i, j) in compatible and (i, k) in compatible and (j, k) in compatible
    ]
    while columns:
        weights = Counter(r for c in columns for r in c)
        pivot = min(
            (
                (len(c), weights[r], j, r)
                for j, c in enumerate(columns)
                for r, b in c.items()
                if abs(b) == 1
            ),
            default=None,
        )
        if pivot is None:
            g = gcd(*(z for c in columns for z in c.values()))
            # All remaining columns are proportional over the rationals.
            first = columns[0]
            r = next(iter(first))
            require(
                all(
                    first[r] * c.get(s, 0) == c.get(r, 0) * first.get(s, 0)
                    for c in columns
                    for s in c.keys() | first.keys()
                ),
                "residual rank",
                edges,
            )
            return () if g == 1 else (g,)
        _, _, j, r = pivot
        u = columns.pop(j)
        for c in columns:
            if r in c:
                mult = u[r] * c[r]
                for s, b in u.items():
                    c[s] = c.get(s, 0) - mult * b
                    if not c[s]:
                        del c[s]
        columns = [c for c in columns if c]
    return ()


def check(edges, expected):
    _, ds = reduced(edges)
    free, torsion = homology(ds)
    result = torsion.get(2, ())
    require(
        result == expected and presentation(edges) == expected,
        "first torsion",
        edges,
        free,
        torsion,
        expected,
    )


def small():
    cores = {frozenset(relabel(CORE, f)) for f in permutations(range(7))}
    groups = Counter()
    for edges in generate():
        contains = len(edges) >= 13 and any(c.issubset(edges) for c in cores)
        check(edges, (3,) if contains else ())
        if contains:
            groups[len(edges)] += 1
    require(
        [groups[i] for i in range(13, 22)] == [1, 3, 9, 10, 8, 5, 2, 1, 1],
        "distribution",
    )
    print(
        "Unique torsion subgroup Z/3 precisely for the following counts by edge number"
    )
    print(dict(sorted(groups.items())))


def three_rows():
    count = 0
    for m in (5, 6):
        for a, b, c in combinations_with_replacement(range(m + 1), 3):
            t = m - a - b - c
            if t < 0 or b + c + t > 4:
                continue
            cols = [(0, 1)] * a + [(0, 2)] * b + [(1, 2)] * c + [(0, 1, 2)] * t
            edges = [(j, k + 3) for k, col in enumerate(cols) for j in col]
            check(edges, ())
            count += 1
            print("Three rows, column counts", a, b, c, t, "torsion free")
    require(count == 5, "column cases")


if __name__ == "__main__":
    small()
    three_rows()

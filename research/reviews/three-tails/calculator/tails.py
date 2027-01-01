#!/usr/bin/env python3
"""Compute both three-vertex tails and decide natural splittings.

Bit 3*i+j uses row i=0,1,2 from the top and tail column j=x,y,z
in that order (x and y are leaves, z is the centre).  The output
uses reduced simplicial dimensions.  Python 3.9+, standard library.
"""

from argparse import ArgumentParser
from collections import Counter
from functools import lru_cache
from itertools import combinations
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "second"))
from grid_check import advance, formula  # noqa: E402

ROWS = tuple(range(3))


def validate(n, boards):
    if n < 1 or any(not 0 <= f < 512 for f in boards):
        raise ValueError("Use n >= 1 and board codes 0 through 511.")


@lru_cache(maxsize=6)
def states(n):
    a = Counter({("7", 0, False, 0): 1})
    for _ in range(n):
        a = advance(a)
    return a


def groups(n, f, triangle):
    """Return dimension -> (free rank, number of Z/3, old free rank).

    All torsion is in the old image.  The direct checker records
    chain sizes, which must be shifted down by one.
    """
    validate(n, [f])
    free, tor, image = formula(states(n), f, triangle)
    sizes = set(free) | set(image) | {i for i, _ in tor}
    return {i - 1: (free[i], tor[i, 3], image[i]) for i in sorted(sizes)}


@lru_cache(maxsize=512)
def data(f):
    """For each centre find its set of triple colours."""
    colours = {}
    for r in ROWS:
        g = 1 << (3 * r + 2)
        if f & g:
            i, j = [x for x in ROWS if x != r]
            colours[r] = frozenset(
                v
                for v in (0, 1)
                if f & (1 << (3 * i + v)) and f & (1 << (3 * j + 1 - v))
            )
    doubled = frozenset(r for r, marks in colours.items() if len(marks) == 2)
    return colours, doubled, sum(len(marks) for marks in colours.values())


def components(nodes, edges):
    adj = {v: set() for v in nodes}
    for u, v in edges:
        adj[u].add(v)
        adj[v].add(u)
    while adj:
        part = set()
        todo = [next(iter(adj))]
        while todo:
            u = todo.pop()
            if u in adj:
                todo.extend(adj.pop(u))
                part.add(u)
        yield part


def comparable(boards):
    # The integer order agrees with strict inclusion on comparable pairs.
    return [(x, y) for x, y in combinations(sorted(boards), 2) if x & y == x]


def gate(boards, triangle, threshold):
    def active(f):
        _, d, t = data(f)
        return t >= threshold if triangle else len(d) >= 2

    active_boards = {f for f in boards if active(f)}
    for part in components(active_boards, comparable(active_boards)):
        bottom = 511
        for f in part:
            bottom &= f
        if not active(bottom):
            return False
    return True


def colour_test(boards, killed_by_three):
    for r in ROWS:
        here = {f for f in boards if r in data(f)[0]}
        blank = {f for f in here if not data(f)[1]}
        if killed_by_three:
            for comp in components(blank, comparable(blank)):
                if len(set().union(*(data(f)[0][r] for f in comp))) > 1:
                    return False
            continue
        p, q = [i for i in ROWS if i != r]
        rows = (p, q)
        nodes, edges = set(), []
        for i in rows:
            local = {f for f in here if data(f)[1] <= {i}}
            nodes.update((f, i) for f in local)
            edges.extend(((f, i), (g, i)) for f, g in comparable(local))
        above = {g for g in here if data(g)[1] == {r}}
        for f in blank:
            if any(f & g == f for g in above):
                edges.append(((f, p), (f, q)))
        for comp in components(nodes, edges):
            if len(set().union(*(data(f)[0][r] for f, _ in comp))) > 1:
                return False
    return True


def decisions(n, boards, triangle):
    """Booleans in order: graded (3D=0), graded (3D!=0),
    spatial inclusion alone, spatial inclusion with retraction.

    D is nonzero. Spatial assertions refer to integral homology and
    the based homotopy category. The source is always the empty board.
    """
    boards = set(boards)
    validate(n, boards)
    if n <= 7:
        return True, True, True, True
    spatial = gate(boards, triangle, 4)
    if triangle:
        spatial = spatial and (n == 8 or gate(boards, True, 3))
        return True, True, spatial, spatial
    integer = colour_test(boards, False)
    return colour_test(boards, True), integer, spatial, spatial and integer


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("n", type=int)
    parser.add_argument("boards", nargs="*", type=int)
    parser.add_argument(
        "--all", action="store_true", help="test the entire board lattice"
    )
    args = parser.parse_args()
    boards = sorted(set(args.boards)) or [511]
    validate(args.n, boards)
    for triangle in (False, True):
        print("K3" if triangle else "P3")
        print("  Board: dimension -> (free, Z/3, old free)")
        for f in boards:
            print(" ", f, groups(args.n, f, triangle))
        family = range(512) if args.all else boards
        print("  Number of boards tested together", len(family))
        print("  Graded (3D=0), graded (3D!=0), spatial, spatial retract")
        print(" ", decisions(args.n, family, triangle))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without optimization to enable checks")
    main()

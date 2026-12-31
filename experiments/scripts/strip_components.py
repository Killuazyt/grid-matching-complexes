"""Exact compression of edge-cone calculations by direct summands.

A state is a connected block of the graded differential matrix with boundary
occupancy labels. Reuse is by exact equality after renumbering and a common
translation of size. Every distinct matrix used is constructed and checked.
"""
from collections import Counter
from edge_cones import Cell, attach, check, contract, ranks


def parts(cells):
    """Partition the basis by undirected connected components of the differential."""
    parent = list(range(len(cells)))

    def root(i):
        while parent[i] != i:
            parent[i] = parent[parent[i]]
            i = parent[i]
        return i

    for i, g in enumerate(cells):
        for j in g.boundary:
            a, b = root(i), root(j)
            if a != b:
                parent[max(a, b)] = min(a, b)
    groups = {}
    for i in range(len(cells)):
        groups.setdefault(root(i), []).append(i)
    return groups.values()


def restore(key):
    cells = [Cell(size, mask, dict(entries)) for size, mask, entries in key]
    check(cells)
    return cells


def first_column():
    cells = [Cell(0, 0, {})]
    for edge in (3, 6):
        attach(cells, edge, 0)
        cells = contract(cells, 7)
    return cells


def next_column(cells):
    """Old vertices have bits 1,2,4. Fresh vertices have bits 8,16,32."""
    # Install three crossing edges, releasing the old endpoints one at a time.
    for bit in (1, 2, 4):
        attach(cells, bit | (bit << 3), 0)
        cells = contract(cells, 63 ^ (2*bit-1))
    for edge in (3 << 3, 6 << 3):
        attach(cells, edge, 0)
        cells = contract(cells, 7 << 3)
    for g in cells:
        if g.used & 7:
            raise ArithmeticError("old endpoint remained at the cut")
        g.used >>= 3
    return cells


class Blocks:
    """Intern exact matrix descriptions and memoize the two operations on them."""

    def __init__(self):
        self.keys = []
        self.numbers = {}
        self.images = {}
        self.outputs = {}

    def split(self, cells):
        copies = Counter()
        for part in parts(cells):
            lookup = {i: j for j, i in enumerate(part)}
            shift = min(cells[i].size for i in part)
            key = tuple((cells[i].size-shift, cells[i].used,
                         tuple((lookup[k], a) for k, a in cells[i].boundary.items()))
                        for i in part)
            index = self.numbers.get(key)
            if index is None:
                index = len(self.keys)
                self.numbers[key] = index
                self.keys.append(key)
            copies[shift, index] += 1
        return copies

    def extend(self, copies):
        new = Counter()
        for (shift, i), count in copies.items():
            if i not in self.images:
                self.images[i] = self.split(next_column(restore(self.keys[i])))
            for (offset, j), factor in self.images[i].items():
                new[shift+offset, j] += count*factor
        return new

    def finish(self, copies):
        result = Counter()
        for (shift, i), count in copies.items():
            if i not in self.outputs:
                self.outputs[i] = ranks(contract(restore(self.keys[i]), 0), 0)
            for dimension, rank in self.outputs[i].items():
                result[shift+dimension] += count*rank
        return dict(sorted(result.items()))


def homology(limit):
    """Yield (n, free ranks by reduced dimension) for 1 <= n <= limit."""
    if type(limit) is not int or limit < 1:
        raise ValueError("positive length required")
    blocks = Blocks()
    copies = blocks.split(first_column())
    for n in range(1, limit+1):
        yield n, blocks.finish(copies)
        if n < limit:
            copies = blocks.extend(copies)

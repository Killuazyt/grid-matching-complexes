"""Integral matching homology by successive one-edge mapping cones.

Pass any ordered list of edges of a finite simple graph to compute().
Vertex names may be arbitrary hashable objects. Marking edges computes the
pair with the matching complex on the unmarked edges. A residual differential
raises IncompleteReduction instead of returning unverified ranks.

Only Python 3.9+ standard library modules are required.
"""
from collections import Counter
from typing import NamedTuple


class IncompleteReduction(ArithmeticError):
    """A nonzero differential survived after all available unit pivots."""


class Result(NamedTuple):
    ordinary: dict
    relative: dict
    total: dict
    peak_cells: int


class Cell:
    """A based generator with integer face size, bit mask and sparse boundary."""
    __slots__ = ("size", "used", "boundary")

    def __init__(self, size, used, boundary):
        self.size = size
        self.used = used
        self.boundary = boundary


def check(cells):
    """Check grading, filtration and d^2 on every generator over Z."""
    for g in cells:
        square = {}
        for i, a in g.boundary.items():
            if type(i) is not int or not 0 <= i < len(cells):
                raise ArithmeticError("bad row index")
            b = cells[i]
            if type(a) is not int or not a or b.size + 1 != g.size:
                raise ArithmeticError("bad coefficient or degree")
            if b.used & g.used != b.used:
                raise ArithmeticError("filtration increased")
            for j, t in b.boundary.items():
                square[j] = square.get(j, 0) + t*a
        if any(square.values()):
            raise ArithmeticError("nonzero boundary squared")


def ranks(cells, mask):
    """Read off the graded homology only when the internal differential is zero."""
    counts = Counter()
    for g in cells:
        if g.used == mask:
            if any(cells[j].used == mask for j in g.boundary):
                raise IncompleteReduction("nonzero differential in requested part")
            counts[g.size-1] += 1
    return dict(sorted(counts.items()))


def attach(cells, edge, flag):
    """Put the new edge e first in each new face. Use d(e*x) = x - e*dx."""
    old = len(cells)
    lift = [None]*old
    for i in range(old):
        g = cells[i]
        if not g.used & edge:
            lift[i] = len(cells)
            cells.append(Cell(g.size+1, g.used | edge | flag, {}))
    for i, j in enumerate(lift):
        if j is not None:
            dx = cells[j].boundary
            for t, a in cells[i].boundary.items():
                dx[lift[t]] = -a
            dx[i] = 1
    check(cells)


def contract(cells, keep):
    """Consume a complex, forget unused label bits and quotient by unit pairs."""
    alive = bytearray([1])*len(cells)
    labels = {}
    for g in cells:
        label = g.used & keep
        g.used = labels.setdefault(label, label)
    for k in sorted(set(g.size for g in cells)):
        sources = [j for j, g in enumerate(cells) if alive[j] and g.size == k]
        rows = {}
        for j in sources:
            # Project away upper cells cancelled in the preceding degree.
            col = cells[j].boundary
            for i in tuple(col):
                if not alive[i]:
                    del col[i]
                else:
                    rows.setdefault(i, set()).add(j)
        sources.sort(key=lambda j: len(cells[j].boundary))
        changed = True
        while changed:
            changed = False
            for j in sources:
                if not alive[j]:
                    continue
                g = cells[j]
                units = (a for a, b in g.boundary.items()
                         if abs(b) == 1 and cells[a].used == g.used)
                i = next(units, None)
                if i is None:
                    continue
                # Quotient by span{g, d g}. Solve the unit relation for i.
                alive[i] = alive[j] = 0
                p = g.boundary.pop(i)
                for a in g.boundary:
                    rows[a].remove(j)
                for other in rows.pop(i):
                    if other == j:
                        continue
                    col = cells[other].boundary
                    t = col.pop(i)*p
                    for a, b in g.boundary.items():
                        value = col.get(a, 0) - b*t
                        if value:
                            rows[a].add(other)
                            col[a] = value
                        else:
                            rows[a].remove(other)
                            del col[a]
                g.boundary.clear()
                cells[i].boundary.clear()
                changed = True
        del rows
    serial = [None]*len(cells)
    out = []
    for j, g in enumerate(cells):
        if alive[j]:
            serial[j] = len(out)
            out.append(g)
    for g in out:
        g.boundary = {serial[i]: a for i, a in g.boundary.items()}
    check(out)
    return out


def encode(edges, marked):
    """Encode endpoints as bit sets and validate a simple graph and marked subset."""
    vertices = {}
    seen = set()
    selected = set()
    masks = []
    required = {frozenset((u, v)) for u, v in marked}
    for u, v in edges:
        key = frozenset((u, v))
        if len(key) != 2 or key in seen:
            raise ValueError("expected a loopless graph with no repeated edge")
        seen.add(key)
        a = vertices.setdefault(u, len(vertices))
        b = vertices.setdefault(v, len(vertices))
        edge = (1 << a) | (1 << b)
        masks.append(edge)
        if key in required:
            selected.add(edge)
    if not required <= seen:
        raise ValueError("marked edge missing from graph")
    return masks, selected, 1 << len(vertices)


def compute(edges, marked=()):
    """Return free ranks by reduced dimension for the unmarked graph, pair, and graph.

    The endpoint bits test compatibility. An extra bit records the use of at
    least one marked edge and never participates in a compatibility test.
    """
    masks, selected, marker = encode(edges, marked)
    suffix = [marker]*(len(masks)+1)
    for j in reversed(range(len(masks))):
        suffix[j] = suffix[j+1] | masks[j]
    cells = [Cell(0, 0, {})]
    peak = 1
    for j, edge in enumerate(masks):
        attach(cells, edge, marker if edge in selected else 0)
        peak = max(peak, len(cells))
        cells = contract(cells, suffix[j+1])
    ordinary = ranks(cells, 0)
    relative = ranks(cells, marker)
    total = ranks(contract(cells, 0), 0) if selected else ordinary.copy()
    return Result(ordinary, relative, total, peak)


def strip(n, pendant_rows=(), reverse=True):
    """Three rows, row-major vertices. Mark one right leaf in each requested row.

    Rows are numbered 0, 1, 2. The default reverse order processes pendants
    first if present. A forward sweep encounters them last.
    """
    if type(n) is not int or n < 1:
        raise ValueError("positive length required")
    pendant_rows = tuple(pendant_rows)
    if any(r not in range(3) for r in pendant_rows):
        raise ValueError("unknown row")
    edges = []
    for r in range(3):
        for c in range(n):
            v = r*n+c
            if r+1 < 3:
                edges.append((v, v+n))
            if c+1 < n:
                edges.append((v, v+1))

    def order(edge):
        return max(u % n for u in edge), edge[1]-edge[0], edge[0]

    edges.sort(key=order)
    leaves = [((r+1)*n-1, 3*n+r) for r in pendant_rows]
    edges.extend(leaves)
    if reverse:
        edges.reverse()
    return compute(edges, leaves)

"""Four-row integer homology by edge cones with sparse unit elimination.

Only the pivot selection differs from edge_cones.contract. Low-degree
differentials are reduced first. Replacement of a generator by its boundary
and projection off a unit pair work over Z and preserve the active labels.
"""
from heapq import heappop, heappush

from edge_cones import Cell, attach, check, ranks


def eliminate(cells, keep, on_pivot=None, *, on_signed_pivot=None, ordered=False):
    """Erase inactive bits and contract integral units in equal labels.

    The optional observer reads a pivot before substitution. Its arguments
    are the row, source, remaining boundary of the source and incident sources.
    The signed observer also receives the unit as its third argument.
    Use ordered=True for reproducible bases across Python set implementations.
    """
    alive = bytearray([1])*len(cells)
    for g in cells:
        g.used &= keep
    for degree in sorted({g.size for g in cells}):
        rows = {}
        for j, g in enumerate(cells):
            if g.size != degree or not alive[j]:
                continue
            for i in tuple(g.boundary):
                if not alive[i]:
                    del g.boundary[i]
                else:
                    rows.setdefault(i, set()).add(j)

        # The possible elimination at (i,j) touches at most (r-1)(c-1)
        # entries away from its row and column. Priorities may go stale.
        # Only nonzero equal-label units are ever used as pivots.
        queue = []

        def offer(j):
            source = cells[j]
            c = len(source.boundary)
            best = None
            for i, a in source.boundary.items():
                if abs(a) == 1 and source.used == cells[i].used:
                    r = len(rows[i])
                    score = (r-1)*(c-1), r+c, i, j
                    if best is None or score < best:
                        best = score
            if best is not None:
                heappush(queue, best)

        def refill():
            queue.clear()
            for j, g in enumerate(cells):
                if g.size == degree and alive[j]:
                    offer(j)

        refill()
        while queue:
            cost, _, i, j = heappop(queue)
            if not alive[i] or not alive[j]:
                continue
            pivot = cells[j].boundary
            if abs(pivot.get(i, 0)) != 1:
                continue
            if cost < (len(rows[i])-1)*(len(pivot)-1):
                offer(j)
                continue
            if cells[i].used != cells[j].used:
                raise ArithmeticError("unit in incompatible labels")
            alive[i] = alive[j] = 0
            sign = pivot.pop(i)
            if on_pivot is not None:
                on_pivot(i, j, pivot, rows[i])
            if on_signed_pivot is not None:
                on_signed_pivot(i, j, sign, pivot, rows[i])
            for row in pivot:
                rows[row].remove(j)
            incident = rows.pop(i)
            for other in sorted(incident) if ordered else incident:
                if other == j:
                    continue
                col = cells[other].boundary
                factor = col.pop(i)*sign
                for row, value in pivot.items():
                    entry = col.get(row, 0)-value*factor
                    if entry:
                        if row not in col:
                            rows[row].add(other)
                        col[row] = entry
                    else:
                        rows[row].remove(other)
                        del col[row]
                offer(other)
            cells[i].boundary.clear()
            pivot.clear()
            if len(queue) > 4*len(cells):
                refill()
        del rows

    renumber = [None]*len(cells)
    out = []
    for j, g in enumerate(cells):
        if alive[j]:
            renumber[j] = len(out)
            out.append(g)
    for g in out:
        g.boundary = {renumber[i]: v for i, v in g.boundary.items()}
    check(out)
    return out


def homology(limit):
    """Yield reduced homology ranks for all 4-by-n grids through limit.

    The function raises IncompleteReduction on a nonzero final differential.
    No hypothesized bound on homology degrees is used.
    """
    if type(limit) is not int or limit < 1:
        raise ValueError("positive length required")
    cells = [Cell(0, 0, {})]
    for n in range(1, limit+1):
        if n > 1:
            keep = 255
            for bit in (1, 2, 4, 8):
                attach(cells, bit | (bit << 4), 0)
                keep ^= bit
                cells = eliminate(cells, keep)
            for g in cells:
                if g.used & 15:
                    raise ArithmeticError("old column not released")
                g.used >>= 4
        for edge, terminal_keep in [(3, 14), (6, 12), (12, 0)]:
            attach(cells, edge, 0)
            cells = eliminate(cells, terminal_keep if n == limit else 15)
        if n == limit:
            yield n, ranks(cells, 0)
        else:
            copy = [Cell(g.size, g.used, g.boundary.copy()) for g in cells]
            yield n, ranks(eliminate(copy, 0), 0)
            del copy

"""Exact augmented simplicial chains indexed by matching size.

A label is a set of occupied boundary rows, stored as a mask. Every nonzero
boundary entry goes to a subset of the label. A unit pivot between equal
labels is valid simultaneously on every downward-closed set of labels.
No division except by +/-1 is used.
"""
from collections import Counter
from copy import deepcopy
from functools import lru_cache


def require(condition, message):
    """Keep the verification active even when Python is invoked with -O."""
    if not condition:
        raise ValueError(message)


class Complex:
    """Sparse boundary matrix and its reverse incidence lists."""

    def __init__(self):
        self.degree = []
        self.label = []
        self.columns = []
        self.rows = []
        self.live = set()

    def generator(self, degree, label):
        index = len(self.degree)
        self.live.add(index)
        self.degree.append(degree)
        self.label.append(label)
        self.columns.append({})
        self.rows.append(set())
        return index

    def add(self, source, target, value):
        column = self.columns[source]
        value += column.get(target, 0)
        if value:
            column[target] = value
            self.rows[target].add(source)
        else:
            column.pop(target, None)
            self.rows[target].discard(source)

    def check(self):
        """Check grading, filtration, sparse indices, integrality, and d^2 = 0."""
        for s in self.live:
            square = Counter()
            for t, a in self.columns[s].items():
                require(type(a) is int and a != 0, "not a nonzero integer")
                require(t in self.live and s in self.rows[t], "bad row index")
                require(self.degree[t]+1 == self.degree[s], "bad grading")
                require((self.label[t] & self.label[s]) == self.label[t], "label increased")
                for u, b in self.columns[t].items():
                    square[u] += a*b
            require(not any(square.values()), "nonzero boundary squared")
            for u in self.rows[s]:
                require(u in self.live and s in self.columns[u], "bad column index")

    def _forget(self, s):
        self.live.remove(s)
        for t in self.columns[s]:
            self.rows[t].remove(s)
        for u in self.rows[s]:
            del self.columns[u][s]
        self.columns[s].clear()
        self.rows[s].clear()

    def _cancel(self, s, t):
        """Cancel s -> t. The pivot equals its own inverse in Z."""
        pivot = self.columns[s][t]
        require(abs(pivot) == 1 and self.label[s] == self.label[t], "bad pivot")
        for u in tuple(self.rows[t]):
            if u == s:
                continue
            factor = -self.columns[u][t]*pivot
            for v, a in self.columns[s].items():
                if v != t:
                    self.add(u, v, factor*a)
        self._forget(s)
        self._forget(t)

    def reduce(self):
        """Return the number of elementary unit cancellations."""
        self.check()
        before = len(self.live)
        while True:
            old_size = len(self.live)
            for s in sorted(self.live):
                if s not in self.live:
                    continue
                eligible = (t for t, value in self.columns[s].items()
                            if abs(value) == 1 and self.label[s] == self.label[t])
                t = min(eligible, key=lambda i: len(self.rows[i]), default=None)
                if t is not None:
                    self._cancel(s, t)
            if len(self.live) == old_size:
                break
        self.check()
        return (before-len(self.live))//2

    def graded_ranks(self, label):
        """Report ranks by size only when the associated graded differential is zero."""
        result = Counter()
        for s in self.live:
            if self.label[s] == label:
                require(all(self.label[t] != label for t in self.columns[s]),
                        "residual differential: cannot read off homology")
                result[self.degree[s]] += 1
        return dict(sorted(result.items()))

    def coarsen(self, relabel):
        """Use only after all columns have been attached."""
        result = deepcopy(self)
        result.label = [relabel(t) for t in self.label]
        result.check()
        return result


def initial():
    c = Complex()
    c.generator(0, 0)
    return c


@lru_cache(None)
def choices(incoming):
    """Choose no vertical edge or one vertical edge, then the outgoing stubs."""
    return tuple((v, t) for v in (0, 3, 6) for t in range(8)
                 if not (incoming & v or incoming & t or v & t))


def extend(c):
    """Append a column. All old edges precede the vertical edge and then stubs."""
    out = Complex()
    lift = {}
    for s in sorted(c.live):
        for v, t in choices(c.label[s]):
            degree = c.degree[s] + int(bool(v)) + bin(t).count("1")
            lift[s, v, t] = out.generator(degree, t)

    for (s, v, t), source in lift.items():
        for u, a in c.columns[s].items():
            out.add(source, lift[u, v, t], a)
        sign = (-1)**c.degree[s]
        if v:
            out.add(source, lift[s, 0, t], sign)
            sign = -sign
        for bit in (1, 2, 4):
            if t & bit:
                out.add(source, lift[s, v, t ^ bit], sign)
                sign = -sign
    return out

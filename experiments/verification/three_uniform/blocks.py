"""Typed block matrices with exact finite-word entries."""
from collections import defaultdict

from words import ID, ONES, ZERO, lengths, require


class Blocks(dict):
    """(output type, input type) -> series, omitting zeros."""

    def put(self, i, j, value):
        a = self.get((i, j), ZERO) + value
        if a.start:
            self[i, j] = a
        else:
            self.pop((i, j), None)

    def __rmul__(self, n):
        return Blocks((k, n*v) for k, v in self.items() if n)

    def __add__(self, other):
        z = Blocks(self)
        for (i, j), v in other.items():
            z.put(i, j, v)
        return z

    def __sub__(self, other):
        return self + (-1)*other

    def __matmul__(self, other):
        by_row = defaultdict(list)
        for (j, k), w in other.items():
            by_row[j].append((k, w))
        z = Blocks()
        for (i, j), v in self.items():
            for k, w in by_row[j]:
                z.put(i, k, v @ w)
        return z

    def prefix(self, left=None, right=None):
        def name(t, i):
            return (t, i) if t is not None else i
        return Blocks(((name(left, i), name(right, j)), v)
                      for (i, j), v in self.items())

    @property
    def T(self):
        return Blocks(((j, i), v.T) for (i, j), v in self.items())

    def size(self):
        """The sum of the diagonal support entries, repeated in every entry."""
        total = ZERO
        for (i, j), w in self.items():
            require(i == j)
            total += w
        return ONES @ total @ ONES


def diagonal(live):
    return Blocks(((i, i), w) for i, w in live.items() if w.start)


class Cells:
    def __init__(self):
        self.degree = {}
        self.mask = {}
        self.d = Blocks()

    def add(self, name, q, allowed):
        require(name not in self.degree, name)
        self.degree[name] = q
        self.mask[name] = {m: v for m, v in allowed.items() if v.start}

    def on(self, names=None, exact=None, sub=7, q=None):
        selected = {}
        for name, levels in self.mask.items():
            if names is not None and name not in names:
                continue
            if q is not None and q != self.degree[name]:
                continue
            selected[name] = sum((v for m, v in levels.items()
                                  if not (m & ~sub) and (exact is None or m == exact)), ZERO)
        return diagonal(selected)

    def cut(self, omit=(), shift=0):
        z = Cells()
        for i, labels in self.mask.items():
            if i not in omit:
                z.add(i, self.degree[i]+shift, labels)
        live = z.on()
        z.d = live @ self.d @ live
        return z


class Audit:
    def __init__(self, name, minimum, modulus=1, value=0):
        self.name = name
        self.guard = lengths(minimum, modulus, value)
        self.equations = 0

    def zero(self, w, *label):
        self.equations += 1
        if w.hadamard(self.guard).start:
            for n in range(1, 24):
                for i in range(n):
                    for j in range(n):
                        a = w.entry(n, i, j)
                        if a and self.guard.evaluate([0]*n):
                            raise ArithmeticError((self.name, label, n, i, j, a))
            raise ArithmeticError((self.name, label, 'nonzero series'))

    def eq(self, A, B, *label):
        self.equations += 1
        for key, w in (A - B).items():
            self.zero(w, *label, key)

    def graded(self, M, target, source, shift, label, filtered=True):
        """Check all support, degree and (optionally) containment conditions."""
        self.eq(target.on() @ M @ source.on(), M, label, 'outside')
        for (i, j), w in M.items():
            if target.degree[i] != source.degree[j]+shift:
                self.zero(w, label, 'degree', i, j)
            if filtered:
                for a, u in target.mask[i].items():
                    for b, v in source.mask[j].items():
                        if a & ~b:
                            self.zero(u @ w @ v, label, 'labels', i, j, a, b)

    def complex(self, X, name):
        for i, levels in X.mask.items():
            taken = ZERO
            for m, v in levels.items():
                require(0 <= m <= 7)
                self.zero(v - v.hadamard(ID), name, 'diagonal', i, m)
                self.zero(v @ v - v, name, 'indicator', i, m)
                self.zero(taken @ v, name, 'disjoint', i, m)
                taken += v
        self.graded(X.d, X, X, -1, name)
        self.eq(X.d @ X.d, Blocks(), name, 'd^2')

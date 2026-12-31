"""Check the frozen code's series equalities on *all words* by suffix spans.

We inspect inputs/outputs of the frozen arithmetic. Our own comparison engine
uses integer column elimination from the final vector, with no minimization.
"""
from collections import Counter, deque
from dataclasses import dataclass
from fractions import Fraction
from functools import lru_cache
from math import gcd, lcm

from reader_common import insist, load_source
load_source()
import words
import check

counts = Counter()


@dataclass(frozen=True)
class Automaton:
    initial: tuple
    final: tuple
    arcs: tuple  # (from, letter, to, weight), parallel arcs allowed


EMPTY = Automaton((), (), ())


@lru_cache(None)
def read(x):
    n = len(x.start)
    insist(n == len(x.stop) and len(x.move) == 4, "bad dimensions")
    arcs = []
    for letter, rows in enumerate(x.move):
        insist(len(rows) == n, "bad row count")
        for i, row in enumerate(rows):
            for j, value in row:
                insist(isinstance(j, int) and 0 <= j < n, "bad target")
                arcs.append((i, letter, j, value))
    scalars = x.start + x.stop + tuple(a[3] for a in arcs)
    insist(all(isinstance(x, (int, Fraction)) for x in scalars), "inexact input")
    counts["representations"] += 1
    counts["with_noninteger_coordinates"] += any(x.denominator != 1 for x in scalars)
    return Automaton(x.start, x.stop, tuple(arcs))


def primitive(v):
    """Normalize a rational vector into a primitive integer column."""
    den = lcm(*(x.denominator for x in v.values()))
    col = {i: x.numerator * (den // x.denominator) for i, x in v.items() if x}
    if not col:
        return {}
    g = gcd(*col.values())
    if col[max(col)] < 0:
        g = -g
    return {i: x // g for i, x in col.items()}


def same(a, b, context):
    """Prove a-b vanishes by exhausting the span of transition suffixes."""
    start = a.initial + tuple(-x for x in b.initial)
    end = a.final + b.final
    incoming = [[] for _ in start]
    for offset, representation in [(0, a), (len(a.initial), b)]:
        for i, letter, j, w in representation.arcs:
            incoming[offset + j].append((letter, offset + i, w))
    pending = deque([primitive(dict(enumerate(end)))])
    basis = {}
    while pending:
        v = pending.popleft()
        while v and max(v) in basis:
            top = max(v)
            ref = basis[top]
            c, d = ref[top], v[top]
            v = primitive({i: c*v.get(i, 0) - d*ref.get(i, 0)
                           for i in v.keys() | ref.keys()})
        if v:
            insist(sum(start[i]*x for i, x in v.items()) == 0,
                   "series mismatch", context, v)
            basis[max(v)] = v
            images = [{} for _ in range(4)]
            for j, x in v.items():
                for letter, i, w in incoming[j]:
                    z = images[letter]
                    z[i] = z.get(i, 0) + w*x
            pending.extend(primitive(z) for z in images if z)
    counts["tested"] += 1
    counts["independent_suffixes"] += len(basis)
    counts["max_comparison_size"] = max(counts["max_comparison_size"], len(start))
    counts["max_suffix_rank"] = max(counts["max_suffix_rank"], len(basis))


def dfa(origin, transition, accept):
    """Only finite languages of states. A missing transition rejects the word."""
    states = [origin]
    indexes = {origin: 0}
    arcs = []
    for here in states:
        for code in range(4):
            there = transition(here, code)
            if there is not None:
                if there not in indexes:
                    indexes[there] = len(states)
                    states.append(there)
                arcs.append((indexes[here], code, indexes[there], 1))
    return Automaton(tuple(int(s == origin) for s in states),
                     tuple(int(accept(s)) for s in states), tuple(arcs))


def length_filter(lower, mod=1, r=0):
    # Keep an independently saturated length and a residue counter.
    return dfa((0, 0), lambda pos, a: (min(lower, pos[0]+1), (pos[1]+1) % mod),
               lambda pos: pos == (lower, r))


def marks(name, r=None):
    # Track cumulative marks. A position receives zero, one, or both marks.
    # For S, on reaching the column mark insist on a row at the next letter.
    def step(state, code):
        seen, first, residue = state
        if seen & code:
            return None
        if name in ("ID", "FIRST", "LAST", "RES") and code in (1, 2):
            return None
        if name == "FIRST" and first and code != 3:
            return None
        if name == "LAST" and seen == 3:
            return None
        if name == "RES" and code == 3 and residue != r:
            return None
        if name in ("S", "LOWER") and (code & 2) and seen != 1:
            return None
        if name == "S" and seen == 1 and code != 2:
            return None
        return (seen | code, False, (residue+1) % 3 if name == "RES" else 0)
    return dfa((0, True, 0), step, lambda t: t[0] == 3)


def plus(a, b):
    n = len(a.initial)
    return Automaton(a.initial+b.initial, a.final+b.final,
                     a.arcs + tuple((i+n, l, j+n, c) for i, l, j, c in b.arcs))


def scale(a, m):
    insist(isinstance(m, int), "nonintegral external coefficient")
    return Automaton(tuple(m*x for x in a.initial), a.final, a.arcs)


def prod(a, b, hadamard):
    # Intersect arcs by agreement on their common bits. Reverse the order
    # of factors in state indexing relative to the implementation tested.
    dim = len(a.initial)
    arcs = []
    for i, l, j, v in a.arcs:
        for p, k, q, w in b.arcs:
            if (l == k if hadamard else (l & 1) == (k >> 1)):
                arcs.append((p*dim+i, (l & 2) | (k & 1), q*dim+j, v*w))
    return Automaton(tuple(t*s for t in b.initial for s in a.initial),
                     tuple(t*s for t in b.final for s in a.final), tuple(arcs))


def test_primitives():
    same(read(words.ZERO), EMPTY, "ZERO")
    for name in ("ID", "FIRST", "LAST", "ONES", "S", "LOWER"):
        same(read(getattr(words, name)), marks(name), name)
    for r in range(3):
        same(read(words.residue(r)), marks("RES", r), ("residue", r))


@lru_cache(None)
def verify_op(name, x, y, z):
    counts[name] += 1
    a = read(x)
    if name == "__add__":
        ref = plus(a, read(y))
    elif name == "__sub__":
        ref = plus(a, scale(read(y), -1))
    elif name == "__rmul__":
        ref = scale(a, y)
    elif name in ("__matmul__", "hadamard"):
        ref = prod(a, read(y), name == "hadamard")
    elif name == "T":
        ref = Automaton(a.initial, a.final,
                        tuple((i, (l % 2)*2 + (l//2), j, w) for i, l, j, w in a.arcs))
    else:
        raise ValueError(name)
    same(read(z), ref, name)


def wrap_arithmetic():
    def wrap(name, impl):
        def traced(self, arg):
            z = impl(self, arg)
            verify_op(name, self, arg, z)
            return z
        return traced
    for name in ("__add__", "__sub__", "__rmul__", "__matmul__", "hadamard"):
        setattr(words.Series, name, wrap(name, getattr(words.Series, name)))
    transpose = words.Series.T.fget

    @property
    def transposed(self):
        z = transpose(self)
        verify_op("T", self, None, z)
        return z
    words.Series.T = transposed


def test_case(family, r):
    cond = length_filter(2, 3, (r+1) % 3) if family == "C" else length_filter(2 if r == 0 else 3)
    original = check.Audit.zero

    def checked(self, x, *where):
        # This verifies even guard-filtered identities *before* the tested
        # implementation reduces a guarded representation to zero.
        same(prod(read(x), cond, True), EMPTY, (family, r, where))
        counts["guarded_residuals"] += 1
        return original(self, x, *where)
    check.Audit.zero = checked
    try:
        audit = check.proof(family, r)
        same(read(audit.guard), cond, ("guard", family, r))
    finally:
        check.Audit.zero = original


def probe_rejections():
    # A disagreement supported only at length 37 defeats bounded entry tests
    # through 23. A spurious word with duplicate row marks must also fail.
    late = dfa(0, lambda n, a: min(38, n+1), lambda t: t == 37)
    malformed = dfa(0, lambda n, a: n+1 if n < 2 and a == (3, 2)[n] else None,
                    lambda n: n == 2)
    for m in (prod(marks("ID"), late, True), malformed):
        try:
            same(m, EMPTY, "negative control")
        except AssertionError as err:
            insist(err.args[0][0] == "series mismatch")
        else:
            raise AssertionError("missed deliberately false identity")
    print("Rejected both long-delay and malformed-word negative controls.")


if __name__ == "__main__":
    test_primitives()
    wrap_arithmetic()
    for family in "ABC":
        for r in range(3):
            test_case(family, r)
    print(dict(sorted(counts.items())))
    probe_rejections()

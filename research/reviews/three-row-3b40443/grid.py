"""Absolute and relative homology checks against §§3–6."""

from collections import Counter
from functools import lru_cache

from complexes import check, column, hom, raw
from families import state, step

# -1 denotes an absolute test. The other tests use strict nesting of masks.
BOUNDS = [
    (s, t) for s in range(8) for t in range(-1, 8) if t != s and (t < 0 or not t & ~s)
]
assert len(BOUNDS) == 27


@lru_cache(None)
def state_homology(X, k, f, s, t):
    return hom(state(X, k, f), s, t)


def compare(C, models, title):
    for s, t in BOUNDS:
        predicted = Counter()
        for (X, k, f, h), multiplicity in models.items():
            for q, r in state_homology(X, k, f, s, t).items():
                if multiplicity and r:
                    predicted[q + h] += multiplicity * r
        actual = hom(C, s, t)
        assert actual == predicted, (title, s, t, actual, predicted)


def audit(max_n):
    models = {("J", 7, 0, 0): 1}
    grids = [[(0, 0, {})] for _ in (0, 1)]
    for n in range(1, max_n + 1):
        updated = Counter()
        for descriptor, m in models.items():
            for new, r in step(*descriptor):
                if r:
                    updated[new] += r * m
        models = updated
        for order in (0, 1):
            grids[order] = column(grids[order], n, order)
            compare(grids[order], models, (n, order))
        if n <= 5:
            D = raw(n)
            check(D)
            compare(D, models, ("raw", n))
            print("Raw cells", n, len(D))
        ranks = sorted(hom(grids[0]).items())
        print("Grid", n, "cells in two orders", list(map(len, grids)), "ranks", ranks)


def audit_rules():
    starts = [("J", 7), ("J", 3), ("D", 0), ("E", 0), ("G", 0)]
    starts += [(X, k) for X in "ABC" for k in range(61)]
    count = 0
    for X, k in starts:
        for f in (0, 1):
            if f and X == "J" and k == 7:
                continue
            C = column(state(X, k, f), 2)
            compare(C, dict(step(X, k, f, 0)), (X, k, f))
            count += 1
    print(count, "transitions with", len(BOUNDS), "absolute or relative groups each")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without optimization to enable checks")
    audit(15)
    audit_rules()

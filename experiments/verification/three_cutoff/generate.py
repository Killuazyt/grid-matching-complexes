"""Regenerate the optional tables from the six finite-word programs.

The separate finite proof uses only the resulting small integer arrays.
This generator is outside its trusted input.
"""
from functools import lru_cache
from itertools import product
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "three_uniform"))

from blocks import Audit
from horizontal import horizontal
from states import models
from vertical import vertical
from words import require


def keys(family, r):
    d = 3 if family == "C" else 1
    g = range(d+2)
    for a, c in product(g, repeat=2):
        n = a+c+1
        if valid(family, r, n):
            yield f"={a}{c}", n, a, a
    for a, b, c in product(g, repeat=3):
        n = a+b+c+2
        if valid(family, r, n):
            yield f"<{a}{b}{c}", n, a, a+b+1
            yield f">{a}{b}{c}", n, a+b+1, a


def valid(family, r, n):
    if family == "C":
        return n >= 2 and n % 3 == (r+1) % 3
    return n >= 2+int(r != 0)


def tag(t):
    if isinstance(t, str):
        return t
    i, j = t
    return str(i)+"."+str(j)


@lru_cache(maxsize=None)
def patterns(family, r, w):
    by_value = {}
    for key, n, i, j in keys(family, r):
        v = w.entry(n, i, j)
        if v:
            require(int(v) == v)
            by_value.setdefault(int(v), []).append(key)
    return tuple((v, tuple(ls)) for v, ls in sorted(by_value.items()))


def emit(family, r):
    a = Audit("C", 2, 3, (r+1) % 3) if family == "C" else Audit("AB", 2+int(r != 0))
    X, Z, full = models(family, r)
    _, J, Q, K = horizontal(a, family, r, X, Z)
    _, _, M, inverse = vertical(a, family, r, Z, full)
    for name, A in zip("JQKMI", (J, Q, K, M, inverse)):
        entries = [(tag(i), tag(j), w) for (i, j), w in A.items()]
        for i, j, w in sorted(entries):
            for value, keys_ in patterns(family, r, w):
                print(family+str(r), name, i, j, value, *keys_)


if __name__ == "__main__":
    for first in "ABC":
        for residue in range(3):
            emit(first, residue)

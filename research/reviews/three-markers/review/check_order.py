#!/usr/bin/env python3
"""A direct triangular order for the complete fourth-diagonal construction.
The proof needs only 140 integer weights and the checks below.
"""

from itertools import product
from pathlib import Path
import os
import sys

if not __debug__:
    raise SystemExit("Use assertions.")

HERE = Path(__file__).resolve().parent
ROOT = Path(
    os.environ.get(
        "MARKERS_ROOT", HERE if (HERE / "letters.txt").is_file() else HERE.parent
    )
)
sys.path.insert(0, str(ROOT / "original"))
import extension


def reverse_ten(mask):
    rev = 0
    while mask:
        bit = mask & -mask
        i, r = divmod(bit.bit_length() - 1, 5)
        rev |= 1 << (5 * (9 - i - int(r >= 2)) + r)
        mask ^= bit
    return rev


def concatenate(a, b, n):
    return tuple(x | (y << (5 * n)) for x, y in zip(a, b))


def constraints():
    K = extension.check()
    prescribed = set(extension.fixed())
    J = [i for i, x in enumerate(K) if x not in prescribed]
    assert len(K) == 140 and len(J) == 132
    L = [extension.ten(f) for f in (False, True)]
    R = [tuple(map(reverse_ten, x)) for x in L]
    for t in (L, R):
        for i in range(2):
            assert t[i][1] & ~t[1 - i][0]
    # In the seven-column overlap, L starts three columns before R.
    # Every L marker has an absent edge anchored in columns 4 through 10.
    # Every R marker has an absent edge anchored no later than column 10.
    for (s, f), (t, g) in product(L, R):
        assert f & ~((1 << 15) - 1) & ~(t << 15)
        assert (g << 15) & ((1 << 50) - 1) & ~s
    arcs = set()

    def compare(i, j, a, b, d):
        # A marker supported on another pair forces that other pair earlier.
        if not a[1] & ~b[0]:
            arcs.add((j, i, -d))
        if not b[1] & ~a[0]:
            arcs.add((i, j, d))

    for i, j in product(range(140), repeat=2):
        if i < j:
            compare(i, j, K[i], K[j], 0)
    for i, j, r, l in product(J, range(140), R, L):
        compare(i, j, concatenate(K[i], r, 13), concatenate(l, K[j], 10), 1)
    return sorted(arcs)


def check():
    arcs = constraints()
    assert len(arcs) == 352
    w = [6] * 140
    # A constraint (i,j,d) says score(i,p)<score(j,p+d).
    for _ in range(140):
        for i, j, d in arcs:
            w[i] = min(w[i], w[j] + 2 * d - 1)
    assert min(w) == 0 and max(w) == 6
    assert all(w[i] < w[j] + 2 * d for i, j, d in arcs)
    print("352 strict constraints verified. Order by increasing 2p + w[i].")
    print("Weights, one per extension.check() pair in list order")
    print("".join(map(str, w)))
    return w


if __name__ == "__main__":
    check()

"""Check the minimum-column construction on arbitrary short onset sequences."""

from itertools import product
from time import monotonic
from random import Random
from verify_isolated import length


def staircase(d):
    out = []
    old = 0
    for j, val in enumerate(d, start=1):
        assert val - old in (0, 1)
        if val > old and (j == len(d) or d[j] == val):
            out.append((j, j - val))
        old = val
    assert all(
        max([0] + [min(t, j) - v for t, v in out]) == val
        for j, val in enumerate(d, start=1)
    )
    return out


def arbitrary(s, p):
    S = max(s)
    lam = [1]
    for prev, cur in zip(s, s[1:]):
        lam.append(lam[-1] + (cur < prev))
    exps = []
    elements = []
    for k in range(1, S + 2):
        d = [x - 1 + int(S - v < k <= S) for x, v in zip(lam, s)]
        elt = []
        for t, v in staircase(d):
            elt.append((len(exps), p**v))
            exps.append(t)
        elements.append(elt)
    columns = []
    last = []
    for elt in elements:
        columns.append([(0, x, b) for x, b in last] + [(1, x, -b) for x, b in elt])
        last = elt
    if S == 0:
        columns = []
    assert len(columns) == S + (S > 0)
    return exps, 0, columns


def check(s, p):
    data = arbitrary(s, p)
    mmax = max(s) + 2
    for j in range(1, len(s) + 3):
        row = [length(*data, p, j, m) for m in range(mmax + 1)]
        for i in range(1, mmax):
            assert row[i - 1] - 2 * row[i] + row[i + 1] == int(
                i == s[min(len(s), j) - 1]
            ), (s, p, j, row, data)
    return (len(s) + 2) * (mmax + 1)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without optimization to enable checks")
    tic = monotonic()
    cases = values = 0
    for s in product(range(4), repeat=5):
        for p in (2, 3):
            values += check(s, p)
            cases += 1
    print(
        "grid",
        cases,
        "presentations",
        values,
        "homogeneous lengths",
        round(monotonic() - tic, 2),
        "seconds",
        flush=True,
    )
    rng = Random(773177)
    for _ in range(120):
        s = [rng.randrange(6) for _ in range(rng.randint(5, 12))]
        values += check(s, rng.choice([2, 3, 5]))
        cases += 1
    print(
        "total",
        cases,
        "presentations",
        values,
        "homogeneous lengths",
        round(monotonic() - tic, 2),
        "seconds",
        flush=True,
    )

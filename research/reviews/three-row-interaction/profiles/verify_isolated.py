"""Check packing by independent Smith computations in each homogeneous degree."""

from collections import Counter
from itertools import product
import random
from time import monotonic


def parameters(layers):
    B = [sum(strings) for e, strings in layers]
    r = [len(strings) for e, strings in layers]
    D = max(sum(r[i:]) - sum(B[i + 1 :]) for i in range(len(layers)))
    N = sum(B) + D
    q = max(b + t for b, t in zip(B, r))
    return N, D, q


def presentation(layers, shifted, p, randomize=None):
    N, D, q = parameters(layers)
    assert 0 <= shifted <= D
    slots = [[] for a in range(q)]
    exponents = []
    flags = 0
    for e, strings in layers:
        first, incoming = [], []
        for h in strings:
            offset = len(exponents)
            exponents.extend([e] * h)
            first.append((offset, None))
            for k in range(h):
                incoming.append((offset + k + 1 if k + 1 < h else None, offset + k))
        blocked = [t for t in slots if t and t[-1][2] is None]
        free = [t for t in slots if not t or t[-1][2] is not None]
        assert len(blocked) == flags
        if randomize:
            for w in [free, blocked, first, incoming]:
                randomize.shuffle(w)
        assert len(free) >= len(first)
        for col, (x, y) in zip(free, first):
            col.append((e, x, y))
        available = blocked + free[len(first) :]
        assert len(available) >= len(incoming)
        for col, (x, y) in zip(available, incoming):
            col.append((e, x, y))
        flags = len(first) + max(0, flags - len(incoming))
    assert flags == D
    n0 = N - shifted
    exponents.extend([layers[-1][0] + 1] * (D - shifted))
    assert len(exponents) == n0
    last = N - D
    columns = []
    for col in slots:
        assert col
        v, n = -1, 0
        values = []
        for e, x, y in col:
            ov, on = v, n
            if y is None:
                n = on + 1
                v = e - n
            else:
                v = ov + 1
                n = e - v
            assert v > ov and n > on
            if x is not None:
                values.append((0, x, p**v))
            if y is not None:
                values.append((1, y, -(p**v)))
        if col[-1][2] is None:
            values.append((1 if last < n0 else 2, last, -(p ** (v + 1))))
            last += 1
        columns.append(values)
    assert last == N
    return exponents, shifted, columns


def length(exponents, g, columns, p, j, m):
    # Homogeneous degree m consists of m+1 degree-zero copies and m shifted copies.
    n0 = len(exponents)
    n = (m + 1) * n0 + m * g
    P = p**j
    offsets = [0, n0, (m + 1) * n0]
    matrix = []
    for a in range(m + 1):
        for i, e in enumerate(exponents):
            if e < j:
                matrix.append({a * n0 + i: p**e})
    for a in range(m):
        for col in columns:
            row = {}
            for h, x, v in col:
                ix = offsets[h] + (a * n0 + x if h < 2 else a * g + x - n0)
                row[ix] = (row.get(ix, 0) + v) % P
            if any(row.values()):
                matrix.append({k: x for k, x in row.items() if x})
    # In a finite chain ring a globally least valuation pivot divides every entry.
    # Splitting that row/column decreases the log order by j minus the valuation.
    from math import gcd

    total = j * n
    while matrix:
        pivot = P
        for i, row in enumerate(matrix):
            for k, x in row.items():
                f = gcd(x, P)
                if f < pivot:
                    pivot, oi, ok = f, i, k
                if pivot == 1:
                    break
            if pivot == 1:
                break
        if pivot == P:
            break
        base = matrix.pop(oi)
        inv = pow(base[ok] // pivot, -1, P)
        base = {k: (x * inv) % P for k, x in base.items()}
        f = pivot
        while f < P:
            total -= 1
            f *= p
        for row in matrix:
            if ok in row:
                fac = row[ok] // pivot
                for k, v in base.items():
                    x = (row.get(k, 0) - fac * v) % P
                    if x:
                        row[k] = x
                    else:
                        row.pop(k, None)
            assert ok not in row
        matrix = [row for row in matrix if row]
    return total


def check(layers, g, p, rng):
    data = presentation(layers, g, p, rng)
    maxj = layers[-1][0] + 2
    maxm = max(max(strings) for e, strings in layers) + 2
    prescribed = dict(layers)
    for j in range(1, maxj + 1):
        vals = [length(*data, p, j, m) for m in range(maxm + 1)]
        mu = [vals[i - 1] - 2 * vals[i] + vals[i + 1] for i in range(1, maxm)]
        expected = Counter(prescribed.get(j, ()))
        assert all(mu[i - 1] == expected[i] for i in range(1, maxm)), (
            layers,
            g,
            p,
            data,
            j,
            vals,
            mu,
        )
    return maxj * (maxm + 1)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without optimization to enable checks")
    rng = random.Random(7131979)
    started = monotonic()
    cases = values = 0
    for es in [(1,), (3,), (1, 3), (1, 5), (2, 5), (1, 3, 5)]:
        options = [(1,), (2,), (3,), (1, 1), (1, 2), (1, 1, 1)]
        if len(es) == 3:
            options = [(1,), (2,), (1, 1)]
        for specs in product(options, repeat=len(es)):
            layers = list(zip(es, specs))
            N, D, q = parameters(layers)
            for p in [2, 3]:
                for g in range(D + 1):
                    values += check(layers, g, p, rng)
                    cases += 1
    print(
        "exhaustive grid",
        cases,
        "presentations",
        values,
        "homogeneous lengths",
        round(monotonic() - started, 2),
        "seconds",
        flush=True,
    )
    for _ in range(250):
        e = rng.randint(1, 3)
        layers = []
        for i in range(rng.randint(1, 5)):
            strings = tuple(rng.randint(1, 4) for _ in range(rng.randint(1, 3)))
            layers.append((e, strings))
            e += rng.randint(2, 5)
        N, D, q = parameters(layers)
        g = rng.randrange(D + 1)
        values += check(layers, g, rng.choice([2, 3, 5]), rng)
        cases += 1
    print(
        "total",
        cases,
        "presentations",
        values,
        "homogeneous lengths",
        round(monotonic() - started, 2),
        "seconds",
        flush=True,
    )

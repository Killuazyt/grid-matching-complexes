"""Validate simultaneous minima for separated intervals including a constant tail."""

from collections import Counter
from itertools import product
from random import Random
from time import monotonic
from verify_isolated import length


def parameters(layers):
    B = sum(sum(strings) for a, b, strings in layers)
    q = max(sum(strings) + len(strings) for a, b, strings in layers)
    N = max(
        B,
        max(
            sum(sum(x[2]) for x in layers[: i + 1])
            + sum(len(x[2]) for x in layers[i:] if x[1] is not None)
            for i in range(len(layers))
        ),
    )
    return B, N, q


def presentation(layers, shifted, p, rng):
    B, N, q = parameters(layers)
    assert 0 <= shifted <= N - B
    exponents = []
    slots = [[] for _ in range(q)]
    for a, b, strings in layers:
        first, incoming = [], []
        for h in strings:
            offset = len(exponents)
            exponents.extend([a] * h)
            first.append((offset, None))
            for k in range(h):
                incoming.append((offset + k + 1 if k + 1 < h else None, offset + k))
        pending = [t for t in slots if t and t[-1][-1] is None]
        free = [t for t in slots if not t or t[-1][-1] is not None]
        for w in [free, pending, first, incoming]:
            rng.shuffle(w)
        assert len(free) >= len(first)
        for slot, (x, y) in zip(free, first):
            slot.append((a, b, x, y))
        options = pending + free[len(first) :]
        assert len(options) >= len(incoming)
        for slot, (x, y) in zip(options, incoming):
            slot.append((a, b, x, y))
    first_extra = B
    columns = []
    for slot in slots:
        assert slot
        v, n, L = -1, 0, 1
        values = []
        for a, b, x, y in slot:
            prev_v, prev_n = v, n
            if y is None:
                n = prev_n + 1
                v = a - n
            else:
                v = prev_v + L
                n = a - v
            assert v >= prev_v + L and n > prev_n
            if x is not None:
                values.append((0, x, p**v))
            if y is not None:
                values.append((1, y, -(p**v)))
            L = b - a + 1 if b is not None else None
        if y is None and b is not None:
            h = 1 if first_extra < N - shifted else 2
            if h == 1:
                exponents.append(b + 1)
            values.append((h, first_extra, -(p ** (v + L))))
            first_extra += 1
        columns.append(values)
    assert first_extra == N and len(exponents) == N - shifted
    return exponents, shifted, columns


def check(layers, g, p, rng):
    data = presentation(layers, g, p, rng)
    maxj = (layers[-1][1] or layers[-1][0]) + 2
    maxm = max(max(strings) for a, b, strings in layers) + 2
    for j in range(1, maxj + 1):
        vals = [length(*data, p, j, m) for m in range(maxm + 1)]
        mu = [vals[i - 1] - 2 * vals[i] + vals[i + 1] for i in range(1, maxm)]
        expected = Counter(
            h
            for a, b, strings in layers
            if a <= j and (b is None or j <= b)
            for h in strings
        )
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
    rng = Random(19737)
    started = monotonic()
    cases = values = 0
    for spans in [
        [(1, 3)],
        [(2, None)],
        [(1, 2), (4, 6)],
        [(1, 2), (4, None)],
        [(2, 5), (8, 9)],
        [(2, 5), (8, None)],
        [(1, 2), (4, 4), (7, None)],
        [(1, 2), (4, 6), (8, 11)],
    ]:
        options = (
            [(1,), (2,), (1, 1), (1, 2), (1, 1, 1)]
            if len(spans) < 3
            else [(1,), (2,), (1, 1)]
        )
        for specs in product(options, repeat=len(spans)):
            layers = [(a, b, x) for (a, b), x in zip(spans, specs)]
            B, N, q = parameters(layers)
            for p in [2, 3]:
                for g in range(1 + N - B):
                    values += check(layers, g, p, rng)
                    cases += 1
    print(
        "grid",
        cases,
        "presentations",
        values,
        "homogeneous lengths",
        round(monotonic() - started, 2),
        "seconds",
        flush=True,
    )
    for _ in range(220):
        a = rng.randint(1, 4)
        layers = []
        count = rng.randint(1, 4)
        for i in range(count):
            strings = tuple(rng.randint(1, 4) for _ in range(rng.randint(1, 3)))
            b = a + rng.randint(0, 5)
            layers.append(
                (a, None if i == count - 1 and rng.randrange(2) else b, strings)
            )
            a = b + rng.randint(2, 5)
        B, N, q = parameters(layers)
        values += check(layers, rng.randrange(1 + N - B), rng.choice([2, 3, 5]), rng)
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

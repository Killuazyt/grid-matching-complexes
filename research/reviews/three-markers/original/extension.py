#!/usr/bin/env python3
"""A 140-pair triangular list containing the prescribed 8 pairs T * H.
Place this script beside geometry140.py. No other imports outside the
standard library are required. Supports and marks use geometry140's bits.
"""

import geometry140 as g

if not __debug__:
    raise SystemExit("Run without -O to enable the verification checks.")


def factor(names, indices, flip=False):
    p = []
    for v in names.split():
        r = "abc".index(v[0])
        p.append(3 * (int(v[1:]) - 1) + (2 - r if flip else r))
    es = [g.ebit(a, b) for a, b in zip(p, p[1:] + p[: int(len(p) == 8)])]
    return sum(es), sum(es[i] for i in indices)


def join(blocks):
    return tuple(map(sum, zip(*blocks)))


def ten(flip):
    return join(
        [
            factor("b3 b2 a2 a1 b1 c1 c2 c3", (0, 2, 5), flip),
            factor("a3 a4 a5", (1,), flip),
            factor("b4 b5 b6 b7 c7 c6 c5 c4", (1, 3, 6), flip),
            factor("a6 a7 a8", (1,), flip),
            factor("c9 c10 b10 a10 a9 b9 b8 c8", (0, 2, 5), flip),
        ]
    )


def three():
    return [
        join(
            [
                factor("b1 a1 a2", (0,)),
                factor("c1 c2 b2", (1,)),
                factor("a3 b3 c3", (0,)),
            ]
        ),
        join(
            [
                factor("a1 a2 b2", (1,)),
                factor("b1 c1 c2", (0,)),
                factor("a3 b3 c3", (1,)),
            ]
        ),
        join(
            [
                factor("b1 a1 a2", (1,)),
                factor("c1 c2 c3", (0,)),
                factor("b2 b3 a3", (0,)),
            ]
        ),
        join(
            [
                factor("a1 b1 b2", (1,)),
                factor("c1 c2 c3", (1,)),
                factor("a2 a3 b3", (0,)),
            ]
        ),
    ]


def fixed():
    return [
        (s | (u << 50), m | (v << 50))
        for s, m in (ten(False), ten(True))
        for u, v in three()
    ]


def check():
    required = dict(fixed())
    assert len(required) == 8
    for s, m in required.items():
        assert all(m & ~t for t in required if t != s)
        g.check_marker(s, m)
    normal = dict(g.ordinary())
    assert all(s in normal and a in normal[s] for s, a in required.items())
    labels = {a: i for i, a in enumerate(sorted(set().union(*normal.values())))}
    order = list(required) + sorted(
        set(normal) - set(required), key=lambda s: (len(normal[s]), s)
    )
    pivots = {}
    active = {}
    for s in order:
        U = normal[s]
        v = sum(1 << labels[a] for a in U)
        while v:
            i = v.bit_length() - 1
            if i not in pivots:
                pivots[i] = v
                active[s] = U
                break
            v ^= pivots[i]
    assert len(active) == 136 and set(required) <= set(active)
    sizes = []
    pairs = [g.theta(i, j) for i in (False, True) for j in (False, True)]
    while active:
        wave = []
        for s, U in active.items():
            allowed = (required[s],) if s in required else U
            private = [m for m in allowed if all(t == s or m & ~t for t in active)]
            if private:
                wave.append((s, min(private)))
        assert wave
        sizes.append(len(wave))
        pairs.extend(wave)
        for s, m in wave:
            del active[s]
    assert sizes == [64, 32, 18, 10, 12]
    assert len(pairs) == 140 and set(required.items()) <= set(pairs)
    for i, (s, m) in enumerate(pairs):
        g.check_marker(s, m)
        assert all(m & ~t for t, _ in pairs[i + 1 :])
    print("All 140 triangular pairs verified, including the 8 prescribed pairs.")
    print(
        "Zero-based indices in the order returned by fixed():",
        [pairs.index(pair) for pair in fixed()],
    )
    return pairs


if __name__ == "__main__":
    check()

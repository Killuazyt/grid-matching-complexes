#!/usr/bin/env python3
"""Compare the reduced presentations against differentials on the actual Y.
Run after check_cut.py. No third-party packages are used.
"""

import argparse
import random
from collections import Counter
from time import monotonic

from check_cut import (
    Exterior,
    Pair,
    State,
    audit_states,
    audit_support,
    cases,
    compose,
    examples,
    extras,
)

results = Counter()


def image_length(columns, p, L):
    """Log-p order of the column image over Z/p**L by split unit columns.
    Columns are sparse integer vectors, with arbitrary hashable coordinates.
    A unit pivot splits off one free cyclic factor. If all entries are
    divisible by p, divide and work modulo p**(L-1).
    """
    ans = 0
    while L > 0:
        mod = p**L
        pivots = {}
        order = {}
        remain = []

        def clear(v):
            while True:
                x = min((i for i in v if i in pivots), key=order.get, default=None)
                if x is None:
                    return
                a = v.pop(x)
                for i, b in pivots[x].items():
                    t = (v.get(i, 0) - a * b) % mod
                    if t:
                        v[i] = t
                    elif i in v:
                        del v[i]

        for w in columns:
            v = {i: a % mod for i, a in w.items() if a % mod}
            clear(v)
            x = next((i for i, a in v.items() if a % p), None)
            if x is None:
                if v:
                    remain.append(v)
                continue
            unit = pow(v.pop(x), -1, mod)
            order[x] = len(pivots)
            pivots[x] = {i: (unit * a) % mod for i, a in v.items()}
            ans += L
        if L == 1 or not remain:
            return ans
        columns = []
        for v in remain:
            clear(v)
            if v:
                assert all(a % p == 0 for a in v.values())
                columns.append({i: a // p for i, a in v.items()})
        if not columns:
            return ans
        L -= 1
    return ans


def check_images():
    """Verify the modular elimination by enumerating actual finite images."""
    rng = random.Random(898934243)
    for p, L in ((2, 1), (2, 2), (2, 3), (3, 1), (3, 2), (5, 1)):
        mod = p**L
        for _ in range(60):
            n = rng.randint(1, 4)
            cols = [
                {j: rng.randrange(-mod, mod + 1) for j in range(n)}
                for _ in range(rng.randint(0, 4))
            ]
            subset = {(0,) * n}
            for col in cols:
                subset = {
                    tuple((v[i] + k * col[i]) % mod for i in range(n))
                    for v in subset
                    for k in range(mod)
                }
            assert p ** image_length(cols, p, L) == len(subset)
            results["brute force image orders"] += 1


def specialize(pair, cols, z):
    for (kind, x), col in cols.items():
        for j in range(z + 1 - pair.g[x]):
            vec = {}
            for (y, t), a in col.items():
                position = j + (t == "u")
                assert 0 <= position <= z - pair.g[y]
                vec[y, position] = vec.get((y, position), 0) + a
            if vec:
                yield vec


def length_W(pair, pres, z, p, a, e):
    rows, cols = pres
    n = sum(z + 1 - b for b in rows.values())
    length = n * (a + e) - image_length(specialize(pair, cols, z), p, a + e)
    assert 0 <= length <= n * (a + e)
    results["specialized presentation lengths"] += 1
    return length


def actual_Y(pair, p, a, e):
    """Directly generate the image of each mixed differential on old chains.
    View S_a inside S_(a+e) by multiplying by p**e. Then image generators are
    (p**e dS x, dT f(x)) and (0,p**a dT y) in the larger product.
    No quotient, degree-zero extension or common-target elimination is used.
    """

    def columns(xs):
        for x in xs:
            d = pair.d[x]
            if x[0] == 0:
                v = {y: p**e * b for (y, t), b in d.items()}
                for (y, t), b in compose(pair.d, pair.f[x]).items():
                    assert y[0] == 1 and t == "1" and y not in v
                    v[y] = b
            else:
                v = {y: p**a * b for (y, t), b in d.items()}
            if v:
                yield v

    images = {}
    Y = {}
    for i, xs in pair.byq.items():
        images[i] = image_length(columns(xs), p, a + e)
        Y[i] = sum((e if x[0] else a) for x in xs)
    h = {i: Y[i] - images[i] - images.get(i + 1, 0) for i in Y}
    assert all(k >= 0 for k in h.values())
    return {i: q for i, q in h.items() if q}


def actual_index(c, k):
    if c[0] == "C":
        return (k % 3 or 3) == int(c[1]), k // 3
    return k % 3 == int(c[1]), (2 * k + 2) // 3


def check_fixture(E, types, p, a, e, raw_m, verbose=False):
    K = max(1, (E.M - 1) // 2)
    for kind in E.sides:
        diffs = {family: [] for family in "ABC"}
        for c in cases:
            pair = Pair(E, kind, c, types)
            all_i = sorted(set(pair.byq) | {j - 1 for j in pair.byq})
            presentations = {i: pair.present(i, p, a, e) for i in all_i}
            start = {i: audit_support(pair, i, *presentations[i]) for i in all_i}
            values = {}

            def W(i, z):
                if i not in presentations:
                    return 0
                if (i, z) not in values:
                    values[i, z] = length_W(pair, presentations[i], z, p, a, e)
                return values[i, z]

            def h(z):
                out = {}
                for i in pair.byq:
                    size = sum(
                        (e if x[0] else a) * (z + 1 - pair.g[x])
                        for x in pair.byq.get(i - 1, ())
                    )
                    b = W(i, z) + W(i - 1, z) - size
                    assert b >= 0, (E, kind, c, z, i, b)
                    if b:
                        out[i] = b
                return out

            for i, t in start.items():
                for z in range(t, t + 3):
                    assert W(i, z + 2) - 2 * W(i, z + 1) + W(i, z) == 0, (
                        E,
                        kind,
                        c,
                        z,
                        i,
                        t,
                    )
                    results["second differences at computed starts"] += 1
                if t and W(i, t + 1) - 2 * W(i, t) + W(i, t - 1):
                    results["last pre-start nonzero differences"] += 1
                if pair.common:
                    unpruned = pair.present(i, p, a, e, omit=False)
                    for z in (0, 1, 2):
                        assert W(i, z) == length_W(pair, unpruned, z, p, a, e)
                        results["common-target elimination comparisons"] += 1
            for m in raw_m:
                old = State(c, m)
                full = Pair(E, kind, c, types, raw=old)
                hraw = actual_Y(full, p, a, e)
                assert h(old.z) == hraw, (E, kind, c, m, old.z, h(old.z), hraw)
                results[f"direct homology {kind}"] += 1
                if hraw:
                    results["nonzero direct homology examples"] += 1
            k = next(k for k in range(K, K + 3) if actual_index(c, k)[0])
            z = actual_index(c, k)[1]
            step = 1 if c[0] == "C" else 2
            assert z >= max(start.values(), default=0), (c, E, z, start)
            if z > 10:
                # Only affine interpolation is needed at these long indices.
                delta = {}
                for i in pair.byq:
                    t = max(start.get(i, 0), start.get(i - 1, 0))
                    value = step * (h(t + 1).get(i, 0) - h(t).get(i, 0))
                    if value:
                        delta[i] = value
            else:
                h0, h1 = h(z), h(z + step)
                delta = {
                    i: h1.get(i, 0) - h0.get(i, 0)
                    for i in set(h1) | set(h0)
                    if h1.get(i, 0) != h0.get(i, 0)
                }
            diffs[c[0]].append(delta)
        for f, v in diffs.items():
            assert v[0] == v[1] == v[2], (f, E, kind, p, a, e, v)
            results["common increments over three residues"] += 1
        if verbose:
            print(
                E.M, kind, results["common increments over three residues"], flush=True
            )
    results["coefficient and exterior cases"] += 1


def check_rounding():
    for M in range(1, 100001):
        K = max(1, (M - 1) // 2)
        for k in range(K, K + 3):
            assert (2 * k + 2) // 3 >= M // 3
            d = {1: 0, 2: -1, 0: 2}[k % 3]
            assert k // 3 >= (M + d) // 6
        assert max(16, K + 15) == max(16, (M - 1) // 2 + 15)
        results["rounding values of M"] += 1


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without optimization to enable checks")
    parser = argparse.ArgumentParser()
    parser.add_argument("--quick", action="store_true")
    args = parser.parse_args()
    stamp = monotonic()
    check_images()
    check_rounding()
    types = audit_states()
    fixtures = list(examples())
    if args.quick:
        fixtures = fixtures[:4]
    for j, E in enumerate(fixtures):
        check_fixture(E, types, 2, 1, 2, [0, 1] if args.quick else [0, 1, 2])
        print(
            "checked fixture",
            j + 1,
            "M",
            E.M,
            "seconds",
            round(monotonic() - stamp, 3),
            flush=True,
        )
    if not args.quick:
        for p, a, e in ((2, 3, 2), (3, 2, 3), (5, 1, 1)):
            for j, E in enumerate(fixtures[:8]):
                if j % 2:
                    E = Exterior(E.edges, E.smaller, flip=True)
                check_fixture(E, types, p, a, e, [0, 1, 2])
            print(
                "checked coefficients",
                p,
                a,
                e,
                "seconds",
                round(monotonic() - stamp, 3),
                flush=True,
            )
        for j, E in enumerate(extras(12)):
            check_fixture(E, types, 2, 2, 4, [0, 1] if E.M <= 45 else [0])
            print(
                "checked random",
                j + 1,
                "M",
                E.M,
                "seconds",
                round(monotonic() - stamp, 3),
                flush=True,
            )
    for what, count in sorted(results.items()):
        print(what, count)

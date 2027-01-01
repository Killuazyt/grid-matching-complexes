"""Reconstruct the shorter-cutoff models without any outside code."""

from functools import lru_cache
from itertools import combinations

from check_base import linear, op, removed, state


def add(x, y, k=1, mod=0):
    for a, v in y.items():
        c = x.get(a, 0) + k * v
        if mod:
            c %= mod
        if c:
            x[a] = c
        elif a in x:
            del x[a]
    return x


def reduce_basis(v, basis):
    out = v.copy()
    for i, row in basis.items():
        if i in out:
            add(out, row, -out[i])
    return out


def eliminate(vectors, avoid):
    old = {}
    for v in vectors:
        y = reduce_basis(v, old)
        i = next((j for j, w in y.items() if abs(w) == 1 and j not in avoid), None)
        assert i is not None, (y, old, avoid)
        old[i] = {k: w * y[i] for k, w in y.items()}
    return old


def predicted_lists(F, r, m, U):
    l = int(r == 1)
    p = l + m
    seq = lambda t, i, j: [f"{t}{u}" for u in range(i, j + 1)]
    a = seq("x", l, p)
    h = seq("b", int(r != 2), p)
    if F == "A":
        v = seq("x", 0, p)
        g = seq("g", 1, p) + ["nu"]
        return [
            (a, []),
            (a, []),
            (v, []),
            ([], []),
            (a, []),
            (a, h),
            (v, g),
            ([], ["b0"] * (r == 2) + g),
        ][U]
    if F == "B":
        t = seq("g", l + 1, p + 1)
        s = seq("g", 1, p + 1)
        return [
            (a, []),
            ([], []),
            (a, h),
            ([], h + ["R"]),
            (a, t),
            ([], s),
            ([], [f"b{l}"] * (r != 0) + t),
            ([], ["b0"] * (r == 2) + s),
        ][U]
    raise AssertionError(F)


@lru_cache(None)
def model(F, r, m, U, raw=False):
    if m < 0:
        assert (F, r, m, raw) == ("C", 3, -1, False)
        return (
            [["virtual"] if U == 3 else [], []],
            {"virtual": {"virtual": 1}} if U == 3 else {},
        )
    data = {z: q for z, q in state(F, r, m).items() if not q[1] & ~U}
    if raw:
        return (
            [[z for z, q in data.items() if q[0] == i] for i in range(3)],
            {z: {z: 1} for z in data},
        )
    if F == "C":
        pi = {z: {} for z in data}
        reps = []
        if 0 < U < 7:
            for i in range(r + 3 * m):
                if f"x{i}" not in data:
                    continue
                if f"c{i}" not in data:
                    reps.append(f"x{i}")
                pi[f"x{i}"] = {reps[-1]: 1}
        return ([reps, []], pi)
    b = predicted_lists(F, r, m, U)
    keep = set(b[0] + b[1])
    assert keep <= set(data)
    assert all(data[z][0] == i for i, seq in enumerate(b) for z in seq)
    vec = []
    if F == "A" and U in (3, 7):
        vec.extend(removed("A", r, m, 7).values())
    if F == "B":
        vec.extend(removed("B", r, m, U).values())
    if U == 7:
        extra = (
            [z for z in data if data[z][0] == 2]
            if F == "A"
            else ["RR"] + ["r1"] * (r == 1)
        )
        for z in extra:
            vec.extend([{z: 1}, data[z][2]])
    assert all(set(w) <= set(data) for w in vec)
    # The discarded vectors and the proposed survivors must be a unimodular basis.
    pivots = eliminate(vec, keep)
    assert set(pivots) == set(data) - keep
    pi = {z: reduce_basis({z: 1}, pivots) for z in data}
    assert all(not linear(pi.__getitem__, w) for w in vec)
    # The kernel is a subcomplex. Its ranks in each degree agree with disk counts.
    for w in vec:
        dw = linear(lambda z: data[z][2], w)
        assert not linear(pi.__getitem__, dw)
    return b, pi


def total(F, r, m, U, raw=False):
    b, pi = model(F, r, m, U, raw)
    return [z for row in b for z in row]


def check_models():
    cases = 0
    inclusions = 0
    for F in "ABC":
        for r in range(1, 4) if F == "C" else range(3):
            for m in range(8):
                a = state(F, r, m)
                for U in range(8):
                    b, pi = model(F, r, m, U)
                    c, q = model(F, r, m + 1, U)
                    cases += 1
                    for z in pi:
                        # Natural square with the old differential.
                        assert linear(pi.__getitem__, a[z][2]) == linear(
                            lambda y: linear(pi.__getitem__, a[y][2]), pi[z]
                        )
                        for V in range(8):
                            if U & ~V:
                                continue
                            dest = model(F, r, m, V)[1]
                            assert dest[z] == linear(dest.__getitem__, pi[z])
                            inclusions += 1
                        for j, letter in enumerate(("v", "u")):
                            R = lambda x: linear(q.__getitem__, op(F, r, m, letter, x))
                            assert R(z) == linear(R, pi[z])
                    for i, row in enumerate(b):
                        for j, z in enumerate(row):
                            for h, letter in enumerate(("v", "u")):
                                assert linear(
                                    q.__getitem__, op(F, r, m, letter, z)
                                ) == {c[i][j + h]: 1}
                        if F in "AB":
                            assert not row or len(row) - m in (
                                (0, 1) if r == 0 else (1, 2)
                            )
                            if len(row) or len(c[i]):
                                assert len(c[i]) == len(row) + 1
                        elif i == 0:
                            n = m + (r == 3)
                            if U in (0, 7):
                                assert not row
                            else:
                                big = (
                                    U in {1: (4, 5, 6), 2: (1, 2, 3, 5, 6), 3: (3,)}[r]
                                )
                                assert len(row) == n + big
                            if r == 3 and U in (1, 2, 4):
                                for V in (3, 5, 6):
                                    if U & ~V:
                                        continue
                                    target, proj = model(F, r, m, V)
                                    for j, z in enumerate(row):
                                        offset = int((U, V) == (1, 3))
                                        assert proj[z] == {target[0][j + offset]: 1}
    print(
        "Passed",
        cases,
        "refined quotient cases and",
        inclusions,
        "cellwise inclusion checks.",
    )


def exterior(edges, allowed):
    # Negative endpoints -1,-2,-4 are the three boundary vertices.
    E = {}
    for r in range(len(allowed) + 1):
        for sig in combinations(allowed, r):
            pts = {v for j in sig for v in edges[j]}
            if len(pts) == 2 * r:
                E[sig] = 7 - sum(-v for v in pts if v < 0)
    return E


def test_pairs():
    examples = [
        ([], []),
        ([(-1, 0)], []),
        ([(-4, 0)], [0]),
        ([(0, 1), (-2, 0)], []),
        ([(-1, 0), (-2, 0), (-4, 0)], [1]),
        ([(-1, 0), (-4, 1)], [0]),
        ([(-1, 0), (-1, 1), (-1, 2), (-1, 3)], [1, 2]),
        ([(-1, 0), (-4, 1), (-2, 0)], [0, 2]),
        ([(-1, 0), (-4, 1), (0, 2)], [1, 2]),
        ([(-1, 0), (-2, 1), (-4, 2)], [0, 2]),
        ([(-1, 0), (-2, 1), (-4, 2)], []),
        ([(-1, 0), (-2, 1), (-4, 2)], [0, 1, 2]),
        ([(-1, 0), (-2, 1), (-4, 2), (0, 1)], [1, 3]),
        ([(-1, 0), (-2, 1), (-4, 2), (2, 3)], [0, 3]),
    ]
    for edges, small in examples:
        large = exterior(edges, range(len(edges)))
        little = exterior(edges, small)
        rel = {sig: U for sig, U in large.items() if sig not in little}
        yield little, large, rel


def bookkeeping():
    z = 0
    for little, large, rel in test_pairs():
        M = len(large)
        maps = [(little, large, 0), (large, rel, 0), (rel, little, 1)] + [
            (g, {}, 0) for g in (little, large, rel)
        ]
        for P, Q, shift in maps:
            for F in "ABC":
                for r in range(1, 4) if F == "C" else range(3):
                    starts = []
                    for i in range(7):
                        b = c = 0
                        matches = {}
                        for E, d in ((P, 0), (Q, shift)):
                            for s, U in E.items():
                                if E is Q and s in P:
                                    # The objects happen to coincide when both dictionaries are empty.
                                    assert not shift
                                    continue
                                m = -1 if F == "C" and r == 3 else 0
                                ls0 = model(F, r, m, U)[0]
                                ls1 = model(F, r, m + 1, U)[0]

                                def size(k, ls):
                                    k -= len(s) + d
                                    return len(ls[k]) if 0 <= k < len(ls) else 0

                                old = size(i, ls0)
                                incoming = int(
                                    not size(i + 1, ls0) and size(i + 1, ls1) > 0
                                )
                                local = int(old == 2) + incoming
                                assert s not in matches
                                matches[s] = old, local
                                b += old
                                c += local
                                assert local <= 1
                                if F == "C":
                                    assert old + local <= 1
                        start = min(b, max(0, c - 1))
                        if F == "C":
                            assert b + c <= M - 1 and start <= max(0, (M - 2) // 2)
                        else:
                            assert c <= M and start <= M - 1
                        starts.append(start)
                        z += 1
    print("Passed", z, "presentation bookkeeping cases.")
    for M in range(1, 10001):
        H = max(0, (M - 2) // 2)
        K = max(1, (3 * (M - 1) + 1) // 2)
        assert 2 * K // 3 >= M - 1 and K >= 3 * H + 1
        assert max(16, K + 15) == max(16, 3 * M // 2 + 14)
    print("Arithmetic checks passed for 1 <= M <= 10000.")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without optimization to enable checks")
    check_models()
    bookkeeping()

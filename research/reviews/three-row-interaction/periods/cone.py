"""Integer tests for the mixed cone arrows, with no project imports."""

from itertools import combinations
from collections import Counter

stats = Counter()
interior = [(0, 2), (1, 3), (2, 4), (3, 5), (4, 6), (6, 7)]
joins = [(r, u) for r in range(3) for u in range(2)]
p_a, p_e = 9, 27


def vertices(tau):
    return [v for i in tau for v in interior[i]]


def all_matchings():
    for n in range(len(interior) + 1):
        for tau in combinations(range(len(interior)), n):
            if len(set(vertices(tau))) == 2 * n:
                yield tau


matchings = list(all_matchings())


def insert(vec, key, amount):
    vec[key] += amount
    if not vec[key]:
        del vec[key]


def compose(after, before):
    result = {}
    for key, vec in before.items():
        out = Counter()
        for u, a in vec.items():
            for v, b in after[u].items():
                insert(out, v, a * b)
        result[key] = out
    return result


def restricted(which, small_mask, avoided, inside):
    large = {tau for tau in matchings if not avoided.intersection(vertices(tau))}
    small = {tau for tau in large if inside and all(small_mask >> i & 1 for i in tau)}
    return {
        "incl": (small, large),
        "proj": (large, large - small),
        "conn": (large - small, small),
    }[which]


def cone(which, model):
    basis = [
        (shift, side, tau)
        for side in range(2)
        for tau in model[side]
        for shift in range(2)
    ]
    degree = {x: len(x[2]) + x[0] + int(which == "conn" and x[1] == 1) for x in basis}
    matrix = {}
    for key in basis:
        shift, side, tau = key
        out = Counter()
        for j in range(len(tau)):
            face = tau[:j] + tau[j + 1 :]
            if face in model[side]:
                sign = (-1) ** (j + shift + int(which == "conn" and side == 1))
                insert(out, (shift, side, face), sign)
            if which == "conn" and shift and side == 0 and face in model[1]:
                insert(out, (0, 1, face), -((-1) ** j))
        if shift:
            insert(out, (0, side, tau), p_e if side else p_a)
            if side == 0 and which != "conn" and tau in model[1]:
                insert(out, (0, 1, tau), -1)
        assert all(degree[z] == degree[key] - 1 for z in out)
        matrix[key] = out
    assert all(not v for v in compose(matrix, matrix).values())
    stats["vertical cone squares"] += 1
    return degree, matrix


def arrow(which, dom, cod, delete):
    # Compute the horizontal part *with* the original alternating deletion,
    # suspended target, cone signs and -delta, then normalize it in degree q.
    degree, d = dom
    target, bdy = cod
    normalized = {}
    for key, q in degree.items():
        shift, side, tau = key
        raw = Counter()
        exterior = (-1) ** (len(tau) + delete)
        if key in target:
            insert(
                raw,
                key,
                exterior * (-1) ** (shift + int(which == "conn" and side == 1)),
            )
        if which == "conn" and shift and side == 0 and (0, 1, tau) in target:
            insert(raw, (0, 1, tau), -exterior)
            stats["connecting cross terms"] += 1
        row = {z: a * (-1) ** (q + delete) for z, a in raw.items()}
        assert all(target[z] == q and a == 1 for z, a in row.items())
        normalized[key] = row
    assert compose(bdy, normalized) == compose(normalized, d)
    stats["normalized chain maps"] += 1
    return normalized


def embedding(source, target):
    assert source[0].keys() <= target[0].keys()
    result = {key: {key: 1} for key in source[0]}
    assert compose(result, source[1]) == compose(target[1], result)
    return result


def cycle_tests():
    # Full six joins to endpoints 0 and 1. Twelve consecutive incidences.
    singles = [(i % 3, i % 2) for i in range(6)]
    doubles = [
        tuple(sorted((a, b))) for a, b in zip(singles, singles[1:] + singles[:1])
    ]
    for which in ("incl", "proj", "conn"):
        for mask in range(1 << len(interior)):
            models = {
                (inside, avoid): cone(
                    which, restricted(which, mask, set(avoid), inside)
                )
                for inside in (False, True)
                for avoid in [(0,), (1,), (0, 1)]
            }
            labels = {}
            for a, b in [(False, False), (True, True), (False, True)]:
                dom = models[a, (0, 1)]
                cod = models[b, (0, 1)]
                for delete in (0, 1):
                    compressed = arrow(which, dom, cod, delete)
                    if (a, b) in labels:
                        assert labels[a, b] == compressed
                    labels[a, b] = compressed
                    if a == b:
                        assert compressed == {key: {key: 1} for key in dom[0]}
                    for v in (0, 1):
                        actual = models[b, (v,)]
                        extended = compose(embedding(cod, actual), compressed)
                        assert extended == arrow(which, dom, actual, delete)
                        stats["restriction squares"] += 1
            for item in range(64):
                smaller = {join for i, join in enumerate(joins) if item >> i & 1}
                double_types = [set(pair) <= smaller for pair in doubles]
                all_in = all(double_types)
                assert all_in or double_types.count(False) >= 2
                for j, pair in enumerate(doubles):
                    for single in pair:
                        a, b = double_types[j], single in smaller
                        assert not a or b
                        assert (
                            compose(labels[a, b], labels[all_in, a])
                            == labels[all_in, b]
                        )
                        stats["cycle incidences"] += 1
                stats["decorated cycles"] += 1


def test_exception():
    # M=26, k=11. The only interior edge avoids both join endpoints.
    # At a missing join the internal complex has either zero or both faces.
    whole = {(), (5,)}
    empty = set()
    for item in range(128):
        smaller = {join for i, join in enumerate(joins) if item >> i & 1}
        small_edge = bool(item & 64)
        if len(smaller) == 6:
            # Every double can be marked even when the internal edge is absent.
            stats["exceptional all-marked cases"] += 1
            continue
        missing = next(join for join in joins if join not in smaller)
        assert not set(vertices((5,))) & {missing[1]}
        small = {tau for tau in whole if missing in smaller and (not tau or small_edge)}
        for which, model in [
            ("incl", (small, whole)),
            ("proj", (whole, whole - small)),
            ("conn", (whole - small, small)),
            ("small", (small, empty)),
            ("large", (whole, empty)),
            ("relative", (whole - small, empty)),
        ]:
            degree, d = cone(which, model)
            homotopy = {
                (shift, side, tau): (
                    {(shift, side, (5,)): (-1) ** shift} if not tau else {}
                )
                for shift, side, tau in degree
            }
            dh = compose(d, homotopy)
            hd = compose(homotopy, d)
            for key in degree:
                for u, a in hd[key].items():
                    insert(dh[key], u, a)
                assert dh[key] == {key: 1}
            stats["exceptional contractions"] += 1


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without optimization to enable checks")
    assert __debug__
    cycle_tests()
    test_exception()
    for key, value in stats.items():
        print(key, value)

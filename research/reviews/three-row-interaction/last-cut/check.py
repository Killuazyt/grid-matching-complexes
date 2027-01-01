"""Independent bounded enumeration for the small-slack proof. Python 3."""

from collections import Counter
from itertools import product, permutations

rows = range(3)
directed = tuple(permutations(rows, 2))


def census(n):
    # n records the seven nonempty Venn regions. Endpoints are labelled
    # individually so no formula for the sizes of intersections is needed.
    color = [m for m, c in enumerate(n, 1) for _ in range(c)]
    choices = [[v for v, m in enumerate(color) if m & (1 << i)] for i in rows]
    projections = {ij: set() for ij in directed}
    total = doubles = 0
    for join in product(*([None] + allowed for allowed in choices)):
        ends = [v for v in join if v is not None]
        if len(ends) != len(set(ends)):
            continue
        total += 1
        if len(ends) == 2:
            doubles += 1
            i, j = (i for i, v in enumerate(join) if v is not None)
            projections[i, j].add(join[i])
            projections[j, i].add(join[j])
    full = sum(
        1 for i, j in permutations(range(len(color)), 2) if color[i] == color[j] == 7
    )
    P = sum(map(len, projections.values()))
    E = 8 * total - 7 * P - 5 * (doubles - full)
    return total, P, doubles - full, E


def profiles():
    # A >= 6 is impossible for slack <= 6 by the inequalities in the review.
    result, count = {}, 0
    for n in product(range(6), repeat=7):
        if any(sum(n[m - 1] for m in range(1, 8) if m & (1 << i)) > 5 for i in rows):
            continue
        count += 1
        data = census(n)
        if data[-1] <= 6:
            result[n] = data
    target = {(0, 0, 0, 0, 0, 0, 2): (13, 12, 4, 0)}
    for m in (3, 5, 6):
        target[tuple(int(i in (m, 7)) for i in range(1, 8))] = (10, 8, 4, 4)
    assert count == 4069 and result == target
    print("Labelled Venn profiles examined", count)
    print("Small-slack profiles", Counter(result.values()))


def residual():
    candidates = []
    # Write u = D - F - (k - 4). The summed slack forces 4m + 5u <= 6.
    for m, u in product(range(2), repeat=2):
        if 4 * m + 5 * u > 6:
            continue
        # k = 4n + 4m + 4 - u and 2(k+1) = 12n + 8m.
        for n in range(3):  # 2n = 5-u
            k = 4 * n + 4 * m + 4 - u
            M = 13 * n + 10 * m
            if 2 * (k + 1) == 12 * n + 8 * m and 19 * k >= 8 * M:
                candidates.append((M, k))
    assert candidates == [(26, 11)]
    print("Residual (M,k)", candidates)


def endpoints():
    cycle = ("a", "ab", "b", "bc", "c", "ac")
    visits = []
    for phase, direction in product((1, 3, 5), (1, -1)):
        nodes = [cycle[(phase + direction * i) % 6] for i in range(25)]
        visits.append(Counter(nodes))
        assert sorted(visits[-1].values()) == [4, 4, 4, 4, 4, 5]
        assert all(visits[-1][i] == 4 for i in "abc")
    # The two fixed endpoint choices give two possible single summands.
    # A missing join induces the acyclic unit interval at that summand.
    joins = tuple(product("abc", range(2)))
    cases = Counter()
    coarse_failures = 0
    for bits in product(range(2), repeat=7):  # six joins and the internal edge
        small = {j for j, bit in zip(joins, bits) if bit}
        for c in visits:
            if len(small) < 6:
                # Each unmarked double assignment has two internal matchings.
                U = {
                    d: 2
                    * sum(
                        (d[0], x) in small and (d[1], 1 - x) in small for x in range(2)
                    )
                    for d in ("ab", "ac", "bc")
                }
                coarse_fails = all(c[i] - 1 < 4 for i in "abc") and all(
                    c[d] - 1 < 2 + U[d] for d in U
                )
                repeated = next(d for d in U if c[d] == 5)
                missing = set(joins) - small
                assert coarse_fails == (
                    len(missing) == 1 and next(iter(missing))[0] not in repeated
                )
                coarse_failures += int(coarse_fails)
                for j in missing:
                    assert c[j[0]] - 1 >= 2
                cases["missing"] += 1
            else:
                assert all(c[d] - 1 >= 2 for d in ("ab", "ac", "bc"))
                cases["all"] += 1
    assert cases == {"missing": 756, "all": 12}
    assert coarse_failures == 24
    print("Smaller attachments times oriented phases", cases)
    print("Cases requiring the finer test", coarse_failures)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without optimization to enable checks")
    profiles()
    residual()
    endpoints()

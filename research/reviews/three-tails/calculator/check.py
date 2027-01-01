"""The two signed group formulas, ideal tests and small obstruction examples."""

from itertools import combinations
from tails import data, groups, decisions


def run():
    for K, f, h in [(False, 484, 10), (True, 438, 16)]:
        assert groups(8, 511, K)[8][:2] == (f, 2)
        assert groups(8, 511, K)[9][:2] == (h, 0)
        assert decisions(7, range(512), K) == (True,) * 4
        assert decisions(8, range(512), K) == (K, K, False, False)
        for m in range(512):
            _, d, t = data(m)
            sub = [f for f in range(512) if f & m == f]
            for n in (8, 9):
                a, b, i, s = decisions(n, sub, K)
                assert a == b == (K or not d)
                assert i == (m != 511 if n == 8 or not K else t <= 3)
                assert s == (i and b)
                torsion = sum(g[1] for g in groups(n, m, K).values())
                expected = (
                    (
                        0
                        if t < 3
                        else 2
                        if n == 9 and t == 3
                        else 0
                        if t == 3
                        else (2 if n == 8 else 8)
                    )
                    if K
                    else ((2 if n == 8 else 8) if len(d) >= 2 else 0)
                )
                assert torsion == expected, (n, K, m, torsion, expected)
                assert decisions(n, [m], K) == (True,) * 4
    for n in (8, 9, 18, 29):
        assert decisions(n, [252, 253, 254], False) == (True, False, True, False)
        chain = [161, 33, 35, 34, 98]
        assert decisions(n, chain, False) == (False, False, True, False)
        for proper in combinations(chain, 4):
            assert decisions(n, proper, False) == (True,) * 4
        assert decisions(n, [510, 509, 511], True) == (True, True, False, False)
    for j in range(5):
        for K, m, e in [
            (True, 511, 0),
            (False, 511, 0),
            (True, next(f for f in range(512) if data(f)[2] == 3), 1),
        ]:
            n = 8 + 10 * j + e
            assert groups(n, m, K)[n + j][1] == 2 ** (j + 1)
            assert groups(n - 1, m, K).get(n - 1 + j, (0, 0, 0))[1] == 0
    print(
        "All 2048 ideals, 2048 singletons, 20 thresholds and selected examples passed."
    )


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without optimization to enable checks")
    run()

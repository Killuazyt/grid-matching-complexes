"""Independent full column-word additions, rejecting missing and repeated paths.
Check at arbitrary r including admissible composite moduli as a combinatorial test.
"""

from collections import Counter
from math import prod
from itertools import product


def words(r, verbose=False):
    p = 2 * r - 1
    n = r * r + 2 * r - 1
    t = (r * (r + 1) - 2) // 2
    la = (2 * r,) + (r + 1,) * (r - 1)
    mu = (2 * r + 1,) * 2 + (r + 1,) * (r - 3)
    beta = (2 * r,) + (r,) * (r - 1) + (1,) * (r - 1)
    gamma = (2 * r - 1,) + (r,) * (r - 1) + (1,) * r
    expected = {
        la: [
            la,
            beta,
            gamma,
            (r,) * r + (r - 1,) + (1,) * r,
            (r - 1,) * (r + 1) + (2,) * r,
        ],
        mu: [
            mu,
            (2 * r + 1,) + (r + 1,) * (r - 2) + (r,),
            beta,
            gamma,
            (r,) * (r + 1) + (1,) * (r - 1),
        ],
    }
    for origin in la, mu:
        pool = Counter({(): 1})
        branches = []
        for j in range(1, origin[0] + 1):
            for i, s in enumerate(origin, 1):
                if s < j:
                    break
                target = (j - i) % p
                new = Counter()
                for a, m in pool.items():
                    rows = []
                    for k, v in enumerate(a + (0,)):
                        if k and v >= a[k - 1]:
                            continue
                        if (v - k) % p != target:
                            continue
                        b = a[:k] + (v + 1,) + a[k + 1 :]
                        new[b] += m
                        rows.append(k + 1)
                    assert rows, (r, i, j, a, "dead")
                    if len(rows) >= 2:
                        branches.append((j, i, tuple(rows)))
                        if verbose:
                            print("fork at", j, i, a, rows)
                if verbose and len(new) > 1:
                    print("after", j, i, list(new))
                pool = new
        assert pool == Counter(expected[origin]), (r, origin, pool)
        need = (
            [
                (r, 1, (1, r + 1)),
                (r + 1, 2, (2, r + 1)),
                (r + 1, 2, (1, r + 2)),
                (2 * r, 1, (1, 2 * r)),
            ]
            if origin == la
            else [
                (r + 1, 1, (1, r)),
                (r + 2, 2, (2, r)),
                (r + 2, 2, (1, r + 1)),
                (2 * r + 1, 2, (1, 2 * r)),
            ]
        )
        assert Counter(branches) == Counter(need), (r, origin, branches)
        for a in pool:
            # Exhaust all partitions interlacing a. Distinct constant blocks make this enumeration short.
            choices = [range(y, x + 1) for x, y in zip(a, a[1:] + (0,)) if x != y]
            expanded = [
                (k, x) for k, (x, y) in enumerate(zip(a, a[1:] + (0,))) if x != y
            ]
            mul = Counter()
            for values in product(*choices):
                b = list(a)
                for (k, x), v in zip(expanded, values):
                    b[k] = v
                if all(
                    v == 1 + sum(y > k for y in b) for k, v in enumerate(b) if v > k
                ):
                    assert sum(b) % 2 == 0
                    mul[sum(b) // 2] += 1
            if a in (la, beta):
                assert mul == {t: 1, t + 1: 1}
                assert sum(
                    v * (v + 1) // 2 - i * v for i, v in enumerate(a, 1)
                ) == p * (r if a == la else 1)
            elif a == expected[mu][1]:
                assert max(mul, default=0) <= t
            else:
                assert not mul


if __name__ == "__main__":
    for r in range(4, 41):
        words(r)
        if r % 5 == 0:
            print("through", r)

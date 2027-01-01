"""Optional improvement by extending positively truncated free modules."""

from check_mixed import probe
from check_refinement import linear, model, state, test_pairs


def test_lifts():
    total = 0
    for F in "AB":
        for r in (1, 2):
            cells = state(F, r, 0)
            for U in range(8):
                lists, pi = model(F, r, 0, U)
                for i, row in enumerate(lists):
                    if len(row) != 2:
                        continue
                    assert i == 0 or i == 1
                    for V in range(8):
                        if U & ~V:
                            continue
                        dest, q = model(F, r, 0, V)
                        for boundary in (False, True):
                            if boundary and not i:
                                continue
                            target = dest[i - int(boundary)]
                            x = [
                                linear(q.__getitem__, cells[z][2]) if boundary else q[z]
                                for z in row
                            ]
                            if len(target) < 2:
                                assert x == [{}, {}]
                            else:
                                a = x[0].get(target[0], 0)
                                assert x == [
                                    {target[j]: a} if a else {} for j in range(2)
                                ]
                            total += 1
    print(total, "lifts of positive truncations verified.")
    for M in range(1, 100001):
        H = max(0, (M - 2) // 2)
        K = 3 * H + 1
        assert (2 * K + 2) // 3 >= M - 2 and max(16, 3 * (M // 2) + 13) == max(
            16, K + 15
        )
    print("Optional bound arithmetic passes up through M=100000.")


def test_all():
    count = slopes = 0
    for num, pair in enumerate(test_pairs()):
        M = len(pair[1])
        H = max(0, (M - 2) // 2)
        K = 3 * H + 1
        pae = [(2, 1, 2), (3, 2, 1), (2, 3, 3)][num % 3]
        for F in "ABC":
            cache = {}

            def get(r, m):
                if (r, m) not in cache:
                    cache[r, m] = probe(F, r, m, pair, pae)
                return cache[r, m]

            for r in range(1, 4) if F == "C" else range(3):
                shift = int(r == 3 if F == "C" else r != 0)
                n0 = H if F == "C" else max(0, M - 2)
                for n in (0, n0, n0 + 1, n0 + 2, n0 + 3):
                    get(r, n - shift)
                for n in (n0, n0 + 1):
                    a, b, c = [get(r, n - shift + i) for i in range(3)]
                    for j in set(a) | set(b) | set(c):
                        assert a[j] + c[j] == 2 * b[j]
                    count += 3

            def actual(k):
                if F == "C":
                    return get((k - 1) % 3 + 1, (k - 1) // 3)
                return get(k % 3, 2 * k // 3)

            h = [actual(k) for k in range(K, K + 9)]
            for j in set().union(*h):
                assert len({h[k + 3][j] - h[k][j] for k in range(6)}) == 1
            slopes += 3
    print(
        count,
        "new second-difference checks and",
        slopes,
        "common-increment checks passed.",
    )


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without optimization to enable checks")
    test_lifts()
    test_all()

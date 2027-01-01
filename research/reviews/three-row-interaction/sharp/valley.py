"""Direct tests for the three-level theorem using the walk engine in check.py."""

from check import constructed


def build(S, r, k, start):
    t = S - k
    strings = [r] * (t // r)
    if t % r:
        strings.append(t % r)
    g = max(0, len(strings) - k - 1)
    e, cols = [], []
    if k == 0:
        e = [2] * S
        cols = [[(1, 0, 0)]] + [[(0, i, 0), (1, i + 1, 0)] for i in range(S - 1)]
        cols.append([(0, S - 1, 0), (2, 0, 1)])
        cols.extend([[(0, (i + 1) * r - 1, 1), (2, i, 2)] for i in range(g)])
    else:
        # Mark a gap before each of the first k+1 strings, then add spare gaps.
        active, cuts = [], []
        for i, h in enumerate(strings):
            if i <= k:
                active.append(False)
            else:
                cuts.append(len(active) - 1)
            active.extend([True] * h)
        active.extend([False] * (k + 1 - min(k + 1, len(strings))))
        assert len(active) == S + 1 and len(cuts) == g
        delta = active.index(False, 1)
        cols = [[] for _ in active]
        for i, on in enumerate(active):
            if on:
                terms = [(2, 0)]
            elif i == 0:
                terms = [(3, 1)]
            elif i == delta:
                terms = [(1, 0)]
            else:
                terms = [(1, 0), (3, 1)]
            for order, val in terms:
                cols[i].append((0, len(e), val))
                cols[i - 1].append((1, len(e), val))
                e.append(order)
        for i, cut in enumerate(cuts):
            j = next(index for block, index, _ in cols[cut] if block == 0)
            cols.append([(0, j, 1), (2, i, 2)])
    assert len(e) == S + k and len(cols) == S + 1 + g
    e = [x + start - 1 for x in e]
    cols = [[(b, i, d + start - 1) for b, i, d in c] for c in cols]
    want = [()] * (start - 1) + [(S,), tuple(sorted(strings)), (S,)]
    return e, g, cols, want


def lengths(p, E, e, b, columns, m):
    """Sparse homogeneous image splitting in Z/(p^E) for all j up to E."""
    n, mod = len(e), p**E
    rows = n * (m + 1) + b * m
    matrix = [{n * t + i: p**a} for t in range(m + 1) for i, a in enumerate(e) if a < E]
    for col in columns:
        for t in range(m):
            vec = {}
            for block, i, d in col:
                row = n * (t + block) + i if block < 2 else n * (m + 1) + b * t + i
                value = (-1 if block == 1 else 1) * p**d
                vec[row] = (vec.get(row, 0) + value) % mod
            matrix.append(vec)
    answer = [j * rows for j in range(1, E + 1)]
    for d in range(E):
        unit = p**d
        while True:
            pivot = next(
                (
                    (k, i)
                    for k, col in enumerate(matrix)
                    for i, x in col.items()
                    if x % (unit * p)
                ),
                None,
            )
            if pivot is None:
                break
            k, i = pivot
            u = matrix.pop(k)
            inverse = pow(u[i] // unit, -1, mod)
            for v in matrix:
                if i in v:
                    ratio = v[i] // unit * inverse
                    for row, x in u.items():
                        y = (v.get(row, 0) - ratio * x) % mod
                        if y:
                            v[row] = y
                        else:
                            v.pop(row, None)
                    assert i not in v
            for j in range(d + 1, E + 1):
                answer[j - 1] -= j - d
    return answer


def matrix_tests():
    count = 0
    for p, peaks in ((2, range(2, 10)), (3, range(2, 7)), (7, (2, 5, 11))):
        for S in peaks:
            for r in range(1, S):
                for k in sorted(set(range(S // (r + 1) + 1)) | {S - r}):
                    a = 1 + (S + r + k) % 4
                    e, g, cols, want = build(S, r, k, a)
                    f = [lengths(p, a + 3, e, g, cols, m) for m in range(S + 3)]
                    for j, strings in enumerate(want + [want[-1]]):
                        for m in range(1, S + 2):
                            assert f[m - 1][j] - 2 * f[m][j] + f[m + 1][
                                j
                            ] == strings.count(m)
                    assert all(row[-1] == row[-2] for row in f)
                    count += 1
    print("Direct homogeneous matrix tests", count)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    count = 0
    for p, limit in ((2, 5), (3, 3), (5, 2)):
        for S in range(2, limit + 1):
            for r in range(1, S):
                stop = S // (r + 1)
                assert stop * (r + 1) < S + 1 <= (stop + 1) * (r + 1)
                for k in sorted(set(range(stop + 1)) | {S - r}):
                    for a in (1, 3):
                        e, g, cols, want = build(S, r, k, a)
                        constructed(p, e, g, cols, want)
                        count += 1
    print("Three-level examples with all minimal choices and single strings", count)
    matrix_tests()

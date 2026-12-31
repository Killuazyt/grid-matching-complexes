"""Small, exact checks of the chessboard sections. Run with assertions enabled.

A matching is a tuple of rooks in increasing row order. The row order
determines the chain signs. We test the integral identities on individual
basis vectors, without any symmetric-group linear algebra packages.
"""

from collections import Counter
from itertools import combinations, permutations

from check_complete_uniform import affine_dimension, ideals


def matchings(m, n):
    for k in range(min(m, n) + 1):
        for rows in combinations(range(m), k):
            for columns in permutations(range(n), k):
                yield tuple(zip(rows, columns))


def boundary(z):
    for i in range(len(z)):
        yield (-1) ** i, z[:i] + z[i + 1 :]


def swap(z, c, v):
    return tuple((i, c if j == v else v if j == c else j) for i, j in z)


def prepend(rook, z):
    i, j = rook
    assert all(i != r and j != c for r, c in z)
    return (-1) ** sum(r < i for r, c in z), tuple(sorted((rook,) + z))


def section(z, m, n, c):
    """u=m and v=n are the two new points."""
    q = swap(z, c, n)
    for j in range(n + 1):
        if j != c:
            yield prepend((m, j), swap(q, c, j))
    s, f = prepend((m, c), q)
    yield (m - n) * s, f
    used = {i for i, j in q}
    for i in range(m):
        if i not in used:
            s, f = prepend((i, c), q)
            yield -s, f


def check_section(m, n):
    count = 0
    for z in matchings(m, n):
        # Test all choices of spare column, including at negative imbalance.
        for c in range(n):
            check = Counter()
            cuts = [Counter() for _ in range(n + 1)]
            for a, w in section(z, m, n, c):
                for b, h in boundary(w):
                    check[h] += a * b
                if w[-1][0] == m:
                    cuts[w[-1][1]][w[:-1]] += a * (-1) ** (len(w) - 1)
            for a, w in boundary(z):
                for b, h in section(w, m, n, c):
                    check[h] += a * b
            assert not any(check.values()), (m, n, c, z, check)
            assert cuts[n] == {z: 1}
            assert cuts[c] == {swap(z, c, n): m - n}
            for j in range(n):
                if j != c:
                    assert cuts[j] == {swap(swap(z, c, n), c, j): 1}
            count += 1
    return count


def threshold(p, x, y):
    if x + y <= p:
        return x * y
    return min(b * x + (p - 1 - b) * (y - b) for b in range(1, p - 1))


def label(p, x, y, h):
    k, r = divmod(y, h)
    width = x + (k - 1) * (p - h)
    return (width + p - h,) * (r + 1) + (width,) * (h - r - 1)


def area_test(p, x, y, h, shape):
    assert len(shape) == h and shape[0] - shape[-1] <= p - h
    # Group the columns after x-1 according to the area argument.
    j = x
    positive = []
    while j <= shape[0]:
        a = sum(v >= j for v in shape)
        positive.extend(min(p - a, v - j + 1) for v in shape if v >= j)
        j += p - a
    assert len(positive) == y + 1 and min(positive) == 1 and max(positive) == p - h
    assert sum(positive) + h * (x - 1) == sum(shape)


def content_test(p, x, y, h, shape):
    # Right label on a board with x rows and y columns unused.
    ell = (y - x) % p
    c = x % h + 1
    add = Counter(
        (r - i) % p for i, r in enumerate(shape + (0,)) if not i or shape[i - 1] > r
    )
    remove = Counter(
        (r - i - 1) % p for i, r in enumerate(shape) if i + 1 == h or shape[i + 1] < r
    )
    expected_add = [ell + h - 1, -h]
    expected_remove = [ell - 1]
    if c < h:
        expected_add.append(ell + c - 1)
        expected_remove.append(ell + c - 1)
    assert add == Counter(i % p for i in expected_add)
    assert remove == Counter(i % p for i in expected_remove)
    assert add[ell] - remove[ell] == int(ell == (-h) % p)
    for i, r in enumerate(shape):
        if (i + 1 == h or shape[i + 1] < r) and (r - i - 1) % p == ell:
            assert i == h - 1 and shape[0] - shape[-1] == p - h


def checks(p, x, y):
    t = threshold(p, x, y)
    assert t == threshold(p, y, x) < x * y
    assert 1 <= t - threshold(p, x - 1, y) <= p - 2
    assert 1 <= t - threshold(p, x, y - 1) <= p - 2
    options = [
        (a, p - 1 - a)
        for a in range(1, p - 1)
        if t == x * y - (x - a) * (y - (p - 1 - a))
    ]
    assert len(options) == 1 + (abs(x - y) < p - 3 and (x + y) % 2)
    assert max(x, y) >= 2
    left_ok = right_ok = True
    for a, b in options:
        assert a < x and b < y
        left = label(p, x, y, b + 1)
        right = label(p, y, x, a + 1)
        assert sum(left) == t + x and sum(right) == t + y
        area_test(p, x, y, b + 1, left)
        area_test(p, y, x, a + 1, right)
        content_test(p, x, y, a + 1, right)
        content_test(p, y, x, b + 1, left)
        left_ok &= (y - x - b - 1) % p != 0
        right_ok &= (y - x + a + 1) % p != 0
    assert left_ok or right_ok
    if abs(x - y) <= p - 3:
        assert left_ok and right_ok
    return options


def main():
    if not __debug__:
        raise SystemExit("Run with assertions enabled")
    cases = sum(check_section(m, n) for m in range(1, 6) for n in range(1, 6))
    print("basis vectors with chosen spare column", cases)
    count = ties = 0
    for p in (3, 5, 7, 11, 13, 17, 19):
        for x in range(2, 4 * p + 1):
            for y in range(2, 4 * p + 1):
                if x + y >= p + 1:
                    opts = checks(p, x, y)
                    count += 1
                    ties += len(opts) == 2
    print("parameter triples", count, "including ties", ties)
    for p, x, y in [
        (3, 2, 3),
        (5, 2, 4),
        (5, 3, 3),
        (5, 3, 4),
        (5, 4, 4),
        (5, 2, 7),
        (7, 4, 5),
        (7, 5, 5),
    ]:
        t = threshold(p, x, y)
        summands = []
        for a, b in checks(p, x, y):
            sizes = []
            for z in (label(p, x, y, b + 1), label(p, y, x, a + 1)):
                d = affine_dimension(z, p)
                assert d == ideals(z, p)
                sizes.append(d)
            summands.append(sizes[0] * sizes[1])
        print("p", p, "board", t + x, t + y, "degree", t - 1, "ranks", summands)


if __name__ == "__main__":
    main()

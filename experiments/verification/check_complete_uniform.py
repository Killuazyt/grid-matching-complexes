"""Cross-checks for the uniform primary-group theorem. Python 3.9+, stdlib.

None of the finite ranges in these tests is a premise of the proof.
The affine reflection formula itself has no size restriction on r >= 3.
"""

from collections import Counter
from itertools import combinations_with_replacement
from math import factorial, prod


def transpose(a):
    return tuple(sum(x >= j for x in a) for j in range(1, a[0] + 1))


def shapes(total, height, limit=None):
    if not total:
        yield ()
        return
    if not height:
        return
    for x in range(min(total, limit or total), 0, -1):
        for tail in shapes(total - x, height - 1, x):
            yield (x,) + tail


def target(r):
    return (2 * r,) + (r + 1,) * (r - 1), (2 * r + 1,) * 2 + (r + 1,) * (r - 3)


def shape(h, p, height):
    k, b = divmod(h - 1, height)
    b += 1
    width = h + k * (p - height)
    short = width - (p - height)
    return (width,) * b + (short,) * (height - b)


def labels(h, r):
    return {shape(h, 2 * r - 1, b) for b in (r, r - 1)}


def signature(w, p):
    return tuple(tuple(x for x in w if x in (j, (j + 1) % p)) for j in range(p))


def check_step(h, r):
    p = 2 * r - 1
    lam = shape(h, p, r)
    mu = shape(h, p, r - 1)
    first = signature(word(lam, p), p)
    assert first == signature(tuple(-x % p for x in word(mu, p)), p)
    for segment in first:
        assert all(i != j for i, j in zip(segment, segment[1:]))
    assert Counter(word(lam, p)) == {i: h - min(i, p - i) for i in range(p)}
    if h == r + 1:
        return
    tau = tuple(x - 1 for x in lam)
    prev = shape(h - 1, p, r)
    assert shape(h - 1, p, r - 1)[0] > tau[0]
    row = (h - 1) % r
    assert tau == tuple(a + (r - 1 if i == row else 0) for i, a in enumerate(prev))
    assert signature(word(prev, p) + tuple(range(r, p)), p) == signature(
        word(tau, p), p
    )
    # The only ordinary shape obtainable by adding the specified residues.
    a = prev
    for i in range(r, p):
        allowed = [
            (j, (b - j) % p)
            for j, b in enumerate(a + (0,))
            if (not j or a[j - 1] > b) and (b - j) % p >= i
        ]
        assert allowed == [(row, i)]
        a = a[:row] + (a[row] + 1,) + a[row + 1 :]
    assert a == tau


def positives(lam, h, p):
    """Number of positive blocks after the first h-1 negative columns."""
    cols = transpose(lam)
    at = h - 1
    count = 0
    while at < len(cols):
        b = cols[at]
        assert 1 <= b < p
        count += b
        at += p - b
    return count


def check_bound(r):
    p = 2 * r - 1
    assert labels(r + 1, r) == set(target(r))
    for h in range(2, 3 * p + 1):
        minimum = min(h * p - p * b + b * b for b in range(1, min(h, r + 1)))
        if h <= r:
            assert minimum >= h * h
            continue
        assert minimum == h * p - r * (r - 1)
        check_step(h, r)
        for shape in labels(h, r):
            assert sum(shape) == minimum
            assert len(shape) < h
            assert positives(shape, h, p) == h
        # Exhaust small equality diagrams as an independent check.
        if minimum <= 50:
            surviving = {a for a in shapes(minimum, r) if positives(a, h, p) >= h}
            assert surviving == labels(h, r)
    print("p", p, "boundary degrees checked", 3 * p - r)


def word(lam, p):
    return tuple((j - i) % p for j, h in enumerate(transpose(lam)) for i in range(h))


def check_paths(r):
    p = 2 * r - 1
    lam, mu = target(r)
    beta = (2 * r,) + (r,) * (r - 1) + (1,) * (r - 1)
    gamma = (p,) + (r,) * (r - 1) + (1,) * r
    ends = {
        lam: [
            lam,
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
    signatures = []
    for shape in (lam, mu):
        current = Counter({(): 1})
        changes = []
        for j, height in enumerate(transpose(shape), 1):
            for i in range(1, height + 1):
                new = Counter()
                for a, m in current.items():
                    for k, width in enumerate(a + (0,)):
                        if k and a[k - 1] == width:
                            continue
                        if (width - k - j + i) % p == 0:
                            new[a[:k] + (width + 1,) + a[k + 1 :]] += m
                if len(new) != len(current):
                    changes.append((j, i, len(new)))
                assert all(v == 1 for v in new.values())
                current = new
        if shape == lam:
            assert changes == [(r, 1, 2), (r + 1, 2, 4), (2 * r, 1, 5)]
        else:
            assert changes == [(r + 1, 1, 2), (r + 2, 2, 4), (2 * r + 1, 2, 5)]
        assert current == Counter(ends[shape])
        w = word(shape, p)
        if shape == mu:
            w = tuple(-i % p for i in w)
        signatures.append(
            tuple(tuple(a for a in w if a in (b, (b + 1) % p)) for b in range(p))
        )
    assert signatures[0] == signatures[1]
    for s in signatures[0]:
        assert all(i != j for i, j in zip(s, s[1:]))
    assert signatures[0][r - 1] == (r, r - 1, r, r - 1)


def ideals(lam, p):
    """Number of words by the order-ideal recursion, independent of reflection."""
    w = word(lam, p)
    required = [
        sum(1 << i for i, a in enumerate(w[:j]) if (a - b) % p in (0, 1, p - 1))
        for j, b in enumerate(w)
    ]
    table = Counter({0: 1})
    for _ in w:
        new = Counter()
        for mask, count in table.items():
            for j, need in enumerate(required):
                if not (mask & (1 << j)) and need & mask == need:
                    new[mask | (1 << j)] += count
        table = new
    return table[(1 << len(w)) - 1]


def det_bareiss(a):
    """Fraction-free elimination with row swaps."""
    sign = last = 1
    for j in range(len(a) - 1):
        pivot = next((i for i in range(j, len(a)) if a[i][j]), None)
        if pivot is None:
            return 0
        if pivot != j:
            a[j], a[pivot] = a[pivot], a[j]
            sign = -sign
        for i in range(j + 1, len(a)):
            for col in range(j + 1, len(a)):
                v = a[i][col] * a[j][j] - a[i][j] * a[j][col]
                a[i][col], rem = divmod(v, last)
                assert not rem
        last = a[j][j]
    return sign * a[-1][-1]


def affine_dimension(lam, p):
    """Reflect to the nonnegative coordinates congruent to the endpoint.

    Scale rows to integers. The total lift from least residues is fixed.
    For large shapes many affine translates can occur.
    """
    height = len(lam)
    n = sum(lam)
    endpoints = [a - 1 - i + height for i, a in enumerate(lam)]
    residues = [a % p for a in endpoints]
    assert len(set(residues)) == height
    total = 0
    for shifts in combinations_with_replacement(
        range(height), sum(a // p for a in endpoints)
    ):
        y = [a + p * shifts.count(i) for i, a in enumerate(residues)]
        table = [
            [prod(end - k for k in range(height - 1 - j)) for j in range(height)]
            for end in y
        ]
        determinant = det_bareiss(table)
        assert determinant == prod(a - b for i, a in enumerate(y) for b in y[i + 1 :])
        count, rem = divmod(factorial(n) * determinant, prod(factorial(b) for b in y))
        assert rem == 0
        total += count
    return total


def check_boards():
    known = {
        (2, 2): 1,
        (2, 4): 55,
        (3, 3): 3025,
        (2, 6): 2380,
        (3, 5): 322870800,
        (4, 4): 18403635600,
    }
    for (x, y), rank in known.items():
        p = x + y - 1
        result = 1
        for a, b in ((x, y), (y, x)):
            lam = (2 * a - 1,) + (a,) * (b - 1)
            twist = (2 * b + 1,) + (b + 1,) * (a - 2)
            assert signature(word(lam, p), p) == signature(
                tuple(-i % p for i in word(twist, p)), p
            )
            count = affine_dimension(lam, p)
            assert count == affine_dimension(twist, p) == ideals(lam, p)
            result *= count
        assert result == rank
        print("chessboard", x * y + x - 1, x * y + y - 1, "rank", result)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled")
    known = {3: 233, 4: 3456026, 6: 853511132990535084780}
    for r in (3, 4, 6, 7, 9, 10, 12, 15, 16):
        p = 2 * r - 1
        if r >= 4:
            check_paths(r)
        check_bound(r)
        n = affine_dimension(target(r)[0], p)
        if r <= 7:
            assert n == ideals(target(r)[0], p)
        if r in known:
            assert n == known[r]
        print("  dimension", n)

    for p in (5, 7):
        r = (p + 1) // 2
        for h in range(r + 1, 2 * p + 1):
            lam, mu = sorted(labels(h, r))
            assert affine_dimension(lam, p) == affine_dimension(mu, p) == ideals(lam, p)
    check_boards()

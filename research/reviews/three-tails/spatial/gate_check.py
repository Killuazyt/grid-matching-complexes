"""Independent finite tests of the signed path and triangle presentations.

Run with Python 3.9+ and assertions enabled. Uses no project modules or data.
"""

from itertools import permutations, combinations
from collections import Counter
from functools import lru_cache


def smith(cols):
    """Euclidean Smith reduction. Only nonzero diagonal entries are returned."""
    a = [list(c) for c in cols if any(c)]
    out = []
    while a:
        r, c = min(
            ((r, c) for r, row in enumerate(a) for c, v in enumerate(row) if v),
            key=lambda p: abs(a[p[0]][p[1]]),
        )
        a[0], a[r] = a[r], a[0]
        for row in a:
            row[0], row[c] = row[c], row[0]
        while True:
            if a[0][0] < 0:
                a[0] = [-x for x in a[0]]
            p = a[0][0]
            for i in range(1, len(a)):
                if a[i][0]:
                    q = a[i][0] // p
                    a[i] = [x - q * y for x, y in zip(a[i], a[0])]
                    if a[i][0]:
                        a[i], a[0] = a[0], a[i]
                        break
            else:
                for j in range(1, len(a[0])):
                    if a[0][j]:
                        q = a[0][j] // p
                        for row in a:
                            row[j] -= q * row[0]
                        if a[0][j]:
                            for row in a:
                                row[j], row[0] = row[0], row[j]
                            break
                else:
                    if p != 1:
                        bad = next(
                            (
                                i
                                for i, row in enumerate(a[1:], 1)
                                if any(x % p for x in row)
                            ),
                            None,
                        )
                        if bad is not None:
                            a[0] = [x + y for x, y in zip(a[0], a[bad])]
                            continue
                    out.append(p)
                    a = [row[1:] for row in a[1:] if any(row[1:])]
                    break
    assert all(y % x == 0 for x, y in zip(out, out[1:]))
    return out


def rank3(cols):
    pivots = {}
    for v in cols:
        w = list(v)
        while True:
            p = next((j for j, x in enumerate(w) if x % 3), None)
            if p is None:
                break
            d = w[p]
            if p not in pivots:
                pivots[p] = [(x * d) % 3 for x in w]
                break
            w = [(x - d * y) % 3 for x, y in zip(w, pivots[p])]
    return len(pivots)


def board(t):
    return sum(1 << (3 * i + j) for i, j in enumerate(t))


triples = tuple(permutations(range(3)))  # tail endpoints x,y,z
boards = [tuple(t for t in triples if board(t) & ~f == 0) for f in range(512)]


def doubly(T):
    return sum(v == 2 for v in Counter(t.index(2) for t in T).values())


def unit(n, i):
    return tuple(int(i == j) for j in range(n))


@lru_cache(None)
def columns(s, T):
    b = s + 1
    # In path blocks order old, centre at rows 1,2,4; add harmless zero rows.
    # q_x=b, q_y=a, q_z=c in triangle notation. Forgetting shifts, the
    # two triangle coordinates are (a-b),(c-b).
    pat, tri = [], []
    for t in T:
        for j in range(s):
            path = [0] * (4 * b)
            triangle = [0] * (2 * b)
            # From the three two-bit cycles t4-t2, t1-t4, t2-t1.
            for row, (left, right) in enumerate(((-1, 1), (0, -1), (1, 0))):
                if t[row]:
                    base = 0 if t[row] == 1 else (row + 1) * b
                    path[base + j] += left
                    path[base + j + 1] += right
            # Independently, from the signed columns q_h-q_f and q_f-q_g.
            f, g, h = t
            for i in [1, 2]:
                triangle[(i - 1) * b + j] = (h == i) - (f == i)
                triangle[(i - 1) * b + j + 1] = (f == i) - (g == i)
            assert path[:b] + [sum(path[i::b]) - path[i] for i in range(b)] == triangle
            pat.append(tuple(path))
            tri.append(tuple(triangle))
    return tuple(pat), tuple(tri)


def quotient(t, s):
    if t == 0:
        return 2 * s + 2, False
    if t == 1:
        return s + 2, False
    if t == 2:
        return 2, False
    if t == 3 and s == 1:
        return 1, False
    return 0, True


def stats(s, T):
    b, t, d = s + 1, len(T), doubly(T)
    pat, tri = columns(s, T)
    sp, st = smith(pat), smith(tri)
    r, tor = quotient(t, s)
    assert len(st) == 2 * b - r
    assert [v for v in st if v > 1] == [3] * tor
    assert rank3(tri) == len(st) - tor
    j = b if d == 0 else int(d == 1)
    assert len(sp) == (t - d) * s + b - j
    assert [v for v in sp if v > 1] == [3] * (d >= 2)
    assert rank3(pat) == len(sp) - (d >= 2)
    old_all = smith(pat + tuple(unit(4 * b, i) for i in range(b)))
    assert len(old_all) == len(sp) + j and all(v == 1 for v in old_all)
    if tor:
        # Every adjacent old path coordinate maps nontrivially to the
        # cyclic triangle quotient. One primitive witness suffices here.
        assert all(v == 1 for v in smith(tri + (unit(2 * b, 0),)))
    if d >= 2:
        assert tor and all(v == 1 for v in smith(pat + (unit(4 * b, 0),)))


def bad_pairs(path, s):
    def torsion(B):
        if path:
            return doubly(boards[B]) >= 2
        return quotient(len(boards[B]), s)[1]

    good = [f for f in range(512) if torsion(f)]
    forks = []
    for f, g in combinations(good, 2):
        meet = f & g
        if not torsion(meet):
            cols = columns(s, boards[meet])[0 if path else 1]
            if s <= 2:
                assert rank3(cols) == len(cols)
            forks.append((bin(f | g).count("1"), f, g))
    return len(forks), min(forks)[0]


def one_board_equivariance():
    pat, tri = columns(1, triples)
    assert rank3(tri) == 3 and len(smith(tri)) == 4
    for parity in (0, 1):
        group = [
            i
            for i, t in enumerate(triples)
            if sum(x > y for j, y in enumerate(t) for x in t[:j]) % 2 == parity
        ]
        assert len(group) == 3
        assert all(sum(tri[i][j] for i in group) == 0 for j in range(4))


def tests():
    assert smith(((2, 0), (0, 3))) == [1, 6]
    assert smith(((4, 2), (4, 8))) == [2, 12]
    assert smith(((0, 3), (0, 6))) == [3]
    hist = Counter(map(len, boards))
    assert hist == {0: 265, 1: 150, 2: 69, 3: 18, 4: 9, 6: 1}
    print("permanent histogram", sorted(hist.items()))
    cases = set(boards)
    print("distinct triple sets", len(cases))
    for s in (1, 2, 3, 4, 5, 6, 7, 8):
        for T in cases:
            stats(s, T)
        print("s =", s, "all signed matrix tests passed")
    one_board_equivariance()
    assert sum(doubly(T) >= 2 for T in boards) == 4
    print("incompatible torsion pairs and smallest size of an upper board")
    for tag, path, s, nb in (
        ("K, s=1", 0, 1, 9),
        ("K, s=2", 0, 2, 8),
        ("P, s=1", 1, 1, 9),
    ):
        total, q = bad_pairs(path, s)
        print(tag, total, q)
        assert q == nb
    print("all tests passed")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without optimization to enable checks")
    tests()

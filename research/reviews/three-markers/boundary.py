"""Check the strengthened excursions, alternate marks and the two displaced tests."""

from collections import Counter, defaultdict
from itertools import combinations, product
from pathlib import Path
from original.marker_certificate import (
    LIBRARY,
    E,
    repeated,
    read,
    first_column,
    excludes,
    path_support,
)


def lists():
    rows = Path(__file__).with_name("letters.txt").read_text().splitlines()
    assert len(rows) == 21
    out = []
    alts = defaultdict(list)
    for i, (s, row) in enumerate(zip(sum(LIBRARY, []), rows)):
        index, first, numbers = row.split(" | ")
        assert int(index) == i and first == s
        marks = numbers.split(",")
        assert len(s.split()) == len(marks)
        alt = " ".join(t.split(".")[0] + "." + u for t, u in zip(s.split(), marks))
        for flip in [False, True]:
            primary = read(s.split(), flip)
            out.append(primary)
            t = read(alt.split(), flip, ordinary=False)
            assert t[:2] == primary[:2]
            alts[t[0]].append(t)
    return out, alts


def reverse(s, n):
    return {frozenset((r, n + 1 - j) for r, j in e) for e in s}


def shift(s, d):
    return {frozenset((r, j + d) for r, j in e) for e in s}


def left_right(alts):
    assert {k: len(v) for k, v in alts.items()} == {10: 2, 11: 10, 12: 30}
    for w, T in alts.items():
        for n, S, F, free, z in T:
            right = {r for r, j in free if j == n}
            assert right <= ({1} if n == 12 else set())
            cuts = {first_column(e) for e in F if len({j for r, j in e}) == 2}
            assert set(range(10, n)) <= cuts
            assert F <= S
        for earlier, later in combinations(T, 2):
            assert earlier[2] - later[1]
    for n, S, F, free, z in alts[10]:
        assert S == reverse(S, n)
        assert {r for r, j in free if j == 1} == {1}
        for _, T, _, _, _ in alts[10]:
            if S != T:
                assert F - T
            assert any(first_column(e) > 3 for e in F - shift(T, 3))
    print("At the two ends: 2, 10, 30 triangular pairs and the two displaced tests.")


def excursions(W):
    extra = [
        read(repeated(i, q), f) for i, q, f in product(range(4), range(1, 5), range(2))
    ]
    assert Counter(n for n, S, F, free, z in W if all(j < n for r, j in free)) == {
        11: 6,
        12: 20,
    }
    assert not any(z and all(j < n for r, j in free) for n, S, F, free, z in W)
    assert all(any(j == n for r, j in free) for n, S, F, free, z in extra)
    W = W + extra
    R = path_support(["c1 b1 b2", "c2 c3 c4", "a1 a2 a3", "b3 b4 a4"])
    blocks = [(4, R, 1)]
    for m in range(1, 6):
        if m == 1:
            blocks.append((1, path_support(["a1 b1 c1"]), 2))
        else:
            for start in [["b1 a1 a2", "c1 c2 b2"], ["b1 c1 c2", "a1 a2 b2"]]:
                U = path_support(start + [f"a{i} b{i} c{i}" for i in range(3, m + 1)])
                blocks.append((m, U, 2 if m <= 3 else 1))
    for m, U, b in blocks:
        T = U | set().union(*(shift(E, m + 3 * i) for i in range(b)))
        assert m + 3 * b <= 9
        assert all(excludes(t[2], m + 3 * b, T) for t in W)
    for m, U, b in blocks:
        if m == 3:
            T = U | shift(E, 3)
            for follower in W:
                if follower[-1]:
                    S = T | shift(follower[1], 6)
                    assert all(excludes(t[2], 9, S) for t in W)
    print("Verified the stronger excursion rule through column 9.")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O to enable checks.")
    W, A = lists()
    left_right(A)
    excursions(W)

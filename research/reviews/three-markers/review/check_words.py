#!/usr/bin/env python3
"""Independent marker check. Only the explicit raw shape/letter data are read.
No import of the reference certificates or transfer code.
"""

import ast
from collections import Counter, namedtuple, defaultdict
from functools import lru_cache
from itertools import combinations, product, chain
from pathlib import Path
from time import monotonic

if not __debug__:
    raise SystemExit("Assertions must be enabled.")

import os

HERE = Path(__file__).resolve().parent
ROOT = Path(
    os.environ.get(
        "MARKERS_ROOT", HERE if (HERE / "letters.txt").is_file() else HERE.parent
    )
)
BASE = ROOT / "original"


def literals(filename, keys):
    T = ast.parse((BASE / filename).read_text())
    out = {}
    for node in T.body:
        if isinstance(node, ast.Assign):
            for var in node.targets:
                if isinstance(var, ast.Name) and var.id in keys:
                    out[var.id] = ast.literal_eval(node.value)
    return [out[k] for k in keys]


shapes, library, reps = literals(
    "marker_certificate.py", ["SHAPES", "LIBRARY", "FAMILIES"]
)
stats = Counter()
Tile = namedtuple("Tile", "n support marks free")
unit = Tile(0, 0, 0, 0)


def pop(x):
    return bin(x).count("1")


def cells(xs):
    return sum(1 << i for i in xs)


def cutmask(k):
    return (1 << (5 * k)) - 1


def digit(t, k):
    return (t >> (5 * k)) & 31


def edge_index(i, j):
    a, b = sorted((i, j))
    if a + 3 == b:
        return 5 * (a // 3) + a % 3
    assert a + 1 == b and a // 3 == b // 3
    return 5 * (a // 3) + 3 + a % 3


@lru_cache(None)
def endpoints(index):
    c, r = divmod(index, 5)
    a = c * 3 + r % 3
    return (1 << a) | (1 << (a + (3 if r < 3 else 1)))


def colfree(n, mask):
    U = (1 << (3 * n)) - 1
    while mask:
        bit = mask & -mask
        e = endpoints(bit.bit_length() - 1)
        assert e & U == e
        U ^= e
        mask ^= bit
    assert not (U & (U >> 3))
    assert not (U & (U >> 1) & (((1 << (3 * n)) - 1) // 7 * 3))
    return U


def path(text, pick=0, delta=0, flip=False):
    vs = [("abc".index(s[0]), int(s[1:]) + delta - 1) for s in text.split()]
    return [3 * c + (2 - r if flip else r) for r, c in vs], (pick,)


def make(parts, excess=0):
    support = marked = 0
    seen = set()
    for vs, ix in parts:
        q = len(vs)
        assert q in (3, 8, 14) and len(set(vs)) == q and not seen.intersection(vs)
        seen.update(vs)
        es = [edge_index(vs[k - 1], vs[k % q]) for k in range(1, q + (q > 3))]
        if q == 3:
            assert ix in ((0,), (1,))
        if q == 8:
            assert frozenset(ix) in {
                frozenset([k, (k + 2) % 8, (k + 5) % 8]) for k in range(8)
            }
        if q == 14:
            assert frozenset(ix) in {
                frozenset((k + j) % 14 for j in [0, 2, 5, 8, 11]) for k in range(14)
            }
        support |= cells(es)
        marked |= cells(es[i] for i in ix)
    n = len(seen) // 3
    assert seen == set(range(3 * n))
    assert pop(marked) == n + excess
    return Tile(n, support, marked, colfree(n, marked))


def parse(spec, flip=False, dx=0):
    for word in spec.split():
        name, ids = word.split(".")
        vs = path(
            shapes[name[0].upper()], 0, dx + int(name[1:]) - 1, flip ^ name[0].islower()
        )[0]
        yield vs, tuple(int(i, 16) for i in ids)


def rep(index, q, flip):
    a, b, c = reps[index]
    return make(
        chain(
            parse(a, flip),
            *(parse(b, flip, 3 * k) for k in range(q)),
            parse(c, flip, 3 * q),
        ),
        1,
    )


def left(x):
    return x.free & 7


def right(x):
    return (x.free >> (3 * x.n - 3)) & 7 if x.n else 0


def glue(a, b):
    assert not right(a) & left(b), (a, b, "seam")
    return Tile(
        a.n + b.n,
        a.support | (b.support << (5 * a.n)),
        a.marks | (b.marks << (5 * a.n)),
        a.free | (b.free << (3 * a.n)),
    )


def power_a(a, n):
    t = unit
    for _ in range(n):
        t = glue(t, a)
    return t


G = make([path(f"{r}1 {r}2 {r}3", int(r != "b")) for r in "abc"])
E = make([path("b1 a1 a2", 1), path("c1 c2 c3", 0), path("b2 b3 a3", 0)])
R = make(
    [path("a1 a2 a3", 1), path("c1 b1 b2", 1), path("c2 c3 c4", 0), path("b3 b4 a4", 0)]
)


@lru_cache(None)
def run(m, flip):
    if m == 1:
        return make([path("a1 b1 c1", 1 - int(flip))])
    return make(
        [path("b1 a1 a2", 0, flip=flip), path("c1 c2 b2", 1, flip=flip)]
        + [path("a1 b1 c1", i % 2, i, flip=flip) for i in range(2, m)]
    )


def letters(Q=40):
    finite = [
        make(parse(word, flip), 1)
        for level in library
        for word in level
        for flip in (False, True)
    ]
    assert Counter(t.n for t in finite) == {10: 2, 11: 10, 12: 30}
    assert Counter(t.n for t in finite if not left(t)) == {10: 2, 11: 4, 12: 2}
    assert Counter(t.n for t in finite if not right(t)) == {11: 6, 12: 20}
    assert all(left(t) or right(t) for t in finite)
    groups = []
    for f in range(4):
        group = []
        for q in range(1, Q + 1):
            for flip in (False, True):
                t = rep(f, q, flip)
                assert (
                    t.n == [10, 11, 11, 12][f] + 3 * q
                    and left(t) == 0
                    and right(t) == 2
                )
                if q >= 3:
                    prev = group[-2]
                    for a, b, unit_width in (
                        (t.marks, prev.marks, 5),
                        (t.support, prev.support, 5),
                        (t.free, prev.free, 3),
                    ):
                        head = (1 << (5 * unit_width)) - 1
                        assert ((a & head) | ((a >> (3 * unit_width)) & ~head)) == b
                    stats["deleted-period identities"] += 1
                group.append(t)
        groups.append(group)
    order = finite[:8] + groups[3] + finite[8:] + groups[0] + groups[1] + groups[2]
    for i, t in enumerate(order):
        assert not left(t) & 2 and not right(t) & 5
        if not left(t):
            assert t.marks & 7
        assert any(digit(t.marks, k - 1) & 7 for k in range(2, 7))
        for opponent in order[i + 1 :]:
            assert t.marks & cutmask(opponent.n) & ~opponent.support
            stats["ordered large-letter exclusions"] += 1
        for extra in (G, E):
            assert t.marks & cutmask(3) & ~extra.support
        for u in [R, run(1, False)] + [
            run(n, f) for n in range(2, 6) for f in (False, True)
        ]:
            prefix = glue(u, power_a(E, 1 if u.n > 3 else 2))
            assert 6 <= prefix.n <= 9
            assert t.marks & cutmask(prefix.n) & ~prefix.support
            stats["finite excursion exclusions"] += 1
        for orient in (False, True):
            u = glue(run(3, orient), E)
            for v in order:
                if not left(v):
                    prefix = glue(u, v)
                    assert t.marks & cutmask(9) & ~prefix.support, (i, t, v)
                    stats["width-six excursion with special follower"] += 1
    return order


def code(mask, n):
    return "".join(
        {8: "u", 16: "l"}.get(digit(mask, i), str(digit(mask, i))) for i in range(n)
    )


def bottom_test(N):
    assert [code(x.marks, x.n) for x in [G, E, R]] == ["250", "520", "2520"]
    for a, b in product(range(N // 3), repeat=2):
        n = 3 * (a + b) + 1
        if n > N:
            continue
        pref = power_a(G, a)
        suf = power_a(E, b)
        J = glue(glue(pref, run(1, False)), suf)
        cut = 3 * a
        marked = J.marks ^ (16 << (5 * cut))
        free = J.free | (7 << (3 * cut))
        new = {
            marked | (1 << i)
            for i in range(5 * n)
            if endpoints(i) & free == endpoints(i)
        }
        expected = {glue(glue(pref, run(1, f)), suf).marks for f in (False, True)}
        if a:
            expected.add(glue(glue(power_a(G, a - 1), R), suf).marks)
        if b:
            expected.add(glue(glue(pref, R), power_a(E, b - 1)).marks)
        assert new == expected, (a, b)
        stats["bottom star relations"] += 1


def segments(large, N):
    terminal = defaultdict(list)
    main = defaultdict(list)
    powers = [(power_a(G, k), power_a(E, k)) for k in range(N // 3 + 1)]
    runs = [(run(1, False), 0)] + [
        (run(m, f), int(f)) for m in range(2, N + 1) for f in (False, True)
    ]
    tails = [(R, (1,))] + [(u, (3, int(u.n > 1), flip, u.n)) for u, flip in runs]
    for a, (pref, _) in enumerate(powers):
        gkey = ((2,),) * a
        terminal[pref.n].append((gkey, pref, False))
        if a:
            terminal[3 * a].append((((3,),), powers[a][1], True))
        for i, v in enumerate(large):
            if pref.n + v.n <= N:
                main[pref.n + v.n].append(
                    (gkey + ((0, i),), glue(pref, v), not right(v))
                )
        for u, key in tails:
            if pref.n + u.n > N:
                continue
            for b, (_, end) in enumerate(powers):
                if pref.n + u.n + end.n > N:
                    break
                segment = glue(glue(pref, u), end)
                terminal[segment.n].append(
                    (
                        gkey + ((4 if key[0] == 3 else key[0],) + key[1:] + (b,),),
                        segment,
                        False,
                    )
                )
                if u.n + end.n < 6 or segment.n + 10 > N:
                    continue
                for i, v in enumerate(large):
                    if segment.n + v.n <= N and not left(v):
                        main[segment.n + v.n].append(
                            (gkey + (key + (b, i),), glue(segment, v), not right(v))
                        )
    return {n: sorted(v) for n, v in terminal.items()}, {
        n: sorted(v) for n, v in main.items()
    }


def ordered(large, N=24):
    term, main = segments(large, N)
    for n, options in term.items():
        for i, (key, t, _) in enumerate(options):
            for other, v, w in options[i + 1 :]:
                assert key != other and t.marks & ~v.support, (n, key, other)
                stats["terminal exclusions"] += 1
    groups = sorted(v for xs in main.values() for v in xs)
    for i, (key, t, _) in enumerate(groups):
        for other, v, w in groups[i + 1 :]:
            assert key != other and t.marks & cutmask(v.n) & ~v.support, (key, other)
            stats["main exclusions including distinct widths"] += 1

    # Exhaustive check of whole-word markings by a bit-parallel support test.
    # For every earlier marker, intersect later support sets one edge at a time.
    @lru_cache(None)
    def words(n, j, allow):
        if j == 0:
            return tuple((key, t) for key, t, bare in term[n] if allow or not bare)
        out = []
        for m in range(10, n - 10 * (j - 1) + 1):
            for key, u, ok in main[m]:
                for suffix, t in words(n - m, j - 1, ok):
                    out.append(((key, suffix), glue(u, t)))
        return tuple(sorted(out))

    totals = {}
    for n in range(1, N + 1):
        for j in range(n // 10 + 1):
            row = words(n, j, True)
            totals[n, j] = len(row)
            later = [0] * (5 * n)
            active = 0
            for key, t in reversed(row):
                assert pop(t.marks) == n + j and t.free == colfree(n, t.marks)
                test = active
                m = t.marks
                while m and test:
                    q = m & -m
                    test &= later[q.bit_length() - 1]
                    m ^= q
                assert not test, (n, j, key)
                bit = active + 1
                active |= bit
                m = t.support
                while m:
                    q = m & -m
                    later[q.bit_length() - 1] |= bit
                    m ^= q
                stats["whole words checked"] += 1
            stats["whole-word pair tests"] += len(row) * (len(row) - 1) // 2
    return totals


def check_cycles():
    # Test an actual suspension and stellar subdivision following each gap.
    K = {frozenset((i, (i + 2) % 8, (i + 5) % 8)) for i in range(8)}
    K |= {frozenset(map(int, s)) for s in ("024", "046", "135", "157")}

    def visit(F, mark, n):
        assert mark in F
        assert all(all((v + 1) % n not in face for v in face) for face in F)
        panels = Counter(face - {v} for face in F for v in face)
        assert set(panels.values()) == {2}
        stats["cycle sphere checks"] += 1
        if n == 14:
            assert mark in {
                frozenset((i + d) % 14 for d in [0, 2, 5, 8, 11]) for i in range(14)
            }
            return
        for i in mark:
            if (i + 3) % n not in mark:
                continue

            # Put the marked vertex before a three-gap at index 0.
            def move(j):
                d = (j - i) % n
                return d if d < 2 else d + 3

            # u=1, v=5, new apices 2,3, subdivision point 4.
            faces = set()
            for f in F:
                old = frozenset(map(move, f))
                faces.add(old | {3})
                if 1 in old:
                    faces.add(old | {4})
                    faces.add((old - {1}) | {2, 4})
                else:
                    faces.add(old | {2})
            visit(faces, frozenset(map(move, mark)) | {3}, n + 3)

    for i in range(8):
        visit(K, frozenset((i, (i + 2) % 8, (i + 5) % 8)), 8)


if __name__ == "__main__":
    stamp = monotonic()
    check_cycles()
    bottom_test(100)
    large = letters()
    counts = ordered(large)
    print(counts)
    print(stats, "seconds", round(monotonic() - stamp, 3))

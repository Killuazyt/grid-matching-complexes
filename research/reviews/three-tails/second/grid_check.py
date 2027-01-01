"""Standalone checks of the triangle and path tail formulas. Standard Python 3.9+.

Run python3 -B grid_check.py 10 for all boards through length 10.
No project imports, stored matrices, or input files. Use assertions enabled.
"""

from collections import Counter, defaultdict
from itertools import permutations
import sys

ROWS = range(3)
PERMS = tuple(permutations(ROWS))
# A cell is (size, label, {index: coefficient in its boundary}).
# A new edge is (endpoint mask, label). The old active vertices are bits 0-2.


def expand(cells, edges, grid):
    faces = [((), 0, 0)]
    for j, (edge, flag) in enumerate(edges):
        faces += [
            (face + (j,), used | edge, tag | flag)
            for face, used, tag in faces
            if not edge & used
        ]
    out, ids = [], {}
    for face, used, tag in faces:
        m = len(face)
        for i, (size, label, boundary) in enumerate(cells):
            if label & used:
                continue
            b = {ids[face, j]: (-1) ** m * x for j, x in boundary.items()}
            for k in range(m):
                b[ids[face[:k] + face[k + 1 :], i]] = (-1) ** k
            ids[face, i] = len(out)
            out.append((size + m, used >> 3 if grid else tag, b))
    return out


def select(cells, keep, forget=False):
    ids = {i: j for j, i in enumerate(keep)}
    return [
        (
            cells[i][0],
            0 if forget else cells[i][1],
            {ids[k]: x for k, x in cells[i][2].items() if k in ids},
        )
        for i in ids
    ]


def reduce_units(cells):
    """Cancel pairs of the same label, with integral changes of bases."""
    live = set(range(len(cells)))
    into = [set() for _ in cells]
    for i, (_, _, d) in enumerate(cells):
        for j in d:
            into[j].add(i)
    while True:
        before = len(live)
        for i in sorted(live, reverse=True):
            if i not in live:
                continue
            _, tag, d = cells[i]
            j = min(
                (r for r in d if cells[r][1] == tag and abs(d[r]) == 1),
                default=None,
                key=lambda r: (len(into[r]), r),
            )
            if j is None:
                continue
            for k in tuple(into[j] - {i}):
                t = cells[k][2]
                q = t[j] * d[j]
                for r, x in d.items():
                    y = t.get(r, 0) - q * x
                    if y:
                        t[r] = y
                        into[r].add(k)
                    else:
                        del t[r]
                        into[r].remove(k)
            for k in into[i]:
                del cells[k][2][i]
            for k in (i, j):
                live.remove(k)
                for r in cells[k][2]:
                    into[r].remove(k)
        if before == len(live):
            break
    return select(cells, sorted(live, key=lambda i: (cells[i][0], i)))


def check_complex(cells):
    for q, flag, d in cells:
        boundary = Counter()
        for j, x in d.items():
            r, tag, t = cells[j]
            assert r == q - 1 and tag & flag == tag
            for k, y in t.items():
                boundary[k] += x * y
        assert not any(boundary.values())


def smith(a):
    """Diagonal factors by Euclidean operations, without modular arithmetic."""
    while a and a[0]:
        pivot = min(
            ((abs(x), i, j) for i, row in enumerate(a) for j, x in enumerate(row) if x),
            default=None,
        )
        if pivot is None:
            return
        _, i, j = pivot
        a[0], a[i] = a[i], a[0]
        for row in a:
            row[0], row[j] = row[j], row[0]
        h = a[0][0]
        for i in range(1, len(a)):
            q = a[i][0] // h
            if q:
                a[i] = [x - q * y for x, y in zip(a[i], a[0])]
        if any(row[0] for row in a[1:]):
            continue
        for j in range(1, len(a[0])):
            a[0][j] %= h  # Equivalent column operation, column 0 cleared below.
        if any(a[0][1:]):
            continue
        bad = next((row for row in a[1:] if any(x % h for x in row)), None)
        if bad is not None:
            a[0] = [x + y for x, y in zip(a[0], bad)]
            continue
        yield abs(h)
        a = [row[1:] for row in a[1:]]


def homology(cells):
    cells = reduce_units(cells)
    free = Counter(q for q, _, _ in cells)
    torsion = Counter()
    blocks = defaultdict(list)
    for q, _, d in cells:
        if d:
            blocks[q].append(d)
    for q, block in blocks.items():
        rows = sorted(set().union(*block))
        for factor in smith([[d.get(i, 0) for i in rows] for d in block]):
            free[q - 1] -= 1
            free[q] -= 1
            if factor > 1:
                torsion[q - 1, factor] += 1
    assert min(free.values(), default=0) >= 0
    return +free, torsion


def direct(ambient, f, source):
    included = [i for i, (_, flag, _) in enumerate(ambient) if flag & f == flag]
    relative = [i for i in included if ambient[i][1]]
    ranks, torsion = homology(select(ambient, included, True))
    rel, rel_torsion = homology(select(ambient, relative, True))
    # A free relative group implies all absolute torsion belongs to the image.
    assert not rel_torsion
    image = Counter()
    for q in range(max([*ranks, *rel, *source, 0]) + 2):
        image[q] = ranks[q] + source[q - 1] - rel[q] - image[q - 1]
        assert 0 <= image[q] <= min(ranks[q], source[q])
    return ranks, torsion, +image


def advance(states):
    out = Counter()
    for (name, k, rev, r), number in states.items():
        s = (2 * k + 2) // 3

        def add(target, dk=0, shift=0, reflected=rev, times=1):
            if times:
                out[target, dk, reflected, r + shift] += number * times

        if name == "7":
            add("A")
        if name in "AB":
            add(name, k + 1, 1)
            for flip in (False, True):
                add("J" if name == "A" else "C", 0, 2, flip, s)
        if name == "J":
            add("D")
            add("J", 0, 1, not rev)
        if name == "D":
            add("E", shift=2)
        if name == "E":
            add("G")
            add("J", shift=1)
        if name == "G":
            add("B", shift=1)
            add("C", shift=2)
        if name == "C":
            add("C", k + 1, 1)
            add("7", 0, 2, False, (2 * k) // 3)
    return out


def features(f, rev):
    rows = [{j for j in ROWS if f & (1 << (3 * i + j))} for i in ROWS]
    if rev:
        rows.reverse()
    pairs = [sum(x != y for x in rows[i - 2] for y in rows[i - 1]) for i in ROWS]
    places = [p for p in PERMS if all(p[i] in rows[i] for i in ROWS)]
    both = Counter(p.index(2) for p in places)
    centers = {i for i in ROWS if 2 in rows[i]}
    leaves = {i for i in ROWS if rows[i] - {2}}
    return (
        pairs,
        len(places),
        len(both),
        sum(x == 2 for x in both.values()),
        centers,
        leaves,
    )


def formula(states, f, triangle):
    data = [features(f, rev) for rev in (False, True)]
    ranks, torsion, image = Counter(), Counter(), Counter()
    for (name, k, rev, r), number in states.items():
        N, t, c, d, R, leaves = data[rev]
        if triangle:
            R = set()
        a = 2 if triangle else 1
        p, s, l = (2 * k + 1) // 3, (2 * k + 2) // 3, k % 3 == 1
        b = s + 1
        h1 = h2 = h3 = old2 = old1 = 0
        if name in "7JE":
            old1 = a
            h1 = a + {"7": 0, "J": int(2 in R), "E": len(R & {0, 1})}[name]
        elif name == "G":
            old2 = a
            h2 = a + N[2] - t + len(R & {0, 2})
        elif name == "D":
            h2 = N[0] + N[1] - t
        elif name == "A":
            old2 = a * b
            e = int(1 in R and k % 3 == 0)
            hit = e if leaves & {0, 2} else 0
            h1 = e - hit
            h2 = old2 + (N[0] + N[2] - t) * (p + 1 - l) + N[1] * (p + 1) - hit
        elif name == "C":
            colors = [(k + 1 + i) % 3 for i in range(k)]
            h1 = int(k == 0 and 2 in R)
            h2 = sum(N[i] for i in colors)
            for j in R:
                run = []
                for i in colors + [j]:
                    if i != j:
                        run.append(i)
                    elif run:
                        hit = any(3 - j - x in leaves for x in run)
                        h1 += 1 - int(hit)
                        h2 -= int(hit)
                        run = []
        elif name == "B":
            if triangle:
                if not t or not s:
                    old2 = 2 * b
                elif t == 1:
                    old2 = s + 2
                elif t == 2:
                    old2 = 2
                elif t == 3 and s == 1:
                    old2 = 1
                h3 = t * s - 2 * b + old2
            else:
                old2 = b if not d or not s else int(d == 1)
                h3 = d * s - b + old2
                h2 = b * len(R & {0, 2}) + (p + 1) * (1 in R) - s * c
            if not old2:
                torsion[r + 2, 3] += number
            h2 += old2 + (k % 3 == 0) * (N[1] - t)
        else:
            raise ValueError(name)
        assert min(h1, h2, h3) >= 0
        for i, h in enumerate([h1, h2, h3], 1):
            ranks[r + i] += number * h
        image[r + 1] += number * old1
        image[r + 2] += number * old2
    return +ranks, torsion, +image


def main(limit):
    boards = range(512)
    counts = Counter(features(f, False)[1] for f in boards)
    assert counts == {0: 265, 1: 150, 2: 69, 3: 18, 4: 9, 6: 1}
    assert sum(features(f, False)[3] >= 2 for f in boards) == 4
    # In the two-branch example all 14 legal matching supports lie in one branch.
    first, second = 161, 98
    supports = [
        f
        for f in boards
        if f & (first | second) == f
        and all(sum((f >> (3 * i + j)) & 1 for j in ROWS) <= 1 for i in ROWS)
        and all(sum((f >> (3 * i + j)) & 1 for i in ROWS) <= 1 for j in ROWS)
    ]
    assert len(supports) == 14 and all(
        f & first == f or f & second == f for f in supports
    )
    grid = [(0, 7, {})]
    column = [(9, 0), (18, 0), (36, 0), (24, 0), (48, 0)]
    joins = [((1 << i) | (8 << j), 1 << (3 * i + j)) for i in ROWS for j in ROWS]
    states = Counter({("7", 0, False, 0): 1})
    for n in range(1, limit + 1):
        states = advance(states)
        grid = reduce_units(expand(grid, column, True))
        check_complex(grid)
        for triangle in (False, True):
            tail = [(40, 0), (48, 0)] + [(24, 0)] * triangle
            ambient = reduce_units(expand(grid, joins + tail, False))
            check_complex(ambient)
            source, tors = homology(
                select(
                    ambient, [i for i, cell in enumerate(ambient) if not cell[1]], True
                )
            )
            assert not tors
            for f in boards:
                actual = direct(ambient, f, source)
                expected = formula(states, f, triangle)
                assert actual == expected, (n, triangle, f, actual, expected)
                if (
                    n == 8
                    and not triangle
                    and f in {first, second, first | second, 511}
                ):
                    assert actual[2][9] == {161: 94, 98: 94, 227: 92, 511: 90}[f]
            print(
                n,
                "K3" if triangle else "P3",
                "512 boards passed. Full board",
                *(dict(c) for c in actual),
                flush=True,
            )


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without optimization to enable checks")
    main(int(sys.argv[1]) if len(sys.argv) > 1 else 10)

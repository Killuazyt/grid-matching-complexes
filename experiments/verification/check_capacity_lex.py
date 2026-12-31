"""Small direct checks of the Hall maps, leaf quotients and padding spheres.

Python 3.9+, standard library. The bounds do not require these tests.
Each edge copy has a distinct index. Chain degrees are face sizes.
"""

from collections import Counter
from itertools import combinations, product
from random import Random

from pentagon import require
from check_line_graphs import boundary, extend


def degrees(edges, face):
    return Counter(v for i in face for v in edges[i])


def legal(edges, cap, face):
    return all(m <= cap[v] for v, m in degrees(edges, face).items())


def self_map(edges, row_count, cap, sigma, stats):
    """Brute force the assignment, trying every deficient set if it fails."""
    columns = set(range(row_count, len(cap)))
    fixed = degrees(edges, sigma)
    slots = {c: cap[c] - fixed[c] for c in columns}
    stats["no slots"] += int(0 in slots.values())
    while True:
        rows = {}
        for i, (a, c) in enumerate(edges):
            if i in sigma or c not in columns:
                continue
            earlier = rows.setdefault(a, [])
            if not earlier or not any(earlier[0] < s < i for s in sigma):
                earlier.append(i)
        for representatives in product(*rows.values()):
            load = Counter(edges[i][1] for i in representatives)
            if all(v <= slots[c] for c, v in load.items()):
                chosen = dict(zip(rows, representatives))
                require(bool(columns), "discarded all columns")
                return tuple(
                    chosen[a] if c in columns and i not in sigma else i
                    for i, (a, c) in enumerate(edges)
                )
        for k in range(1, len(rows) + 1):
            cut = None
            for group in combinations(rows, k):
                union = {edges[i][1] for a in group for i in rows[a]}
                if sum(slots[c] for c in union) < k:
                    cut = union
                    break
            if cut is not None:
                stats["deficient"] += 1
                stats["multiple rows"] += int(k > 1)
                columns -= cut
                break
        else:
            raise ArithmeticError("no assignment or deficiency")


def test_maps(rng):
    stats = Counter()
    for d in (1, 2, 3):
        for run in range(30):
            r = rng.randint(2, 4)
            size = 1 + run % 2
            n = (2 * size + r) // d + 1
            cap = [d + rng.randrange(2) for i in range(r + n)]
            board = [
                (rng.randrange(r), c)
                for c in range(r, r + n)
                for _ in range(cap[c] + 1)
            ]
            rng.shuffle(board)
            edges = sorted(board, key=lambda e: e[0]) + [(0, 1)]
            if cap[0] >= 2:
                edges.append((0, 0))
            faces = [
                F for F in combinations(range(len(edges)), size) if legal(edges, cap, F)
            ]
            for j, sigma in enumerate(faces):
                f = self_map(edges, r, cap, sigma, stats)
                require(len(set(f)) < len(f), "surjective", edges, sigma)
                require(all(f[i] == i for i in sigma), "fixed face")
                # All columns are constrained. Discarded ones are fixed
                # pointwise. A modified column receives at most its capacity.
                for c in range(r, r + n):
                    orig = {i for i, e in enumerate(edges) if c == e[1]}
                    image = orig & set(f)
                    require(
                        len(image) <= cap[c]
                        or (
                            all(f[i] == i for i in orig)
                            and not any(f[i] in orig for i in set(range(len(f))) - orig)
                        ),
                        "column",
                        c,
                    )
                for i, (a, c) in enumerate(edges):
                    require(
                        i == f[i]
                        or (edges[f[i]][0] == a and c >= r and edges[f[i]][1] >= r),
                        "row",
                    )
                for tau in faces[:j]:
                    image = tuple(sorted({f[i] for i in tau}))
                    require(legal(edges, cap, image), "degree")
                    require(len(image) < size or image < sigma, "order", sigma, tau)
                stats["maps"] += 1
            stats["graphs"] += 1
    require(stats["multiple rows"] and stats["no slots"], "missing coverage")
    print("Hall tests", dict(stats))


def betti(edges, cap, field):
    """Use every face and both adjacent boundary ranks, including size zero."""
    levels = [[()]]
    result = Counter()
    rank = 0
    while levels[-1]:
        current = levels[-1]
        size = len(levels) - 1
        next_level = []
        pivots = {}
        for face in current:
            for e in range(face[-1] + 1 if face else 0, len(edges)):
                bigger = face + (e,)
                if legal(edges, cap, bigger):
                    next_level.append(bigger)
                    extend(pivots, boundary(bigger), field)
        result[size] = len(current) - rank - len(pivots)
        require(result[size] >= 0, "negative rank")
        rank = len(pivots)
        levels.append(next_level)
    return +result


def by_saturation(edges, cap, field):
    full = degrees(edges, range(len(edges)))
    high = {v for v, k in full.items() if k > cap[v]}
    designated = {}
    for i, e in enumerate(edges):
        if not high.intersection(e):
            return Counter()
        if not set(e) <= high:
            designated[next(iter(high.intersection(e)))] = i
    centers = set(designated)
    locked = [
        i
        for i, e in enumerate(edges)
        if centers.intersection(e) and i not in designated.values()
    ]
    free = [e for e in edges if not centers.intersection(e)]
    result = Counter()
    for k in range(len(locked) + 1):
        for f in combinations(locked, k):
            used = degrees(edges, f)
            if not legal(edges, cap, f) or any(used[v] != cap[v] for v in centers):
                continue
            left = [c - used[j] for j, c in enumerate(cap)]
            for a, count in betti(free, left, field).items():
                result[a + k] += count
    return result


def test_leaf(rng):
    total = 0
    nonzero = 0
    for trial in range(300):
        n = rng.randint(2, 7)
        cap = [rng.randint(1, 3) for _ in range(n)]
        offer = list(combinations(range(n), 2)) + [
            (i, i) for i in range(n) if cap[i] >= 2
        ]
        edges = rng.choices(offer, k=rng.randint(3, 9))
        for field in (2, 3):
            expected = betti(edges, cap, field)
            actual = by_saturation(edges, cap, field)
            require(actual == expected, edges, cap, actual, expected)
            nonzero += bool(actual)
            total += 1
    print("Leaf quotients", total, "nonzero", nonzero)
    for d in range(1, 6):
        for t in range(d + 1):
            edges = [(0, 1)] * t
            for a in (0, 1):
                for _ in range(d + 1 - t):
                    edges.append((a, len(edges) + 2))
            for field in (2, 3):
                actual = betti(edges, [d] * (len(edges) + 2), field)
                require(actual == {2 * d - t: 1}, d, t, actual)
    print("Padding spheres through capacity five over both fields")


if __name__ == "__main__":
    rng = Random(665901)
    test_maps(rng)
    test_leaf(rng)

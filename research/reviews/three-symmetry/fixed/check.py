#!/usr/bin/env python3
"""Direct checks of geometric fixed spaces for open three-row grids.

No third-party dependencies. The orbit enumeration does not use the folded
graphs or the labelled transitions. Run with e.g. python3 check.py --max-m 5.
"""

from argparse import ArgumentParser
from collections import Counter
from functools import lru_cache


def orbit_masks(n, action):
    """Endpoint footprints of the internally disjoint edge orbits."""

    def vertex(r, c):
        return 3 * c + r

    def transform(v):
        col, row = divmod(v, 3)
        return vertex(2 - row if action == "H" else row, n - 1 - col)

    edges = set()
    for c in range(n):
        for r in range(3):
            v = vertex(r, c)
            if r < 2:
                edges.add((v, v + 1))
            if c + 1 < n:
                edges.add((v, v + 3))
    masks = []
    for e in sorted(edges):
        f = tuple(sorted(map(transform, e)))
        assert f in edges
        if e > f:
            continue
        vertices = set(e + f)
        if e == f or len(vertices) == 4:
            masks.append(sum(1 << v for v in vertices))
    return masks


def all_faces(masks):
    faces = [[] for _ in range(1 + len(masks))]

    def grow(start, used, face, size):
        faces[size].append(face)
        for i in range(start, len(masks)):
            if not used & masks[i]:
                grow(i + 1, used | masks[i], face | (1 << i), size + 1)

    grow(0, 0, 0, 0)
    return [f for f in faces if f]


def relative_faces(masks):
    """Collapse a contractible union of closed stars to economize memory.

    Greedily select a simplex of disjoint orbit vertices. The union of their
    closed stars is contractible since all intersections are stars of faces.
    The remaining faces avoid the simplex and block every chosen vertex.
    Filtering the ordinary deletion boundary by this test gives the relative
    chains. This choice is made from the original orbits only.
    """
    if not masks:
        return all_faces(masks)

    def priority(mask):
        first = mask & -mask
        second = (mask ^ first) & -(mask ^ first)
        return second == first << 1, -first

    chosen = []
    occupied = 0
    for mask in sorted(masks, key=priority):
        if not occupied & mask:
            chosen.append(mask)
            occupied |= mask
    # Preserve multiplicities even if different vertices have equal footprints.
    removed = Counter(chosen)
    rest = []
    for mask in masks:
        if removed[mask]:
            removed[mask] -= 1
        else:
            rest.append(mask)
    hits = [
        sum(1 << i for i, point in enumerate(chosen) if mask & point) for mask in rest
    ]
    suffix = [0] * (len(rest) + 1)
    for i in reversed(range(len(rest))):
        suffix[i] = suffix[i + 1] | hits[i]
    faces = [[] for _ in range(1 + len(rest))]

    def grow(start, used, face, size, missing):
        if not missing:
            faces[size].append(face)
        for i in range(start, len(rest)):
            if missing & ~suffix[i]:
                break
            if not used & rest[i]:
                grow(
                    i + 1, used | rest[i], face | (1 << i), size + 1, missing & ~hits[i]
                )

    grow(0, 0, 0, 0, (1 << len(chosen)) - 1)
    return faces


def boundary(face, previous):
    col = {}
    sign = 1
    remaining = face
    while remaining:
        bit = remaining & -remaining
        remaining ^= bit
        if previous is None or face ^ bit in previous:
            col[face ^ bit] = sign
        sign = -sign
    return col


def unit_rank(faces, previous=None):
    """Integral column reduction, certifying primitive image by unit pivots."""
    pivots = {}
    for face in faces:
        col = boundary(face, previous)
        while col:
            row = max(col)
            a = col[row]
            if row not in pivots:
                if a < 0:
                    col = {i: -v for i, v in col.items()}
                pivots[row] = col
                break
            pivot = pivots[row]
            q = a // pivot[row]
            for i, value in pivot.items():
                v = col.get(i, 0) - q * value
                if v:
                    col[i] = v
                else:
                    col.pop(i, None)
            if row in col:
                # Euclidean division left a smaller positive pivot.
                col, pivots[row] = pivots[row], col
    if any(col[row] != 1 for row, col in pivots.items()):
        raise ArithmeticError("Nonunit pivot. Primitivity not certified.")
    return len(pivots)


def homology(masks, relative=False):
    """Reduced ranks in topological grading, including degree -1 for empty."""
    faces = relative_faces(masks) if relative else all_faces(masks)
    ranks = [
        unit_rank(group, set(faces[i - 1]) if relative and i else None)
        for i, group in enumerate(faces)
    ] + [0]
    result = {}
    for size, group in enumerate(faces):
        free = len(group) - ranks[size] - ranks[size + 1]
        assert free >= 0
        if free:
            result[size - 1] = free
    return result, sum(map(len, faces))


def minus_one(masks):
    """Evaluate the orbit face enumerator at -1 by deletion and contraction."""
    future = [0] * (len(masks) + 1)
    for index in range(len(masks) - 1, -1, -1):
        future[index] = future[index + 1] | masks[index]

    @lru_cache(None)
    def value(i, occupied):
        if i == len(masks):
            return 1
        keep = future[i + 1]
        result = value(i + 1, occupied & keep)
        if not occupied & masks[i]:
            result -= value(i + 1, (occupied | masks[i]) & keep)
        return result

    result = value(0, 0)
    value.cache_clear()
    return result


class Series(tuple):
    """Univariate integer series truncated to class attribute lim."""

    lim = 0

    def __new__(cls, values):
        if isinstance(values, int):
            values = [values]
        data = list(values)[: cls.lim + 1]
        return tuple.__new__(cls, data + [0] * (cls.lim + 1 - len(data)))

    def __add__(self, other):
        return Series(a + b for a, b in zip(self, Series(other)))

    __radd__ = __add__

    def __mul__(self, other):
        out = [0] * (self.lim + 1)
        right = Series(other)
        for i, a in enumerate(self):
            if a:
                for j in range(self.lim + 1 - i):
                    out[i + j] += a * right[j]
        return Series(out)

    __rmul__ = __mul__

    def __pow__(self, power):
        if power < 0:
            raise ValueError(power)
        result = Series(1)
        for _ in range(power):
            result = result * self
        return result

    def inv(self):
        assert self[0] == 1
        out = [1]
        for i in range(1, self.lim + 1):
            out.append(-sum(self[j] * out[i - j] for j in range(1, i + 1)))
        return Series(out)


def predictions(limit):
    """Return exact coefficient tables indexed by (action, parity, m)."""
    Series.lim = limit
    one, x = Series(1), Series([0, 1])
    d = Series([1] * (limit + 1))
    p = Series((2 * k + 1) // 3 for k in range(limit + 1))
    s = Series((2 * k + 2) // 3 for k in range(limit + 1))
    b, h = d + s, d + x * s
    L = (1 + (-1) * x) * (1 + (-1) * x**3)
    D = 1 + (-1) * x + (-1) * x**3
    u = x**2 * s * D.inv()
    B = 2 * x**10 * Series([1, 1, 1, 4, 5, 3, 1]) * (L**3 * D).inv()
    even_c = x * p + 2 * u * (
        x + x**2 + x**3 * (1 + x * (p + 2 * d) + x * d * (1 + 2 * x * s))
    )
    even_h = 2 * u * x**4 * (p + s + 2 * x * s**2)
    odd_h = 2 * u * x**3 * (1 + x * b + x * h * (1 + 2 * x * s))
    # Odd C is the suspension of the smaller open grid.
    E = L * (1 + x**2) * Series([1, -2, 1, 0, 3, -3, 1, 1, 2]) * (L**3 * D).inv()
    tables = {}
    for kind, parity, base, extra in [
        ("C", 0, one, even_c),
        ("H", 0, 1 + x * (p + 2 * d) + 2 * u, even_h),
        ("H", 1, 1 + x * b, odd_h),
        ("C", 1, E, Series(0)),
    ]:
        all_m = [dict() for _ in range(limit + 1)]
        coeff = base
        for j in range(2 + limit // 10):
            for m, value in enumerate(coeff):
                if value:
                    dim = m + j - 1 + int(kind == "C" and parity == 1)
                    all_m[m][dim] = value
            coeff = coeff * B + (extra if j == 0 else Series(0))
        assert not any(coeff)
        for m in range(1 - parity, limit + 1):
            tables[kind, parity, m] = all_m[m]
    return tables


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument(
        "--max-m",
        type=int,
        default=5,
        help="largest half-length for integral reduction",
    )
    parser.add_argument(
        "--relative-m",
        type=int,
        default=8,
        help="largest half-length for supplementary relative chains",
    )
    parser.add_argument(
        "--euler-m",
        type=int,
        default=40,
        help="largest half-length for signed enumeration",
    )
    args = parser.parse_args()
    assert 0 <= args.max_m <= args.euler_m and 0 <= args.relative_m <= args.euler_m
    tables = predictions(args.euler_m)
    count = Counter()
    for m in range(args.euler_m + 1):
        for parity in (0, 1):
            n = 2 * m + parity
            if not n:
                continue
            for kind in ("C", "H"):
                expected = tables[kind, parity, m]
                masks = orbit_masks(n, kind)
                actual = minus_one(masks)
                signed = sum((-1) ** (d + 1) * rank for d, rank in expected.items())
                assert actual == signed, (n, kind, actual, signed)
                count["signed"] += 1
                if m <= args.max_m:
                    actual, size = homology(masks)
                    assert actual == expected, (n, kind, actual, expected)
                    count["integral"] += 1
                    print(
                        f"n={n:2d} {kind}  faces={size:8d}  ranks={actual}", flush=True
                    )
                if m <= args.relative_m:
                    actual, size = homology(masks, relative=True)
                    assert actual == expected, (n, kind, actual, expected)
                    count["relative"] += 1
                    if m > args.max_m:
                        print(
                            f"n={n:2d} {kind}  relative cells={size:8d}  ranks={actual}",
                            flush=True,
                        )
    print(
        f"Verified {count['integral']} full reductions, {count['relative']} relative reductions and "
        f"{count['signed']} signed counts."
    )


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without optimization to enable checks")
    main()

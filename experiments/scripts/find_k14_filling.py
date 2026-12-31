"""Regenerate k14-filling.csv from scratch, writing only CSV to stdout.

Search in an integral character subcomplex for an explicit rational
filling, then clear denominators. Correctness of the resulting certificate
can be checked much faster with verification/check_k14_filling.py.
"""

import csv
import sys
from collections import Counter
from fractions import Fraction
from itertools import combinations, product
from math import gcd, lcm


def sign(t):
    return (-1) ** sum(x > y for x, y in combinations(t, 2))


def group():
    # Dihedral group on the pentagon, a swap of the first two triples,
    # and independent reversals of the three triples.
    for direction, i, perm, flips in product(
        (1, -1), range(5), [(0, 1, 2), (1, 0, 2)], product((1, -1), repeat=3)
    ):
        p = [(i + direction * a) % 5 for a in range(5)]
        for j, eps in zip(perm, flips):
            p.extend(6 + 3 * j + eps * u for u in (-1, 0, 1))
        char = direction * sign(perm) * flips[0] * flips[1] * flips[2]
        yield (
            bytes(
                min(p[x], p[y]) * 14 + max(p[x], p[y])
                for x in range(14)
                for y in range(14)
            ),
            char,
        )


def matchings(s, vertices):
    """Leave the least vertex unmatched or give it a partner."""
    if s == 0:
        yield ()
    elif len(vertices) >= 2 * s:
        if len(vertices) > 2 * s:
            yield from matchings(s, vertices[1:])
        for i, v in enumerate(vertices[1:]):
            e = vertices[0] * 14 + v
            for w in matchings(s - 1, vertices[1 : i + 1] + vertices[i + 2 :]):
                yield (e,) + w


def orbits(k, transformations):
    """Index a face by the signed, one-based index of its orbit.

    A conflict in signs forces all coefficients on this orbit to be zero.
    Give such faces index zero.
    """
    index = {}
    basis = []
    for f in matchings(k, tuple(range(14))):
        if bytes(f) in index:
            continue
        orb = {}
        legal = True
        for p, c in transformations:
            u = [p[i] for i in f]
            g = bytes(sorted(u))
            h = c * sign(u)
            if g in orb and orb[g] != h:
                legal = False
            orb[g] = h
        if legal:
            basis.append((bytes(f), len(orb)))
            index.update({g: h * len(basis) for g, h in orb.items()})
        else:
            index.update(dict.fromkeys(orb, 0))
    assert len(index) == 945945
    return index, basis


def generator():
    h = [tuple(sorted((i, (i + 1) % 5))) for i in range(5)]
    for i, t in product(range(5), product((0, 1), repeat=3)):
        g = [14 * u + v for u, v in (h[i], h[(i + 2) % 5])]
        g.extend(14 * (j + w) + (j + 1 + w) for j, w in zip((5, 8, 11), t))
        yield bytes(sorted(g)), sign(g) * (-1) ** sum(t)


def system():
    transformations = list(group())
    assert len(transformations) == 160
    index, rows = orbits(5, transformations)
    unused, columns = orbits(6, transformations)
    del unused
    assert (len(rows), len(columns)) == (3580, 4422)
    target = {
        (abs(index[g]) - 1, (1 if index[g] > 0 else -1) * s) for g, s in generator()
    }
    assert len(target) == 1
    i, s = target.pop()
    assert i >= 0 and rows[i][1] == 40
    matrix = []
    for f, n in columns:
        out = Counter()
        for a in range(6):
            j = index[f[:a] + f[a + 1 :]]
            if j:
                out[abs(j) - 1] += (-1) ** a * (1 if j > 0 else -1)
        # The coefficient on each individual face of a target orbit
        # is the total signed incidence divided by its orbit length.
        col = {}
        for j, y in out.items():
            if y:
                assert (y * n) % rows[j][1] == 0
                col[j] = y * n // rows[j][1]
        matrix.append(col)
    return columns, matrix, {i: s}


def solve(matrix, rhs):
    """Sparse rational elimination with integral updates to the matrix."""
    a = [dict(col) for col in matrix]
    rows = {}
    for j, v in enumerate(a):
        for i in v:
            rows.setdefault(i, set()).add(j)
    b = Counter(rhs)
    history = []
    while any(rows.values()):
        choices = []
        for i, active in rows.items():
            if not active:
                continue
            g = gcd(*(a[j][i] for j in active))
            # A pivot dividing its entire row keeps updates integral.
            for j in active:
                if abs(a[j][i]) == g:
                    choices.append(
                        (
                            (len(active) - 1) * (len(a[j]) - 1),
                            g,
                            len(active),
                            len(a[j]),
                            i,
                            j,
                        )
                    )
        assert choices, "No suitable integral pivot"
        *_, i, j = min(choices)
        c = a[j][i]
        src = Fraction(b[i]) / c
        factors = [(p, a[p][i] // c) for p in rows[i] if p != j]
        history.append((j, src, factors))
        for r, t in a[j].items():
            rows[r].remove(j)
            b[r] -= t * src
            for p, x in factors:
                val = a[p].get(r, 0) - t * x
                if val:
                    a[p][r] = val
                    rows[r].add(p)
                else:
                    a[p].pop(r, None)
                    rows[r].discard(p)
        a[j].clear()
    assert all(t == 0 for t in b.values())
    assert len(history) == 2916
    # Use zero for the free variables, then back-substitute.
    answer = [0] * len(a)
    for j, src, factors in reversed(history):
        answer[j] = src - sum(answer[p] * x for p, x in factors)
    scale = lcm(*(u.denominator for u in answer))
    assert scale == 15
    weights = [int(v * scale) for v in answer]
    check = Counter({i: scale * v for i, v in rhs.items()})
    for col, t in zip(matrix, weights):
        for i, d in col.items():
            check[i] -= d * t
    assert not any(check.values())
    return weights


def main():
    if not __debug__:
        raise RuntimeError("Run without -O")
    cols, matrix, rhs = system()
    weights = solve(matrix, rhs)
    table = csv.writer(sys.stdout, lineterminator="\n")
    table.writerow(
        ["coefficient", "orbit_size"]
        + [x + str(i) for i in range(1, 7) for x in ("a", "b")]
    )
    for (face, k), v in zip(cols, weights):
        if v:
            table.writerow([v, k] + [i for edge in face for i in divmod(edge, 14)])


if __name__ == "__main__":
    main()

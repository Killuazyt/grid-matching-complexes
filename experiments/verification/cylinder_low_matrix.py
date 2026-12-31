"""Produce the integral relation matrix of the first cylinder degree.

Use Python 3.9+ and the standard library. Put check_cylinder_support.py
in the same directory. The proof uses augmented chains and the grading
by excess. The program works with a fresh algebra in a single process.

Usage: python3 -B cylinder_low_matrix.py 13 matrix.bin
"""

import argparse
from array import array
from functools import cache
from itertools import chain
from pathlib import Path
import struct
import sys

from check_cylinder_support import (
    BITS, SIZE, VERTICALS, add, basis, echelon, length, normal, reduce_word,
    relations, require, right_relations, substitute, weights,
)

# Coefficients at excess zero in the open-strip series.
B_RANKS = (1, 1, 2, 5, 9, 16, 31, 55, 94, 163, 273, 444, 717, 1137, 1772,
           2739, 4191, 6352, 9573, 14347, 21394)
# A triangular choice of letters. These extra summands consist of earlier
# letters and reduce fill-in in the eventual integral elimination.
SHIFT = {
    "b": {"aa": -1},
    "c": {"ab": -1},
    "d": {"aaa": 1, "ab": -1},
    "e": {"aaaa": -1, "baa": 1, "bb": -1},
}
# Expected reduced Betti numbers in dimensions n-1 and n.
BETTI = {
    3: (16, 0), 4: (15, 0), 5: (24, 3), 6: (48, 0), 7: (58, 1),
    8: (84, 21), 9: (94, 6), 10: (129, 86), 11: (143, 274),
    12: (185, 689), 13: (246, 1701), 14: (297, 3878), 15: (432, 8256),
    16: (571, 16892), 17: (768, 33611), 18: (1137, 64737),
    19: (1542, 121469), 20: (2237, 223310),
}

# A module vector has sparse terms (coefficient word, terminal generator).
# E[m] contains the surviving labelled terminal generators of length m.
E = {}
degree, label, level = {}, {}, {}
boundary, image, append = {}, {}, {}


def new_generator(n, k, mask):
    x = len(degree)
    level[x], degree[x], label[x] = n, k, mask
    boundary[x] = {}
    return x


def add_prefixed(out, w, factor, source):
    for (v, i), c in source.items():
        key = (w+v, i)
        x = out.get(key, 0) + factor*c
        if x:
            out[key] = x
        else:
            out.pop(key, None)


def reduce_module(vector):
    out = {}
    for (w, i), c in vector.items():
        for t, b in reduce_word(w).items():
            add(out, {(t, i): 1}, c*b)
    return out


def cancel(generators, labelled):
    """Set upper generators to zero and solve their boundaries for targets."""
    eliminated = {}
    alive = set(generators)

    def project(vector):
        out = {}
        for (w, i), c in vector.items():
            if i in eliminated:
                add_prefixed(out, w, c, project(eliminated[i]))
            else:
                add(out, {(w, i): c}, 1)
        return out

    for upper in sorted(generators, key=degree.get):
        if upper not in alive:
            continue
        d = project(boundary[upper])
        target = next((i for (w, i), c in d.items() if not w and
                       abs(c) == 1 and (not labelled or
                                        label[i] == label[upper])), None)
        if target is None:
            continue
        s = d.pop(("", target))
        eliminated[upper] = {}
        eliminated[target] = {key: -s*c for key, c in d.items()}
        alive.remove(upper)
        alive.remove(target)
    return [i for i in generators if i in alive], project


def labelled_step(n):
    if n == 1:
        E[1] = [new_generator(1, int(bool(v))-1, v) for v in VERTICALS]
        a, b, c = E[1]
        boundary[b]["", a] = boundary[c]["", a] = 1
        return

    raw = {}
    for x in E[n-1]:
        for h in range(1, 8):
            if h & label[x]:
                continue
            for v in VERTICALS:
                if not h & v:
                    k = degree[x]+SIZE[h]+int(bool(v))-1
                    raw[x, h, v] = new_generator(n, k, h | v)

    for (x, h, v), i in raw.items():
        d = boundary[i]
        for (w, y), c in boundary[x].items():
            if w:
                add_prefixed(d, w, c, append[y, h, v])
            else:
                add(d, {("", raw[y, h, v]): 1}, c)
        sign = (-1)**(degree[x] % 2)
        for bit in BITS:
            if not h & bit:
                continue
            if bit == h:
                if degree[x] == 0:
                    u = E[1][VERTICALS.index(v)]
                    for w, c in image[x].items():
                        add(d, {(w, u): c}, sign)
            else:
                add(d, {("", raw[x, h ^ bit, v]): 1}, sign)
            sign = -sign
        if v:
            add(d, {("", raw[x, h, 0]): 1}, sign)

    E[n], project = cancel(list(raw.values()), True)
    for i in E[n]:
        boundary[i] = reduce_module(project(boundary[i]))
    for key, i in raw.items():
        append[key] = reduce_module(project({("", i): 1}))


def unlabelled_step(n):
    live, project = cancel(E[n], False)
    v0 = (1, 1, 2, 1)[n-1] if n <= 4 else 0
    v1 = int(n == 4) if n <= 4 else 2*((n-1)//3+(n-2)//3)-2
    require(sorted(degree[i] for i in live) == [0]*v0+[1]*v1,
            ("linear homology", n))
    for i in live:
        require(all(w for w, _ in project(boundary[i])),
                ("nonzero linear boundary", n, i))
        if degree[i] == 0:
            letter = chr(97+len(weights))
            weights[letter] = n
            image[i] = {letter: 1, **SHIFT.get(letter, {})}

    def polynomial(vector):
        out = {}
        for (w, i), c in project(vector).items():
            for u, b in image[i].items():
                add(out, {w+u: 1}, c*b)
        return out

    for i in E[n]:
        if i not in live and degree[i] == 0:
            image[i] = polynomial({("", i): 1})
    return [polynomial(boundary[i]) for i in live if degree[i] == 1]


def extend_basis(n, fresh):
    """Reduce proper suffixes, then impose equations beginning at the left."""
    def order(word):
        return -len(word), word

    pivots, _, _ = echelon(right_relations(n), order)
    relations[n] = []
    for polynomial in fresh:
        d = {}
        for w, t in polynomial.items():
            require(len(w) >= 2 and length(w) == n, ("relation length", w))
            add(d, {w[0]+u: b for u, b in reduce_word(w[1:]).items()}, t)
        substitute(d, pivots)
        if not d:
            continue
        candidates = [w for w in d if abs(d[w]) == 1]
        require(candidates, ("nonunit relation", n))
        head = max(candidates, key=order)
        relations[n].append(d.copy())
        sign = d.pop(head)
        pivots[head] = len(pivots), {w: -sign*c for w, c in d.items()}

    out = []
    for letter in weights:
        for suffix in basis[n-weights[letter]]:
            word = letter+suffix
            d = {word: 1}
            if word in pivots:
                substitute(d, pivots)
            else:
                out.append(word)
            normal[word] = d
    basis[n] = out
    require(len(out) == B_RANKS[n], ("open rank", n, len(out)))
    for i in E[n]:
        if degree[i] == 0:
            d = {}
            for w, c in image[i].items():
                add(d, reduce_word(w), c)
            image[i] = d


def check_terminal(n):
    """Check degrees, labels, d squared and P d over the computed algebra."""
    for x in E[n]:
        dd, pd = {}, {}
        for (w, y), c in boundary[x].items():
            require(degree[y] == degree[x]-1 and level[y]+length(w) == n
                    and label[x] & label[y] == label[y], ("grading", n, x))
            for (v, z), t in boundary[y].items():
                for u, b in reduce_word(w+v).items():
                    add(dd, {(u, z): 1}, c*t*b)
            if degree[y] == 0:
                for v, t in image[y].items():
                    add(pd, reduce_word(w+v), c*t)
        require(not dd and not pd, ("terminal chain maps", n, x))


def prepare(n):
    for m in range(1, n+1):
        labelled_step(m)
        extend_basis(m, unlabelled_step(m))
        check_terminal(m)
        reduce_word.cache_clear()


def relation_columns(n):
    for m, equations in relations.items():
        for eq in equations:
            occurrences = []
            for w, c in eq.items():
                position = 0
                for i, letter in enumerate(w):
                    occurrences.append((letter, position, w[i+1:], w[:i], c))
                    position += weights[letter]
                require(position == m, ("inhomogeneous equation", w))
            for t in basis[n-m]:
                cols = [{} for _ in range(m)]
                for letter, pos, right, left, c in occurrences:
                    products = reduce_word(right+t+left)
                    for j in range(weights[letter]):
                        for s, d in products.items():
                            add(cols[pos+j], {(letter, j, s): 1}, c*d)
                yield from cols


@cache
def labelled_matching(horizontal):
    """Start at the empty first column, then append nonempty cuts."""
    if not horizontal:
        return {("", E[1][0]): 1}
    h = horizontal[-1]
    out = {}
    sign = (-1)**(len(horizontal)*SIZE[h])
    for (w, x), c in labelled_matching(horizontal[:-1]).items():
        for (u, y), b in append[x, h, 0].items():
            for t, d in reduce_word(w+u).items():
                add(out, {(t, y): 1}, sign*c*b*d)
    return out


@cache
def project_matching(horizontal):
    out = {}
    for (w, x), c in labelled_matching(horizontal).items():
        require(degree[x] == 0, "opened matching of wrong excess")
        for u, b in image[x].items():
            add(out, reduce_word(w+u), b*c)
    return out


def sectors(n):
    return [w for w in range(-n, n+1)
            if abs(3*w) < n and (w-n) % 2 == 0]


def flips(n, winding):
    heights = [0]
    for i in range(n):
        step = 1 if 2*i < n+3*winding else -1
        heights.append(heights[-1]+step)
    require(heights.pop() == 3*winding, "bad lift")
    target = [h+6 for h in heights]
    for _ in range(3*n):
        p = next(i for i, h in enumerate(heights)
                 if h < target[i] and h < heights[i-1]-3*winding*(i == 0)
                 and h < heights[(i+1) % n]+3*winding*(i+1 == n))
        masks = [1 << (h % 3) for h in heights]
        old = masks[p]
        heights[p] += 2
        new = 1 << (heights[p] % 3)
        masks[p] |= new
        require(all(not (masks[i-1] & masks[i]) for i in range(n)),
                ("bad coloring cell", n, p))
        yield tuple(masks), p, 1 if new > old else -1
    require(heights == target, "bad deck translation")


def reroot(out, word, p, factor):
    for i, a in enumerate(word):
        if p < weights[a]:
            for u, c in reduce_word(word[i+1:]+word[:i]).items():
                add(out, {(a, p, u): 1}, factor*c)
            return
        p -= weights[a]
    raise ArithmeticError("root outside interval")


def winding_columns(n):
    for w in sectors(n):
        out = {}
        for masks, p, sign in flips(n, w):
            for t in range(n):
                if t == p:
                    continue
                horizontal = masks[t+1:]+masks[:t]
                factor = sign*(-1)**(p+t+n*(p < t))
                for word, c in project_matching(horizontal).items():
                    reroot(out, word, (-t) % n, factor*c)
        yield out


def euler_excess(n):
    # Incoming and outgoing disjoint horizontal masks at one column.
    step = [[0 if a & b else (-1)**SIZE[b] *
             (1-int((a | b) & 3 == 0)-int((a | b) & 6 == 0))
             for b in range(8)] for a in range(8)]
    power = [[int(i == j) for j in range(8)] for i in range(8)]
    for _ in range(n):
        power = [[sum(power[i][k]*step[k][j] for k in range(8))
                  for j in range(8)] for i in range(8)]
    return (-1)**n * sum(power[i][i] for i in range(8))


def write_matrix(n, path):
    require(array("i").itemsize == 4, "32-bit integer arrays required")
    prepare(n)
    keys = ((a, j, z) for a, k in weights.items() if k <= n
            for j in range(k) for z in basis[n-k])
    rows = {key: i for i, key in enumerate(keys)}
    width = sum(m*len(q)*len(basis[n-m]) for m, q in relations.items())
    width += len(sectors(n))
    total = count = 0
    with path.open("wb") as out:
        out.write(struct.pack("<ii", len(rows), width))
        for d in chain(relation_columns(n), winding_columns(n)):
            column = array("i", [len(d)])
            for x, v in d.items():
                column.extend((rows[x], v))
            if sys.byteorder != "little":
                column.byteswap()
            column.tofile(out)
            total += len(d)
            count += 1
    require(count == width, ("number of columns", n))
    first, second = BETTI[n]
    third = 48 if n == 20 else 0
    require(first-second+third == euler_excess(n), ("Euler characteristic", n))
    extra = len(sectors(n))+6*(n % 3 == 0)
    print(f"Length {n}, shape {len(rows)} x {width}, {total} entries.")
    print(f"A free cokernel of rank {first-extra} "
          f"would give first Betti numbers {first} and {second}.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("n", type=int, choices=BETTI)
    parser.add_argument("path", type=Path)
    args = parser.parse_args()
    write_matrix(args.n, args.path)

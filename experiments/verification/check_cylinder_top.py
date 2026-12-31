"""Finite integral tests for the highest layer of length 10q cylinders.

Python 3.9+ standard library. Requires check_cylinder_support.py in the
same directory. All projections and products use its open word basis.
"""
from itertools import product

import check_cylinder_support as cs


def prepare():
    # One further length is needed beyond the original support check.
    if len(cs.B_RANKS) == 13:
        cs.B_RANKS += (1137,)
    cs.M_RANKS[13] = 144
    for m in range(1, 14):
        cs.extend_dga(m)
        cs.extend_b(m)
    kernels = {n: cs.kernel_basis(n) for n in range(10, 14)}
    cs.require([len(cs.relations[n]) for n in range(7, 11)] == [4, 6, 6, 8],
               "number of relation types")
    print("One-factor ranks", [len(kernels[n]) for n in range(10, 14)])
    return kernels


def unit_rank(columns, expected, tag):
    pivots, _, size = cs.echelon(columns)
    cs.require(len(pivots) == expected, (tag, expected, len(pivots)))
    return size


def exclude_small_maximum(kernels):
    # The original test covers each earlier length.
    cs.single_test()
    for m, expected in [(4, 9457), (5, 10232), (6, 6602)]:
        d = 20-m
        columns = (cs.derivative(g, max(1, d-13)) for g in cs.blocks(d, m))
        count = unit_rank(columns, expected, ("extra derivative", m))
        cs.require(count == expected, ("dependent derivative", m))
        print("Additional one-factor test", m, count)


def two_factors(x, y):
    """Image of a balanced product, recording relation lengths at least seven."""
    out = {}
    for (a, m, i, b), z in x.items():
        if m < 7:
            continue
        for (c, h, j, d), v in y.items():
            if h < 7:
                continue
            for t, k in cs.reduce_word(b+c).items():
                key = (a, (m, i), t, (h, j), d)
                cs.add(out, {key: 1}, z*v*k)
    return out


def pair_products(d, kernels):
    for a in range(10, d-9):
        for x, y in product(kernels[a], kernels[d-a]):
            yield two_factors(x, y)


def exclude_large_maximum(kernels):
    # tails[h] retains the final two relation types and the gaps following
    # each of them, for all two-factor lengths at most 30-h.
    tails = {}
    for h in (10, 9, 8, 7):
        available = set() if h == 10 else tails[h+1].copy()
        for column in pair_products(30-h, kernels):
            available.update(k[1:] for k in column)
        tails[h] = available
    print("Possible tail coordinates", [len(tails[h]) for h in (10, 9, 8, 7)])

    for m in (10, 9, 8):
        for d, expected in ((20, 4), (21, 44), (22, 268)):
            if d > 30-m:
                continue
            columns = list(pair_products(d, kernels))
            for i in range(len(cs.relations[m])):
                def forbidden(column):
                    out = {}
                    for term, c in column.items():
                        a, v, b, w, _ = term
                        if (max(v[0], w[0]) > m or
                                ((m, i), a, v, b) not in tails[w[0]]):
                            out[term] = c
                    return out

                unit_rank((forbidden(x) for x in columns),
                          expected, ("large maximum", m, i, d))
            print("Large maximum test", m, d, len(cs.relations[m]), expected)


def multiply(prefix, x, suffix):
    """Left and right multiplication in B tensor V_1 tensor B."""
    out = {}
    for (a, m, i, b), c in x.items():
        for u, r in cs.reduce_word(prefix+a).items():
            for v, t in cs.reduce_word(b+suffix).items():
                cs.add(out, {(u, m, i, v): 1}, c*r*t)
    return out


def middle(x, word, y):
    """Use the leftmost seven of x and the rightmost seven of y."""
    out = {}
    for (a, m, i, b), p in x.items():
        if a or m != 7:
            continue
        for (c, h, j, d), q in y.items():
            if d or h != 7:
                continue
            for v, t in cs.reduce_word(b+word+c).items():
                cs.add(out, {(i, v, j): 1}, p*q*t)
    return out


def short_decomposition(kernels):
    minimal = kernels[10]
    for x in minimal:
        for u, m, _, v in x:
            cs.require(m <= 7 and (m < 7 or not u or not v),
                       "position of a seven in the minimal space")
    for surplus, inside in enumerate((2, 4, 10, 28)):
        d = 10+surplus
        projected = ({t: c for t, c in x.items() if t[1] > 7}
                     for x in kernels[d])
        unit_rank(projected, len(kernels[d])-inside, ("high relations", d))
        spanning = (multiply(u, x, v) for a in range(surplus+1)
                    for u in cs.basis[a] for x in minimal
                    for v in cs.basis[surplus-a])
        count = unit_rank(spanning, inside, ("free products", d))
        cs.require(count == inside, ("product count", d))

        # The low coefficients B_{<=3} M_10 are part of a homogeneous
        # right-free basis of M.  Check independence modulo M B_{>0}.
        positive = [multiply("", x, v) for j in range(1, surplus+1)
                    for x, v in product(kernels[d-j], cs.basis[j])]
        extra = [multiply(u, x, "") for u, x in
                 product(cs.basis[surplus], minimal)]
        rank = (0, 2, 14, 60)[surplus]
        unit_rank(positive, rank, ("positive products", d))
        unit_rank(positive+extra, rank+len(extra),
                  ("right module generators", d))

        columns = (middle(x, w, y) for x, w, y in
                   product(minimal, cs.basis[surplus], minimal))
        expected = 4*len(cs.basis[surplus])
        size = unit_rank(columns, expected, ("middle", surplus))
        cs.require(size == expected, ("middle count", surplus))
        print("Short decomposition, right module and middle map",
              d, inside, rank, rank+len(extra), size)

    columns = ({t: c for t, c in multiply("", x, w).items()
                if t[1] == 7 and not t[0]}
               for x, w in product(minimal, cs.basis[3]))
    cs.require(unit_rank(columns, 10, "last product") == 10, "last count")
    print("Last product map has 10 independent columns.")


def exact_twenty(kernels):
    # The two-relation test bounds the top by 48.
    count = unit_rank(cs.rotation_columns(20, kernels), 18512,
                      "length 20 rotation")
    cs.require(count == 18560, "rotation variable count")
    print("Length 20 upper bound", count-18512)

    # Use literal words in the letters before quotienting by the relations.
    words = {0: [""]}
    for d in range(1, 9):
        words[d] = [a+w for a, h in cs.weights.items() if h <= d
                    for w in words[d-h]]
    labels = [(a, h, i, b) for h in range(4, 9)
              for i in range(len(cs.relations[h])) for d in range(9-h)
              for a, b in product(words[d], words[8-h-d])]
    cols = [{a+w+b: c for w, c in cs.relations[h][i].items()}
            for a, h, i, b in labels]
    pivots, _, count = cs.echelon(cols, kernel=True)
    cs.require((count, len(pivots)) == (86, 85), "linear equation count")

    vectors = [
        ({"aab": -1, "aba": 1, "ac": 1, "e": 1},
         (1, 1, 0, 0, 0, 0)),
        ({"aba": -1, "ac": -1, "ad": 1, "baa": 1, "bb": -1,
          "ca": 1, "e": 1}, (0, 0, 1, 1, -1, -1)),
    ]
    for x, predicted in vectors:
        cs.require(all(w in cs.basis[4] for w in x), "nonbasis word")
        square = {}
        cs.product(square, x, x, 1)
        work = square.copy()
        cs.substitute(work, pivots)
        relation = {}
        for row, c in work.items():
            cs.require(row[0] is None, "unsolved square")
            relation[labels[row[1]]] = -c
            cs.add(square, cols[row[1]], c)
        cs.require(not square, "incorrect primitive")
        pure = tuple(relation.get(("", 8, i, ""), 0) for i in range(6))
        cs.require(pure == predicted, ("length eight relation", pure))
        print("Square-zero element, length eight relation coordinates", pure)


def main():
    kernels = prepare()
    exclude_small_maximum(kernels)
    exclude_large_maximum(kernels)
    short_decomposition(kernels)
    exact_twenty(kernels)


if __name__ == "__main__":
    main()

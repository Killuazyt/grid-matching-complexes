"""Small checks of the dimension, relations, and modular formulas for flows.
These checks are optional. The arguments for arbitrary n are in the proofs.
"""

from collections import Counter
from itertools import combinations, permutations
from math import comb

from check_complete_ranks import rank


def parity(word):
    return (-1) ** sum(a > b for a, b in combinations(word, 2))


def signed_edge(a, b):
    return ((a, b), 1) if a < b else ((b, a), -1)


def triangle(t):
    return dict(signed_edge(i, j) for i, j in zip(t, t[1:] + t[:1]))


def exterior(x, y, sign=1):
    return ((x, y), sign) if x < y else ((y, x), -sign)


def wedge(t, u):
    return dict(
        exterior(x, y, a * b)
        for x, a in triangle(t).items()
        for y, b in triangle(u).items()
    )


def rank_table(index, columns):
    return rank(({index[k]: a for k, a in col.items()} for col in columns), 3)


def pairs(items, compatible):
    return {
        pair: i
        for i, pair in enumerate(
            pair for pair in combinations(items, 2) if compatible(*pair)
        )
    }


def check(n):
    v = tuple(range(n))

    def disjoint(a, b):
        return not set(a).intersection(b)

    edges = list(combinations(v, 2))
    coords = pairs(edges, disjoint)
    symbols = pairs(combinations(v, 3), disjoint)
    assert len(coords) == 3 * comb(n, 4)
    divs = []
    constant = []
    for e in edges:
        previous = None
        for a in v:
            if a in e:
                continue
            row = {}
            for b in v:
                if b in e or b == a:
                    continue
                f, c = signed_edge(a, b)
                h, d = exterior(e, f, c)
                row[h] = d
            divs.append(row)
            if previous is not None:
                difference = Counter(row)
                difference.subtract(previous)
                constant.append(difference)
            previous = row
    z = 3 * comb(n, 4) - (n - 3) * comb(n, 2) + comb(n - 1, 2) - 1
    assert len(coords) - rank_table(coords, divs) == z
    # A constant row divergence sums to zero on n-2 points, so it must
    # vanish outside the n = 2 mod 3 case in the matching theorem.
    correction = comb(n - 1, 2) if n % 3 == 2 else 0
    assert len(coords) - rank_table(coords, constant) == z + correction
    images = {key: wedge(*key) for key in symbols}
    assert rank_table(coords, images.values()) == z

    relations = []
    for w in combinations(v, 4):
        for t in combinations([i for i in v if i not in w], 3):
            relations.append(
                dict(exterior(w[:j] + w[j + 1 :], t, (-1) ** j) for j in range(4))
            )
    if n >= 7:
        assert rank_table(symbols, relations) == len(symbols) - z
    for a in combinations(v, 6):
        relations.append(
            {(t, u): parity(t + u) for t, u in symbols if set(t + u) == set(a)}
        )
    for rel in relations:
        total = Counter()
        for key, c in rel.items():
            for coord, d in images[key].items():
                total[coord] += c * d
        assert not any(total.values())
    assert rank_table(symbols, relations) == len(symbols) - z
    print(
        n, "skew cycles", z, "symbols", len(symbols), "relation rank", len(symbols) - z
    )
    if n % 3 != 2:
        return
    # All circulation generators on the graph lift through row divergence.
    for t in combinations(v, 3):
        cycle = triangle(t)

        def flow(i, j, cycle=cycle):
            if i == j:
                return 0
            f, a = signed_edge(i, j)
            return a * cycle.get(f, 0)

        section = {}
        for (a, b), (c, d) in coords:
            section[((a, b), (c, d))] = (
                -flow(a, c) + flow(a, d) + flow(b, c) - flow(b, d)
            )
        for row in divs:
            first = next(iter(row))
            e = next(e for e in first if all(e in pair for pair in row))
            assert (
                sum(section[p] * d for p, d in row.items()) - cycle.get(e, 0)
            ) % 3 == 0
    if n == 5:
        return
    assert n == 8
    # Span by the column-alternating arrays p_(A,B). Test all integrally
    # vanishing divergences. Check the pairing of two spanning families.
    arrays = []
    for a in combinations(v, 4):
        for bs in combinations([i for i in v if i not in a], 2):
            data = {}
            for x, y, third, w in permutations(a):
                if x > y:
                    continue
                for i, b in enumerate(bs, 1):
                    e, k = signed_edge(third, b)
                    pos, val = exterior(
                        (x, y), e, k * (-1) ** i * parity((x, y, third, w))
                    )
                    data[pos] = val
            for row in divs:
                assert sum(data.get(key, 0) * value for key, value in row.items()) == 0
            arrays.append(data)
    assert rank_table(coords, arrays) == z
    # Pair against the disjoint triangle wedges.
    gram = [
        {
            i: sum(val * array.get(key, 0) for key, val in w.items())
            for i, w in enumerate(images.values())
        }
        for array in arrays
    ]
    assert rank(gram, 3) == z
    print("K8 column-alternating array rank and pairing rank", z)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O")
    for n in range(5, 11):
        check(n)

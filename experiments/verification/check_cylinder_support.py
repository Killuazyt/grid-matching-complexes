"""Integral certificate for exact three-row cylinder support.

Python 3.9+ standard library. No input files or external packages.
Lengths always refer to numbers of columns. Homological degree is excess.
See the proof for the interpretation of the unit eliminations.
"""
from collections import defaultdict
from functools import cache


BITS = (1, 2, 4)
VERTICALS = (0, 3, 6)
SIZE = tuple(bin(i).count("1") for i in range(8))
B_RANKS = (1, 1, 2, 5, 9, 16, 31, 55, 94, 163, 273, 444, 717)
M_RANKS = {10: 2, 11: 12, 12: 44}
SINGLE = {
    4: (155, 326, 663, 1332, 2612, 5008),
    5: (295, 636, 1315, 2658, 5276),
    6: (359, 776, 1625, 3310),
}


def require(condition, tag):
    if not condition:
        raise ArithmeticError(tag)


def add(out, source, factor):
    """out += factor * source, keeping sparse dictionaries integral."""
    for key, value in source.items():
        entry = out.get(key, 0) + factor * value
        if entry:
            out[key] = entry
        else:
            out.pop(key, None)


def product(out, left, right, sign):
    for u, a in left.items():
        for v, b in right.items():
            add(out, {u+v: 1}, sign*a*b)


def indivisible(n):
    """Yield words and excesses through degree two.

    One column has just a vertical choice. Otherwise a word has the
    two end vertical choices surrounding the nonempty horizontal masks.
    """
    if n == 1:
        for v in VERTICALS:
            yield (v,), int(bool(v))-1
        return

    def grow(word, last, excess):
        if len(word) == n:
            for v in VERTICALS:
                d = excess + int(bool(v))
                if not v & last and d <= 2:
                    yield word+(v,), d
            return
        for v in range(1, 8):
            d = excess + SIZE[v]-1
            if not last & v and d <= 2:
                yield from grow(word+(v,), v, d)

    for v in VERTICALS:
        yield from grow((v,), v, int(bool(v))-1)


# projection maps an indivisible degree-zero word to its polynomial
# of letters after the triangular cancellation of contractible pairs.
projection = {}
weights = {}
relations = {}


def boundary(word, n, quadratic):
    """Internal differential and the projected two-factor differential."""
    column = {}
    polynomial = {}
    sign = 1
    for i, v in enumerate(word):
        if not v:
            continue
        if i in (0, n):
            column[word[:i]+(0,)+word[i+1:]] = sign
            sign = -sign
        elif SIZE[v] > 1:
            for bit in BITS:
                if v & bit:
                    column[word[:i]+(v ^ bit,)+word[i+1:]] = sign
                    sign = -sign
        else:
            if quadratic:
                left = word[:i]+(0,) if i > 1 else word[:i]
                right = (0,)+word[i+1:] if i < n-1 else word[i+1:]
                if left in projection and right in projection:
                    product(polynomial, projection[left], projection[right],
                            sign * (-1)**(i*(n-i)))
            sign = -sign
    return column, polynomial


def linear_pairs(sources, targets, n, quadratic=False):
    """Triangular unit pivots. Lower words are solved in increasing order."""
    pivots = {}
    free = []
    residual = []
    keep = set(targets)
    for word in sources:
        column, polynomial = boundary(word, n, quadratic)
        column = {v: a for v, a in column.items() if v in keep}
        while column:
            t = max(column)
            c = column.pop(t)
            if t not in pivots:
                require(abs(c) == 1, ("nonunit in linear part", n, word, t, c))
                pivots[t] = ({v: -c*a for v, a in column.items()},
                             {u: -c*a for u, a in polynomial.items()})
                break
            lower, terms = pivots[t]
            add(column, lower, c)
            add(polynomial, terms, c)
        else:
            free.append(word)
            residual.append(polynomial)
    return pivots, free, residual


def extend_dga(n):
    cells = defaultdict(list)
    for word, degree in indivisible(n):
        cells[degree].append(word)
    first, remaining, _ = linear_pairs(cells[0], cells[-1], n)
    require(len(first) == len(cells[-1]), ("negative degree", n))
    # Pivots in the first step have zero image in the quotient.
    second, upper, polys = linear_pairs(cells[1], remaining, n, True)
    for x in sorted(remaining):
        if x in second:
            lower, terms = second[x]
            p = terms.copy()
            for y, c in lower.items():
                add(p, projection[y], c)
            projection[x] = p
        else:
            letter = chr(ord("a")+len(weights))
            weights[letter] = n
            projection[x] = {letter: 1}
    third, _, _ = linear_pairs(cells[2], upper, n)
    relations[n] = [p for x, p in zip(upper, polys) if x not in third]
    v0 = (1, 1, 2, 1)[n-1] if n <= 4 else 0
    v1 = int(n == 4) if n <= 4 else 2*((n-1)//3+(n-2)//3)-2
    require(len(remaining)-len(second) == v0 and len(relations[n]) == v1,
            ("wrong indivisible ranks", n))
    for p in relations[n]:
        require(all(len(w) >= 2 and length(w) == n for w in p),
                ("relation not homogeneous", n))


@cache
def length(word):
    return sum(weights[a] for a in word)


def substitute(column, pivots):
    """Eliminate known rows in their creation order.

    Earlier pivot solutions may involve later pivots. The reverse
    dependence is excluded by the order of the eliminations.
    """
    todo = {r for r in column if r in pivots}
    while todo:
        row = min(todo, key=lambda r: pivots[r][0])
        todo.remove(row)
        if row not in column:
            continue
        index, replacement = pivots[row]
        add(column, replacement, column.pop(row))
        for other in replacement:
            if other in pivots:
                require(pivots[other][0] > index, "pivot order")
                todo.add(other)


def echelon(columns, order=None, kernel=False):
    """Eliminate using unit entries. Refuse unresolved residual columns.

    If kernel is true, append an identity matrix in the special rows
    (None, j). These rows never participate in pivot selection.
    """
    pivots = {}
    dependencies = []
    waiting = []
    count = 0

    def process(column):
        substitute(column, pivots)
        available = [r for r, a in column.items()
                     if abs(a) == 1 and (not kernel or r[0] is not None)]
        if available:
            row = max(available, key=order)
            c = column.pop(row)
            pivots[row] = len(pivots), {k: -c*v for k, v in column.items()}
            return
        if kernel and all(r[0] is None for r in column):
            dependencies.append({r[1]: v for r, v in column.items()})
        elif column:
            waiting.append(column)

    for j, original in enumerate(columns):
        count += 1
        column = original.copy()
        if kernel:
            column[None, j] = 1
        process(column)
    while waiting:
        previous, waiting = waiting, []
        for column in previous:
            process(column)
        require(len(waiting) < len(previous), ("nonunit residual", len(waiting)))
    if kernel:
        require(len(pivots)+len(dependencies) == count, "kernel count")
    return pivots, dependencies, count


normal = {"": {"": 1}}
basis = {0: [""]}


@cache
def reduce_word(word):
    if word in normal:
        return normal[word]
    out = {}
    for v, c in reduce_word(word[1:]).items():
        add(out, normal[word[0]+v], c)
    return out


def right_relations(n):
    """Reduce all relation times suffix words modulo smaller suffix relations."""
    for h, equations in relations.items():
        for v in basis[n-h]:
            for equation in equations:
                column = {}
                for w, t in equation.items():
                    add(column, {w[0]+u: b for u, b in reduce_word(w[1:]+v).items()}, t)
                yield column


def extend_b(n):
    candidates = [a+b for a in weights for b in basis[n-weights[a]]]
    pivots, _, _ = echelon(right_relations(n), order=lambda w: (-len(w), w))
    out = []
    for w in candidates:
        column = {w: 1}
        if w not in pivots:
            out.append(w)
        else:
            substitute(column, pivots)
        normal[w] = column
    basis[n] = out
    require(len(out) == B_RANKS[n], ("wrong B rank", n, len(out)))


def blocks(n, largest):
    """Basis of B tensor V_1 tensor B with indicated length restriction."""
    for l in range(4, largest+1):
        for i in range(len(relations[l])):
            for a in range(n-l+1):
                for u in basis[a]:
                    for v in basis[n-a-l]:
                        yield u, l, i, v


def derivative(tag, min_letter=1):
    u, l, i, v = tag
    out = {}
    for word, t in relations[l][i].items():
        for k, letter in enumerate(word):
            if weights[letter] < min_letter:
                continue
            for a, c in reduce_word(u+word[:k]).items():
                for b, q in reduce_word(word[k+1:]+v).items():
                    add(out, {(a, letter, b): 1}, t*c*q)
    return out


def kernel_basis(n):
    generators = list(blocks(n, n))
    columns = [derivative(g) for g in generators]
    _, dependencies, _ = echelon(columns, kernel=True)
    require(len(dependencies) == M_RANKS[n], ("wrong M rank", n))
    for v in dependencies:
        check = {}
        for g, c in v.items():
            add(check, columns[g], c)
        require(not check, ("incorrect kernel vector", n))
    return [{generators[g]: c for g, c in v.items()} for v in dependencies]


def single_test():
    for m, expected in SINGLE.items():
        ranks = []
        for n in range(10, 20-m):
            columns = (derivative(x, max(1, n-12)) for x in blocks(n, m))
            pivots, _, count = echelon(columns)
            require(len(pivots) == count, ("single projection", n, m))
            ranks.append(count)
        require(tuple(ranks) == expected, ("single ranks", m, ranks))
        print("Single-factor test", m, ranks)


def pair_columns(n, kernels):
    """Project products of kernel bases. Only the middle gap is multiplied."""
    for s in range(10, n-9):
        for x in kernels[s]:
            for y in kernels[n-s]:
                out = {}
                for (u, l, i, v), c in x.items():
                    if l < 7:
                        continue
                    for (p, m, j, q), a in y.items():
                        if m < 7:
                            continue
                        if l+m+length(v)+length(p) < 20:
                            if n < 22 or max(l, m) < 8:
                                continue
                        for t, k in reduce_word(v+p).items():
                            add(out, {(u, l, i, t, m, j, q): 1}, c*a*k)
                yield out


def pair_test(kernels):
    for n, expected, total in [(20, 4, 4), (21, 44, 48), (22, 268, 320)]:
        pivots, _, count = echelon(pair_columns(n, kernels))
        require((len(pivots), count) == (expected, total), ("pair test", n))
        print("Pair test", n, len(pivots), "unit pivots among", count, "columns")


def rotation_columns(n, kernels):
    for m in range(7, n-9):
        for pos in range(n):
            for i in range(len(relations[m])):
                for v in kernels[n-m]:
                    column = {}
                    for (u, w, j, t), k in v.items():
                        if w < 7:
                            continue
                        a = pos, m, i, u
                        b = (pos+m+length(u)) % n, w, j, t
                        require(a[0] != b[0], "repeated starting column")
                        add(column, {tuple(sorted((a, b))): 1}, k)
                    yield column


def rotation_test(kernels):
    for n, target in [(17, 136), (18, 1080), (19, 4940)]:
        pivots, _, count = echelon(rotation_columns(n, kernels))
        require(len(pivots) == count == target, ("rotation test", n))
        print("Rotation test", n, count, "independent columns")


def main():
    for n in range(1, 13):
        extend_dga(n)
        extend_b(n)
    print("B ranks", [len(basis[n]) for n in range(13)])
    kernels = {n: kernel_basis(n) for n in M_RANKS}
    print("M ranks", [len(v) for v in kernels.values()])
    single_test()
    pair_test(kernels)
    rotation_test(kernels)


if __name__ == "__main__":
    main()

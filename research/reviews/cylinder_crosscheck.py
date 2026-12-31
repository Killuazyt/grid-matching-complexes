"""Independent integral repeat of the cyclic-word finite tests, Python 3.9+.

Use numbered grid edges, an independent ordering of primitive generators,
explicit polynomial images through excess one, and the entire two-sided
relation ideal in the raw free letter algebra through length twelve.
"""

from collections import Counter, defaultdict
from functools import lru_cache
from itertools import product


def must(test, *info):
    if not test:
        raise ArithmeticError(info)


def accumulate(a, b, c=1):
    for k, x in b.items():
        y = a.get(k, 0) + c * x
        if y:
            a[k] = y
        elif k in a:
            del a[k]


def concatenate(a, b):
    out = {}
    for u, x in a.items():
        for v, y in b.items():
            accumulate(out, {u + v: x * y})
    return out


class Rewrite:
    """Store source relations as triangular substitutions with a decoration."""

    def __init__(self):
        self.rules = {}

    def reduce(self, col, decoration):
        while True:
            r = min(
                (r for r in col if r in self.rules),
                default=None,
                key=lambda r: self.rules[r][0],
            )
            if r is None:
                return
            _, terms, extra = self.rules[r]
            factor = col.pop(r)
            accumulate(col, terms, factor)
            accumulate(decoration, extra, factor)

    def introduce(self, col, decoration):
        self.reduce(col, decoration)
        if not col:
            return 0
        units = [r for r in col if abs(col[r]) == 1]
        if not units:
            return -1
        # A different pivot order from the original certificate.
        target = min(units)
        factor = -col.pop(target)
        self.rules[target] = (
            len(self.rules),
            {r: a * factor for r, a in col.items()},
            {k: x * factor for k, x in decoration.items()},
        )
        return 1

    def solve(self, image):
        for k in reversed(self.rules):
            _, terms, extra = self.rules[k]
            value = extra.copy()
            for r, x in terms.items():
                accumulate(value, image[r], x)
            image[k] = value


def primitive(n):
    """Encode each primitive as its simplex of sorted edge numbers.

    Column c has vertical edge numbers 5c and 5c+1 and outgoing horizontal
    numbers 5c+2, 5c+3, 5c+4. Empty terminal vertical choices are allowed.
    """
    if n == 1:
        yield ()
        yield (1,)
        yield (0,)
        return

    def walk(c, blocked, seq):
        if c == n - 1:
            yield seq
            for j in (1, 0):
                if not blocked & (3 << j) and len(seq) < n + 2:
                    yield seq + (5 * c + j,)
            return
        for m in (4, 2, 1, 6, 5, 3, 7):
            if blocked & m:
                continue
            extra = tuple(5 * c + r + 2 for r in range(3) if m >> r & 1)
            if len(seq) + len(extra) + n - 2 - c <= n + 2:
                yield from walk(c + 1, m, seq + extra)

    for m, seq in ((6, (1,)), (3, (0,)), (0, ())):
        yield from walk(0, m, seq)


def faces(n, seq):
    """(sign, linear word, left block, right block) in the free algebra."""
    for k, e in enumerate(seq):
        offset, port = divmod(e, 5)
        sign = 1 if k % 2 == 0 else -1
        shared = any(q != e and q // 5 == offset and q % 5 >= 2 for q in seq)
        if port < 2 or shared:
            yield sign, seq[:k] + seq[k + 1 :], None, None
        else:
            left = offset + 1
            back = tuple(y - 5 * left for y in seq[k + 1 :])
            yield (
                sign * (-1) ** (left * len(back)),
                None,
                (left, seq[:k]),
                (n - left, back),
            )


class DifferentialModel:
    def __init__(self):
        self.letter = []
        self.relation = []
        self.length = {}
        self.d = {}
        self.map = {}
        self.normal = {}
        self.basis = {0: [()]}
        self.normal[()] = {(): 1}
        self.checks = Counter()

    def allocate(self, n, diff=None):
        if diff is None:
            key = len(self.letter) + 1
            self.letter.append(key)
        else:
            key = len(self.relation) + 100
            self.relation.append(key)
            self.d[key] = diff
        self.length[key] = n
        return {(key,): 1}

    def degree(self, word):
        return sum(self.length[k] for k in word)

    def derivation(self, word):
        out = {}
        sign = 1
        for j, k in enumerate(word):
            if k in self.d:
                for t, c in self.d[k].items():
                    accumulate(out, {word[:j] + t + word[j + 1 :]: sign * c})
                sign *= -1
        return out

    def image(self, n, x):
        return self.map.get((n, x), {})

    def coordinates(self, n, x, targets):
        linear, extra = {}, {}
        for c, y, left, right in faces(n, x):
            if y is None:
                accumulate(extra, concatenate(self.image(*left), self.image(*right)), c)
            elif y in targets:
                linear[y] = c
        return linear, extra

    def layer(self, n, src, tgt):
        rules = Rewrite()
        free = {}
        todo = list(reversed(src))
        while todo:
            left = []
            for x in todo:
                terms, extra = self.coordinates(n, x, tgt)
                flag = rules.introduce(terms, extra)
                if flag == 0:
                    free[x] = extra
                elif flag < 0:
                    left.append(x)
            must(len(left) < len(todo), "nonunit", n, len(left))
            todo = left
        return rules, free

    @lru_cache(None)
    def words(self, n, degree=0):
        if n == 0:
            return [()] if not degree else []
        if n < 4 * degree:
            return []
        symbols = self.letter + (self.relation if degree else [])
        return [
            (a,) + w
            for a in symbols
            if self.length[a] <= n
            for w in self.words(n - self.length[a], degree - (a in self.d))
        ]

    def verify_dga(self, n, cells):
        # The missing degree-two images need only exist. Explicitly test that
        # all projected boundaries lie in the span of free degree-two boundaries.
        image2 = Rewrite()
        for w in self.words(n, 2):
            must(image2.introduce(self.derivation(w), {}) >= 0, "D2 pivots")
        for a in (1, 2):
            for x in cells[a]:
                value = {}
                for c, y, left, right in faces(n, x):
                    if y is None:
                        part = concatenate(self.image(*left), self.image(*right))
                    else:
                        part = self.image(n, y)
                    accumulate(value, part, c)
                if a == 1:
                    for w, t in self.image(n, x).items():
                        accumulate(value, self.derivation(w), -t)
                else:
                    image2.reduce(value, {})
                must(not value, "projected d", n, a, x, value)
                self.checks[a] += 1

    def build(self, n):
        cells = defaultdict(list)
        for x in primitive(n):
            cells[len(x) - n].append(x)
        r0, f0 = self.layer(n, cells[0], set(cells[-1]))
        must(len(r0.rules) == len(cells[-1]), "negative excess")
        r1, f1 = self.layer(n, cells[1], set(f0))
        out0 = {x: self.allocate(n) for x in f0 if x not in r1.rules}
        n0 = len(out0)
        r1.solve(out0)
        self.map.update({(n, x): a for x, a in out0.items() if a})
        r2, f2 = self.layer(n, cells[2], set(f1))
        out1 = {x: self.allocate(n, v) for x, v in f1.items() if x not in r2.rules}
        n1 = len(out1)
        r2.solve(out1)
        self.map.update({(n, x): a for x, a in out1.items() if a})
        self.verify_dga(n, cells)
        return n0, n1, sum(map(len, cells.values()))

    def algebra(self, n):
        rules = Rewrite()

        def columns():
            for k in self.relation:
                size = n - self.length[k]
                for i in range(size + 1):
                    for left, right in product(self.words(i), self.words(size - i)):
                        yield {left + u + right: c for u, c in self.d[k].items()}

        waiting = list(columns())
        while waiting:
            left = []
            for t in waiting:
                if rules.introduce(t, {}) < 0:
                    left.append(t)
            must(len(left) < len(waiting), "unresolved ideal relations", n)
            waiting = left
        basis = [w for w in self.words(n) if w not in rules.rules]
        self.basis[n] = basis
        for w in basis:
            self.normal[w] = {w: 1}
        rules.solve(self.normal)
        # Evaluate every raw relation with all left and right contexts again.
        for t in columns():
            out = {}
            for w, c in t.items():
                accumulate(out, self.normal[w], c)
            must(not out, "incomplete presentation", n)
        return len(basis)


def independent(columns, track=False):
    """Simultaneous low-fill integer pivots. Preserve complete source vectors."""
    from heapq import heappush, heappop

    cols = []
    coeffs = []
    rows = defaultdict(set)
    for tag, col in columns:
        for r in col:
            rows[r].add(len(cols))
        cols.append(col)
        coeffs.append({tag: 1} if track else {})
    heap = []

    def offer(j):
        col = cols[j]
        rank = min(
            (
                ((len(col) - 1) * (len(rows[r]) - 1), len(rows[r]), r)
                for r in col
                if abs(col[r]) == 1
            ),
            default=None,
        )
        if rank is not None:
            heappush(heap, (*rank, j))

    for j in range(len(cols)):
        offer(j)
    rank = 0
    while heap:
        cost, number, r, j = heappop(heap)
        pivot = cols[j]
        if not pivot or abs(pivot.get(r, 0)) != 1:
            continue
        if cost < (len(pivot) - 1) * (len(rows[r]) - 1):
            offer(j)
            continue
        rank += 1
        for k in pivot:
            rows[k].remove(j)
        cols[j] = None
        for t in list(rows[r]):
            col = cols[t]
            multiple = -col[r] * pivot[r]
            for k, y in pivot.items():
                value = col.get(k, 0) + multiple * y
                if value:
                    rows[k].add(t)
                    col[k] = value
                elif k in col:
                    rows[k].remove(t)
                    del col[k]
            if track:
                accumulate(coeffs[t], coeffs[j], multiple)
            offer(t)
        coeffs[j] = None
    must(all(not col for col in cols), "nonunit residual", len(cols), rank)
    return len(cols), rank, [v for v in coeffs if v is not None]


def derivative(m, degree, limit, cutoff=1):
    for n in range(degree + 1):
        for r in m.relation:
            t = m.length[r]
            if t > limit or n + t > degree:
                continue
            for first, last in product(m.basis[n], m.basis[degree - n - t]):
                col = {}
                for w, c in m.d[r].items():
                    for k, a in enumerate(w):
                        if m.length[a] < cutoff:
                            continue
                        left = m.normal[first + w[:k]]
                        right = m.normal[w[k + 1 :] + last]
                        for (u, p), (v, q) in product(left.items(), right.items()):
                            accumulate(col, {(a, u, v): p * q * c})
                yield (r, first, last), col


def two(m, ker, degree):
    for d in range(10, degree - 9):
        for ix, (x, y) in enumerate(product(ker[d], ker[degree - d])):
            out = {}
            for ((r, a, b), p), ((s, c, v), q) in product(x.items(), y.items()):
                i, j = m.length[r], m.length[s]
                span = degree - m.degree(a) - m.degree(v)
                if min(i, j) < 7:
                    continue
                if span < 20 and not (degree == 22 and max(i, j) >= 8):
                    continue
                for u, value in m.normal[b + c].items():
                    accumulate(out, {(r, s, u, a, v): value * p * q})
            yield (d, ix), out


def marked(m, ker, n):
    for r in reversed(m.relation):
        a = m.length[r]
        if not 7 <= a <= n - 10:
            continue
        for x, vec in enumerate(ker[n - a]):
            for i in reversed(range(n)):
                col = {}
                for (s, u, v), p in vec.items():
                    if m.length[s] < 7:
                        continue
                    j = (i + a + m.degree(u)) % n
                    must(j != i, "same root")
                    record = ((i, r, u), (j, s, v))
                    row = record if i < j else record[::-1]
                    accumulate(col, {row: p})
                yield (r, i, x), col


def checks(m):
    ker = {}
    for n in range(10, 13):
        source = dict(derivative(m, n, n))
        total, rank, basis = independent(
            ((k, v.copy()) for k, v in source.items()), True
        )
        for vec in basis:
            image = {}
            for x, p in vec.items():
                accumulate(image, source[x], p)
            must(not image, "kernel", n)
        must(len(basis) == (2, 12, 44)[n - 10], "kernel rank", n)
        ker[n] = basis
        print("Derivative", n, total, rank, len(basis), flush=True)
    for cap in (4, 5, 6):
        ranks = []
        for n in range(10, 20 - cap):
            total, rank, _ = independent(derivative(m, n, cap, max(1, n - 12)))
            must(total == rank, "single", n, cap, total, rank)
            ranks.append(rank)
        expected = {
            4: [155, 326, 663, 1332, 2612, 5008],
            5: [295, 636, 1315, 2658, 5276],
            6: [359, 776, 1625, 3310],
        }
        must(ranks == expected[cap], "single counts", cap)
        print("Single", cap, ranks, flush=True)
    for n in (20, 21, 22):
        total, rank, _ = independent(two(m, ker, n))
        must((total, rank) == ((4, 4), (48, 44), (320, 268))[n - 20], "pair", n)
        print("Pair", n, total, rank, flush=True)
    for n in (17, 18, 19):
        total, rank, _ = independent(marked(m, ker, n))
        must(total == rank == (136, 1080, 4940)[n - 17], "marking", n)
        print("Marked", n, total, rank, flush=True)


if __name__ == "__main__":
    model = DifferentialModel()
    for n in range(1, 13):
        sizes = model.build(n)
        b = model.algebra(n)
        must(
            b == (1, 1, 2, 5, 9, 16, 31, 55, 94, 163, 273, 444, 717)[n], "B rank", n, b
        )
        must(sizes[0] == (1, 1, 2, 1, 0, 0, 0, 0, 0, 0, 0, 0)[n - 1], "letters", n)
        must(sizes[1] == (0, 0, 0, 1, 2, 2, 4, 6, 6, 8, 10, 10)[n - 1], "relations", n)
        print(n, sizes, b, flush=True)
    print("DGA checks", model.checks)
    model.map.clear()
    checks(model)

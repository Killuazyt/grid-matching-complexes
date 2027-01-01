"""Independent integer replay for the marked-gap transition certificates.

Run python3 -B audit.py [maps.txt] [--flips]. The only input is the certificate.
This script imports no code from the authors' checker.
"""
from collections import defaultdict, Counter
from itertools import product
from pathlib import Path
from sys import argv


def need(value, *info):
    if not value:
        raise ValueError(info)


class Matrix(dict):
    """Sparse coordinate matrix. Keys are (output cell, input cell)."""
    def plus(self, *others):
        result = Counter(self)
        for other in others:
            result.update(other)
        return Matrix((k, c) for k, c in result.items() if c)

    def __neg__(self):
        return Matrix((k, -c) for k, c in self.items())

    def __matmul__(self, other):
        factors = defaultdict(list)
        for (j, k), y in other.items():
            factors[j].append((k, y))
        result = Counter()
        for (i, j), x in self.items():
            for k, y in factors[j]:
                result[i, k] += x*y
        return Matrix((k, c) for k, c in result.items() if c)

    def typed(self, source, target, degree=0):
        for (y, x), coeff in self.items():
            a, s = source.cells[x]
            b, t = target.cells[y]
            need(type(coeff) is int and coeff and b-a == degree and s | t == s,
                 'incorrect coefficient, degree or filtration', y, x, coeff)


class Complex:
    def __init__(self):
        self.cells = {}
        self.d = Matrix()

    def put(self, x, deg, label, *edges):
        need(x not in self.cells and 0 <= label < 8, x)
        self.cells[x] = deg, label
        for y, a in edges:
            need((y, x) not in self.d, 'repeated term', y, x)
            self.d[y, x] = a

    def id(self):
        return Matrix(((a, a), 1) for a in self.cells)

    def check(self):
        self.d.typed(self, self, -1)
        need(not self.d @ self.d, 'square')

    def sub(self, keep, shift=0):
        out = Complex()
        out.cells = {x: (q+shift, m) for x, (q, m) in self.cells.items() if keep(x)}
        out.d = Matrix(((y, x), a) for (y, x), a in self.d.items() if keep(x))
        out.check()
        return out


def strong_retract(small, large, j, q, h):
    j.typed(small, large)
    q.typed(large, small)
    h.typed(large, large, 1)
    need(large.d @ j == j @ small.d and small.d @ q == q @ large.d, 'chain maps')
    need(q @ j == small.id(), 'left inverse')
    need((j @ q).plus(large.d @ h, h @ large.d) == large.id(), 'deformation')
    need(not h @ h and not h @ j and not q @ h, 'side conditions')


def abc(family, r, size):
    """size is p+1 on A,B and exactly k on C. Positions of gamma_j are j-1."""
    c = Complex()
    if family == 'C':
        word = ((2, 4, 1), (4, 1, 2), (1, 2, 4))[r]
        need(size >= 1 and size % 3 == r)
        for j in range(size):
            c.put(('v', j), 0, word[j % 3])
        for j in range(1, size):
            c.put(('e', j), 1, word[j % 3] + word[(j-1) % 3],
                  (('v', j), 1), (('v', j-1), -1))
        anchor = (1, 0, 0)[r]
        c.put(('z', anchor), 1, 7, (('v', anchor), 1))
        c.check()
        return c

    p = size-1
    ell = int(r == 1)
    if family == 'A':
        for j in range(size):
            c.put(('v', j), 0, 2 if r == 1 and not j else 0)
        for j in range(1, size):
            c.put(('a', j), 1, 3, (('v', j), 1), (('v', j-1), -1))
            c.put(('g', j-1), 1, 6, (('v', j-1), 1))
        for kind, mask in (('mu', 3), ('nu', 6)):
            c.put((kind, p), 1, mask, (('v', p), 1))
    else:
        need(family == 'B')
        for j in range(ell, size):
            c.put(('v', j), 0, 0)
            diff = [(('v', j), 1)] + ([(('v', j-1), -1)] if j > ell else [])
            c.put(('a', j), 1, 1, *diff)
            c.put(('g', j), 1, 4, (('v', j), 1))
        if ell:
            c.put(('g', 0), 1, 5)
        c.put(('L', ell), 1, 6, (('v', ell), 1))
        c.put(('R', p), 1, 3, (('v', p), 1))
        c.put(('rL', ell), 2, 7, (('a', ell), 1), (('L', ell), -1))
        c.put(('rR', p), 2, 7, (('g', p), 1), (('R', p), -1))
    for j in range(0 if r == 2 else 1, size):
        c.put(('b', j), 1, 5 if family == 'A' else 2, (('v', j), 1))
    for j in range(1, size):
        c.put(('r', j), 2, 7, (('a', j), 1), (('b', j), -1), (('g', j-1), 1))
    c.check()
    return c


def horizontal(c):
    # Append possible bits in increasing order. Appending b to a chain z
    # gives d(z b) = (d z) b + (-1)^deg(z) z.
    y = Complex()
    for x, (q, _) in c.cells.items():
        y.put((0, x), q, 0)
    y.d = Matrix((((0, b), (0, a)), t) for (b, a), t in c.d.items())
    for bit in (1, 2, 4):
        move = {(h, x): (h+bit, x) for h, x in y.cells if not bit & c.cells[x][1]}
        lifted = { (move[b], move[a]): t for (b, a), t in y.d.items() if a in move }
        for x, z in move.items():
            q, h = y.cells[x]
            y.put(z, q+1, h+bit, (x, (-1)**q))
        y.d.update(lifted)
    def name(x):
        h, (t, j) = x
        return (str(h)+'.'+t, j)
    y.cells = {name(x): val for x, val in y.cells.items()}
    y.d = Matrix(((name(b), name(a)), t) for (b, a), t in y.d.items())
    y.check()
    return y


def cone(v, x):
    return (str(v)+'.'+x[0], x[1])


def vertical(y):
    w = y.sub(lambda x: True)
    for v in (6, 3):
        for x, (q, h) in y.cells.items():
            if not h & v:
                w.put(cone(v, x), q+1, v+h, (x, 1))
        for (b, a), c in y.d.items():
            if not y.cells[a][1] & v:
                w.d[cone(v, b), cone(v, a)] = -c
    w.check()
    return w


def lift(f, source, degree=0):
    g = Matrix(f)
    for (b, a), t in f.items():
        for v in (6, 3):
            if not source.cells[a][1] & v:
                g[cone(v, b), cone(v, a)] = (-1)**degree * t
    return g


def models(family, r, n):
    old = abc(family, r, n-1)
    raw = horizontal(old)
    # The next p increases in residues 0 and 2 only.
    size = n-int(family in 'AB' and r == 1)
    next_state = abc(family, (r+1) % 3, size).sub(lambda x: True, 1)
    keep = {'a', 'b', 'g', 'v', 'e', 'r'}
    red = next_state.sub(lambda x: x[0] in keep)
    w = vertical(red)
    b = next_state
    p = n-2
    if family == 'C':
        anchors = [pos for kind, pos in b.cells if kind == 'z']
        for (kind, i), (_, m) in red.cells.items():
            if kind == 'v' and m in (1, 4) and i not in anchors:
                b.put(('extra', i), 2, 7)
        need(len(b.cells)-2*size == 2*(n-1)//3, 'wrong c_k')
    else:
        extra_count = p+int(r == 2)
        for v in (3, 6):
            # Only vertices of label 0 get cone cells. The special vertex
            # of label 2 on A cannot support one.
            sites = sorted(i for (t, i), (q, h) in red.cells.items() if t == 'v' and h == 0)
            sites.pop(0 if family == 'B' and v == 6 else -1)
            need(len(sites) == extra_count, 'wrong s_k')
            for i in sites:
                base = ('y.'+str(v), i)
                b.put(base, 2, v)
                if family == 'B':
                    b.put(('u.'+str(v), i), 3, 7, (base, 1))
    b.check()
    return old, raw, red, w, b


def read_tables(path):
    data = defaultdict(dict)
    for line in path.read_text(encoding='ascii').splitlines():
        tag, typ, row, col, sign, *words = line.split()
        need(tag in {x+str(r) for x in 'ABC' for r in range(3)})
        need(typ in set('JQKMI') and sign in {'-1', '1'} and words)
        for word in words:
            need((word[0], len(word)) in {('<', 4), ('>', 4), ('=', 3)})
            gaps = tuple(map(int, word[1:]))
            need(max(gaps) <= (4 if tag[0] == 'C' else 2))
            key = typ, row, col, word[0], gaps
            need(key not in data[tag], 'repeated key', tag, key)
            data[tag][key] = int(sign)
    return data


def expand(tag, n, entries, covered):
    # Invert a word by listing lengths of its gaps, rather than
    # determining a dictionary key separately for each pair of positions.
    d = 3 if tag[0] == 'C' else 1
    def options(g):
        return (g,) if g < 2 else range(g, n, d)
    out = {s: Matrix() for s in 'JQKMI'}
    for key, coeff in entries.items():
        t, row, col, order, gaps = key
        for pre in product(*(options(x) for x in gaps[:-1])):
            left = pre[0]
            right = pre[0] if order == '=' else left + 1 + pre[1]
            if n-right-1 not in options(gaps[-1]):
                continue
            i, j = (right, left) if order == '>' else (left, right)
            pair = (row, i), (col, j)
            need(pair not in out[t], 'overlapping words')
            out[t][pair] = coeff
            covered.add((tag, key))
    return [out[t] for t in 'JQKMI']


def replay(family, r, n, tables, covered, profiles):
    tag = family+str(r)
    x, y, z, w, b = models(family, r, n)
    signatures(tag, n, (x, y, z, w, b), profiles)
    j, q, h, m, inv = expand(tag, n, tables[tag], covered)
    strong_retract(z, y, j, q, h)
    strong_retract(b, w, m, inv, Matrix())
    # A separate end-to-end check with the full, unreduced T.
    t = vertical(y)
    strong_retract(b, t, lift(j, z) @ m, inv @ lift(q, y), lift(h, y, 1))
    return sum(len(c.cells) for c in (x, y, z, w, b)), len(t.cells)


def constant(tag):
    c = Complex()
    def put(name, q, mask, *diff):
        c.put((name, 0), q, mask, *[((x, 0), t) for x, t in diff])
    if tag in ('J7', 'J3'):
        put('p', 0, int(tag[1]))
    elif tag == 'C0':
        put('p', 0, 3)
        put('z', 1, 7, ('p', 1))
    elif tag == 'E':
        put('5', 0, 5)
        put('6', 0, 6)
        put('e', 1, 7, ('6', 1), ('5', -1))
    else:
        need(tag in ('D', 'G'))
        put('p', 0, 0)
        for s in ([4, 3] if tag == 'D' else [1, 2, 6]):
            put(str(s), 1, s, ('p', 1))
        rel = [('4', 1), ('3', -1)] if tag == 'D' else [('1', 1), ('6', -1)]
        put('r', 2, 7, *rel)
    c.check()
    return c


def constant_target(tag):
    if tag == 'J7':
        return abc('A', 0, 1)
    if tag == 'C0':
        return abc('C', 1, 1).sub(lambda x: True, 1)
    if tag == 'D':
        return constant('E').sub(lambda x: True, 2)
    if tag == 'G':
        b = abc('B', 0, 1).sub(lambda x: True, 1)
        b.put(('y', 0), 2, 3)
        b.put(('u', 0), 3, 7, (('y', 0), 1))
    else:
        b = constant('D' if tag == 'J3' else 'G')
        b.put(('extra', 0), 1, 6 if tag == 'J3' else 3)
    b.check()
    return b


def contract(c):
    # Repeatedly cancel a unit arrow with equal labels. Test every step,
    # including the chain homotopy reassembled on the original input.
    initial = c
    j, q, h = c.id(), c.id(), Matrix()
    while True:
        pivot = next(((b, a, coeff) for (b, a), coeff in c.d.items()
                      if abs(coeff) == 1 and c.cells[b][1] == c.cells[a][1]), None)
        if pivot is None:
            break
        b, a, t = pivot
        k = Matrix({(a, b): t})
        smaller = Complex()
        smaller.cells = {x: data for x, data in c.cells.items() if x not in (b, a)}
        inclusion = c.id().plus(-(k @ c.d)) @ smaller.id()
        projection = smaller.id() @ c.id().plus(-(c.d @ k))
        smaller.d = projection @ c.d @ inclusion
        smaller.check()
        strong_retract(smaller, c, inclusion, projection, k)
        j, q, h = j @ inclusion, projection @ q, h.plus(j @ k @ q)
        c = smaller
    strong_retract(c, initial, j, q, h)
    return c, j, q, h


def constant_maps(tag):
    raw = vertical(horizontal(constant(tag)))
    red, j, q, h = contract(raw)
    goal = constant_target(tag)
    # Images of the desired generators after contraction. Each string
    # denotes one signed basis term of the reduced raw complex.
    images = {
        'J7': {'v': '0.p', 'mu': '3.0.p', 'nu': '6.0.p'},
        'J3': {'p': '0.p', '3': '3.0.p', '4': '4.p',
               'r': '3.4.p', 'extra': '6.0.p -4.p'},
        'D': {'5': '5.p', '6': '6.p', 'e': '7.p'},
        'E': {'p': '0.5', '1': '1.6', '2': '2.5', '6': '6.0.6',
              'r': '6.1.6', 'extra': '3.0.6 -1.6'},
        'G': {'v': '0.2', 'a': '1.6', 'g': '-4.2', 'L': '6.0.2',
              'R': '3.0.2', 'rL': '6.1.6', 'rR': '-3.4.2',
              'y': '3.p 3.0.2', 'u': '7.p 3.4.2'},
        'C0': {'v': '4.p', 'z': '3.4.p'}
    }[tag]
    main, extra = Matrix(), Matrix()
    for name, terms in images.items():
        for i, t in enumerate(terms.split()):
            component = extra if i else main
            component[(t.lstrip('-'), 0), (name, 0)] = -1 if t.startswith('-') else 1
    m = main.plus(extra)
    transpose = Matrix(((x, y), t) for (y, x), t in main.items())
    inv = transpose.plus(-(transpose @ extra @ transpose))
    strong_retract(goal, red, m, inv, Matrix())
    strong_retract(goal, raw, j @ m, inv @ q, h)
    return raw, goal, j @ m, inv @ q, h


def check_constant(tag):
    raw, goal, *_ = constant_maps(tag)
    print(f'{tag}: {len(raw.cells)} raw cells -> {len(goal.cells)} target cells')


def signatures(tag, n, five, store):
    # Compare all active generators, degrees, masks and differentials
    # on the five models for pairs having the same capped gaps.
    period = 3 if tag[0] == 'C' else 1
    def residue(x):
        return x if x < 2 else ('long', x % period)
    basis = defaultdict(list)
    diff = defaultdict(list)
    for index, model in enumerate(five):
        for (s, a), (q, v) in model.cells.items():
            need(0 <= a < n)
            basis[a].append((index, s, q, v))
        for ((s, a), (t, b)), c in model.d.items():
            diff[a, b].append((index, s, t, c))
    basis = {i: tuple(sorted(arr)) for i, arr in basis.items()}
    for a, b in product(range(n), repeat=2):
        i, j = sorted((a, b))
        key = (tag, (a>b)-(a<b), residue(i), residue(j-i-1), residue(n-j-1))
        value = (basis.get(a, ()), basis.get(b, ()), tuple(sorted(diff[a, b])))
        need(store.setdefault(key, value) == value, 'profile mismatch', key, n, a, b)


def negative_controls(data):
    """Reverse each sign separately in memory and replay at the shortest size."""
    caught = Counter()
    for tag, records in data.items():
        for key in records:
            _, _, _, order, gaps = key
            n = sum(gaps) + (1 if order == '=' else 2)
            records[key] *= -1
            try:
                replay(tag[0], int(tag[1]), n, data, set(), {})
            except ValueError as error:
                failure = error.args[0][0]
                need(failure in {'chain maps', 'deformation', 'left inverse',
                                 'side conditions'}, 'unexpected failure', failure)
                caught[failure] += 1
            else:
                raise ValueError(('undetected sign change', tag, key))
            finally:
                records[key] *= -1
    print('Rejected individual sign changes', sum(caught.values()), dict(caught))


def main():
    args = [x for x in argv[1:] if x != '--flips']
    need(len(args) <= 1, 'expected at most one certificate')
    path = Path(args[0]) if args else Path(__file__).resolve().parents[3]/'experiments'/'verification'/'three_cutoff'/'maps.txt'
    data = read_tables(path)
    covered = set()
    profiles = {}
    small = Counter()
    large = Counter()
    for family in 'ABC':
        cutoff = 29 if family == 'C' else 17
        period = 3 if family == 'C' else 1
        for n in [*range(2, cutoff + 2*period + 1), 41, 42, 43]:
            residues = [(n-1) % 3] if family == 'C' else ([0] if n == 2 else [0, 1, 2])
            for r in residues:
                count, raw = replay(family, r, n, data,
                                    covered if n <= cutoff else set(), profiles)
                totals = small if n <= cutoff else large
                totals.update(cases=1, cells=count, full_T=raw)
    need(covered == {(tag, key) for tag, group in data.items() for key in group})
    print('Through cutoff', dict(small), 'certificate keys', len(covered))
    print('Beyond cutoff', dict(large))
    print('Different profiles', len(profiles), dict(Counter(x[0] for x in profiles)))
    for tag in ['J7', 'J3', 'D', 'E', 'G', 'C0']:
        check_constant(tag)
    if '--flips' in argv[1:]:
        negative_controls(data)


if __name__ == '__main__':
    main()

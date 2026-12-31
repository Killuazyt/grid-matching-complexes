"""Independent implementation of the four-row bottom-line transfer.

Standalone, no project imports. Part of the elementary labelled-pivot routine
is shared with the independent three-row checker. Requires Python 3.10+.
By default read the link potentials in the support proof from this workspace,
or supply that Markdown file as the sole argument.
"""

import re
import sys
from pathlib import Path
from collections import Counter
from heapq import heappop, heappush
from itertools import product

if not __debug__:
    raise RuntimeError("Use ordinary Python for the chain checks")
path = (
    Path(sys.argv[1])
    if len(sys.argv) > 1
    else Path(__file__).resolve().parent / "../proofs/four-row-support.md"
)
part = path.read_text().split(r"V=\begin{pmatrix}", 1)[1].split(r"\end{pmatrix}", 1)[0]
weights = list(map(int, re.findall(r"-?\d+", part)))
assert len(weights) == 81
V = {
    sum(1 << i for i, x in enumerate(w) if x == "D"): v
    for w, v in zip(product("RDP", repeat=4), weights)
    if "P" not in w
}
assert len(V) == 16 and V[0] == 1


def add(u, v, t=1):
    for a, b in v.items():
        z = u.get(a, 0) + t * b
        if z:
            u[a] = z
        else:
            u.pop(a, None)
    return u


def scale(u, c):
    return {a: b * c for a, b in u.items() if c * b}


def lin(f, v):
    w = {}
    for a, b in v.items():
        add(w, f[a], b)
    return w


def inside(i, j):
    return i & ~j == 0


class Complex:
    def __init__(self):
        self.dim = {}
        self.m = {}
        self.d = {}
        self.n = 0

    def cell(self, a, r, m, d=None):
        if a is None:
            a = self.n
            self.n += 1
        assert a not in self.d
        self.dim[a] = r
        self.m[a] = m
        self.d[a] = {} if d is None else d.copy()
        return a

    def check(self):
        for a, d in self.d.items():
            for b in d:
                assert self.dim[b] + 1 == self.dim[a] and inside(
                    self.m[b], self.m[a]
                ), (a, b)
            assert not lin(self.d, d), (a, d)

    def cone(self, e):
        # The actual new boundary. There is no perturbation formula here.
        eligible = [a for a, m in self.m.items() if not e & m]
        copies = {a: self.cell(None, self.dim[a] + 1, self.m[a] | e) for a in eligible}
        for a, c in copies.items():
            self.d[c] = {a: 1, **{copies[b]: -t for b, t in self.d[a].items()}}
        return copies

    def retire(self, bits):
        for a in self.m:
            self.m[a] &= ~bits

    def simplify(self):
        # The pair a, d(a) is a contractible subcomplex in its common mask.
        # Projection replaces b by -p times the other terms of d(a).
        rows = {a: set() for a in self.d}
        todo = []

        def cost(a, b):
            return (len(self.d[a]) - 1) * (len(rows[b]) - 1)

        def push(a, b):
            heappush(todo, (cost(a, b), a, b))

        for a, col in self.d.items():
            for b in col:
                rows[b].add(a)
        for a, col in self.d.items():
            for b, t in col.items():
                if self.m[a] == self.m[b] and abs(t) == 1:
                    push(a, b)
        while todo:
            price, a, b = heappop(todo)
            p = self.d.get(a, {}).get(b, 0)
            if abs(p) != 1:
                continue
            if cost(a, b) > price:
                push(a, b)
                continue
            sub = scale(self.d[a], -p)
            del sub[b]
            for i in self.d[a]:
                rows[i].remove(a)
            for i in self.d[b]:
                rows[i].remove(b)
            for c in rows[b]:
                w = self.d[c]
                x = w.pop(b)
                for i, t in sub.items():
                    y = w.get(i, 0) + x * t
                    if y:
                        w[i] = y
                        rows[i].add(c)
                        if abs(y) == 1 and self.m[i] == self.m[c]:
                            push(c, i)
                    else:
                        w.pop(i)
                        rows[i].remove(c)
            for c in rows[a]:
                del self.d[c][a]
            for z in (self.d, self.m, self.dim, rows):
                del z[a], z[b]
        self.check()


HORD = (8, 4, 2, 1)
VERT = (3, 6, 12)
MASKS = tuple(range(16))
stats = Counter()


def horizontal(X):
    for b in HORD:
        X.cone(17 * b)
        X.retire(b)
        X.check()
        X.simplify()
    for a, m in X.m.items():
        assert not m & 15
        X.m[a] = m >> 4
    X.check()
    return X


def transfer(X):
    horizontal(X)
    for e in VERT:
        X.cone(e)
        X.check()
        X.simplify()
    return X


def dual(X, offset=0):
    Y = Complex()
    dst = {a: Y.cell(None, offset - X.dim[a], X.m[a] ^ 15) for a in X.d}
    for a, col in X.d.items():
        for b, t in col.items():
            Y.d[dst[b]][dst[a]] = t
    Y.check()
    return Y


def wedge_bit(u, b):
    return (-1) ** ((u & (b - 1)).bit_count())


def fiber(X, S, t, selector=None):
    # f maps into the unshifted cubes. First prove f is a chain map
    # in those gradings, and only then form and test the fiber.
    if selector is None:
        selector = lambda d: V[S] - 3 * (S.bit_count() - d) < t
    picked = [a for a in X.d if X.m[a] == S and selector(X.dim[a])]
    if not picked:
        return
    stats["nonempty fibers"] += 1
    stats["cube terms"] += len(picked)
    cube = Complex()
    f = {a: {} for a in X.d}
    for a in picked:
        for u in range(16):
            if u & S:
                continue
            d = {(a, u ^ b): wedge_bit(u, b) for b in HORD if b & u}
            cube.cell((a, u), X.dim[a] + u.bit_count(), S | u, d)
        f[a][a, 0] = 1
    cube.check()
    for a in sorted(X.d, key=X.dim.get):
        label = X.m[a]
        rhs = lin(f, X.d[a])
        if label != S and inside(S, label):
            # The largest additional bit contracts this restricted cube.
            b = 1 << ((label ^ S).bit_length() - 1)
            f[a] = {
                (root, u | b): wedge_bit(u, b) * c
                for (root, u), c in rhs.items()
                if not b & u
            }
        assert lin(cube.d, f[a]) == rhs, (
            S,
            t,
            a,
            X.dim[a],
            X.m[a],
            X.d[a],
            rhs,
            lin(cube.d, f[a]),
            picked,
        )
        assert all(cube.dim[j] == X.dim[a] and inside(cube.m[j], label) for j in f[a])
        stats["map columns"] += 1
    shift = {j: X.cell(None, cube.dim[j] - 1, cube.m[j]) for j in cube.d}
    for j, col in cube.d.items():
        X.d[shift[j]] = {shift[r]: -val for r, val in col.items()}
    for a, col in f.items():
        X.d[a].update({shift[r]: val for r, val in col.items()})
    X.check()
    X.simplify()


def truncate(X, t):
    Z = dual(horizontal(horizontal(X)), 4)
    for mask in MASKS:
        fiber(Z, mask, t)
    return horizontal(dual(Z))


def restore(key):
    X = Complex()
    for d, m, col in key:
        X.cell(None, d, m, dict(col))
    X.check()
    return X


def components(X, t, scale_shift=3):
    adj = {x: set(col) for x, col in X.d.items()}
    for x, col in X.d.items():
        for y in col:
            adj[y].add(x)
    while adj:
        part, queue = set(), [next(iter(adj))]
        while queue:
            x = queue.pop()
            if x not in part:
                part.add(x)
                queue.extend(adj.pop(x) - part)
        vertices = sorted(part, key=lambda x: (X.m[x], X.dim[x], x))
        index = {x: i for i, x in enumerate(vertices)}
        a = min(X.dim[x] for x in vertices)
        key = tuple(
            (
                X.dim[x] - a,
                X.m[x],
                tuple(sorted((index[y], c) for y, c in X.d[x].items())),
            )
            for x in vertices
        )
        yield t + scale_shift * a, key


def build():
    start = (1, ((0, 15, ()),))
    nodes = [start]
    lookup = {start: 0}
    A, c = [], []
    for t, key in nodes:
        if len(nodes) > 200 or len(key) > 400:
            raise ArithmeticError(("automaton too large", len(nodes), len(key)))
        X = restore(key)
        X.retire(15)
        X.simplify()
        assert not any(X.d.values())
        c.append(sum(-3 * X.dim[x] == t for x in X.d))
        Y = truncate(transfer(restore(key)), t - 4)
        row = Counter()
        for state in components(Y, t - 4):
            if state not in lookup:
                lookup[state] = len(nodes)
                nodes.append(state)
            row[lookup[state]] += 1
        A.append(row)
    assert len(A) == len(nodes)
    print("Nodes", len(nodes), "largest", max(len(key) for t, key in nodes))
    print("Maps", dict(stats))
    return A, c


def check(A, c):
    def apply(vec):
        return tuple(sum(n * vec[j] for j, n in row.items()) for row in A)

    def values(v):
        w = tuple(v)
        while True:
            yield w
            w = apply(w)

    # Apply A to the terminal column. Test the scalar relation as well as
    # the stronger identity from the whole vector.
    stream = values(c)
    vectors = [next(stream) for _ in range(len(A) + 17)]
    u = [v[0] for v in vectors]
    assert u[:16] == [0, 1, 0, 0, 6, 0, 0, 15, 0, 0, 27, 0, 0, 43, 0, 0]
    for n in range(7, 7 + len(A)):
        assert u[n + 9] - 3 * u[n + 6] + 3 * u[n + 3] - u[n] == 0
    full = [
        n
        for n in range(len(vectors) - 9)
        if all(
            z - 3 * y + 3 * x - w == 0
            for w, x, y, z in zip(
                vectors[n], vectors[n + 3], vectors[n + 6], vectors[n + 9]
            )
        )
    ]
    print("Initial values", u[:16])
    print("Scalar third differences at", 7, "through", 6 + len(A), "are zero")
    assert full and full[0] == 5
    if full:
        print("A^n(A^3-I)^3c = 0 first at n =", full[0])
    print("Checks passed.")


if __name__ == "__main__":
    check(*build())

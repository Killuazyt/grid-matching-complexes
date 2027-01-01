"""Check filtered integral invariants against the draft's claimed state outputs.

Evaluation uses sparse unit elimination, with no prescribed basis of homology,
no horizontal projection formulas, and no assembled transition maps.
The compared invariants alone do not certify chain equivalence.
Run from this directory with python3 -B integral_diagrams.py.
"""

from collections import Counter, defaultdict
from graph_checks import edges, match_poly
from functools import lru_cache


def mirror(i):
    return (i & 2) | ((i & 1) << 2) | ((i & 4) >> 2)


def bits(i):
    return bin(i).count("1")


class Matrix:
    def __init__(self):
        self.dim = []
        self.lab = []
        self.boundary = []

    def __len__(self):
        return len(self.dim)

    def add(self, q, l, *pairs):
        k = len(self)
        self.dim.append(q)
        self.lab.append(l)
        self.boundary.append({i: a for i, a in pairs if a and i is not None})
        return k

    def check(self):
        for j, ds in enumerate(self.boundary):
            dd = Counter()
            for i, a in ds.items():
                assert self.dim[i] + 1 == self.dim[j] and not (
                    self.lab[i] & ~self.lab[j]
                )
                for t, b in self.boundary[i].items():
                    dd[t] += a * b
            assert not any(dd.values())

    def plus(self, X, r=0, reflect=False):
        offset = len(self)
        self.dim.extend(q + r for q in X.dim)
        self.lab.extend(mirror(l) if reflect else l for l in X.lab)
        self.boundary.extend(
            {i + offset: a for i, a in col.items()} for col in X.boundary
        )

    def edge(self, e):
        new = {}
        for i in sorted(range(len(self)), key=self.dim.__getitem__):
            if not (e & self.lab[i]):
                new[i] = self.add(
                    self.dim[i] + 1,
                    e | self.lab[i],
                    (i, 1),
                    *((new[h], -v) for h, v in self.boundary[i].items()),
                )

    def sizes(self):
        return Counter(zip(self.dim, self.lab))

    def append(self):
        Y = Matrix()
        Y.plus(self)
        # Add the verticals FIRST. The orientation always puts the new edge first.
        # Old column rows have weights 1,2,4 and new rows 8,16,32.
        for e in (48, 24, 9, 18, 36):
            Y.edge(e)
        Y.lab = [l >> 3 for l in Y.lab]
        Y.check()
        return Y

    def reduce(self):
        # A Schur step removes a unit pair column c -> row i.
        # The inclusion of labels is never reversed because their masks agree.
        D = [d.copy() for d in self.boundary]
        incoming = [set() for _ in D]
        for j, ds in enumerate(D):
            for i in ds:
                incoming[i].add(j)
        active = [True] * len(D)
        while True:
            changed = False
            for c in reversed(range(len(D))):
                if not D[c]:
                    continue
                i = min(
                    (
                        r
                        for r, v in D[c].items()
                        if self.lab[r] == self.lab[c] and abs(v) == 1
                    ),
                    key=lambda r: len(incoming[r]),
                    default=None,
                )
                if i is None:
                    continue
                changed = True
                assert active[c] and active[i]
                unit = D[c][i]
                for j in tuple(incoming[i]):
                    if c == j:
                        continue
                    mul = D[j][i] * unit
                    for r, v in D[c].items():
                        x = D[j].get(r, 0) - mul * v
                        if x:
                            D[j][r] = x
                            incoming[r].add(j)
                        else:
                            del D[j][r]
                            incoming[r].remove(j)
                for j in incoming[c]:
                    del D[j][c]
                for j in (i, c):
                    for r in D[j]:
                        incoming[r].remove(j)
                    D[j].clear()
                    active[j] = False
            if not changed:
                break
        keep = [j for j, yes in enumerate(active) if yes]
        loc = {j: i for i, j in enumerate(keep)}
        Y = Matrix()
        for j in keep:
            Y.add(self.dim[j], self.lab[j], *((loc[r], v) for r, v in D[j].items()))
        Y.check()
        assert all(
            Y.lab[j] != Y.lab[r] for j, col in enumerate(Y.boundary) for r in col
        ), "nonunit residual"
        return Y


def model(state):
    X = Matrix()
    a = X.add
    name, k = state
    if name == "J":
        a(0, k)
    elif name == "D":
        x = a(0, 0)
        u = a(1, 4, (x, 1))
        v = a(1, 3, (x, 1))
        a(2, 7, (u, 1), (v, -1))
    elif name == "G":
        x = a(0, 0)
        u, v, w = [a(1, l, (x, 1)) for l in (1, 2, 6)]
        a(2, 7, (u, 1), (w, -1))
    elif name == "E":
        u, v = a(0, 5), a(0, 6)
        a(1, 7, (v, 1), (u, -1))
    elif name == "C":
        if not k:
            u = a(0, 3)
            a(1, 7, (u, 1))
        else:
            colours = [1 << ((i + k + 1) % 3) for i in range(k)]
            nodes = [a(0, l) for l in colours]
            for i in range(1, k):
                a(1, colours[i - 1] | colours[i], (nodes[i], 1), (nodes[i - 1], -1))
            a(1, 7, (nodes[k // 2], 1))
    elif name in ("A", "B"):
        p = (2 * k + 1) // 3
        l = int(k % 3 == 1)
        I = range(int(k % 3 != 2), p + 1)
        if name == "A":
            v = [a(0, 2 if i == 0 and l else 0) for i in range(p + 1)]
            alpha = {i: a(1, 3, (v[i], 1), (v[i - 1], -1)) for i in range(1, p + 1)}
            beta = {i: a(1, 5, (v[i], 1)) for i in I}
            gamma = {i: a(1, 6, (v[i - 1], 1)) for i in range(1, p + 1)}
            for mask in (3, 6):
                a(1, mask, (v[p], 1))
        else:
            v = [None] * l + [a(0, 0) for i in range(l, p + 1)]
            alpha = {
                i: a(1, 1, (v[i], 1), (v[i - 1] if i else None, -1))
                for i in range(l, p + 1)
            }
            beta = {i: a(1, 2, (v[i], 1)) for i in I}
            gamma = {
                i: a(1, 5 if l and i == 1 else 4, (v[i - 1], 1))
                for i in range(1, p + 2)
            }
            L = a(1, 6, (v[l], 1))
            R = a(1, 3, (v[p], 1))
            a(2, 7, (alpha[l], 1), (L, -1))
            a(2, 7, (gamma[p + 1], 1), (R, -1))
        for i in range(1, p + 1):
            a(2, 7, (alpha[i], 1), (beta[i], -1), (gamma[i], 1))
    else:
        raise ValueError(state)
    X.check()
    return X


def rules(state):
    name, k = state
    J3, J6, J7, D, E, G = ("J", 3), ("J", 6), ("J", 7), ("D", 0), ("E", 0), ("G", 0)
    # (state, degree shift, reflection, multiplicity)
    standard = {
        J7: [(("A", 0), 0, False, 1)],
        J3: [(D, 0, False, 1), (J6, 1, False, 1)],
        J6: [(D, 0, True, 1), (J3, 1, False, 1)],
        D: [(E, 2, False, 1)],
        E: [(G, 0, False, 1), (J3, 1, False, 1)],
        G: [(("B", 0), 1, False, 1), (("C", 0), 2, False, 1)],
    }
    if state in standard:
        return standard[state]
    s = (2 * k + 2) // 3
    c = 2 * k // 3
    X = [((name, k + 1), 1, False, 1)]
    if name == "A":
        return X + [(J3, 2, False, s), (J6, 2, False, s)]
    if name == "B":
        return X + [(("C", 0), 2, False, s), (("C", 0), 2, True, s)]
    if name == "C":
        return X + [(J7, 2, False, c)]
    raise ValueError(state)


def step(counts):
    result = Counter()
    for (state, r, reflect), number in counts.items():
        for next_state, shift, turn, pieces in rules(state):
            if pieces:
                result[next_state, r + shift, turn ^ reflect] += number * pieces
    return result


def assemble(counts):
    X = Matrix()
    for (state, r, reflect), number in counts.items():
        for _ in range(number):
            X.plus(model(state), r, reflect)
    X.check()
    return X


# Enumerate all nested lower ideals in the boundary Boolean lattice.
ideals = [
    m
    for m in range(256)
    if all(
        not (m >> s & 1) or all(m >> t & 1 for t in range(8) if t & s == t)
        for s in range(8)
    )
]
pairs = [(i, j) for i in ideals for j in ideals if i & j == j]
intervals = sorted({i ^ j for i, j in pairs})
assert len(ideals) == 20 and len(pairs) == 168


def rank_with_unit_pivots(rows):
    # Streaming exact integral column reduction.
    # Postpone a nonunit residual until the next successful pivot. Stop if any survive.
    # Unit pivots throughout certify free cokernel, independently of the field.
    todo = [v.copy() for v in rows if v]
    basis = {}
    postponed = []
    while todo:
        v = todo.pop()
        while True:
            r = next((r for r in v if r in basis), None)
            if r is None:
                break
            b = basis[r]
            m = v[r] * b[r]
            for t, x in b.items():
                y = v.get(t, 0) - m * x
                if y:
                    v[t] = y
                else:
                    v.pop(t, None)
        if not v:
            continue
        pivot = next((r for r in v if abs(v[r]) == 1), None)
        if pivot is None:
            postponed.append(v)
        else:
            basis[pivot] = v
            if postponed:
                todo.extend(postponed)
                postponed.clear()
    if postponed:
        raise ValueError(("No unit in residual", postponed[:3]))
    return len(basis)


def profile(X, s):
    # Use a sole interval for all pairs giving the same difference of lower ideals.
    d = defaultdict(list)
    selected = [s >> l & 1 for l in X.lab]
    count = Counter(q for i, q in enumerate(X.dim) if selected[i])
    for j, col in enumerate(X.boundary):
        if selected[j]:
            d[X.dim[j]].append({r: v for r, v in col.items() if selected[r]})
    for q, columns in d.items():
        rank = rank_with_unit_pivots(columns)
        count[q] -= rank
        count[q - 1] -= rank
    assert all(r >= 0 for r in count.values())
    return +count


def compare(Y, X):
    assert Y.sizes() == X.sizes(), (Y.sizes() - X.sizes(), X.sizes() - Y.sizes())
    for s in intervals:
        a = profile(Y, s)
        b = profile(X, s)
        assert a == b, (s, a, b)


def raw_grid(n):
    X = Matrix()
    X.add(0, 0)
    # No reductions here. All matchings occur in the basis simultaneously.
    for i, j in reversed(edges(n)):
        X.edge((1 << i) | (1 << j))
    assert len(X) == sum(match_poly(n))
    X.lab = [l >> (3 * n - 3) for l in X.lab]
    X.check()
    return X


def test_states(max_k=100):
    states = [("J", 7), ("J", 3), ("D", 0), ("E", 0), ("G", 0)]
    states += [(name, k) for k in range(101) for name in ("A", "B", "C")]
    total = count = 0
    for state in states:
        X = model(state)
        Y = X.append()
        total += len(Y)
        if state[1] > max_k and state[0] in ("A", "B", "C"):
            continue
        try:
            Z = assemble(step({(state, 0, False): 1}))
            compare(Y.reduce(), Z)
        except Exception:
            print("Failure at", state)
            raise
        count += 1
    assert len(states) == 308 and total == 288721
    print("raw generator count", total, "on", len(states), "inputs")
    print(
        "all",
        len(pairs),
        "lower-ideal quotients,",
        len(intervals),
        "distinct differences,",
        count,
        "transitions",
    )


def test_grids(last=12):
    X = model(("J", 7))
    counts = {(("J", 7), 0, False): 1}
    for n in range(1, last + 1):
        X = X.append().reduce()
        counts = step(counts)
        Z = assemble(counts)
        compare(X, Z)
        actual = ""
        if n <= 6:
            raw = raw_grid(n)
            compare(raw.reduce(), Z)
            actual = str(len(raw)) + " explicit matching chains"
        print(
            "length",
            n,
            "size",
            len(X),
            "full H in size grading",
            dict(profile(X, 255)),
            actual,
            flush=True,
        )


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without optimization to enable checks")
    test_states()
    test_grids()

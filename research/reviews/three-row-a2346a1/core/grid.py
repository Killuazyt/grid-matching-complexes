"""Integral edge insertion and unit cancellation versus all eight predicted ranks.

No precomputed data or nonstandard libraries. Exponents are matching sizes.
This tests finite cases. Equality of restriction ranks alone would not imply
a homotopy equivalence of diagrams.
"""
from collections import Counter
from functools import lru_cache

if not __debug__:
    raise RuntimeError("Run without -O")


def add(d, j, value):
    d[j] = d.get(j, 0) + value
    if not d[j]:
        del d[j]


def check(C):
    for q, L, d in C:
        dd = {}
        for j, a in d.items():
            assert a and C[j][0] == q-1 and (C[j][1] & ~L) == 0
            for k, b in C[j][2].items():
                add(dd, k, a*b)
        assert not dd


def cancel(C):
    """Quotient by pairs (i,d i) with a unit entry at the same label."""
    check(C)
    gone, rules = set(), {}
    def project(raw):
        pending, out = dict(raw), {}
        while pending:
            j, a = pending.popitem()
            if j in gone:
                continue
            if j not in rules:
                add(out, j, a)
            else:
                for k, b in rules[j].items():
                    add(pending, k, a*b)
        return out
    for i in sorted(range(len(C)), key=lambda t: C[t][0]):
        q, L, d = C[i]
        current = project(d)
        for j, a in current.items():
            if abs(a) == 1 and L == C[j][1]:
                gone.add(i)
                rules[j] = {k: -a*b for k, b in current.items() if k != j}
                break
    keep = [i for i in range(len(C)) if i not in gone and i not in rules]
    idx = {i: k for k, i in enumerate(keep)}
    out = [(C[i][0], C[i][1], {idx[j]: a for j, a in project(C[i][2]).items()})
           for i in keep]
    check(out)
    return out


def insert(C, e, live):
    """Add an edge with two endpoint bits e. Retain only live vertex labels."""
    old = [(q, L & live, d) for q, L, d in C]
    choices = [i for i, (_, L, _) in enumerate(C) if not L & e]
    copy = {i: len(C)+j for j, i in enumerate(choices)}
    for i in choices:
        q, L, d = C[i]
        new = {i: 1}
        new.update({copy[j]: -a for j, a in d.items()})
        old.append((q+1, (L | e) & live, new))
    return cancel(old)


def append(C, n, reverse):
    # Bits 0 through 2 are the old column. Bits 3 through 5 are fresh.
    edges = [0b011000, 0b110000]
    if n > 1:
        edges += [0b001001, 0b010010, 0b100100]
    if reverse:
        edges.reverse()
    while edges:
        e = edges.pop()
        live = 0b111000
        for remaining in edges:
            live |= remaining
        C = insert(C, e, live)
    return [(q, L >> 3, d) for q, L, d in C]


def homology(C, U):
    ids = [i for i, (_, L, _) in enumerate(C) if not L & ~U]
    renum = {i: j for j, i in enumerate(ids)}
    restricted = [(C[i][0], 0, {renum[j]: a for j, a in C[i][2].items()}) for i in ids]
    reduced = cancel(restricted)
    assert not any(d for _, _, d in reduced), "unit pivots left a nonzero matrix"
    return Counter(q for q, _, _ in reduced)


def step(states):
    """Generate the predicted summands. 'J' means J_3, 'O' means J_7."""
    out = Counter()
    for (f, k, mirror, q), mult in states.items():
        def put(g, j=0, r=0, flip=False, count=1):
            h = False if g in ('O', 'A') else mirror ^ flip
            if count:
                out[(g, j, h, q+r)] += mult*count
        if f == 'O':
            put('A')
        elif f in ('A', 'B'):
            put(f, k+1, 1)
            for flip in (True, False):
                put('J' if f == 'A' else 'C', 0, 2, flip, (2*k+2)//3)
        elif f == 'J':
            put('D')
            put('J', r=1, flip=True)
        elif f == 'D':
            put('E', r=2)
        elif f == 'E':
            put('G')
            put('J', r=1)
        elif f == 'G':
            put('B', r=1)
            put('C', r=2)
        elif f == 'C':
            put('C', k+1, 1)
            put('O', r=2, count=2*k//3)
        else:
            raise ValueError(f)
    return out


@lru_cache(None)
def local(f, k, U):
    """Dimensions in old degrees zero and one, from the restriction descriptions."""
    p, l, b = (2*k+1)//3, int(k % 3 == 1), (2*k+2)//3+1
    if f == 'O':
        return int(U == 7), 0
    if f == 'J':
        return int(U in (3, 7)), 0
    if f == 'A':
        v = {0: p+1-l, 1: p+1-l, 2: p+1, 4: p+1-l, 5: int(k % 3 == 0)}
        return v.get(U, 0), b*int(U == 7)
    if f == 'B':
        v = {0: p+1-l, 2: int(k % 3 == 0)}
        return v.get(U, 0), (p+1 if U == 5 else b*int(U in (3, 6, 7)))
    if f == 'C':
        if k == 0:
            return int(U == 3), 0
        word = [1 << ((i+k+1) % 3) for i in range(k)]
        present = [bool(x & U) for x in word]
        return (sum(a and not b for a, b in zip(present, [False]+present)) if U < 7 else 0), 0
    if f == 'D':
        return int(U in (0, 1, 2)), 0
    if f == 'E':
        return int(U in (5, 6, 7)), 0
    if f == 'G':
        return int(U in (0, 4)), int(U in (3, 6, 7))
    raise ValueError(f)


def predict(states, U=7):
    ranks = Counter()
    for (f, k, mirror, q), mult in states.items():
        V = (U & 2) | ((U & 1) << 2) | (U >> 2) if mirror else U
        for r, a in enumerate(local(f, k, V)):
            if a:
                ranks[q+r] += a*mult
    return ranks


def run(limit):
    for reverse in (False, True):
        C = [(0, 0, {})]
        states = Counter({('O', 0, False, 0): 1})
        for n in range(1, limit+1):
            C = append(C, n, reverse)
            states = step(states)
            for U in range(8):
                actual = homology(C, U)
                expected = predict(states, U)
                assert dict(actual) == dict(expected), (reverse, n, U, actual, expected)
            if n == 4:
                profile = Counter((q-1, L) for q, L, _ in C)
                assert dict(profile) == {(2, 0): 5, (3, 1): 1, (3, 3): 7,
                                         (3, 4): 1, (3, 5): 2, (3, 6): 7, (4, 7): 4}
            print("order=%d n=%2d labels=8 cells=%5d full ranks" %
                  (reverse, n, len(C)), dict(actual))


if __name__ == "__main__":
    run(17)

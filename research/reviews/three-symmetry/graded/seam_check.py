#!/usr/bin/env python3
"""Finite certificates for the seam identities and independent Lefschetz tests.
Python 3.9+, standard library only.
"""

from collections import Counter, defaultdict
from functools import lru_cache
from itertools import product

NAMES = ("J7", "A", "J3", "D", "E", "G", "B", "C")
R = (0, 4, 2, 6, 1, 5, 3, 7)
AUX = (0, 1, 0, 1, 0, 1, 1, 0)
FAMILIES = (1, 6, 7)


def sign(i):
    return 1 if i % 2 == 0 else -1


def s(k):
    return (2 * k + 2) // 3


def c(k):
    return (2 * k) // 3


def p(k):
    return (2 * k + 1) // 3


def ell(k):
    return int(k % 3 == 1)


def b(k):
    return s(k) + 1


@lru_cache(None)
def cells(i, k=0, r=0):
    """List (size, exact mask) for each cell using the defining chains."""
    labels = []

    def add(q, mask, n=1):
        assert n >= 0
        labels.extend([(q, R[mask] if r else mask)] * n)

    if i == 0:
        add(0, 7)
    elif i == 1:
        add(0, 0, p(k) + 1 - ell(k))
        add(0, 2, ell(k))
        add(1, 3, p(k) + 1)
        add(1, 6, p(k) + 1)
        add(1, 5, s(k))
        add(2, 7, p(k))
    elif i == 2:
        add(0, 3)
    elif i == 3:
        add(0, 0)
        add(1, 4)
        add(1, 3)
        add(2, 7)
    elif i == 4:
        add(0, 5)
        add(0, 6)
        add(1, 7)
    elif i == 5:
        add(0, 0)
        for mask in (1, 2, 6):
            add(1, mask)
        add(2, 7)
    elif i == 6:
        d = p(k) + 1 - ell(k)
        add(0, 0, d)
        add(1, 1, d)
        add(1, 2, s(k))
        add(1, 3)
        add(1, 4, d)
        add(1, 5, ell(k))
        add(1, 6)
        add(2, 7, p(k) + 2)
    else:
        assert i == 7
        if k == 0:
            add(0, 3)
        else:
            word = [(1, 2, 4)[(k + 1 + h) % 3] for h in range(k)]
            for mask in word:
                add(0, mask)
            for u, v in zip(word, word[1:]):
                add(1, u | v)
        add(1, 7)
    return tuple(labels)


@lru_cache(None)
def vector(i, k=0, r=0):
    v = [0] * 8
    for q, S in cells(i, k, r):
        v[S] += sign(q - AUX[i])
    return tuple(v)


def pair(x, y):
    return sum(a * b for S, a in enumerate(x) for T, b in enumerate(y) if (S | T) == 7)


def phase(i, j):
    return (i + j) // 8


def odd_phase(i, j):
    return int(i + j >= 7 and (i, j) not in ((1, 6), (6, 1), (4, 4)))


def transitions(i, k=0, r=0):
    """State, shift, multiplicity. Reflections conjugate each transition."""
    return [
        ((j, t, r ^ flip if j else 0), h, n)
        for j, t, flip, h, n in (
            [(1, 0, 0, 0, 1)],
            [(1, k + 1, 0, 1, 1), (2, 0, 0, 2, s(k)), (2, 0, 1, 2, s(k))],
            [(3, 0, 0, 0, 1), (2, 0, 1, 1, 1)],
            [(4, 0, 0, 2, 1)],
            [(5, 0, 0, 0, 1), (2, 0, 0, 1, 1)],
            [(6, 0, 0, 1, 1), (7, 0, 0, 2, 1)],
            [(6, k + 1, 0, 1, 1), (7, 0, 0, 2, s(k)), (7, 0, 1, 2, s(k))],
            [(7, k + 1, 0, 1, 1), (0, 0, 0, 2, c(k))],
        )[i]
        if n
    ]


def finite_certificate(verbose=False):
    # On a fixed residue k=3r+a every vector is v0+r*dv. The k=0
    # special case for C has v=e3-e7, as supplied by the affine formula.
    types = [
        (i, a, r)
        for i in range(8)
        for a in (range(3) if i in FAMILIES else range(1))
        for r in range(2)
    ]
    bases = {}
    for i, a, r in types:
        z = vector(i, a, r)
        if i in FAMILIES:
            h = tuple(t - w for w, t in zip(z, vector(i, a + 3, r)))
            for t in range(5):
                assert vector(i, a + 3 * t, r) == tuple(w + t * d for w, d in zip(z, h))
            bases[(i, a, r)] = z, h
        else:
            bases[(i, a, r)] = (z,)
    n = 0
    nonzero = set()
    for X, Y in product(types, repeat=2):
        i, j = X[0], Y[0]
        for u, v in product(bases[X], bases[Y]):
            h = pair(u, v)
            n += 1
            assert h * sign(phase(i, j)) >= 0, (X, Y, u, v, h)
            if h:
                nonzero.add((i, j))
    # In G and B transitions the C child is forced to C_0.
    for j in range(8):
        possible = {W[0] for k in range(6) for W, h, t in transitions(j, k)}
        for i in range(8):
            for w in possible:
                if phase(i, w) + int(w == 0) == odd_phase(i, j):
                    continue
                if w == 7 and j in (5, 6):
                    assert all(
                        pair(u, vector(7, 0, r)) == 0
                        for X in types
                        if X[0] == i
                        for u in bases[X]
                        for r in (0, 1)
                    )
                else:
                    assert (i, w) not in nonzero, (i, j, w)
    for i in range(8):
        for k in range(12):
            for (j, t, f), h, mult in transitions(i, k):
                assert h - 1 + AUX[j] - AUX[i] == (j == 0)
    print(
        "Euler sign certificate:",
        n,
        "coefficients,",
        len(nonzero),
        "potentially nonzero ordered type pairs.",
    )
    if verbose:
        for i in range(8):
            print(
                NAMES[i].ljust(3),
                "".join(
                    ("+" if phase(i, j) == 0 else "-") if (i, j) in nonzero else "."
                    for j in range(8)
                ),
            )
    return nonzero


def weight(g, e, S):
    if g == "C":
        return -1 if e else int(S == 7)
    if e:
        return ((S & 1) > 0) + ((S & 4) > 0) - 1
    return int(S in (3, 6, 7))


def rank_state(i, k):
    return (1, b(k), 1, 0, 1, 1, b(k), 0)[i]


def absolute_trace(i, k, e, g):
    if g == "C" and not e:
        return (1, p(k), 0, 1, 1, 1, p(k) + 2, 1)[i]
    if g == "H" and not e:
        return (1, p(k) + 2, 1, 0, 0, 0, p(k), s(k))[i]
    if g == "C":
        return rank_state(i, k)
    return (1, b(k), 0, 0, 0, 1, b(k), c(k) + 1)[i]


def predicted(max_n):
    """Return {n: {excess: (rank,{g: (trace, nonregular count)})}}."""
    halves = Counter({(0, 0, 0, 0): 1})
    frozen = {}
    out = {}
    for n in range(0, max_n + 1):
        rows = {}
        for (i, k, r, j), amount in halves.items():
            if rank_state(i, k):
                rows.setdefault(j, [0, {}])[0] += amount * rank_state(i, k)
        for j, (_, gs) in rows.items():
            gs["R"] = (sign(n) * int(j == 0 and n % 3 != 2), int(j == 0 and n % 3 != 2))
        m, e = divmod(n, 2)
        if n <= max_n // 2:
            frozen[n] = halves
        halfstates = frozen[m]
        for g in ("C", "H"):
            traces = Counter()
            defects = Counter()
            for (i, k, r, j), mult in halfstates.items():
                d = odd_phase(i, i) if e else phase(i, i)
                val = sum(
                    coeff * weight(g, e, S) for S, coeff in enumerate(vector(i, k, r))
                )
                assert abs(val) == absolute_trace(i, k, e, g), (i, k, g, e, val)
                key = 2 * j + d
                traces[key] += sign(m + j + e + d) * mult * val
                defects[key] += mult * abs(val)
            for j in set(traces) | set(rows):
                assert j in rows or defects[j] == 0
                if j in rows:
                    rows[j][1][g] = (traces[j], defects[j])
        for j, (rank, gs) in rows.items():
            for trace, defect in gs.values():
                assert (
                    abs(trace) <= defect <= rank
                    and (rank - defect) % 2 == 0
                    and (defect - trace) % 2 == 0
                )
            assert all(
                (rank + x * gs["R"][0] + y * gs["C"][0] + x * y * gs["H"][0]) % 4 == 0
                and rank + x * gs["R"][0] + y * gs["C"][0] + x * y * gs["H"][0] >= 0
                for x, y in product([1, -1], repeat=2)
            )
        out[n] = rows
        nextstates = Counter()
        for (i, k, r, j), mult in halves.items():
            for (w, t, f), h, d in transitions(i, k, r):
                nextstates[w, t, f, j + int(w == 0)] += d * mult
        halves = nextstates
    return out


def lefschetz(n, g):
    """Count invariant matching orbits with (-1) per orbit, independent of states."""
    vertices = range(3 * n)

    def image(v):
        x, y = divmod(v, 3)
        return 3 * (n - 1 - x if g in ("C", "H") else x) + (
            2 - y if g in ("R", "H") else y
        )

    orbits = sorted({min(v, image(v)) for v in vertices})
    idx = {v: orbits.index(min(v, image(v))) for v in vertices}
    incident = defaultdict(list)
    for u in vertices:
        for v in (u + 1, u + 3):
            if v >= 3 * n or (v == u + 1 and u % 3 == 2):
                continue
            edge = (u, v)
            other = tuple(sorted((image(u), image(v))))
            if edge > other or (edge != other and set(edge).intersection(other)):
                continue
            mask = (1 << idx[u]) | (1 << idx[v])
            incident[idx[u]].append(mask)
            if idx[v] != idx[u]:
                incident[idx[v]].append(mask)

    @lru_cache(None)
    def visit(mask):
        if not mask:
            return 1
        first = mask & -mask
        return visit(mask ^ first) - sum(
            visit(mask ^ e) for e in incident[first.bit_length() - 1] if mask & e == e
        )

    return visit((1 << len(orbits)) - 1)


def tests(N):
    finite_certificate(True)
    predictions = predicted(N)
    for n, rows in predictions.items():
        for g in ("I", "R", "C", "H"):
            a = lefschetz(n, g)
            h = sum(
                sign(n + j) * (rank if g == "I" else gs[g][0])
                for j, (rank, gs) in rows.items()
            )
            assert a == h, (n, g, a, h)
    print(
        "Signed edge-orbit counts agree with all graded sums for I,R,C,H at n=0.."
        + str(N)
        + "."
    )
    print("n excess rank traceR defectR traceC defectC traceH defectH")
    for n in (0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 17, 20, 21, 30, 40, 60, 100):
        if n <= N:
            for j, (rank, gs) in sorted(predictions[n].items()):
                print(n, j, rank, *[a for g in ("R", "C", "H") for a in gs[g]])


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without optimization to enable checks")
    import sys

    tests(int(sys.argv[1]) if len(sys.argv) > 1 else 100)

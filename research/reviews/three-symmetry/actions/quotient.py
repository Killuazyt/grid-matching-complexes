"""Integral quotient homology by explicit subdivision and integer reduction.

Run python3 quotient.py.  No files are read.  The only local import is
direct.raw, which computes the character of the uncut grid independently.
Both subdivisions have no inversions. In each orbit choose the lexicographically
smaller simplex and project every oriented boundary to orbit representatives.
"""

import sys
from collections import Counter, defaultdict

from direct import raw


def add(v, w, c):
    for i, a in w.items():
        b = v.get(i, 0) + c * a
        if b:
            v[i] = b
        else:
            v.pop(i, None)


def indices(m):
    while m:
        k = m & -m
        yield k
        m -= k


def bitcount(m):
    return bin(m).count("1")


def grid(n, g):
    edges = []
    for u in range(3 * n):
        if u + 3 < 3 * n:
            edges.append((u, u + 3))
        if u % 3 < 2:
            edges.append((u, u + 1))

    def vertex(u):
        c, r = divmod(u, 3)
        return 3 * (c if g == "R" else n - 1 - c) + (r if g == "C" else 2 - r)

    ordered = []
    exchanged = 0
    for e in edges:
        if e in ordered:
            continue
        ge = tuple(sorted(map(vertex, e)))
        if ge != e:
            exchanged |= 1 << len(ordered)
            ordered.extend([e, ge])
        else:
            ordered.append(e)
    assert sorted(ordered) == sorted(edges)

    def act(s):
        low = s & exchanged
        high = s & (exchanged << 1)
        return (s ^ low ^ high) | (low << 1) | (high >> 1)

    faces = [(0, 0)]
    for i, (u, v) in enumerate(ordered):
        m = (1 << u) | (1 << v)
        faces.extend([(f | (1 << i), a | m) for f, a in faces if not m & a])
    return [f for f, a in faces], act, exchanged, len(ordered)


def barycentric(faces, act, *args):
    """Flags of nonempty faces. The empty flag is the augmentation."""

    def reflect(flag):
        return tuple(act(s) for s in flag)

    def delete(flag):
        return (flag[:j] + flag[j + 1 :] for j in range(len(flag)))

    flags = {0: [()]}
    for m in sorted(faces, key=bitcount):
        if not m:
            continue
        group = []
        a = m
        while a:
            a = (a - 1) & m
            group.extend(t + (m,) for t in flags[a])
        flags[m] = group
    return (t for group in flags.values() for t in group), reflect, len, delete


def stellar(faces, act, exchanged, count):
    """Subdivide every edge whose two endpoints are interchanged.

    Interchanged pairs of old vertices are consecutive in the vertex order.
    Every new midpoint is fixed and assigned an index above all old vertices.
    No new simplex contains both vertices of a transposed pair.
    """

    def simplices():
        for f in faces:
            choices = [f]
            for s in indices(f & (f >> 1) & exchanged):
                choices = [
                    (t ^ (3 * s)) | (s << count) | extra
                    for t in choices
                    for extra in (0, s, 2 * s)
                ]
            for x in choices:
                assert not x & (x >> 1) & exchanged
                yield x

    def delete(m):
        return (m ^ k for k in indices(m))

    return simplices(), act, bitcount, delete


def direct_sum_cyclic(cols):
    """Compute a direct sum of cyclic factors of coker of an integer matrix.
    Column Euclidean reductions produce distinct highest pivots. Eliminate
    all unit pivots, then use Euclidean row and column operations if
    the residual is not diagonal. No divisibility ordering is needed.
    """
    basis = {}
    for v in cols:
        while v:
            i = max(v)
            if i not in basis:
                if v[i] < 0:
                    v = {j: -a for j, a in v.items()}
                basis[i] = v
                break
            b = basis[i]
            q, rem = divmod(v[i], b[i])
            add(v, b, -q)
            if rem:
                basis[i], v = v, b
    rank = len(basis)
    nonunits = []
    for i, v in basis.items():
        if v[i] == 1:
            continue
        w = {}
        while v:
            j = max(v)
            if j in basis and basis[j].get(j) == 1:
                add(v, basis[j], -v[j])
            else:
                w[j] = v.pop(j)
        nonunits.append(w)
    if not nonunits:
        return rank, ()
    if all(len(w) == 1 for w in nonunits):
        return rank, tuple(abs(next(iter(w.values()))) for w in nonunits)
    # For a genuinely nondiagonal residual, use Euclidean row and column
    # operations until a pivot row and column are both cleared.
    rows = sorted({j for w in nonunits for j in w})
    a = [[w.get(j, 0) for w in nonunits] for j in rows]
    r = len(nonunits)
    for i in range(r):
        x, y = min(
            ((x, y) for x in range(i, len(a)) for y in range(i, r) if a[x][y]),
            key=lambda t: abs(a[t[0]][t[1]]),
        )
        a[i], a[x] = a[x], a[i]
        for row in a:
            row[i], row[y] = row[y], row[i]
        while True:
            for x in range(i + 1, len(a)):
                if a[x][i]:
                    q = a[x][i] // a[i][i]
                    a[x] = [v - q * w for v, w in zip(a[x], a[i])]
                    if a[x][i]:
                        a[i], a[x] = a[x], a[i]
                        break
            else:
                for y in range(i + 1, r):
                    if a[i][y]:
                        q = a[i][y] // a[i][i]
                        for row in a:
                            row[y] -= q * row[i]
                        if a[i][y]:
                            for row in a:
                                row[i], row[y] = row[y], row[i]
                            break
                else:
                    break
    assert all(a[x][y] == 0 for x in range(len(a)) for y in range(r) if x != y)
    return rank, tuple(abs(a[i][i]) for i in range(r) if abs(a[i][i]) > 1)


def homology(groups, delete, act):
    """The torsion in coker d_{q+1} equals the torsion in H_q."""
    rank = Counter()
    torsion = {}
    for q in sorted(groups):
        if q == 0:
            continue
        rows = {t: i for i, t in enumerate(groups[q - 1])}

        def boundary(t):
            v = {}
            for k, s in enumerate(delete(t)):
                j = rows[min(s, act(s))]
                assert j not in v
                v[j] = (-1) ** k
            return v

        rank[q], torsion[q - 1] = direct_sum_cyclic(boundary(t) for t in groups[q])
    return {
        q: (len(group) - rank[q] - rank[q + 1], Counter(torsion.get(q, ())))
        for q, group in groups.items()
        if len(group) - rank[q] - rank[q + 1] or torsion.get(q, ())
    }


def compute(n, g, subdivide):
    faces, act, q_of, delete = subdivide(*grid(n, g))
    fixed, quotient = defaultdict(list), defaultdict(list)
    count = 0
    for face in faces:
        count += 1
        other = act(face)
        if face <= other:
            quotient[q_of(face)].append(face)
            if face == other:
                fixed[q_of(face)].append(face)
    for group in fixed.values():
        group.sort()
    for group in quotient.values():
        group.sort()
    fh = homology(fixed, delete, act)
    qh = homology(quotient, delete, act)
    assert all(not torsion for d, torsion in fh.values())
    f = {q: d for q, (d, _) in fh.items()}
    return count, f, qh


def compare(n, action, f, actual):
    assert sum(f.values()) == sum(delta for _, _, delta in action.values())
    assert all(q < n for q in f)
    assert all(q >= n for q in action)
    bound = 3 * n + 5
    A, B, W, delta = Counter(), Counter(), Counter(), Counter()
    for q, (d, tau, l) in action.items():
        A[q], B[q], W[q], delta[q] = (l + tau) // 2, (l - tau) // 2, (d - l) // 2, l
    last = 0
    for q in range(bound):
        b = (
            W[q]
            + sum(d for i, d in f.items() if i <= q - 2)
            - sum(delta[i] for i in range(q))
        )
        torsion = sum(f.get(j - 2, 0) - A[j] - B[j - 1] for j in range(q, -1, -2))
        if q < n:
            positive = sum(f.get(j, 0) for j in range(q - 2, -1, -2))
        else:
            positive = sum(A[j + 2] + B[j + 1] for j in range(q, bound, 2))
        assert torsion == positive
        assert b == A[q] + W[q] + torsion + last
        last = torsion
        r, t = actual.get(q, (0, Counter()))
        assert r == A[q] + W[q] and t == (
            Counter({2: torsion}) if torsion else Counter()
        ), (q, r, t, torsion)
    assert all(q < bound for q in actual)


def check(limit):
    for n in range(2, limit + 1):
        _, actions = raw(n)
        for g in "RCH":
            scount, f, actual = compute(n, g, stellar)
            compare(n, actions[g], f, actual)
            bcount = None
            if n <= 4:
                bcount, f2, actual2 = compute(n, g, barycentric)
                assert (f, actual) == (f2, actual2)
            print(
                "n",
                n,
                g,
                "flags",
                bcount,
                "stellar",
                scount,
                "fixed",
                dict(sorted(f.items())),
                "quotient",
                dict(sorted((q, (r, t[2])) for q, (r, t) in actual.items())),
                flush=True,
            )


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without optimization to enable checks")
    check(int(sys.argv[1]) if len(sys.argv) > 1 else 6)

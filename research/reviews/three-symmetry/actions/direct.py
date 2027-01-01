"""Independent finite checks, Python 3.9+.  No input files or packages.

Raw grid calculations use simplicial boundary matrices.
Longer grids use unit cancellations and integral changes of basis preserving occupied-row masks.
The column and half-turn calculations in even length use the quotient
by pairs of boundary masks failing to cover all rows.  They do not use
the state families, the phase assertion, the trace table or Tate theory.
"""

import sys
from collections import Counter, defaultdict
from functools import lru_cache


def addto(d, e, scale=1):
    if scale:
        for i, a in e.items():
            b = d.get(i, 0) + scale * a
            if b:
                d[i] = b
            else:
                d.pop(i, None)


def toggle_bits(indices):
    v = 0
    for i in indices:
        v ^= 1 << i
    return v


def insert(bits, v):
    while v:
        k = v.bit_length()
        if k not in bits:
            bits[k] = v
            return True
        v ^= bits[k]
    return False


def rank_odd(cols, p):
    basis = {}
    for col in cols:
        v = {i: a % p for i, a in col.items() if a % p}
        while v:
            k = max(v)
            if k not in basis:
                c = pow(v[k], -1, p)
                basis[k] = {i: a * c % p for i, a in v.items()}
                break
            c = v[k]
            for i, a in basis[k].items():
                b = (v.get(i, 0) - c * a) % p
                if b:
                    v[i] = b
                else:
                    v.pop(i, None)
    return len(basis)


def homology_action(degree, d, g, p=101):
    """g[i]=(j,s) means g(e_i)=s e_j. Return degree -> (rank, trace, defect).
    Compute the eigenspace Betti numbers over F_p and the rank of 1+g
    on ordinary homology over F_2 by explicitly following cycles.
    """
    by = defaultdict(list)
    for i, q in enumerate(degree):
        by[q].append(i)
        j, s = g[i]
        assert s in (-1, 1) and g[j] == (i, s) and degree[j] == q
        assert all(degree[k] + 1 == q for k in d[i])
        dd = {}
        for k, a in d[i].items():
            addto(dd, d[k], a)
        assert not dd
        assert {g[k][0]: g[k][1] * a for k, a in d[i].items()} == {
            k: s * a for k, a in d[j].items()
        }
    indices = {i: k for group in by.values() for k, i in enumerate(group)}
    binary = [toggle_bits(indices[k] for k, a in v.items() if a % 2) for v in d]
    eig = {}
    for lam in (1, -1):
        dims, ranks = Counter(), Counter()
        for q, group in by.items():
            cols = []
            for i in group:
                j, s = g[i]
                if i > j or (i == j and s != lam):
                    continue
                col = d[i].copy()
                if i != j:
                    addto(col, d[j], lam * s)
                cols.append({k: a for k, a in col.items() if k <= g[k][0]})
            dims[q] = len(cols)
            ranks[q] = rank_odd(cols, p)
        eig[lam] = {q: dims[q] - ranks[q] - ranks[q + 1] for q in by}
    ret = {}
    for q, group in by.items():
        span = {}
        for i in by.get(q + 1, ()):
            insert(span, binary[i])
        boundaries = len(span)
        lifts = {}
        for i in group:
            v, w = binary[i], (1 << indices[i]) ^ (1 << indices[g[i][0]])
            while v:
                k = v.bit_length()
                if k not in lifts:
                    lifts[k] = (v, w)
                    break
                a, b = lifts[k]
                v, w = v ^ a, w ^ b
            if not v:
                # w is the norm of a cycle. Add to the boundary space.
                insert(span, w)
        h = len(group) - boundaries - len(lifts)
        tr = eig[1][q] - eig[-1][q]
        defect = h - 2 * (len(span) - boundaries)
        assert h == eig[1][q] + eig[-1][q]
        assert 0 <= abs(tr) <= defect <= h
        if h:
            ret[q] = (h, tr, defect)
    return ret


def parity(seq):
    return (-1) ** sum(x > y for i, x in enumerate(seq) for y in seq[i + 1 :])


def raw(n):
    """Enumerate all matchings without cuts, then act on edges."""
    edges = []
    for t in range(3 * n):
        if t % 3 < 2:
            edges.append((t, t + 1))
        if t + 3 < 3 * n:
            edges.append((t, t + 3))
    match = [()]
    for i, (u, v) in enumerate(edges):
        match.extend(
            [
                a + (i,)
                for a in match
                if all(u not in edges[j] and v not in edges[j] for j in a)
            ]
        )
    pos = {a: i for i, a in enumerate(match)}
    degree = list(map(len, match))
    d = [{pos[a[:k] + a[k + 1 :]]: (-1) ** k for k in range(len(a))} for a in match]
    out = {}
    for name in "RCH":

        def act(v):
            x, y = divmod(v, 3)
            return 3 * (x if name == "R" else n - 1 - x) + (y if name == "C" else 2 - y)

        sigma = [edges.index(tuple(sorted((act(u), act(v))))) for u, v in edges]
        g = []
        for a in match:
            b = [sigma[j] for j in a]
            g.append((pos[tuple(sorted(b))], parity(b)))
        out[name] = homology_action(degree, d, g)
    return len(match), out


def compress(deg, label, d, observer=None):
    """Cancel integer units within a mask, then split disconnected supports.
    Returns normalized components with the shift removed.
    """
    incoming = [set() for _ in d]
    for i, col in enumerate(d):
        for j in col:
            incoming[j].add(i)
    pending = list(range(len(d)))
    live = set(pending)
    while pending:
        b = pending.pop()
        if b not in live:
            continue
        a = next(
            (j for j, v in d[b].items() if label[b] == label[j] and abs(v) == 1), None
        )
        if a is None:
            continue
        if observer:
            observer.cancel(a, b, d, incoming, live)
        for t in sorted(incoming[a] - {b}):
            for k in d[t]:
                incoming[k].remove(t)
            addto(d[t], d[b], -d[t][a] * d[b][a])
            for k in d[t]:
                incoming[k].add(t)
            pending.append(t)
        for t in incoming[b]:
            del d[t][b]
        for t in (a, b):
            for k in d[t]:
                incoming[k].remove(t)
            live.remove(t)
    # Among columns with no incoming differential, subtract other columns
    # of the same degree at the same or a smaller label.  This is a
    # unimodular change of source basis and leaves the next matrix alone.
    for q, s in sorted(set((deg[i], label[i]) for i in live)):
        piv = {}
        cols = [i for i in sorted(live) if deg[i] == q and label[i] | s == s]
        cols.sort(key=lambda i: (label[i] == s and not incoming[i], -len(d[i])))
        for i in cols:
            v, comb = d[i].copy(), {i: 1}
            for k, (base, old) in piv.items():
                if k in v:
                    c = -v[k] * base[k]
                    addto(v, base, c)
                    addto(comb, old, c)
            k = max((j for j, a in v.items() if abs(a) == 1), default=None)
            if k is not None:
                piv[k] = (v, comb)
            if label[i] == s and not incoming[i] and not v:
                if observer:
                    observer.change(i, comb, live)
                for k in d[i]:
                    incoming[k].remove(i)
                d[i] = {}
    # Look for a boundary supported within a two-row label, with a
    # unit coefficient at that label, among top-label sources.  This
    # isolates a two-cell direct summand, which must be kept for later.
    frozen = set()

    def replace(i, v):
        for j in d[i]:
            incoming[j].remove(i)
        d[i] = v
        for j in v:
            incoming[j].add(i)

    for s in (3, 5, 6):
        while True:
            piv = {}
            for i in sorted(live - frozen):
                if label[i] != 7 or incoming[i]:
                    continue
                v, comb = d[i].copy(), {i: 1}
                for k, (base, old) in piv.items():
                    if k in v:
                        c = -v[k] * base[k]
                        addto(v, base, c)
                        addto(comb, old, c)
                k = max(
                    (j for j, a in v.items() if label[j] | s != s and abs(a) == 1),
                    default=None,
                )
                if k is not None:
                    piv[k] = (v, comb)
                if not v or any(label[j] | s != s for j in v):
                    continue
                y = next(
                    (
                        j
                        for j, a in v.items()
                        if abs(a) == 1
                        and label[j] == s
                        and all(label[t] == 7 and not incoming[t] for t in incoming[j])
                    ),
                    None,
                )
                if y is None:
                    continue
                # Change the top source i, clear all other uses of y,
                # and use its new boundary as the lower basis vector.
                if observer:
                    observer.change(i, comb, live)
                replace(i, v)
                for t in sorted(incoming[y] - {i}):
                    w = d[t].copy()
                    c = -w[y] * v[y]
                    if observer:
                        observer.change(t, {t: 1, i: c}, live)
                    addto(w, v, c)
                    replace(t, w)
                if observer:
                    observer.change(y, v, live)
                replace(i, {y: 1})
                replace(y, {})
                frozen.update((i, y))
                break
            else:
                break
    if observer:
        observer.collect(deg, label, d, live)
    for start in range(len(d)):
        if start not in live:
            continue
        stack, part = [start], []
        live.remove(start)
        while stack:
            i = stack.pop()
            part.append(i)
            for j in incoming[i].union(d[i]):
                if j in live:
                    stack.append(j)
                    live.remove(j)
        part.sort()
        shift = min(deg[i] for i in part)
        ix = {i: k for k, i in enumerate(part)}
        key = []
        for i in part:
            assert all(
                deg[i] == deg[j] + 1 and (label[j] | label[i]) == label[i] for j in d[i]
            )
            dd = {}
            for j, a in d[i].items():
                addto(dd, d[j], a)
            assert not dd
            key.append(
                (
                    deg[i] - shift,
                    label[i],
                    tuple(sorted((ix[j], a) for j, a in d[i].items())),
                )
            )
        yield shift, tuple(key)


def expand(key):
    """Order all new edges before old ones, including the vertical last among the new."""
    ix, degree, label = {}, [], []
    for h in range(8):
        for v in (0, 3, 6):
            if h & v:
                continue
            p = bin(h).count("1") + bool(v)
            for i, (q, s, _) in enumerate(key):
                if h & s:
                    continue
                ix[h, v, i] = len(degree)
                degree.append(q + p)
                label.append(h | v)
    d = []
    for h, v, i in ix:
        col, sign = {}, 1
        for a in (1, 2, 4):
            if h & a:
                col[ix[h - a, v, i]] = sign
                sign = -sign
        if v:
            col[ix[h, 0, i]] = sign
            sign = -sign
        col.update({ix[h, v, j]: sign * a for j, a in key[i][2]})
        d.append(col)
    return ix, degree, label, d


@lru_cache(None)
def append(key):
    return tuple(compress(*expand(key)[1:]))


def move(terms):
    out = Counter()
    for (t, key), mult in terms.items():
        for u, k in append(key):
            out[t + u, k] += mult
    return out


@lru_cache(None)
def betti(key):
    size, rank = Counter(), Counter()
    basis = {}
    for q, s, col in key:
        size[q] += 1
        v = toggle_bits(j for j, a in col if a % 2)
        rank[q] += insert(basis, v)
    return {
        q: size[q] - rank[q] - rank[q + 1]
        for q in size
        if size[q] - rank[q] - rank[q + 1]
    }


def ranks(terms):
    h = Counter()
    for (t, key), mult in terms.items():
        for q, b in betti(key).items():
            h[q + t] += mult * b
    return dict(sorted(h.items()))


def twist(s):
    return (s & 2) | ((s & 1) << 2) | ((s & 4) >> 2)


@lru_cache(None)
def quotient(key, shift_mod_2, name):
    """Project the tensor product to pairs covering the three middle rows."""
    ix, degree = {}, []
    for i, (q, s, _) in enumerate(key):
        for j, (b, t, _) in enumerate(key):
            if (s | (t if name == "C" else twist(t))) == 7:
                ix[i, j] = len(degree)
                degree.append(q + b)
    d, g = [], []
    for i, j in ix:
        q, _, di = key[i]
        b, _, dj = key[j]
        a = q + shift_mod_2
        col = {ix[k, j]: c for k, c in di if (k, j) in ix}
        col.update({ix[i, k]: (-1) ** a * c for k, c in dj if (i, k) in ix})
        d.append(col)
        g.append((ix[j, i], (-1) ** (a * (b + shift_mod_2))))
    return homology_action(degree, d, g)


@lru_cache(None)
def pair_betti(left, right):
    """Binary homology of an ordered (possibly unequal) pair of halves."""
    ix = {
        (i, j): 0
        for i, (_, s, _) in enumerate(left)
        for j, (_, t, _) in enumerate(right)
        if s | t == 7
    }
    for h, pair in enumerate(ix):
        ix[pair] = h
    size, rank, span = Counter(), Counter(), {}
    for i, j in ix:
        q, _, di = left[i]
        b, _, dj = right[j]
        x = toggle_bits(ix[k, j] for k, a in di if (k, j) in ix and a % 2)
        y = toggle_bits(ix[i, k] for k, a in dj if (i, k) in ix and a % 2)
        size[q + b] += 1
        rank[q + b] += insert(span, x ^ y)
    return {
        q: size[q] - rank[q] - rank[q + 1]
        for q in size
        if size[q] - rank[q] - rank[q + 1]
    }


def joined(left, right):
    ans = Counter()
    for (t, a), n in left.items():
        for (u, b), m in right.items():
            for q, h in pair_betti(min(a, b), max(a, b)).items():
                ans[t + u + q] += n * m * h
    return dict(sorted(ans.items()))


@lru_cache(None)
def centers(s, t):
    """All central matchings at odd length, in a fixed edge order."""
    masks = (3, 6, 1, 2, 4, 1, 2, 4)
    choices = [()]
    for i, m in enumerate(masks):
        if (2 <= i < 5 and s & m) or (5 <= i and t & m):
            continue
        choices.extend([z + (i,) for z in choices if all(not m & masks[j] for j in z)])
    return tuple(choices)


@lru_cache(None)
def odd_block(key, shift_mod_2, name):
    central_action = (
        (0, 1, 5, 6, 7, 2, 3, 4) if name == "C" else (1, 0, 7, 6, 5, 4, 3, 2)
    )
    ix, degree = {}, []
    for i, (q, s, _) in enumerate(key):
        for j, (b, t, _) in enumerate(key):
            for z in centers(s, t if name == "C" else twist(t)):
                ix[z, i, j] = len(degree)
                degree.append(q + b + len(z))
    d, g = [], []
    for z, i, j in ix:
        q, _, di = key[i]
        b, _, dj = key[j]
        a = q + shift_mod_2
        col = {ix[z[:k] + z[k + 1 :], i, j]: (-1) ** k for k in range(len(z))}
        col.update({ix[z, k, j]: (-1) ** len(z) * c for k, c in di})
        col.update({ix[z, i, k]: (-1) ** (a + len(z)) * c for k, c in dj})
        d.append(col)
        w = [central_action[k] for k in z]
        g.append(
            (ix[tuple(sorted(w)), j, i], parity(w) * (-1) ** (a * (b + shift_mod_2)))
        )
    return homology_action(degree, d, g)


def middle(terms, name, odd, degrees):
    traces, defects = Counter(), Counter()
    get = odd_block if odd else quotient
    for (t, key), mult in terms.items():
        for q, (_, tau, delta) in get(key, t % 2, name).items():
            traces[q + 2 * t] += mult * tau
            defects[q + 2 * t] += mult * delta
    assert set(traces) <= set(degrees)
    return {q: (traces[q], defects[q]) for q in sorted(degrees)}


def check(targets):
    small = {}
    for n in range(1, 6):
        count, small[n] = raw(n)
        print("raw", n, count, small[n], flush=True)
    terms = [Counter({(0, ((0, 7, ()),)): 1})]
    for n in range(1, max((max(targets) + 1) // 2, min(24, max(targets))) + 1):
        terms.append(move(terms[-1]))
        if n <= 5:
            assert ranks(terms[n]) == {q: t[0] for q, t in small[n]["R"].items()}
    records = {}
    for n in sorted(targets):
        half = terms[n // 2]
        r = joined(half, terms[(n + 1) // 2])
        if n < len(terms):
            assert r == ranks(terms[n])
        print(
            "length",
            n,
            "distinct left",
            len(half),
            "largest left",
            max(len(k) for t, k in half),
            "ranks",
            r,
            flush=True,
        )
        records[n] = (r, {})
        for name in "CH":
            data = middle(half, name, n % 2, r)
            if n in small:
                assert data == {q: t[1:] for q, t in small[n][name].items()}
            print("action", n, name, data, flush=True)
            records[n][1][name] = data
    return records


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without optimization to enable checks")
    targets = set(map(int, sys.argv[1:])) or {
        1,
        2,
        3,
        4,
        5,
        10,
        11,
        12,
        13,
        15,
        20,
        21,
        24,
        25,
        30,
        31,
        44,
    }
    assert targets and min(targets) > 0
    check(targets)

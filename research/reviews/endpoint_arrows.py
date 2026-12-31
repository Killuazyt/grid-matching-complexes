"""Independent endpoint checks. Uses the earlier checker's integer cone and
unit cancellation engine, but none of the proposed verification modules.
Direct transition tests search the entire linear module of labelled chain
maps between the two minimal models, and check an integral isomorphism.
Every finite terminal test uses integral elimination on relative groups.
"""

from collections import Counter, defaultdict
from functools import cache
from itertools import product
from pathlib import Path
from random import Random
from runpy import run_path
from types import FunctionType
from time import monotonic

data = run_path(str(Path(__file__).with_name("referee_check.py")))
Complex, AB, J, finite = (data[z] for z in ("Complex", "AB", "J", "finite"))
add, refl = data["add"], data["refl"]
bits = 1, 2, 4
rng = Random(4123579)
now = monotonic()


def phase(text):
    print(f"{monotonic() - now:.2f}s  {text}", flush=True)


def masks(s):
    return tuple(t for t in range(8) if not t & ~s)


def all_ends():
    for s in range(8):
        for choices in product((0, 1), repeat=len(masks(s)) - 1):
            f = (0,) + tuple(h for h, k in zip(masks(s)[1:], choices) if k)
            if all(set(masks(h)) <= set(f) for h in f):
                yield s, f


ends = tuple(all_ends())
arrows = tuple(
    (i, j)
    for j, (s, f) in enumerate(ends)
    for i, (r, g) in enumerate(ends)
    if not r & ~s and set(g) <= set(f)
)
assert len(ends) == 41 and len(arrows) == 579


def raw(s, f, vertical=True):
    """Build an independent first column directly by suspended faces."""
    c = Complex()
    cells = {}
    for h in f:
        d = {cells[h ^ a]: (-1) ** i for i, a in enumerate(a for a in bits if a & h)}
        cells[h] = c.cell(None, h.bit_count(), 7 ^ s | h, d)
    if vertical:
        for v in (6, 3):
            c.cone(v)
    c.check()
    return c


def copy(c, shift=0, flip=False, out=None):
    z = Complex() if out is None else out
    idx = {
        a: z.cell(None, c.dim[a] + shift, refl(c.m[a]) if flip else c.m[a]) for a in c.d
    }
    for a, v in c.d.items():
        z.d[idx[a]] = {idx[b]: t for b, t in v.items()}
    return z


def horizontals(c):
    z = copy(c)
    for i in (2, 4, 1):
        z.cone(9 * i)
    z.check()
    return z


def extend(c):
    z = horizontals(c)
    for a in z.m:
        z.m[a] >>= 3
    for v in (6, 3):
        z.cone(v)
    z.check()
    z.simplify()
    z.check()
    return z


def param(k):
    p, l = divmod(2 * k + 2, 3)[0], (k + 2) % 3
    return p, int(l == 1), range(int(l != 2), p + 1)


AB_extra = FunctionType(AB.__code__, {**data, "params": param})


def word(t, k):
    return tuple(1 << ((i + k + int(t == "C")) % 3) for i in range(k))


@cache
def state(t, k=0, l=0, mirror=False):
    if mirror:
        return copy(state(t, k, l), flip=True)
    if t == "J":
        return J(k)
    if t in "DEG":
        return finite(t)
    if t == "K":
        return raw(7 ^ k, masks(l), False)
    if t in ("A", "B", "a", "b"):
        return (AB_extra if t.islower() else AB)(k, t.upper() == "B")
    if t in ("C", "P"):
        z = Complex()
        w = word(t, k) if k else (3,)
        for i, m in enumerate(w):
            z.cell(i, 0, m)
        for i in range(1, len(w)):
            z.cell(("e", i), 1, w[i] | w[i - 1], {i: 1, i - 1: -1})
        z.cell("h", 1, 7, {len(w) - 1: 1})
        z.check()
        return z
    if t == "F":
        z = Complex()
        z.cell(2, 0, 2)
        z.cell(5, 0, 5)
        z.cell(7, 1, 7, {2: 1, 5: -1})
        return z
    assert t in ("Y", "Z", "Q", "Q3")
    z = Complex()
    z.cell(0, 0, 0)
    for a in (6, 3, 4, 1, 2):
        if a != 2 or t != "Z":
            z.cell(a, 1, a, {0: 1})
    z.cell(-1, 2, 7, {6: 1, 1: -1})
    z.cell(-2, 2, 7, {3: 1, 4: -1})
    z.cell(-3, 2, dict(Q=5, Q3=3).get(t, 7), {(2 if t in ("Y", "Q3") else 4): 1, 1: -1})
    z.check()
    return z


def entry(t, shift=0, k=0, l=0, mir=False):
    return ((t, k, l, mir), shift)


def mirror(terms):
    return [
        entry(t, r, refl(k) if t == "J" else k, l, False if t == "J" else not m)
        for (t, k, l, m), r in terms
    ]


def simple(u, p):
    out = []
    for v in (3, 6):
        if not u & v and v & p:
            out.append(entry("C", 1, mir=(v == 6)) if p & ~v else entry("J", 1, u | v))
    if u == p == 0:
        out.append(entry("A"))
    elif u in (4, 1) and not p:
        out.append(entry("C", 0, 1, mir=(u == 1)))
    elif p in (4, 1) and not u:
        out.append(entry("D", mir=(p == 1)))
    elif u == 7:
        out.append(entry("J", 0, 7))
    else:
        out.append(entry("K", 0, u, p))
    return out


def start(s, f):
    p = sum(a for a in bits if a in f)
    if f == masks(p):
        return 1, simple(7 ^ s, p)
    pairs = set(f) & {3, 5, 6}
    if s in (3, 6):
        return 2, [entry("A", 1)] * 2 + [entry("J", 2, s)]
    if s == 5:
        return 2, [entry("a", 1)]
    assert s == 7
    if p in (3, 6):
        return 1, [entry("G", mir=(p == 6)), entry("J", 1, p)]
    if p == 5:
        return 1, [entry("B")]
    if not pairs:
        return 1, [entry("b")]
    if len(pairs) == 1:
        return 1, [entry("Q") if 5 in pairs else entry("Q3", mir=(6 in pairs))]
    w = [entry("C", 2, 1, mir=m) for m in (False, True)]
    if pairs == {3, 6}:
        return 2, w + [entry("P", 2, 1)]
    w.append(entry("J", 3, 7))
    if len(pairs) == 3:
        return 2, w + [entry("A", 2)]
    return 2, w + [entry("C", 2, 1, mir=(3 in pairs))]


@cache
def advance(t, k, l, m):
    if m:
        return mirror(advance(t, k, l, False))
    if t == "K":
        return [(x, r + l.bit_count()) for x, r in simple(l, 7 ^ k ^ l)]
    if t == "J":
        if k == 7:
            return [entry("A")]
        return [entry("D", mir=(k == 6)), entry("J", 1, refl(k))]
    if t in ("A", "B", "a", "b"):
        p, _, idx = param(k) if t.islower() else data["params"](k)
        extra = (
            [entry("J", 2, x) for x in (3, 6)]
            if t.upper() == "A"
            else [entry("C", 2, mir=m) for m in (False, True)]
        )
        return [entry(t, 1, k + 1)] + extra * len(idx)
    if t in ("C", "P"):
        j = sum(a != 2 for a in word(t, k + 1)) - 1
        return [entry(t, 1, k + 1)] + [entry("J", 2, 7)] * j
    w = [entry("C", 2, 1, mir=h) for h in (False, True)]
    return {
        "D": [entry("E", 2)],
        "E": [entry("G"), entry("J", 1, 3)],
        "G": [entry("B", 1), entry("C", 2)],
        "Q": [entry("Z", 1)] + w,
        "F": [entry("Q")],
        "Z": [entry("F", 2)] + w,
        "Y": [entry("Y", 1)] + w,
        "Q3": [entry("Y", 1), w[1]],
    }[t]


def wedge(terms):
    c = Complex()
    for x, r in terms:
        copy(state(*x), shift=r, out=c)
    c.check()
    return c


def exact_fallback(c, allowed):
    # Retry all pivots together in each degree. When no unit is in sight
    # use Euclidean row or column changes until a unit appears.
    ranks = Counter(c.dim[a] for a in allowed)
    for deg in list(ranks):
        cols = [
            {b: k for b, k in c.d[a].items() if b in allowed}
            for a in allowed
            if c.dim[a] == deg
        ]
        cols = [v for v in cols if v]
        while cols:
            p, j, i = min(
                (abs(k), j, i) for j, v in enumerate(cols) for i, k in v.items()
            )
            col = cols[j]
            if p == 1:
                col = cols.pop(j)
                for w in cols:
                    if i in w:
                        add(w, col, -w[i] * col[i])
                cols = [v for v in cols if v]
                ranks[deg] -= 1
                ranks[deg - 1] -= 1
                continue
            k = next((e for e in col if col[e] % p), None)
            h = next((e for e, v in enumerate(cols) if v.get(i, 0) % p), None)
            if k is not None:
                a = col[k] // col[i]
                for v in cols:
                    add(v, {k: v.get(i, 0)}, -a)
            elif h is not None:
                add(cols[h], col, -(cols[h][i] // col[i]))
            else:
                h = next(
                    (e for e, v in enumerate(cols) if any(x % p for x in v.values())),
                    None,
                )
                assert h is not None, ("nonprimitive differential", deg, p)
                add(cols[h], col, -(cols[h].get(i, 0) // col[i]))
                add(col, cols[h])
        assert ranks[deg] >= 0
    return +ranks


def integer_hom(c, allowed):
    # Compute rank of homology from units only, also certifying freeness.
    ranks = Counter(c.dim[a] for a in allowed)
    basis = {}
    for a in allowed:
        v = {b: k for b, k in c.d[a].items() if b in allowed}
        while v:
            b = next((b for b in v if b in basis), None)
            if b is not None:
                add(v, basis[b], -v[b])
            else:
                b = next((b for b, k in v.items() if abs(k) == 1), None)
                if b is None:
                    return exact_fallback(c, allowed)
                if v[b] < 0:
                    v = {d: -k for d, k in v.items()}
                basis[b] = v
                ranks[c.dim[a]] -= 1
                ranks[c.dim[b]] -= 1
                break
    assert all(h >= 0 for h in ranks.values())
    return +ranks


def realization(c):
    lo = min(c.dim.values())
    for a, i in c.dim.items():
        if i >= lo + 2:
            h = integer_hom(c, {b for b in c.d if not c.m[b] & ~c.m[a]})
            assert not any(k < i - 1 for k in h), ("realization hypothesis", a, i, h)


def solve_chain_iso(c, b):
    """Solve dF=Fd for a labelled map F from c to b.
    Search integral solutions whose diagonal blocks are unimodular.
    """
    src = defaultdict(list)
    dst = defaultdict(list)
    for z, d in ((c, src), (b, dst)):
        for i in z.d:
            d[z.dim[i], z.m[i]].append(i)
    assert Counter({a: len(g) for a, g in src.items()}) == Counter(
        {a: len(g) for a, g in dst.items()}
    )
    pairs = [
        (j, i)
        for i in c.d
        for j in b.d
        if c.dim[i] == b.dim[j] and not b.m[j] & ~c.m[i]
    ]
    ids = {v: k for k, v in enumerate(pairs)}
    eq = defaultdict(dict)
    up = defaultdict(dict)
    for h, col in c.d.items():
        for i, t in col.items():
            up[i][h] = t
    for k, (j, i) in enumerate(pairs):
        for j1, t in b.d[j].items():
            eq[j1, i][k] = t
        for i1, t in up[i].items():
            eq[j, i1][k] = -t
    equations = list(eq.values())
    back = []
    while equations:
        r = min(equations, key=len)
        k = next(a for a in r if abs(r[a]) == 1)
        v = {a: -t * r[k] for a, t in r.items() if a != k}
        equations.remove(r)
        for w in equations:
            if k in w:
                add(w, v, w.pop(k))
        equations = [w for w in equations if w]
        back.append((k, v))
    piv = {k for k, _ in back}
    free = set(range(len(pairs))) - piv
    forms = {k: {k: 1} for k in free}
    for k, v in reversed(back):
        forms[k] = data["lin"](forms, v)
    blocks = [[[forms[ids[j, i]] for i in src[key]] for j in dst[key]] for key in src]

    def det(a):
        # Integer fraction-free Gaussian elimination.
        den = 1
        sign = 1
        for k in range(len(a) - 1):
            p = next((i for i in range(k, len(a)) if a[i][k]), None)
            if p is None:
                return 0
            if p != k:
                a[k], a[p] = a[p], a[k]
                sign *= -1
            for i in range(k + 1, len(a)):
                for j in range(k + 1, len(a)):
                    a[i][j] = (a[i][j] * a[k][k] - a[i][k] * a[k][j]) // den
            den = a[k][k]
        return sign * a[-1][-1]

    def eval1(f):
        return sum(vals[k] * t for k, t in f.items())

    necessary = {
        next(iter(r[0][0])) for r in blocks if len(r) == 1 and len(r[0][0]) == 1
    }
    for _ in range(5000):
        vals = {k: rng.choice((-1, 1) if k in necessary else (-1, 0, 1)) for k in free}
        if all(
            abs(det([[eval1(x) for x in v] for v in block])) == 1 for block in blocks
        ):
            images = {i: {} for i in c.d}
            for (j, i), k in ids.items():
                if t := eval1(forms[k]):
                    images[i][j] = t
            for i, col in c.d.items():
                assert data["lin"](b.d, images[i]) == data["lin"](images, col)
            return
    raise AssertionError(("unimodular search", len(pairs), len(free), blocks))


def check_map(c, terms):
    out = wedge(terms)
    realization(out)
    c.simplify()
    out.simplify()
    solve_chain_iso(out, c)


def transitions():
    roots = set()
    for u, f in ends:
        h, terms = start(u, f)
        c = raw(u, f)
        if h == 2:
            c = extend(c)
        check_map(c, terms)
        roots.update(x for x, r in terms)
    for u, p in product(range(8), repeat=2):
        if not u & p:
            roots.add(entry("K", 0, u, p)[0])
    for t in ("Y", "Z", "Q", "Q3", "F", "D", "G", "E"):
        for m in (False, True):
            roots.add(entry(t, mir=m)[0])
    for t in ("a", "b", "P"):
        for k in range(int(t == "P"), 3):
            for m in (False, True):
                roots.add(entry(t, 0, k, mir=m)[0])
    for x in sorted(roots):
        try:
            check_map(extend(state(*x)), advance(*x))
        except Exception:
            print("Offending transition", x)
            raise
    phase(
        f"Labelled integral isomorphisms and realization conditions in all 41 starts and {len(roots)} further transitions"
    )


def arrow_table(c, test_monotonicity=False):
    z = horizontals(c)
    levels = [
        {a for a, m in z.m.items() if not (m & 7) & ~u and m >> 3 in f} for u, f in ends
    ]
    groups = [integer_hom(z, w) for w in levels]
    if test_monotonicity:
        assert all(len(g) <= 1 for g in groups)
    out = {}
    for k, (i, j) in enumerate(arrows):
        ai, aj = groups[i], groups[j]
        if test_monotonicity and ai and aj:
            assert min(ai) <= min(aj)
        for d in set(ai) & set(aj):
            if i == j:
                out[k, d] = ai[d]
        if i == j:
            continue
        # Compute relative homology over Z even when the map must vanish.
        rel = integer_hom(z, levels[j] - levels[i])
        rk = 0
        for d in range(max(z.dim.values()) + 2):
            rk = aj[d] + ai[d - 1] - rel[d] - rk
            assert 0 <= rk <= min(ai[d], aj[d])
            if rk:
                out[k, d] = rk
        assert rk == 0
    return out


@cache
def terminal(x):
    return arrow_table(state(*x), True)


def tableaux(N):
    for u, p in product(range(8), repeat=2):
        if not u & p:
            terminal(entry("K", 0, u, p)[0])
    for t in ("Y", "Z", "Q", "F", "D", "E", "G"):
        for m in (False, True):
            terminal(entry(t, mir=m)[0])
    for t in ("A", "B", "a", "b", "C", "P"):
        for k in range(int(t == "P"), 10):
            for m in (False, True):
                terminal(entry(t, 0, k, mir=m)[0])
    for v in (3, 6, 7):
        terminal(entry("J", 0, v)[0])
    phase(
        f"{terminal.cache_info().currsize} states, all {len(arrows)} arrows, integral relative groups and monotonicity"
    )
    current = []
    diag = {i: k for k, (i, j) in enumerate(arrows) if i == j}
    pred = [[j for j, k in arrows if i == k and i != j] for i in range(len(ends))]
    for s, f in ends:
        raw_c = extend(raw(s, f))
        length, terms = start(s, f)
        if length == 1:
            terms = [(v, p + q) for w, p in terms for v, q in advance(*w)]
        current.append((raw_c, Counter(terms)))
    references = Counter()
    for n in range(2, N + 1):
        maxima = defaultdict(lambda: (-1, -1))
        low = set()
        empty = 0
        for i, (raw_c, terms) in enumerate(current):
            actual = arrow_table(raw_c)
            expected = Counter()
            for (x, r), count in terms.items():
                for (k, d), a in terminal(x).items():
                    expected[k, d + r] += count * a
            assert expected == actual, (
                n,
                ends[i],
                expected - Counter(actual),
                Counter(actual) - expected,
            )
            deg = [[] for _ in ends]
            for (k, d), a in actual.items():
                b, c = arrows[k]
                if b == c:
                    deg[b].append(d - 1)
                    references[n, i, b, d] = a
            for j, D in enumerate(deg):
                if not D:
                    empty += 1
                    continue
                d = min(D)
                low.add(d + 1 - n)
                p, q = maxima[d]
                maxima[d] = (
                    max(p, max(D)),
                    max(q, max((t for j0 in pred[j] for t in deg[j0]), default=-1)),
                )
            if n < N:
                nxt = Counter()
                for (x, r), count in terms.items():
                    for y, t in advance(*x):
                        nxt[y, r + t] += count
                current[i] = extend(raw_c), nxt
        assert all(
            references[n, i, j, d] == references[n, j, i, d]
            for h, i, j, d in references
            if h == n
        )
        if n >= 5:
            assert all(
                a <= 2 * d - 1 and b <= 2 * d - 2 for d, (a, b) in maxima.items()
            )
        phase(
            f"Length {n}, {len(arrows) * len(ends)} integral arrows passed, {empty} empty, low excesses {sorted(low)}, maxima {dict(sorted(maxima.items()))}"
        )


if __name__ == "__main__":
    transitions()
    tableaux(9)

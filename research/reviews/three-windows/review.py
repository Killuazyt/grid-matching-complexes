#!/usr/bin/env python3
"""Independent finite checks of the column interfaces. Python 3.9+, no packages.

Pass the path to ThreeColumnData.lean as the sole argument. This script reads
the published numerical input. It does not execute Lean or import its generator.
"""
import re
import sys
from collections import Counter, defaultdict
from functools import lru_cache
from itertools import combinations
from pathlib import Path

if not __debug__:
    raise RuntimeError("Assertions must be enabled")

def read_books(text):
    books = {}
    for label, body in re.findall(r"^namespace (?!ThreeColumnData)(\w+)\n(.*?)^end \1$", text, re.M | re.S):
        dictionary = {}
        for obj, lines in re.findall(r"-- (\w) in order starting at type 1\n((?:--   .*\n)+)", body):
            dictionary[obj] = lines.replace("--", "").split()
        layers = {}
        for p, arrows, cells in re.findall(r"def p(\d+) : Layer :=\s*⟨\[(.*?)\],\s*\[(.*?)\]⟩", body, re.S):
            entries = re.findall(r"⟨\.(\w), (\d+), (\d+), (true|false)⟩", arrows)
            assert arrows.count("⟨") == len(entries)
            layers[int(p)] = ([(kind, int(row), int(col), -1 if neg == "true" else 1)
                               for kind, row, col, neg in entries],
                              [int(c) for c in re.findall(r"\d+", cells)])
        # Check index dispatch as well as the p-numbered layer declarations.
        dispatch = iter(body.split("def book : Book := fun c =>")[1].replace("⟨[], []⟩", "empty").split())
        def tree():
            t = next(dispatch)
            if t == "empty":
                return lambda c: None
            if t.startswith("p"):
                return lambda c: int(t[1:])
            assert t == "if" and next(dispatch) == "c"
            test, k = next(dispatch), int(next(dispatch))
            assert test in ("<", "==") and next(dispatch) == "then"
            yes = tree()
            assert next(dispatch) == "else"
            no = tree()
            return lambda c: yes(c) if (c < k if test == "<" else c == k) else no(c)
        get = tree()
        assert not list(dispatch)
        assert all(get(i) == (i if i in layers else None) for i in range(375))
        books[label] = dictionary, layers
    assert len(books) == 15
    return books

def put(v, x, n):
    m = v.get(x, 0) + n
    if m:
        v[x] = m
    else:
        v.pop(x, None)

def add(*vectors):
    v = {}
    for a in vectors:
        for x, n in a.items():
            put(v, x, n)
    return v

def apply(f, v):
    w = {}
    for x, n in v.items():
        for y, m in f.get(x, {}).items():
            put(w, y, n*m)
    return w

def typed(source, target, f, delta):
    assert set(f) <= source.keys()
    for x, col in f.items():
        q, m = source[x]
        for y, v in col.items():
            r, l = target[y]
            assert r == q + delta and (l & m) == l and v

def complex_ok(c, d):
    typed(c, c, d, -1)
    for v in d.values():
        assert not apply(d, v)

def flip(m, reflect):
    return (0, 4, 2, 6, 1, 5, 3, 7)[m] if reflect else m

def layer_index(i, j, n, period):
    def cap(g):
        return g if g < 2 else 2 + (g-2) % period
    l, h = sorted((i, j))
    order = 0 if i == j else 1 if i < j else 2
    return 125*order + 25*cap(l) + 5*cap(max(h-l-1, 0)) + cap(n-h-1)

def spec(s):
    family, k = s
    if family in ("A", "B"):
        return family + str(k%3), (2*k+1)//3 + 2, 1, "B"
    if family == "C" and k:
        return "C" + str(k%3), k+1, 3, "B"
    return "Single" + ("C0" if family == "C" else family), 1, 1, "Z"

@lru_cache(None)
def data(s):
    label, n, period, final = spec(s)
    names, layers = books[label]
    cells = defaultdict(dict)
    arrows = defaultdict(lambda: defaultdict(dict))
    def key(j, code):
        obj = "XYZWB"[code//10000]
        t = code//100 % 100
        assert 1 <= t <= len(names[obj])
        return j, names[obj][t-1]
    for i in range(n):
        for j in range(n):
            signals, codes = layers.get(layer_index(i, j, n, period), ([], []))
            assert i == j or not codes
            for code in codes:
                obj = "XYZWB"[code//10000]
                x = key(i, code)
                assert x not in cells[obj] and code % 10 < 8
                cells[obj][x] = (code//10 % 10, code % 10)
            for kind, row, col, sign in signals:
                put(arrows[kind][key(j, col)], key(i, row), sign)
    assert cells["X"] and cells[final]
    for obj in cells:
        complex_ok(cells[obj], arrows[obj])
    return cells, arrows, final

J, U, D, E, G, C0 = [(a, 0) for a in ("J7", "J3", "D", "E", "G", "C")]

def children(s):
    """Children each have their own state, shift, reflection and coordinate map."""
    f, k = s
    def ident(x):
        return x
    def names(i, **table):
        return lambda x: (i, table[x[1]])
    main = {J: (("A", 0), 0), U: (D, 0), D: (E, 2), E: (G, 0), G: (("B", 0), 1)}
    state, sh = main.get(s, ((f, k+1), 1))
    yield state, sh, False, ident
    if s == U or s == E:
        yield U, 1, s == U, names(0, p="extra")
    elif s == G:
        yield C0, 2, False, names(0, p="y", z="u")
    elif f in ("A", "B"):
        first = int(k%3 == 0)
        for j in range(first, first+(2*k+2)//3):
            if f == "A":
                yield U, 2, False, names(j, p="y.3")
                yield U, 2, True, names(j, p="y.6")
            else:
                yield C0, 2, False, names(j, p="y.3", z="u.3")
                yield C0, 2, True, names(j+1, p="y.6", z="u.6")
    elif f == "C" and k:
        new_word = [[2,4,1], [4,1,2], [1,2,4]][(k+1)%3]
        sites = [j for j in range(k+1) if new_word[j%3] != 2]
        assert len(sites)-1 == 2*k//3
        for j in sites[1:]:
            yield J, 2, False, names(j, p="extra")

@lru_cache(None)
def split(s):
    cells, arrows, last = data(s)
    indexed = {}
    for i, (child, sh, reflection, rename) in enumerate(children(s)):
        cc, aa, _ = data(child)
        for x, (q, m) in cc["X"].items():
            y = rename(x)
            assert y not in indexed
            indexed[y] = (i, x)
            assert cells[last][y] == (q+sh, flip(m, reflection)), (s, y, q, m)
            expected = {rename(a): v for a, v in aa["X"].get(x, {}).items()}
            assert arrows[last].get(y, {}) == expected, (s, y, expected)
    assert indexed.keys() == cells[last].keys()
    return indexed

def window(s):
    cc, aa, last = data(s)
    fam, _ = s
    out = {"A": (1, 3), "B": (1, 3), "C": (1, 2), "G": (1, 3),
           "J3": (0, 2), "J7": (0, 1), "D": (2, 3), "E": (0, 2)}
    for obj, (lo, hi) in (("X", (0, 2 if fam in ("A", "B", "D", "G") else 1)),
                           (last, out[fam])):
        c, d = cc[obj], aa[obj]
        assert all(lo <= q <= hi and (q != lo+2 or m == 7) for q, m in c.values())
        if hi == lo+2:
            bot = {i: (i, name) for (i, name), (q, _) in c.items() if q == lo}
            assert len(bot) == sum(q == lo for q, _ in c.values()) > 0
            fill = {}
            for x, (q, m) in c.items():
                if q == lo+1 and (x[1] in ("1", "3", "nu") or (x[1] == "g" and m != 5)):
                    assert x[0] not in fill
                    fill[x[0]] = x
            assert fill.keys() == bot.keys()
            assert all(d[fill[i]] == {x: 1} for i, x in bot.items())

def bits(h):
    return [a for a in (1, 2, 4) if h & a]

def step(c, d):
    """Append a column using the equations in Section 3."""
    cc, dd = {}, {}
    for x, (q, m) in c.items():
        for h in range(8):
            if h & m:
                continue
            for v in (0, 3, 6):
                if h & v:
                    continue
                y = (x, h, v)
                cc[y] = (q + len(bits(h)) + bool(v), h | v)
                sign = -1 if v else 1
                col = {(a, h, v): sign*b for a, b in d.get(x, {}).items()}
                for j, a in enumerate(bits(h)):
                    col[x, h-a, v] = sign*(-1)**(q+j)
                if v:
                    col[x, h, 0] = 1
                dd[y] = col
    complex_ok(cc, dd)
    return cc, dd

def retraction(c, d, raw, diff, section, projection, hom):
    """All identities are checked over Z on basis elements, with all labels."""
    typed(c, raw, section, 0)
    typed(raw, c, projection, 0)
    typed(raw, raw, hom, 1)
    for x in c:
        f = section.get(x, {})
        assert apply(diff, f) == apply(section, d.get(x, {})), "section chain condition"
        assert apply(projection, f) == {x: 1}
        assert not apply(hom, f)
    for y in raw:
        g, k, dy = projection.get(y, {}), hom.get(y, {}), diff.get(y, {})
        assert apply(d, g) == apply(projection, dy)
        assert add(apply(section, g), apply(diff, k), apply(hom, dy)) == {y: 1}
        assert not apply(projection, k) and not apply(hom, k)

@lru_cache(None)
def one(s):
    cc, aa, last = data(s)
    raw, diff = step(cc["X"], aa["X"])
    separate = last == "B"
    def ykey(t):
        (i, name), h, v = t
        return i, (str(v)+"." if v and not separate else "") + str(h)+"."+name
    def wkey(x, v):
        return x[0], (str(v)+"." if v else "")+x[1]
    def decode(t):
        v = t[2] if separate else 0
        return ykey(t), v
    inverse = {decode(t): t for t in raw}
    assert len(inverse) == len(raw)
    section, projection, hom = {}, {}, {}
    unpack = {(wkey(z, v) if separate else z): (z, v)
              for z, (_, m) in cc["Z"].items() for v in ((0, 3, 6) if separate else (0,))
              if not v & m}
    assert unpack.keys() == cc["W" if separate else "Z"].keys()
    for x in cc[last]:
        col = {}
        for w, a in (aa["M"][x] if separate else {x: 1}).items():
            z, v = unpack[w]
            for y, b in aa["J"][z].items():
                put(col, inverse[y, v], a*b)
        section[x] = col
    for t in raw:
        y, v = decode(t)
        col = {wkey(z, v): a for z, a in aa["Q"].get(y, {}).items()}
        projection[t] = apply(aa["I"], col) if separate else col
        hom[t] = {inverse[z, v]: (-a if v else a) for z, a in aa["K"].get(y, {}).items()}
    retraction(cc[last], aa[last], raw, diff, section, projection, hom)
    return raw, section, projection, hom

def sum_of(blocks):
    cells, diff = {}, {}
    for i, (s, sh, ref) in enumerate(blocks):
        cc, aa, _ = data(s)
        for x, (q, m) in cc["X"].items():
            cells[i, x] = (q+sh, flip(m, ref))
            diff[i, x] = {(i, y): a for y, a in aa["X"].get(x, {}).items()}
    return cells, diff

def advance(blocks, omit=None):
    following, F, Gmap, K = [], {}, {}, {}
    for i, (s, sh, ref) in enumerate(blocks):
        start = len(following)
        for child, q, b, _ in children(s):
            following.append((child, sh+q, b != ref))
        small = {y: (start+j, x) for y, (j, x) in split(s).items()}
        raw, sec, proj, hom = one(s)
        def moved(t):
            x, h, v = t
            return (i, x), flip(h, ref), flip(v, ref)
        def sign(t):
            count = len(bits(t[1]))
            shift = 0 if omit == "shift" else sh*count
            reversal = 0 if omit == "reflection" else ref*(count*(count-1)//2)
            return (-1)**(shift + reversal)
        for y, col in sec.items():
            F[small[y]] = {moved(t): sign(t)*a for t, a in col.items()}
        for t in raw:
            Gmap[moved(t)] = {small[y]: sign(t)*a for y, a in proj[t].items()}
            K[moved(t)] = {moved(u): sign(t)*sign(u)*a for u, a in hom[t].items()}
    retraction(*sum_of(following), *step(*sum_of(blocks)), F, Gmap, K)
    return following, F, Gmap, K

def actual(n):
    """Independent graph and face enumeration. Vertices are numbered by columns."""
    edges = []
    for i, j in combinations(range(3*n), 2):
        if abs(i//3-j//3)+abs(i%3-j%3) == 1:
            edges.append((i, j))
    def order(edge):
        u, v = edge
        return (0, -(u//3), u%3) if v-u == 1 else (1, u//3, u%3)
    edges.sort(key=order)
    c, d = {}, {}
    def visit(prefix, occupied, first):
        c[prefix] = (len(prefix), occupied >> (3*n-3))
        d[prefix] = {prefix[:i]+prefix[i+1:]: (-1)**i for i in range(len(prefix))}
        for j in range(first, len(edges)):
            a, b = edges[j]
            mask = (1 << a) | (1 << b)
            if not occupied & mask:
                visit(prefix + (edges[j],), occupied | mask, j+1)
    visit((), 0, 0)
    return c, d

def grow(n, blocks, old, sec, proj, hom):
    """Compose labelled retractions and compare directly with the matching complex."""
    following, f, g, k = advance(blocks)
    cells, diff = sum_of(following)
    raw, bd = actual(n)
    c, d = step(*old)
    b = 3*n-3
    def face(x, h, v):
        vertical = () if not v else ((b, b+1),) if v == 3 else ((b+1, b+2),)
        return vertical + x + tuple((b+r-3, b+r) for r in range(3) if h & (1<<r))
    to_face = {t: face(*t) for t in c}
    assert len(c) == len(raw) and {to_face[t]: a for t, a in c.items()} == raw
    for t, col in d.items():
        assert {to_face[u]: a for u, a in col.items()} == bd[to_face[t]]
    # Lift the preceding retraction by the column functor. The vertical
    # coordinate is first, hence the minus sign for the degree-one homotopy.
    inner = {}
    for t in g:
        x, h, v = t
        inner[t] = {to_face[y, h, v]: a for y, a in sec[x].items()}
    F = {x: apply(inner, col) for x, col in f.items()}
    P, K = {}, {}
    for (x, h, v), y in to_face.items():
        middle = {(z, h, v): a for z, a in proj[x].items()}
        P[y] = apply(g, middle)
        prev = {to_face[z, h, v]: (-a if v else a) for z, a in hom[x].items()}
        K[y] = add(prev, apply(inner, apply(k, middle)))
    retraction(cells, diff, raw, bd, F, P, K)
    return following, (raw, bd), F, P, K

def units(cols):
    """Compute the rank by integral unit pivots only. Fail on a nonunit residue."""
    pending = [dict(v) for v in cols if v]
    rank = 0
    while pending:
        j, i, sign = next((j, i, a) for j, c in enumerate(pending)
                          for i, a in c.items() if abs(a) == 1)
        pivot = pending.pop(j)
        for col in pending:
            if i in col:
                f = -sign*col[i]
                for row, n in pivot.items():
                    put(col, row, f*n)
        pending = [v for v in pending if v]
        rank += 1
    return rank

def profile(c, d):
    result = []
    for level in range(8):
        group = defaultdict(list)
        for x, (q, mask) in c.items():
            if level & mask == mask:
                group[q-1].append(x)
        rank = {q: units(d[x] for x in xs) for q, xs in group.items()}
        h = {q: len(xs)-rank[q]-rank.get(q+1, 0) for q, xs in group.items()}
        result.append({q: r for q, r in h.items() if r})
    return result

def relative_test(small, actual_chains, sec, proj, hom):
    """Compare augmented chains with chains relative to the first vertical."""
    c, d = actual_chains
    point = ((0, 1),)
    assert c[point] == (1, 0) and c[()] == (0, 0) and d[point] == {(): 1}
    relative = {x: a for x, a in c.items() if x != point and x}
    def quotient(v):
        return {x: y for x, y in v.items() if x in relative}
    bd = {x: quotient(d[x]) for x in relative}
    complex_ok(relative, bd)
    lift = {x: ({x: 1, point: -1} if len(x) == 1 else {x: 1}) for x in relative}
    drop = {x: quotient({x: 1}) for x in c}
    retraction(relative, bd, c, d, lift, drop, {(): {point: 1}})
    f = {x: quotient(v) for x, v in sec.items()}
    g = {x: apply(proj, v) for x, v in lift.items()}
    k = {x: quotient(apply(hom, v)) for x, v in lift.items()}
    retraction(*small, relative, bd, f, g, k)
    print("n=4  relative chain comparison passed")

def direct_test():
    blocks = [(J, 0, False)]
    z = next(iter(sum_of(blocks)[0]))
    old, sec, proj, hom = ({(): (0, 7)}, {(): {}}), {z: {(): 1}}, {(): {z: 1}}, {(): {}}
    for n in range(1, 6):
        if n in (3, 5):
            omit = "shift" if n == 3 else "reflection"
            try:
                advance(blocks, omit)
            except AssertionError as err:
                assert str(err) == "section chain condition"
                print(f"n={n}  omitting the {omit} sign breaks the chain condition")
            else:
                raise AssertionError("missing sign was not detected")
        blocks, old, sec, proj, hom = grow(n, blocks, old, sec, proj, hom)
        small = sum_of(blocks)
        print(f"n={n}  actual={len(old[0])}  reduced={len(small[0])}  occurrences={len(blocks)}")
        if n == 4:
            relative_test(small, old, sec, proj, hom)
            h = profile(*old)
            assert h == profile(*small)
            assert h == [{2: 5}, {2: 4}, {2: 5}, {3: 3}, {2: 4}, {2: 1}, {3: 3}, {3: 9}]
            print("n=4  reduced homology ranks by mask and dimension", h)
            print("n=4  reduced model by (cell dimension, mask)",
                  sorted(Counter((q-1, m) for q, m in small[0].values()).items()))
            print("n=4  oriented simplicial faces by size",
                  sorted(Counter(q for q, _ in old[0].values()).items()))

def polynomial(*factors):
    out = [1]
    for factor in factors:
        z = [0]*(len(factor)+len(out)-1)
        for i, a in enumerate(out):
            for j, b in enumerate(factor):
                z[i+j] += a*b
        out = z
    return out

def rank_test():
    """Accumulate actual terminal ranks, then test both polynomial equations."""
    L = [1, -1, 0, -1, 1]
    P = polynomial(L, [1, 0, 1], [1, -2, 1, 0, 3, -3, 1, 1, 2])
    Q = polynomial(L, L, L, [1, -1, 0, -1])
    R = [0]*10 + [2, 2, 2, 8, 10, 6, 2]
    ranks, returns = Counter(), Counter()
    blocks = Counter({(J, 0, False): 1})
    for n in range(41):
        nxt = Counter()
        for (s, sh, reflect), mult in blocks.items():
            for q, r in state_ranks(s).items():
                ranks[n, q+1+sh-n] += mult*r
            if s == J:
                returns[n, sh-n] += mult
            for child, d, ref, _ in children(s):
                nxt[child, sh+d, ref != reflect] += mult
        if n == 10:
            assert blocks[(("A", 9), 9, False)] and blocks[(("C", 3), 10, False)]
            c, d = sum_of([(("A", 9), 9, False), (("C", 3), 10, False)])
            assert (11, 5) in c.values() and profile(c, d)[5][8] > 0
        if n == 12:
            assert blocks[(("A", 11), 11, False)] and blocks[(("A", 1), 12, False)]
            c, _ = sum_of([(("A", 11), 11, False), (("A", 1), 12, False)])
            assert {11, 14} <= {q for q, _ in c.values()}
        blocks = nxt
    for a, numerator in ((ranks, P), (returns, Q)):
        assert all(0 <= 10*j <= n for n, j in a)
        for n in range(41):
            for j in range(6):
                lhs = sum(b*a[n-i, j] for i, b in enumerate(Q))
                rhs = sum(b*a[n-i, j-1] for i, b in enumerate(R))
                if j == 0 and n < len(numerator):
                    rhs += numerator[n]
                assert lhs == rhs
    print("Both coefficient recurrences passed through n=40")
    print("Whole-sum counterexamples confirmed at n=10 and n=12")

@lru_cache(None)
def state_ranks(s):
    c, a, _ = data(s)
    return profile(c["X"], a["X"])[7]

if __name__ == "__main__":
    books = read_books(Path(sys.argv[1]).read_text(encoding="utf-8"))
    states = [J, U, D, E, G] + [(x, k) for x in "ABC" for k in range(40)]
    for state in states:
        split(state)
        window(state)
        one(state)
    print(f"Passed {len(states)} single-input checks, including C_0 as a separate case")
    # One representative of each of the fifteen tables in each parity
    # and orientation. These blocks need not occur in a single grid.
    for s in [J, U, D, E, G, C0] + [(x, k) for x in "ABC" for k in (3, 4, 5)]:
        advance([(s, d, ref) for d in (3, 4) for ref in (False, True)])
    print("Parity and reflection tests passed on all 15 table families")
    direct_test()
    rank_test()

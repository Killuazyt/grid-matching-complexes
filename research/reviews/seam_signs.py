"""Independent audit of the four-row first-loss finite data, over F2.
Read raw lists and transitions, not the main verifier. Use direct projection
ranks and boundary rows. Work from the
repository root. No imports from the public package.
"""

import json
import re
from pathlib import Path
from functools import lru_cache
from collections import Counter
from itertools import product, permutations, combinations

raw = json.loads(Path("experiments/certificates/four-row-pairs.json").read_text())
states = [
    tuple(
        (n, m, sum(1 << i for i, v in zip(d[::2], d[1::2]) if v % 2)) for n, m, d in s
    )
    for s in raw["states"]
]
tr = {int(i): data[0] for i, data in raw["transitions"].items()}
tex = Path("paper/four/fixed.tex").read_text()
table = list(
    map(
        int,
        re.findall(
            r"-?\d+", tex.split(r"B=\begin{pmatrix}")[1].split(r"\end{pmatrix}")[0]
        ),
    )
)
words = list(map("".join, product("RDP", repeat=4)))
assert len(table) == 81
limits = dict(zip(words, [x - 1 for x in table]))


def bits(x):
    while x:
        b = x & -x
        yield b.bit_length() - 1
        x -= b


def test_state(c):
    for i, (n, m, d) in enumerate(c):
        q = 0
        for j in bits(d):
            r, a, e = c[j]
            assert r == n - 1 and a & m == a
            q ^= e
        assert q == 0


for c in states:
    test_state(c)


def rank(cols):
    piv = {}
    for x in cols:
        while x:
            i = x.bit_length()
            if i in piv:
                x ^= piv[i]
            else:
                piv[i] = x
                break
    return len(piv)


def hom(c, allowed=None):
    # Quotient boundaries for selected rows.
    mask = (1 << len(c)) - 1 if allowed is None else allowed
    counts = Counter()
    matrices = {}
    for i in bits(mask):
        k, m, d = c[i]
        counts[k] += 1
        if d & mask:
            matrices.setdefault(k, []).append(d & mask)
    for k, b in matrices.items():
        r = rank(b)
        counts[k] -= r
        counts[k - 1] -= r
    assert all(k >= 0 and n >= 0 for k, n in counts.items())
    return +counts


def kernel(c, k, fullmask):
    bad = [d for i, (n, m, d) in enumerate(c) if n == k and not (1 << i) & fullmask]
    high = [d for n, m, d in c if n == k + 1]
    return len(bad) - rank(bad) - rank(high) + rank(d & fullmask for d in high)


def single(c, k):
    return kernel(c, k, sum(1 << i for i, (_, m, _) in enumerate(c) if m == 15))


def tensor(c, b):
    return tuple(
        (
            k + t,
            m | (a << 4),
            sum(1 << (r * len(b) + j) for r in bits(d)) ^ (e << (i * len(b))),
        )
        for i, (k, m, d) in enumerate(c)
        for j, (t, a, e) in enumerate(b)
    )


all_seams = [
    tuple((1 << x) | (16 << y) for x, y in zip(u, v))
    for s in (1, 2, 3, 4)
    for u in combinations(range(4), s)
    for v in permutations(range(4), s)
]
assert len(all_seams) == 208
complete = [x for x in all_seams if len(x) == 4]


def passes(c, k, seam):
    return kernel(
        c, k, sum(1 << i for i, (_, m, _) in enumerate(c) if all(m & p for p in seam))
    )


def formula(c, offset, frame):
    res = {}
    for w in words:
        avoid = sum(1 << i for i, x in enumerate(w) if x == "D")
        take = sum(1 << i for i, x in enumerate(w) if x == "P")
        b = hom(
            c,
            sum(
                1 << i
                for i, (_, m, _) in enumerate(c)
                if not avoid & m and take & m == take
            ),
        )
        if frame is not None:
            delta, drop = frame
            f = hom(
                drop,
                sum(
                    1 << i
                    for i, (_, m, _) in enumerate(drop)
                    if not avoid & m and take & m == take
                ),
            )
            b.subtract({j + delta: n for j, n in f.items()})
            assert all(n >= 0 for n in b.values())
            b = +b
        if b:
            res[w] = 2 * max(b) + offset
    return res


def quiet(c, k, frame=None):
    return all(x <= limits[w] for w, x in formula(c, -2 * k - 2, frame).items())


def reduce(c):
    # Simultaneous elementary (unlabelled degree, label) contractions over F2.
    # Each target pivot removes the lower row and its source column.
    ds = [d for k, m, d in c]
    who = [0] * len(c)
    for i, d in enumerate(ds):
        for j in bits(d):
            who[j] |= 1 << i
    active = (1 << len(c)) - 1
    while True:
        found = False
        for i in bits(active):
            label = c[i][1]
            for j in bits(ds[i] & active):
                if c[j][1] == label:
                    found = True
                    break
            if found:
                break
        if not found:
            break
        active ^= (1 << i) | (1 << j)
        u = ds[i] & active
        v = who[j] & active
        for t in bits(u):
            who[t] ^= v
        for t in bits(v):
            ds[t] ^= u
    ren = {i: j for j, i in enumerate(bits(active))}
    q = tuple(
        (c[i][0], c[i][1], sum(1 << ren[t] for t in bits(ds[i] & active))) for i in ren
    )
    test_state(q)
    return q


def transfer(c):
    # Raw horizontal-plus-vertical matchings in one fresh column.
    terms = []
    index = {}
    for i, (k, m, d) in enumerate(c):
        for x in range(16):
            if x & m:
                continue
            for y in (0, 3, 6, 12, 15):
                if y & x:
                    continue
                index[i, x, y] = len(terms)
                terms.append((i, x, y))
    out = []
    for i, x, y in terms:
        k, m, d = c[i]
        dd = sum(1 << index[j, x, y] for j in bits(d))
        dd += sum(1 << index[i, x ^ (1 << j), y] for j in bits(x))
        if y == 15:
            dd ^= (1 << index[i, x, 3]) ^ (1 << index[i, x, 12])
        elif y:
            dd ^= 1 << index[i, x, 0]
        out.append((k + x.bit_count() + y.bit_count() // 2, x | y, dd))
    return reduce(out)


def paths(i, h, stop=False):
    z = Counter({(0, i): 1})
    root = {}
    for l in range(1, h + 1):
        a = Counter()
        for (s, j), n in z.items():
            for t, b in tr[j]:
                if stop and (b in (0, 10, 11, 34, 35) or b == 1 and l >= 2):
                    key = (l - (b == 1), s + t, b if b != 1 else 0)
                    root[key] = root.get(key, 0) + n
                else:
                    a[s + t, b] += n
        z = a
    return root, z


def terminal(i, h, t):
    p = {0: 0, 10: 3, 11: 3, 34: 2, 35: 2}[i]
    assert (p + 6 * h - t) % 4 == 0
    k = (p + 6 * h - t) // 4
    a = Counter()
    for (s, j), r in paths(i, h)[1].items():
        assert max(hom(states[j]), default=-100) <= k - s
        if single(states[j], k - s):
            a[j, k - s] += r
    return a


def fixed():
    first = set()
    for i in (10, 11):
        for h in [1, 3, 5]:
            x = terminal(i, h, 1)
            print("first", i, h, x)
            assert all(quiet(states[j], k) for j, k in x)
            assert {a: n for a, n in x.items() if a[0] in (24, 25)} == (
                {(i + 14, 1): 1} if h % 4 == 1 else {}
            )
            first.update(x)
    assert len(first) == 10
    for i in (34, 35):
        for h in [0, 2]:
            x = terminal(i, h, 2)
            loud = {a: n for a, n in x.items() if not quiet(states[a[0]], a[1])}
            assert loud == {(i if h == 0 else 69 - i, 0): 1}
    checked = set()
    for i in (10, 11):
        for h in range(0, 8, 2):
            T = terminal(i, h, 3)
            print("third", i, h, T)
            assert {a: n for a, n in T.items() if a[0] in (41, 43)} == (
                {(2 * i + 21, 1): 1} if h % 4 == 2 else {}
            )
            for j, k in T:
                if (j, k) in checked:
                    continue
                checked.add((j, k))
                for l, a in first:
                    cc = tensor(states[l], states[j])
                    if l in (24, 25) and j in (41, 43):
                        continue
                    for seam in complete:
                        assert not passes(cc, a + k, seam), (j, l, seam)
    print("all unmarked short pairs checked", len(checked) * 10 * 24 - 4 * 24)
    for i in (24, 25):
        for j in (41, 43):
            cc = tensor(states[i], states[j])
            positive = {}
            for seam in all_seams:
                v = passes(cc, 2, seam)
                if v:
                    assert len(seam) == 4 and v == 1
                    positive["".join(str(p.bit_length() - 4) for p in seam)] = v
            print("marked", i, j, positive)
    for i in (10, 11, 34, 35):
        width = 4 if i > 30 else 6
        ret, rest = paths(i, width, True)
        if i < 30:
            ret[7, 11, 0] = 1
        print(
            "return",
            i,
            sorted(
                (h, s, j, ({0: 0, 10: 3, 11: 3, 34: 2, 35: 2}[j] - 6 * h + 4 * s), v)
                for (h, s, j), v in ret.items()
            ),
        )
        for s, j in rest:
            h = width
            c = states[j]
            frame = None
            if j in (134, 136):
                c = transfer(c)
                h += 1
                frame = (3, states[0])
            for delay in range(4):
                if quiet(c, 1.5 * h - s, frame):
                    break
                if h % 2 == 0 and h >= (4 if i > 30 else 8):
                    print("exception", i, h, j, s, len(c))
                    k = 3 * h // 2 - s
                    for l, a in first:
                        cc = tensor(states[l], c)
                        dd = None if frame is None else tensor(states[l], frame[1])
                        for seam in complete:
                            z = passes(cc, k + a, seam)
                            if dd is not None:
                                z -= passes(dd, k + a - frame[0], seam)
                            assert z == 0, (i, h, s, j, l, a, seam, z)
                h += 1
                c = transfer(c)
                if frame is not None:
                    frame = (3, transfer(frame[1]))
            else:
                raise AssertionError((i, h, s, j))
    print("all fixed checks complete")


if __name__ == "__main__":
    fixed()


def boundcheck():
    @lru_cache(None)
    def forest(edges):
        c = [(0, 0, 0)]
        for b in edges:
            index = {}
            for i in range(len(c)):
                k, m, d = c[i]
                if m & b:
                    continue
                index[i] = len(c)
                c.append((k + 1, m | b, (1 << i) | sum(1 << index[j] for j in bits(d))))
        return 2 * max(hom(c), default=-100) - 3

    def loc(u, v):
        mask = sum(1 << i for i in range(4) if "D" not in (u[i], v[i]))
        edges = [j for j in (3, 6, 12) if j & mask == j]
        for z, word in enumerate((u, v)):
            edges.extend(
                (1 << i) | (16 << (i + 4 * z))
                for i in range(4)
                if word[i] == "P" and mask >> i & 1
            )
        return forest(tuple(edges))

    rules = [[("RR", 0), ("DD", 2)], [("DP", 0), ("PR", 0)], [("PD", 0), ("RP", 0)]]
    full = "RRRR"

    def change(w, i, c):
        return w[:i] + c + w[i + 1 :]

    @lru_cache(None)
    def test(u, v, w, pool):
        if not pool:
            return loc(u, v) + limits[w]
        return min(
            max(
                test(u, change(v, i, p), change(w, i, q), pool ^ (1 << i)) + cost
                for (p, q), cost in rule
            )
            for i in bits(pool)
            for rule in rules
        )

    diffs = []
    for w in words:
        free = sum(1 << i for i, c in enumerate(w) if c != "D")
        b = test(w, full, full, free)
        assert b <= limits[w], (w, b, limits[w])
        diffs.append(b - limits[w])
        p = w.count("P")
        d = w.count("D")
        if d and p == 0:
            assert limits[w] <= (-5 if d == 4 else -3)
        if d == 2 and (p == 1 or p == 2 and "DD" not in w):
            assert limits[w] <= -3
    print("profile slack", Counter(diffs))


def cross(a, b):
    # Pair directly: choose any crossing set disjoint from both used labels.
    items = []
    index = {}
    for i, (s, m, _) in enumerate(a):
        for j, (t, n, _) in enumerate(b):
            ok = 15 ^ (m | n)
            q = ok
            while True:
                index[i, j, q] = len(items)
                items.append((i, j, q))
                if not q:
                    break
                q = ok & (q - 1)
    out = []
    for i, j, q in items:
        s, _, d = a[i]
        t, _, e = b[j]
        ds = sum(1 << index[z, j, q] for z in bits(d))
        ds += sum(1 << index[i, z, q] for z in bits(e))
        ds += sum(1 << index[i, j, q ^ (1 << z)] for z in bits(q))
        out.append((s + t + q.bit_count(), 0, ds))
    return hom(out)


def signs():
    @lru_cache(None)
    def m(i, j):
        return cross(states[i], states[j])

    raw = []
    for h in range(0, 11, 2):
        e = min(h, 4)
        row = []
        for a in (34, 35):
            z = 0
            for (s, i), b in paths(10, h - e)[1].items():
                for (t, j), c in paths(a, e)[1].items():
                    z += b * c * m(i, j)[1 + 3 * h // 2 - s - t]
            row.append(z)
        raw.append(row)
    assert raw == [[0, 2], [3, 1], [1, 5], [6, 2], [2, 8], [9, 3]], raw
    print("D+ E± transitions", raw)


def traces():
    signs = {
        (0, 0): ("1324", "3124"),
        (0, 1): ("2431", "4231"),
        (1, 0): ("4213", "4231"),
        (1, 1): ("1324", "1342"),
    }

    def tau(w):
        return 4 if w == "4231" else int(w in ("2431", "4213", "4132", "3241"))

    for p in permutations("1234"):
        s = "".join(p)
        u = "".join(str(p.index(a) + 1) for a in "1234")
        t0 = sum((s in signs[i, i]) + (u in signs[i, i]) for i in (0, 1))
        t1 = sum((s in signs[i, 1 - i]) + (u in signs[i, 1 - i]) for i in (0, 1))
        assert t1 == tau(s) and t0 == tau(s[::-1])
    print("all trace permutations pass")


if __name__ == "__main__":
    boundcheck()
    traces()
    signs()

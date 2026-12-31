"""Additional direct integral audit of the product ranks.

Only four-row-pairs.json is shared with the package. Work from the repository
root. Each rank calculation must admit
unit pivots all the way down, so the result works over every field.
"""

import json
from pathlib import Path
from itertools import combinations, permutations
from collections import Counter, deque

raw = json.loads(Path("experiments/certificates/four-row-pairs.json").read_text())
states = [
    tuple((n, m, dict(zip(d[::2], d[1::2]))) for n, m, d in s) for s in raw["states"]
]
tr = {int(i): data[0] for i, data in raw["transitions"].items()}
stats = Counter()


def add(c, a, d):
    for i, v in d.items():
        q = c.get(i, 0) + a * v
        if q:
            c[i] = q
        elif i in c:
            del c[i]


def check(c):
    for i, (k, m, d) in enumerate(c):
        db = {}
        for j, t in d.items():
            n, v, p = c[j]
            assert n == k - 1 and v & m == v and t
            add(db, t, p)
        assert not db, (i, k, db)


for c in states:
    check(c)


def integer_rank(cols):
    # Keep a triangular collection of unit pivots. Delay nonunit columns.
    b = {}
    pending = list(cols)
    while pending:
        deferred = []
        for v in pending:
            z = v.copy()
            while z:
                hits = [i for i in z if i in b]
                if not hits:
                    break
                i = min(hits, key=lambda i: b[i][0])
                add(z, -z[i], b[i][1])
            if not z:
                continue
            hits = [i for i, t in z.items() if abs(t) == 1]
            if not hits:
                deferred.append(z)
                continue
            i = min(hits)
            if z[i] < 0:
                z = {j: -t for j, t in z.items()}
            b[i] = (len(b), z)
        assert len(deferred) < len(pending), deferred[:3]
        pending = deferred
    stats["rank matrices"] += 1
    stats["unit pivots"] += len(b)
    return len(b)


def top(c):
    counts = Counter(k for k, m, d in c)
    for k in list(counts):
        r = integer_rank(d for n, m, d in c if n == k)
        counts[k] -= r
        counts[k - 1] -= r
    return max(+counts, default=-100)


def direct(c, k):
    mid = [i for i, (n, m, d) in enumerate(c) if n == k]
    higher = [d for n, m, d in c if n == k + 1]
    total = integer_rank(higher)

    def compute(good):
        inside = [i for i in mid if i not in good]
        lo = integer_rank(c[i][2] for i in inside)
        projection = integer_rank(
            {j: t for j, t in d.items() if j in good} for d in higher
        )
        return len(inside) - lo - total + projection

    return compute


def single(c, k):
    return direct(c, k)({i for i, (n, m, d) in enumerate(c) if m == 15 and n == k})


def tensor(a, b):
    out = []
    for i, (s, m, d) in enumerate(a):
        for j, (t, n, e) in enumerate(b):
            dd = {v * len(b) + j: x for v, x in d.items()}
            dd.update({i * len(b) + v: (-1) ** s * x for v, x in e.items()})
            out.append((s + t, m | (n << 4), dd))
    return out


def pair(a, b, k):
    c = tensor(a, b)
    check(c)
    mid = [(i, m) for i, (n, m, d) in enumerate(c) if n == k]
    obs = direct(c, k)

    def kernel(edges):
        return obs({i for i, m in mid if all(m & e for e in edges)})

    return kernel


def contract(c):
    # Cancel a unit between two equal masks. Each update takes the
    # Schur complement at the specified unimodular entry.
    check(c)
    c = [(n, m, d.copy()) for n, m, d in c]
    r = [set() for x in c]
    for i, (n, m, d) in enumerate(c):
        for j in d:
            r[j].add(i)
    active = set(range(len(c)))
    q = deque(sorted(active, key=lambda i: len(c[i][2])))
    while q:
        i = q.popleft()
        if i not in active:
            continue
        n, m, d = c[i]
        cand = [j for j, t in d.items() if abs(t) == 1 and c[j][1] == m]
        if not cand:
            continue
        j = min(cand, key=lambda j: len(r[j]))
        for z in list(r[j]):
            if z == i:
                continue
            p = c[z][2]
            for t in p:
                r[t].remove(z)
            add(p, -p[j] * d[j], d)
            for t in p:
                r[t].add(z)
            q.append(z)
        for z in r[i]:
            del c[z][2][i]
        for z in d:
            r[z].remove(i)
        for z in c[j][2]:
            r[z].remove(j)
        active.remove(i)
        active.remove(j)
    conv = {i: j for j, i in enumerate(sorted(active))}
    a = [(c[i][0], c[i][1], {conv[j]: t for j, t in c[i][2].items()}) for i in conv]
    check(a)
    return a


def transfer(c):
    opts = [(x,) + (v,) for x in range(16) for v in (0, 3, 6, 12, 15) if not x & v]
    terms = [(i, x, v) for i, (k, m, d) in enumerate(c) for x, v in opts if not x & m]
    p = {a: j for j, a in enumerate(terms)}
    out = []
    for i, x, v in terms:
        k, m, d = c[i]
        dd = {p[j, x, v]: t for j, t in d.items()}
        a = k
        for b in (1, 2, 4, 8):
            if x & b:
                dd[p[i, x ^ b, v]] = (-1) ** a
                a += 1
        for b in (3, 12) if v == 15 else ([v] if v else []):
            dd[p[i, x, v ^ b]] = (-1) ** a
            a += 1
        out.append((a, x | v, dd))
    return contract(out)


def paths(i, h):
    z = Counter({(0, i): 1})
    for _ in range(h):
        other = Counter()
        for (s, j), n in z.items():
            for t, v in tr[j]:
                other[s + t, v] += n
        z = other
    return z


def marked(i, h, t):
    q = {10: 3, 11: 3, 34: 2, 35: 2}[i] + 6 * h - t
    assert q % 4 == 0
    k = q // 4
    dst = Counter()
    for (s, j), v in paths(i, h).items():
        assert top(states[j]) <= k - s
        if single(states[j], k - s):
            dst[j, k - s] += v
    return dst


def matches():
    return [
        tuple((1 << i) | (16 << j) for i, j in zip(x, y))
        for n in range(1, 5)
        for x in combinations(range(4), n)
        for y in permutations(range(4), n)
    ]


def main():
    first = set()
    third = set()
    for i in (10, 11):
        for h in (1, 3, 5):
            m = marked(i, h, 1)
            first.update(m)
            assert {a: v for a, v in m.items() if a[0] in (24, 25)} == (
                {(i + 14, 1): 1} if h % 4 == 1 else {}
            )
        for h in (0, 2, 4, 6):
            m = marked(i, h, 3)
            third.update(m)
            assert {a: v for a, v in m.items() if a[0] in (41, 43)} == (
                {(2 * i + 21, 1): 1} if h % 4 == 2 else {}
            )
    assert len(first) == 10
    all_m = matches()
    full = [p for p in all_m if len(p) == 4]
    expected = {
        (24, 41): {"1324", "3124"},
        (24, 43): {"2431", "4231"},
        (25, 41): {"4213", "4231"},
        (25, 43): {"1324", "1342"},
    }
    for i, a in sorted(first):
        for j, b in sorted(third):
            test = pair(states[i], states[j], a + b)
            signs = expected.get((i, j))
            for s in all_m if signs else full:
                word = "".join(str(e.bit_length() - 4) for e in s)
                want = int(bool(signs) and word in signs)
                value = test(s)
                assert value == want, (i, j, s, want, value)
                stats["short marked" if signs else "short unmarked"] += 1
        print("short disc", i, stats)
    for j in (38, 39, 134, 136):
        c = transfer(transfer(states[j]))
        small = transfer(states[0]) if j >= 134 else None
        print("exception", j, len(c))
        for i, a in first:
            test = pair(states[i], c, a + 4)
            if small:
                blank = pair(states[i], small, a + 1)
            for p in full:
                assert test(p) == (blank(p) if small else 0), (j, i, p)
                stats["delayed unmarked"] += 1
    print(stats)


if __name__ == "__main__":
    main()

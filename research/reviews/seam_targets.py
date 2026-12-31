"""Independent integral cross-check of Part IV, including all 208 seams.
Use direct ranks of restricted differentials and of a joint block matrix.
Only the raw JSON and the LaTeX tables are shared with the source verifier.
"""

import runpy, re
from itertools import product, combinations, permutations
from functools import lru_cache
from pathlib import Path
from collections import Counter, defaultdict

D = Path(__file__).resolve().parent
q = runpy.run_path(str(D / "seam_integral.py"))
states, rank, paths, tensor, transfer, stats, tr, check = [
    q[i]
    for i in (
        "states",
        "integer_rank",
        "paths",
        "tensor",
        "transfer",
        "stats",
        "tr",
        "check",
    )
]
notes = Path("paper/four")
tex = (notes / "fixed.tex").read_text()
table = list(
    map(
        int,
        re.findall(
            r"-?\d+", tex.split(r"B=\begin{pmatrix}")[1].split(r"\end{pmatrix}")[0]
        ),
    )
)
words = list(map("".join, product("RDP", repeat=4)))
B = dict(zip(words, table))
params = {0: 0, 10: 4, 11: 4, 34: 2, 35: 2}
width = {0: 10, 10: 6, 11: 6, 34: 4, 35: 4}
weak_data = {
    0: {(0, 0): 0, (1, 0): -1, (2, 0): -1, (3, 0): -3, (4, 0): -3, (1, 1): -1},
    2: {(0, 0): 0, (1, 0): 0, (2, 0): -2, (3, 0): -2, (4, 0): -4, (2, 1): -2},
}


class Strip:
    def __init__(self, c, sub=None):
        self.c = c
        self.sub = sub
        self.memo = {}

    def hom(self, av, force=0):
        if (av, force) not in self.memo:
            allowed = {
                i
                for i, (k, m, d) in enumerate(self.c)
                if not m & av and m & force == force
            }
            vals = Counter(self.c[i][0] for i in allowed)
            for k in list(vals):
                r = rank(
                    {j: v for j, v in self.c[i][2].items() if j in allowed}
                    for i in allowed
                    if self.c[i][0] == k
                )
                vals[k] -= r
                vals[k - 1] -= r
            if self.sub is not None:
                vals.subtract({j + 3: v for j, v in self.sub.hom(av, force).items()})
            assert all(x >= 0 for x in vals.values())
            self.memo[av, force] = +vals
        return self.memo[av, force]

    def joint(self, k, masks):
        # Rank of the map in homology by a single block rank formula.
        # Matrix [[B_{k+1}^T,f_k],[0,B_k^S]] with T sum of restored targets.
        a = self.c
        n = len(a)
        upper = [
            {j + n * t: v for j, v in d.items()}
            for t, m in enumerate(masks)
            for h, u, d in a
            if h == k + 1 and not u & m
        ]
        lower = [
            {j + n * len(masks): v for j, v in d.items()}
            for h, u, d in a
            if h == k and not u
        ]
        both = [
            {**d, **{i + n * t: 1 for t in range(len(masks))}}
            for d, i in zip(
                lower, [i for i, (h, u, d) in enumerate(a) if h == k and not u]
            )
        ]
        r = rank(upper + both) - rank(upper) - rank(lower)
        if self.sub:
            r -= self.sub.joint(k - 3, masks)
        assert 0 <= r <= self.hom(15)[k]
        return r

    def profile(self, theta):
        assert theta % 2 == 0
        out = {}
        for w in words:
            av = sum(1 << i for i, y in enumerate(w) if y == "D")
            p = sum(1 << i for i, y in enumerate(w) if y == "P")
            vals = self.hom(av, p)
            out[w] = 2 * max(vals, default=-100) - theta // 2
        return out

    def bound(self, theta, gap=0):
        return all(v <= B[w] - gap for w, v in self.profile(theta).items())

    def weak(self, t):
        if any(
            v > weak_data[t % 4].get((w.count("D"), w.count("P")), 1000)
            for w, v in self.profile(t).items()
        ):
            return False
        k = (t - 8) // 4
        if (
            t % 4 == 0
            and self.hom(15)[k]
            and self.joint(k, (14, 13, 11, 7)) < self.hom(15)[k]
        ):
            return False
        return True

    def discard(self, t):
        for av in range(15):
            if any(t - 4 * k == 2 * av.bit_count() for k in self.hom(av)):
                return False
        for k, n in self.hom(15).items():
            u = t - 4 * k
            if u == 6:
                return False
            if u == 8 and any(self.joint(k, (m,)) < n for m in (14, 13, 11, 7)):
                return False
            if u == 10 and self.joint(k, (14, 13, 11, 7)) < n:
                return False
        return True

    def step(self):
        return Strip(transfer(self.c), None if self.sub is None else self.sub.step())


def types():
    base = [Strip(c) for c in states]
    ordinary = set()
    disc = set()
    interval = set()
    f = [0, 1, 1, 2, 3, 5]
    signs = [[[10], [11]], [[24], [25]], [[41], [43]], [[19, 63], [21, 65]]]
    for i in params:
        for l in range(width[i] + (i in (10, 11))):
            mark = Counter()
            pm = Counter()
            for (s, j), m in paths(i, l).items():
                t = params[i] + 6 * l - 4 * s
                a = base[j]
                if i in (34, 35):
                    if not a.bound(t):
                        assert a.weak(t)
                        interval.add((j, t))
                        mark[j, t] += m
                    continue
                if not a.discard(t):
                    ordinary.add((j, t))
                    if j < 4:
                        pm[j, t] += m
                if i and not a.weak(t - 2):
                    disc.add((j, t - 1))
                    if j in (10, 11, 24, 25, 41, 43, 19, 63, 21, 65):
                        mark[j, t - 1] += m
            if i == 0:
                expected = {(l % 2, (l % 2) * 6): f[l // 2 + 1]}
                if l >= 2:
                    expected[2 + l % 2, 8 - 2 * (l % 2)] = f[l // 2]
                assert pm == expected, (i, l, pm)
            elif i in (10, 11):
                assert not pm
                assert mark == {
                    (j, [3, 5, 7, 5][l % 4]): 1 for j in signs[l % 4][i - 10]
                }, (i, l, mark)
            else:
                assert mark == {
                    (
                        (55 if l % 2 else 34) + ((i - 34 + l // 2) % 2),
                        2 + 6 * (l % 2),
                    ): 1
                }
    assert list(map(len, (ordinary, disc, interval))) == [29, 25, 4]
    for fam in (ordinary, disc, interval):
        print("types", sorted(fam), Counter(t % 4 for i, t in fam))
        assert len(fam) == len(dict(fam))
    return list(map(dict, (ordinary, disc, interval)))


def returns():
    for i in params:
        todo = {(0, i): 1}
        zero = Counter()
        for h in range(1, width[i] + 1):
            new = Counter()
            for (s, a), m in todo.items():
                for r, b in tr[a]:
                    if b == 1 and h > 1 or b in params:
                        j = 0 if b == 1 else b
                        l = h - (b == 1)
                        cost = params[i] + 6 * l - 4 * (s + r) - params[j]
                        assert cost >= 0 and cost % 2 == 0
                        if cost == 0:
                            zero[l, s + r, j] += m
                    else:
                        new[s + r, b] += m
            todo = new
        delay = 0
        for s, j in todo:
            a = Strip(states[j])
            total = width[i]
            if j in [134, 136]:
                assert i in (10, 11) and s == 8 and todo[s, j] == 1
                total += 1
                a = Strip(transfer(states[j]), Strip(states[0]))
            for g in range(4):
                l = total + g
                t = params[i] + 6 * l - 4 * s
                if a.bound(t, int(i < 30)):
                    delay = max(delay, g)
                    break
                if l >= width[i] + (i in (10, 11)):
                    assert i < 30
                    assert a.discard(t), (i, j, s, l, "discard")
                    if i:
                        assert a.weak(t - 2), (i, j, s, l, "weak")
                a = a.step()
            else:
                raise AssertionError((i, j, s, l, "long residual"))
        assert Strip(states[i]).bound(params[i] + 2)
        if i in (10, 11):
            assert Strip(states[i]).bound(params[i])
        print("returns", i, zero, "delay", delay)


def signatures():
    text = (
        (notes / "targets.tex")
        .read_text()
        .split(r"\begin{tabular}")[1]
        .split(r"\end{tabular}")[0]
    )
    table = {}
    for row in text.splitlines():
        parts = row.split("&")
        if len(parts) != 6 or "$" not in row[:1]:
            continue
        data = tuple(tuple(map(int, v.strip().rstrip("\\"))) for v in parts[1:])
        for a in parts[0].strip().strip("$").split(","):
            digits = re.findall("[1-4]+", a)
            if len(digits) == 1:
                digits = ["1234"] + digits
            t = tuple(zip(*[list(map(int, s)) for s in digits]))
            assert t not in table
            table[t] = data
    out = {}
    for r in range(1, 5):
        for first in combinations(range(1, 5), r):
            for second in permutations(range(1, 5), r):
                t = tuple(zip(first, second))
                pts = []
                for f, g, swap in product((0, 1), repeat=3):
                    ss = [(5 - x if f else x, 5 - y if g else y) for x, y in t]
                    if swap:
                        ss = [(y, x) for x, y in ss]
                    pts.append((tuple(sorted(ss)), f ^ g))
                key = min(x for x, y in pts)
                data = table.get(key, ((0, 0, 0),) + ((0, 0),) * 4)
                for a, b in pts:
                    if a != key:
                        continue
                    val = tuple(v[::-1] if b and k else v for k, v in enumerate(data))
                    assert out.setdefault(t, val) == val
    assert len(out) == 208
    print("parsed", len(table), "nonzero representative rows")
    return out


def windows():
    fams = types()
    target = signatures()
    # Recover all traces directly from the raw signed differential ranks.
    marks = {
        10: (0, 0),
        11: (0, 1),
        24: (1, 0),
        25: (1, 1),
        41: (2, 0),
        43: (2, 1),
        19: (3, 0),
        63: (3, 0),
        21: (3, 1),
        65: (3, 1),
    }
    ints = {34: (0, 0), 35: (0, 1), 55: (1, 0), 56: (1, 1)}
    for h, fam in enumerate(fams):
        got = {t: [[0, 0], [0, 0]] for t in target}
        count = 0
        for i, w in sorted(fam.items()):
            for j, u in sorted(fam.items()):
                if (w + u) % 4:
                    continue
                k = (w + u) // 4
                a = tensor(states[i], states[j])
                check(a)
                pooled = {}

                def rank_at(keep):
                    def r(q):
                        return rank(
                            {p: t for p, t in d.items() if p in keep}
                            for z, (y, _, d) in enumerate(a)
                            if z in keep and y == q
                        )

                    b = sum(a[x][0] == k for x in keep) - r(k) - r(k + 1)
                    assert b >= 0
                    return b

                masks = {m: [] for y, m, d in a if abs(y - k) <= 1}
                for z, (y, m, d) in enumerate(a):
                    if abs(y - k) <= 1:
                        masks[m].append(z)
                for t, data in target.items():
                    sel = tuple((1 << (x - 1)) | (1 << (y + 3)) for x, y in t)
                    key = tuple(m for m in masks if all(m & p for p in sel))
                    if key not in pooled:
                        keep = set(z for m in key for z in masks[m])
                        pooled[key] = rank_at(keep)
                    b = pooled[key]
                    count += 1
                    if h == 0:
                        A, B, C = data[0]
                        assert b == {
                            (0, 0): 1,
                            (1, 1): A,
                            (1, 3): B,
                            (3, 1): B,
                            (2, 2): C,
                        }.get((i, j), 0), (i, j, k, t, b, data)
                    elif b:
                        L = marks if h == 1 else ints
                        x, p = L[i]
                        y, q = L[j]
                        assert x + y in ((1, 3) if h == 1 else (0, 2))
                        got[t][(x + y) // 2][int(p != q)] += b
        if h:
            for t, d in got.items():
                assert tuple(map(tuple, d)) == target[t][2 * h - 1 : 2 * h + 1], (
                    h,
                    t,
                    d,
                    target[t],
                )
        print("all integral windows", h, count, stats)
        assert count == 208 * [445, 312, 8][h]


if __name__ == "__main__":
    returns()
    windows()

"""Extra checks of the odd upper bound and all four sign pairs over Z.
Read the raw state data via the independent integral checker.
"""

import re
from collections import Counter
from functools import lru_cache
from pathlib import Path
import runpy

source = Path(__file__).resolve().parent
a = runpy.run_path(str(source / "seam_targets.py"))
globals().update({k: v for k, v in a.items() if not k.startswith("_")})
raw = (
    Path("research/proofs/four-row-support.md")
    .read_text()
    .split(r"U=\begin{pmatrix}")[1]
    .split(r"\end{pmatrix}")[0]
)
U = dict(zip(words, map(int, re.findall(r"-?\d+", raw))))
assert len(U) == 81


def support():
    for i, o in ((0, 0), (2, 8), (10, 4), (11, 4), (34, 2), (35, 2)):
        c = Strip(states[i])
        assert c.bound(o + 2)
        assert all(v <= U[w] for w, v in c.profile(o).items()), (i, o)
    for w, y in U.items():
        if "P" not in w:
            assert y == -min(3, w.count("D"))
        for i in range(4):
            assert U[w[:i] + "D" + w[i + 1 :]] <= y
    print("all six initial profiles, deletion monotonicity and the +2 full bound")

    @lru_cache(None)
    def local(edges):
        c = [(0, 0, {})]
        for b in edges:
            trn = {}
            for i in range(len(c)):
                k, m, d = c[i]
                if m & b:
                    continue
                trn[i] = len(c)
                c.append((k + 1, m | b, {i: 1, **{trn[j]: -x for j, x in d.items()}}))
        check(c)
        return 2 * q["top"](c) - 3

    def forest(u, v):
        mask = sum(
            1 << i for i, (c, d) in enumerate(zip(u, v)) if c != "D" and d != "D"
        )
        edges = [e for e in (3, 6, 12) if e & mask == e]
        for j, w in enumerate((u, v)):
            edges.extend(
                (1 << i) | (16 << (4 * j + i))
                for i, t in enumerate(w)
                if t == "P" and (1 << i) & mask
            )
        return local(tuple(edges))

    rules = [[("RR", 0), ("DD", 2)], [("DP", 0), ("PR", 0)], [("PD", 0), ("RP", 0)]]

    def sub(w, i, c):
        return w[:i] + c + w[i + 1 :]

    for table in U, B:

        @lru_cache(None)
        def go(u, v, w, todo):
            if not todo:
                return forest(u, v) + table[w]
            return min(
                max(
                    go(u, sub(v, i, a), sub(w, i, b), todo - {i}) + e
                    for (a, b), e in rule
                )
                for i in todo
                for rule in rules
            )

        margins = Counter()
        for w, y in table.items():
            pool = frozenset(i for i, c in enumerate(w) if c != "D")
            val = go(w, "RRRR", "RRRR", pool)
            assert val <= y
            margins[y - val] += 1
        print("minimax margins", "U" if table is U else "B", margins)


def odd():
    cs = [Strip(c) for c in states]
    for i in (10, 11):
        for h in range(7):
            vals = set()
            for s, j in paths(i, h):
                t = 3 + 6 * h - 4 * s
                for av in range(1, 15):
                    for k in cs[j].hom(av):
                        v = t - 4 * k - 2 * av.bit_count() + 1
                        assert v >= 0
                        if v == 0:
                            vals.add((j, t))
            want = {10: [10, 24, 0, 63], 11: [11, 25, 0, 65]}[i][h % 4]
            assert vals == ({(want, 3 + 2 * (h % 2))} if want else set())
    count = 0
    for i, j, k in [(10, 11, 1), (24, 25, 2), (24, 65, 2), (63, 25, 2), (63, 65, 2)]:
        z = tensor(states[i], states[j])
        check(z)
        for s in q["matches"]():
            keep = {i for i, (n, m, d) in enumerate(z) if any(m & e == 0 for e in s)}
            dims = sum(z[i][0] == k for i in keep)
            for w in k, k + 1:
                dims -= rank(z[i][2] for i in keep if z[i][0] == w)
            assert dims == 0, (i, j, k, s, dims)
            count += 1
    print("odd critical windows", count, stats)


@lru_cache(None)
def cross(i, j, k):
    c = states[i]
    b = states[j]
    items = []
    index = {}
    for a, (m, u, d) in enumerate(c):
        for e, (n, v, p) in enumerate(b):
            mask = 15 ^ (u | v)
            w = mask
            while True:
                index[a, e, w] = len(items)
                items.append((a, e, w))
                if not w:
                    break
                w = (w - 1) & mask
    out = []
    for a, e, w in items:
        m, u, d = c[a]
        n, v, p = b[e]
        ds = {index[t, e, w]: x for t, x in d.items()}
        ds.update({index[a, t, w]: (-1) ** m * x for t, x in p.items()})
        deg = m + n
        for y in (1, 2, 4, 8):
            if w & y:
                ds[index[a, e, w ^ y]] = (-1) ** deg
                deg += 1
        out.append((deg, 0, ds))
    check(out)
    d = sum(l == k for l, m, dc in out)
    for z in k, k + 1:
        d -= rank(dc for l, m, dc in out if l == z)
    return d


def signs():
    for i, j in product((10, 11), (34, 35)):
        vals = []
        for h in range(0, 11, 2):
            e = min(h, 4)
            vals.append(
                sum(
                    u * v * cross(a, b, 1 + h * 3 // 2 - s - r)
                    for (s, a), u in paths(i, h - e).items()
                    for (r, b), v in paths(j, e).items()
                )
            )
        assert vals == (
            [0, 3, 1, 6, 2, 9] if i - 10 == j - 34 else [2, 1, 5, 2, 8, 3]
        ), (i, j, vals)
        print("sign pair", i, j, vals, stats)


if __name__ == "__main__":
    support()
    odd()
    signs()

"""Referee comparison with raw signed faces. Requires python-flint."""

import sys
import itertools
import subprocess
from collections import Counter
from flint import fmpz_mat


def cases(n):
    out = subprocess.run(
        [sys.argv[1], "-pc1m2g", str(n)], capture_output=True, text=True, check=True
    )
    return out.stdout.splitlines()


def arrays(g):
    n = ord(g[0]) - 63
    bits = "".join(format(ord(c) - 63, "06b") for c in g[1:])
    edges = [
        (i, j)
        for b, (j, i) in zip(bits, ((j, i) for j in range(n) for i in range(j)))
        if b == "1"
    ]
    assert not int("0" + bits[len(list(itertools.combinations(range(n), 2))) :], 2)
    # In size k list all tuples of sorted edge indices by extending size k-1.
    old = [((), set())]
    mats = {}
    k = 0
    while old:
        ids = {f: j for j, (f, u) in enumerate(old)}
        new = []
        mat = []
        for f, u in old:
            for j in range(f[-1] + 1 if f else 0, len(edges)):
                a, b = edges[j]
                if a not in u and b not in u:
                    e = f + (j,)
                    new.append((e, u | {a, b}))
                    mat.append(
                        {ids[e[:i] + e[i + 1 :]]: (-1) ** i for i in range(k + 1)}
                    )
        if new:
            mats[k + 1] = mat
        old = new
        k += 1
    return mats


def smith(cols):
    # Triangularize columns in stream order against previous unit pivots.
    # Whenever a unit is missing, keep the column for a final Smith test.
    t = {}
    deferred = []

    def rem(c):
        c = dict(c)
        while c:
            i = next((i for i in c if i in t), None)
            if i is None:
                break
            a = c.pop(i)
            for y, b in t[i].items():
                u = c.get(y, 0) - a * b
                if u:
                    c[y] = u
                else:
                    c.pop(y, None)
        return c

    for c in cols:
        d = rem(c)
        if not d:
            continue
        p = next((i for i in d if abs(d[i]) == 1), None)
        if p is None:
            deferred.append(d)
        else:
            a = d.pop(p)
            t[p] = {y: b * a for y, b in d.items()}
    cols = [c for c in map(rem, deferred) if c]
    nz = [1] * len(t)
    if cols:
        rows = sorted(set().union(*cols))
        a = fmpz_mat([[c.get(i, 0) for i in rows] for c in cols]).snf()
        nz.extend(int(a[i, i]) for i in range(min(a.nrows(), a.ncols())) if a[i, i])
    return nz


def exact(g):
    mats = arrays(g)
    betti = Counter({0: 1})
    for k, m in sorted(mats.items()):
        s = smith(m)
        assert not any(x != 1 for x in s)
        betti[k] += len(m) - len(s)
        betti[k - 1] -= len(s)
    return dict(+betti)


def run():
    total = 0
    for n in range(3, 9):
        graphs = cases(n)
        ref = {g: exact(g) for g in graphs}
        for order in ("forward", "backward", "greedy"):
            out = subprocess.run(
                [sys.argv[2], order],
                input="\n".join(graphs) + "\n",
                capture_output=True,
                text=True,
                check=True,
            )
            rows = out.stdout.splitlines()
            assert len(rows) == len(graphs)
            for g, line in zip(graphs, rows):
                h, *gen = line.split()
                assert h == g
                assert dict(Counter(map(int, gen))) == ref[g]
        total += len(graphs)
        print(n, len(graphs), len(ref), flush=True)
    print(total, "graph inputs agree against all three orders.")


if __name__ == "__main__":
    run()

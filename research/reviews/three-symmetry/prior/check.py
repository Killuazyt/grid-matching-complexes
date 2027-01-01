"""Recover all four sets of ranks from the folded graphs at small lengths."""

from collections import Counter

if not __debug__:
    raise RuntimeError("Run without optimization to enable checks")


def compact(C):
    ids = {v: i for i, v in enumerate(C)}
    return {
        ids[v]: (g, m, {ids[w]: k for w, k in col.items()})
        for v, (g, m, col) in C.items()
    }


def extend(C, edges):
    for edge in edges:
        D = C.copy()
        for i, (g, m, col) in C.items():
            if not m & edge:
                new = {j + len(C): -k for j, k in col.items()}
                new[i] = 1
                D[i + len(C)] = (g + 1, m | edge, new)
        C = compact(D)
    return C


def cancel(C, mask):
    C = {i: (g, mask(m), d.copy()) for i, (g, m, d) in C.items()}
    incoming = {i: set() for i in C}
    for i, (g, m, d) in C.items():
        dd = Counter()
        for j, k in d.items():
            h, b, u = C[j]
            assert h == g - 1 and b | m == m
            incoming[j].add(i)
            dd.update({w: k * t for w, t in u.items()})
        assert not any(dd.values())
    todo = set(C)
    while todo:
        i = todo.pop()
        if i not in C:
            continue
        g, m, d = C[i]
        j = next((w for w, k in d.items() if C[w][1] == m and abs(k) == 1), None)
        if j is None:
            continue
        for u in incoming[j] - {i}:
            r = C[u][2]
            factor = r[j] * d[j]
            for w, k in d.items():
                incoming[w].add(u)
                r[w] = r.get(w, 0) - factor * k
                if not r[w]:
                    del r[w]
                    incoming[w].remove(u)
            todo.add(u)
        for w in d:
            incoming[w].remove(i)
        for u in incoming[i]:
            del C[u][2][i]
        del C[i], C[j]
    return compact(C)


def ranks(C, edges, shift=0):
    D = cancel(extend(C, edges), lambda m: 0)
    assert all(not d for g, m, d in D.values())
    return dict(sorted(Counter(g - 1 + shift for g, m, d in D.values()).items()))


from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "fixed"))
from check import predictions

expected = predictions(12)
C = {0: (0, 7, {})}
for m in range(1, 13):
    C = cancel(extend(C, [9, 18, 36]), lambda b: b >> 3)
    C = cancel(extend(C, [3, 6]), lambda b: b)
    res = (ranks(C, [9, 18, 36]), ranks(C, [], 1), ranks(C, [5, 10]), ranks(C, [9, 12]))
    assert res == tuple(expected[g, e, m] for g in ("C", "H") for e in (0, 1))
    print(m, *res)

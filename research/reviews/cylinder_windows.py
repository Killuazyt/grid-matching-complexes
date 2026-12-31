"""Check the two local tests used in the cylinder-range proof.
Only the indecomposable differential is imported. Keep unreduced words
everywhere, including in the source of the degree-10 syzygy calculation.
"""

from itertools import product, combinations
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).parents[2] / "experiments" / "verification"))
import check_cylinder_support as model

for i in range(1, 11):
    model.extend_dga(i)
words = [[""]]
for m in range(1, 11):
    words.append(
        [w + a for a, d in model.weights.items() if d <= m for w in words[m - d]]
    )


def all_rels(m):
    for h in range(4, m + 1):
        for i, r in enumerate(model.relations[h]):
            for j in range(m - h + 1):
                for a, b in product(words[j], words[m - h - j]):
                    yield (a, h, i, b), {a + w + b: c for w, c in r.items()}


def plus(p, q, d):
    for x, y in q.items():
        z = p.get(x, 0) + d * y
        if z:
            p[x] = z
        elif x in p:
            del p[x]


def normal(p, coeff, basis):
    for row, (v, u) in basis.items():
        if row not in p:
            continue
        a = -p[row]
        plus(p, v, a)
        plus(coeff, u, a)
    return p, coeff


def eliminate(cols):
    piv = {}
    ker = []
    while cols:
        deferred = {}
        for name, (p, u) in cols.items():
            normal(p, u, piv)
            if not p:
                ker.append(u)
                continue
            units = [x for x in p if abs(p[x]) == 1]
            if not units:
                deferred[name] = (p, u)
                continue
            row = min(units)
            if p[row] < 0:
                p = {x: -c for x, c in p.items()}
                u = {x: -c for x, c in u.items()}
            piv[row] = (p, u)
        assert len(deferred) < len(cols)
        cols = deferred
    return piv, ker


D = dict(all_rels(10))
P, K = eliminate({r: (dict(u), {r: 1}) for r, u in D.items()})
for v in K:
    y = {}
    for k, x in v.items():
        plus(y, D[k], x)
    assert not y
    assert all(h < 7 or (h == 7 and not (a and b)) for a, h, i, b in v)
print("degree-10 chain count, rank, kernel", len(D), len(P), len(K))
B, _ = eliminate({r: (p, {}) for r, p in all_rels(6)})
assert len(words[6]) - len(B) == 31


def projected(v, z):
    vec = {}
    for (a, h, i, b), x in v.items():
        if a or h != 7:
            continue
        for (c, k, j, d), y in z.items():
            if d or k != 7:
                continue
            terms, _ = normal({b + c: 1}, {}, B)
            for r, s in terms.items():
                plus(vec, {(i, r, j): s}, x * y)
    return vec


G = {(i, j): projected(v, z) for i, v in enumerate(K) for j, z in enumerate(K)}
J, _ = eliminate({k: (dict(y), {}) for k, y in G.items()})
assert len(J) == 4
for a, b in combinations(range(len(K)), 2):
    cols = [G[i, j] for i in (a, b) for j in (a, b)]
    if not all(cols):
        continue
    try:
        q, _ = eliminate({i: (dict(y), {}) for i, y in enumerate(cols)})
    except AssertionError:
        continue
    if len(q) == 4:
        print("two syzygies give a unit 4 by 4 minor", a, b, list(q))
        for r in q:
            print(r, [col.get(r, 0) for col in cols])
        break
else:
    raise AssertionError("no minor")

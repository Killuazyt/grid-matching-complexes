"""Independent direct check of the 3+4 Moore seeds via deficiency quotients.
The column builder uses ordinary one-end labelled chains. The matching
between the ends is imposed all at once, by restricting to covering masks.
The integral checker also reads JSON for its other routines but no state,
transition matrix or known rank is used to build the two strips.
"""

import runpy
from pathlib import Path
from itertools import permutations
from collections import Counter
from math import gcd

src = Path(__file__).resolve().parent
q = runpy.run_path(str(src / "seam_integral.py"))
transfer, contract, tensor, check = (
    q[i] for i in ("transfer", "contract", "tensor", "check")
)
a = [(0, 15, {})]
for _ in range(3):
    a = transfer(a)
b = transfer(a)
z = tensor(a, b)
check(z)
table = dict(
    zip(
        ["1234", "1243", "1324", "1342", "1432", "2143", "2413"],
        [
            (15, 160, 0),
            (12, 159, 1),
            (11, 172, 1),
            (11, 166, 1),
            (13, 160, 0),
            (16, 157, 0),
            (14, 171, 1),
        ],
    )
)
counts = Counter()
moore = []
for perm in permutations(range(4)):
    pairs = [(1 << i) | (16 << x) for i, x in enumerate(perm)]
    idx = {
        i: j
        for j, i in enumerate(
            i for i, (k, m, d) in enumerate(z) if all(m & e for e in pairs)
        )
    }
    out = contract(
        [
            (k, 0, {idx[j]: y for j, y in d.items() if j in idx})
            for i, (k, m, d) in enumerate(z)
            if i in idx
        ]
    )
    assert all(k in (9, 10) for k, m, d in out)
    cols = [d for k, m, d in out if d]
    t = 0
    if cols:
        # Prove rank one by vanishing of all minors meeting a fixed
        # nonzero entry. Smith's first invariant is the gcd of all entries.
        first = cols[0]
        j0 = next(iter(first))
        f = first[j0]
        for col in cols:
            for j in first.keys() | col.keys():
                assert col.get(j, 0) * f == first.get(j, 0) * col.get(j0, 0)
        assert gcd(*(t for d in cols for t in d.values())) == 3
        t = 1
        moore.append("".join(str(x + 1) for x in perm))
    refs = [
        "".join(str(x + 1) for x in p)
        for p in (perm, tuple(perm.index(i) for i in range(4)))
    ]
    refs += [p[::-1] for p in refs]
    refs += [p.translate(str.maketrans("1234", "4321")) for p in refs]
    ref = min(refs)
    a, b = (sum(k == l for k, m, d in out) - t for l in (9, 10))
    assert (a, b, t) == table[ref]
    counts[ref] += 1
assert len(moore) == 16
print(counts)
print(*moore)

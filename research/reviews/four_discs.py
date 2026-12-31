"""Independent four-row disc and gap tests using a different pivot order."""

from pathlib import Path
from collections import Counter
import json
import runpy

if not __debug__:
    raise RuntimeError("Run with assertions enabled")
where = Path(__file__).resolve().parent
core = runpy.run_path(str(where / "four_bottom.py"))
Complex, transfer = core["Complex"], core["transfer"]
restore, horizontal = core["restore"], core["horizontal"]


def after(key, length):
    X = restore(key)
    for _ in range(length):
        X = transfer(X)
    return X


def ranks(X, S=15):
    U = Complex()
    for a, col in X.d.items():
        if X.m[a] & ~S == 0:
            U.cell(a, X.dim[a], 0, col)
    U.check()
    U.simplify()
    assert not any(U.d.values())
    return dict(Counter(U.dim.values()))


def gap(A, B):
    # First add three ordinary columns and retain both sets of labels.
    for _ in range(3):
        transfer(A)
    X = Complex()
    for i, dx in A.d.items():
        for j, dy in B.d.items():
            col = {(x, j): u for x, u in dx.items()}
            col.update({(i, y): v * (-1) ** A.dim[i] for y, v in dy.items()})
            X.cell((i, j), A.dim[i] + B.dim[j], A.m[i] | (B.m[j] << 4), col)
    # Apply actual edge cones to the tensor basis. Reindex first.
    index = {a: i for i, a in enumerate(X.d)}
    Y = restore(
        tuple(
            (X.dim[a], X.m[a], tuple((index[b], v) for b, v in db.items()))
            for a, db in X.d.items()
        )
    )
    for b in [2, 8, 1, 4]:
        Y.cone(17 * b)
        Y.retire(17 * b)
        Y.simplify()
    return ranks(Y)


raw = json.loads(
    (where / "../../experiments/certificates/four-row-pairs.json").read_text()
)
states = raw["states"]


def paths(origin, length):
    out = [((origin,), 0)]
    for _ in range(length):
        out = [
            (p + (j,), t + s)
            for p, t in out
            for s, j in raw["transitions"][str(p[-1])][0]
        ]
    return out


for n in (2, 4, 6):
    first = [(p, t) for p, t in paths(0, n) if p[-1] == 0 and 0 not in p[1:-1]]
    if n <= 4:
        assert len(first) == 1 and first[0][1] == 3 * n // 2
        print("J first return", n, first)
    if n < 4:
        continue
    seen = Counter(
        (p[-1], t)
        for p, t in paths(0, n)
        if 0 not in p[1:5] and (n == 4 or p[4] not in (10, 11)) and p[-1] in (10, 11)
    )
    assert seen == {(i, 3 * n // 2 - 1): 7 - n // 2 for i in [10, 11]}
    X = after(((0, 15, ()),), n)
    whole = ranks(X)
    assert whole == ({5: 6, 6: 2} if n == 4 else {8: 82, 9: 3})
    for S in [12, 3]:
        sub = ranks(X, S)
        print(
            "Start n", n, "S", S, "path counts", seen, "whole", whole, "sublevel", sub
        )
        assert sub == ({5: 6} if n == 4 else {7: 3, 8: 11})


def disk(i):
    S = {10: 12, 11: 3}[i]
    assert states[i][0] == [0, S, []]
    assert states[i][1][0:2] == [1, 15] and states[i][1][2] in ([0, 1], [0, -1])
    return ((0, S, ()), (1, 15, ((0, 1),)))


for i, path in [(10, (10, 24, 41, 19, 10)), (11, (11, 25, 43, 21, 11))]:
    assert paths(i, 4).count((path, 6)) == 1
    X = after(disk(i), 4)
    a, b, c = (
        ranks(X),
        ranks(X, states[i][0][1]),
        gap(restore(disk(i)), restore(disk(21 - i))),
    )
    print("Loop", path, "whole", a, "sublevel", b, "gap", c)
    assert a == {6: 18} and b == c == {5: 2, 6: 1}
print("All disc checks passed.")

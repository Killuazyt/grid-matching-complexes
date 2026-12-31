"""Independent audit of the new four-row asymptotic argument.
Shares the already established basis file, transfer and unit cancellation kernels.
No import of the asymptotic or odd-second verifier.
"""

import sys
from pathlib import Path
from collections import Counter
import sympy as sy

base = Path(__file__).resolve().parents[2] / "experiments"
sys.path.insert(0, str(base / "verification"))
from check_four_row_pairs import verify_certificate, Cell, check, transfer, copy
from check_four_row_even_second import extend
from check_four_row_odd import BOUND
from edge_cones import contract


def bits(x):
    while x:
        b = x & -x
        yield b
        x -= b


def initial():
    cells, transitions = verify_certificate()
    ends = (0, 10, 11, 34, 35)
    widths = (10, 6, 6, 4, 4)
    wts = (0, 2, 2, 2, 2)
    R = [sy.zeros(5) for j in range(3)]
    states = {}
    for i, root in enumerate(ends):

        def give(u, s, j):
            v = ends.index(j)
            d = wts[i] - wts[v] + 3 * u - 2 * s
            assert 0 <= d <= 2 and (u - d) % 2 == 0 and u >= d and u > 0
            R[d][i, v] += z ** ((u - d) // 2)

        def rec(cur, k, s):
            if k and (cur in ends or (k > 1 and cur == 1)):
                return give(k - (cur == 1), s, 0 if cur == 1 else cur)
            elif k < widths[i]:
                for d, nxt in transitions[cur]:
                    rec(nxt, k + 1, s + d)
                return
            if cur in (134, 136):
                pivot = {134: 49, 136: 52}[cur]
                give(7, s + 3, 0)
                raw = transfer(copy(cells[cur]))
                k += 1
                assert raw[pivot].used == 15 and raw[pivot].size == 3
                assert all(pivot not in c.boundary for c in raw)
                del raw[pivot]
                for c in raw:
                    c.boundary = {h - (h > pivot): a for h, a in c.boundary.items()}
            else:
                raw = cells[cur]
            c = 2 * s - 3 * k - wts[i]
            assert states.setdefault(cur, (raw, -2 - c))[1] == -2 - c

        rec(root, 0, 0)
    assert len(states) == 72
    return list(states.values()), R


def cube(m):
    # The last factor inserted is written first.
    cells = []
    idx = {}
    for q in range(16):
        if not q & m:
            idx[q] = len(cells)
            d = {idx[q ^ b]: (-1) ** (q // (2 * b)).bit_count() for b in bits(q)}
            cells.append(Cell(q.bit_count(), q | m, d))
    check(cells)
    return cells


def potential(m):
    letters = "".join("R" if m & b else "D" for b in bits(15))
    return BOUND[letters] + 2 * (15 ^ m).bit_count()


def cut(a, m, t, losses):
    p = potential(m)
    marked = [i for i, c in enumerate(a) if c.used == m and 2 * c.size < t - p]
    if not marked:
        return a
    copies = copy(a)
    loc = {}
    images = [{} for c in a]
    for i in marked:
        dlt = t - p - 2 * a[i].size
        assert dlt > 0
        losses[dlt] += 1
        for q in range(16):
            if q & m:
                continue
            loc[i, q] = len(copies)
            bd = {loc[i, q ^ b]: -((-1) ** (q % (b)).bit_count()) for b in bits(q)}
            copies.append(Cell(a[i].size - 1 + q.bit_count(), q | m, bd))
        images[i][i, 0] = 1
    for i in sorted(range(len(a)), key=lambda k: a[k].size):
        c = a[i]
        if c.used & m != m or c.used == m:
            continue
        b = (c.used ^ m) & -(c.used ^ m)
        for j, k in c.boundary.items():
            for (root, q), val in images[j].items():
                if q & b:
                    continue
                key = root, q | b
                images[i][key] = (
                    images[i].get(key, 0) + k * val * (-1) ** (q % b).bit_count()
                )
    for c, img in zip(copies, images):
        for u, v in img.items():
            if v:
                c.boundary[loc[u]] = v
    check(copies)
    return contract(copies, 15)


def divide(a, t):
    arcs = [set() for _ in a]
    for i, c in enumerate(a):
        for j in c.boundary:
            arcs[i].add(j)
            arcs[j].add(i)
    seen = set()
    for i in range(len(a)):
        if i in seen:
            continue
        ordered = [i]
        seen.add(i)
        for j in ordered:
            for target in arcs[j] - seen:
                seen.add(target)
                ordered.append(target)
        ordered.sort()
        idx = {v: j for j, v in enumerate(ordered)}
        s = min(a[j].size for j in ordered)
        key = tuple(
            (
                a[j].size - s,
                a[j].used,
                tuple(sorted((idx[i], v) for i, v in a[j].boundary.items())),
            )
            for j in ordered
        )
        yield key, t - 2 * s


def scc(edges):
    rev = [[] for e in edges]
    for i, line in enumerate(edges):
        for j in line:
            rev[j].append(i)
    seen = set()
    order = []

    def visit(i, g, order):
        if i in seen:
            return
        seen.add(i)
        for j in g[i]:
            visit(j, g, order)
        order.append(i)

    for i in range(len(edges)):
        visit(i, edges, order)
    seen.clear()
    for i in reversed(order):
        if i in seen:
            continue
        out = []
        visit(i, rev, out)
        yield out


def test_graph(inputs, cubes):
    todo = []
    index = {}
    edges = []
    loss = Counter()

    def add(a, t, cut_now=True):
        if cut_now:
            for m in range(16):
                a = cut(a, m, t, loss)
        result = []
        for item in divide(a, t):
            if item not in index:
                index[item] = len(todo)
                todo.append(item)
            result.append(index[item])
        return result

    for a, t in inputs:
        add(copy(a), t, not cubes)
    for key, t in todo:
        assert len(todo) < 512
        a = [Cell(n, m, dict(b)) for n, m, b in key]
        e = extend(a)
        edges.append(add(e, t + 3))
    count = Counter()
    for group in scc(edges):
        row = [(i, j) for i in group for j in edges[i] if j in group]
        if len(group) == 1 and not row:
            count["point"] += 1
            continue
        rec = sy.eye(len(group))
        for i, j in row:
            rec[group.index(i), group.index(j)] -= z
        det = sy.expand(rec.det())
        if len(row) == len(group):
            assert det == 1 - z ** len(group)
            count["cycle" + str(len(group))] += 1
        else:
            assert len(group) == 4 and len(row) == 5 and det == 1 - z**2 - z**4
            print("branch component", row, "determinant", det)
            count["growth"] += 1
    result = len(todo), max(len(k) for k, t in todo), sum(map(len, edges)), count
    assert result == (
        (265, 1161, 1465, dict(point=233, cycle4=4, cycle12=1, growth=1))
        if cubes
        else (331, 1070, 1576, dict(point=319, cycle4=3))
    )
    print(result, "loss spectrum", loss)


def polys(R):
    Q = 1 - z - z**2
    U = sy.eye(5) - R[0]
    print("R0", R[0])
    print("R1", R[1])
    assert sy.cancel(U[1:, 1:].det() - (1 - z**2) ** 3) == 0
    inv = U.inv()
    assert sy.cancel(inv[0, 0] - 1 / Q) == 0
    W = sy.cancel((inv * R[1] * inv)[0, 0] * Q**2)
    print("from five ends W =", W)

    def fn(arr, d):
        return sum(v * z**k for k, v in enumerate(arr)) / (
            (1 - z) ** (2 * d - 1) * (1 + z) ** d
        )

    A = fn([1, 7, 21, 64, 60, 11, -2], 1)
    A2 = fn(
        [0, 6, 58, 306, 1380, 3839, 4259, -3772, -8986, -2017, 2265, 246, -282, 80, 26],
        2,
    )
    A3 = fn(
        [
            0,
            0,
            15,
            286,
            3180,
            18783,
            78932,
            228006,
            286136,
            -365644,
            -1306171,
            -427737,
            1361180,
            850292,
            -530050,
            -331574,
            163360,
            53070,
            -40390,
            -4653,
            4408,
            163,
            -120,
        ],
        3,
    )
    B = sy.cancel((A2 - A**2) / Q)
    assert sy.cancel((A - W) / Q - (1 + 7 * z + 13 * z**2 - 3 * z**3) / (1 - z)) == 0
    assert (
        sy.cancel(B).as_numer_denom()[1].subs(z, (sy.sqrt(5) - 1) / 2).simplify() != 0
    )
    r = (sy.sqrt(5) - 1) / 2
    q = 1 + r**2
    assert sy.simplify(A.subs(z, r) / q - 20 - 11 * sy.sqrt(5)) == 0
    for d, H in enumerate([None, A, A2, A3]):
        if not d:
            continue
        j = d // 2
        true = z**j * H / (1 + r * z) ** (d + 1)
        main = z**j * A**d / (1 + r * z) ** (d + 1)
        top = sy.simplify((true - main).subs(z, r))
        adj = (d - 1) * z**j * A ** (d - 2) * B / (1 + r * z) ** d
        delta = sy.simplify((-r * sy.diff(true - main, z) - adj).subs(z, r))
        assert top == delta == 0
        print(
            "d",
            d,
            "a",
            sy.simplify(true.subs(z, r)),
            "b",
            sy.simplify(-r * sy.diff(true, z).subs(z, r)),
        )


z = sy.Symbol("z")
vals, G = initial()
polys(G)
test_graph(vals, False)
test_graph([(cube(m), potential(m)) for m in range(16)], True)

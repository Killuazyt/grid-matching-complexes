"""Independent finite audits of state cells and map formulas. Standard library only."""

from collections import Counter


def plus(*terms):
    out = Counter()
    for t in terms:
        if isinstance(t, str):
            t = {t.lstrip("-"): -1 if t.startswith("-") else 1}
        out.update(t)
    return {k: v for k, v in out.items() if v}


def linear(f, x):
    return plus(*({k: v * c for k, v in f(z).items()} for z, c in x.items()))


def state(family, r, m):
    cells = {}

    def add(name, deg, mask, *d):
        cells[name] = (deg, mask, plus(*d))

    if family in "AB":
        l = int(r == 1)
        p = l + m
        A = family == "A"
        for i in range(0 if A else l, p + 1):
            add(f"x{i}", 0, 2 if A and l and not i else 0)
        for i in range(1 if A else l, p + 1):
            add(
                f"a{i}",
                1,
                3 if A else 1,
                f"x{i}",
                *([f"-x{i - 1}"] if A or i > l else []),
            )
        for i in range(0 if r == 2 else 1, p + 1):
            add(f"b{i}", 1, 5 if A else 2, f"x{i}")
        for i in range(1, p + 1 + (not A)):
            exc = not A and i == 1 and l
            add(
                f"g{i}", 1, 6 if A else 5 if exc else 4, *([] if exc else [f"x{i - 1}"])
            )
        for i in range(1, p + 1):
            add(f"r{i}", 2, 7, f"a{i}", f"-b{i}", f"g{i}")
        if A:
            add("mu", 1, 3, f"x{p}")
            add("nu", 1, 6, f"x{p}")
        else:
            add("L", 1, 6, f"x{l}")
            add("R", 1, 3, f"x{p}")
            add("RL", 2, 7, f"a{l}", "-L")
            add("RR", 2, 7, f"g{p + 1}", "-R")
    else:
        k = r + 3 * m
        word = [int(("412", "124", "241")[r - 1][i % 3]) for i in range(k)]
        for j, c in enumerate(word):
            add(f"x{j}", 0, c)
            if j:
                add(f"c{j}", 1, c | word[j - 1], f"x{j}", f"-x{j - 1}")
        add("fill", 1, 7, "x0")
    return cells


def op(family, r, m, which, z):
    if family == "C":
        if which == "v":
            return plus(z)
        if z == "fill":
            return plus(z, "c1", "c2", "c3")
        return plus(f"{z[0]}{int(z[1:]) + 3}")
    l = int(r == 1)
    p = l + m
    if which == "v":
        if family == "A":
            if z == "mu":
                return plus(z, f"-a{p + 1}")
            if z == "nu":
                return plus(f"g{p + 1}")
        else:
            if z == "R":
                return plus(f"b{p + 1}", f"-a{p + 1}")
            if z == "RR":
                return plus(f"r{p + 1}")
        return plus(z)
    if family == "B":
        if z == f"a{l}":
            return plus(z, f"a{l + 1}")
        if z == "L":
            return plus(z, f"b{l + 1}", f"-g{l + 1}")
        if z == "RL":
            return plus(z, f"r{l + 1}")
        if z == "g1" and l:
            return plus("g2", "-a1")
    if z[-1].isdigit():
        return plus(f"{z[0]}{int(z[1:]) + 1}")
    return plus(z)


def removed(family, r, m, mask):
    cells = state(family, r, m)
    if family == "C":
        return {z: plus(z) for z in cells} if mask == 7 else {}
    l = int(r == 1)
    p = l + m
    out = {}
    if family == "A" and mask == 7:
        for i in range(p + 1):
            out[f"x{i}"] = plus(f"x{i}")
            out[f"y{i}"] = plus("mu", *(f"-a{j}" for j in range(i + 1, p + 1)))
    if family == "B" and (mask & 1 or mask & 6 == 6):
        for i in range(l, p + 1):
            out[f"x{i}"] = plus(f"x{i}")
            if mask & 1:
                out[f"y{i}"] = plus(*(f"a{j}" for j in range(l, i + 1)))
            if mask & 6 == 6:
                out[f"f{i}"] = plus(
                    "L", *(plus(f"b{j}", f"-g{j}") for j in range(l + 1, i + 1))
                )
            if mask == 7:
                out[f"K{i}"] = plus("RL", *(f"r{j}" for j in range(l + 1, i + 1)))
    return out


def primitive(vectors):
    # Greedy unit elimination exhibits an integral free summand.
    old = {}
    for v in vectors:
        for i, u in old.items():
            if i in v:
                v = plus(v, {j: -w * v[i] for j, w in u.items()})
        pivot = next((j for j, w in v.items() if abs(w) == 1), None)
        assert pivot is not None
        old[pivot] = {j: w * v[pivot] for j, w in v.items()}


def run():
    cases = 0
    for family in "ABC":
        for r in range(1, 4) if family == "C" else range(3):
            output = []
            for m in range(5):
                a, b, c = (state(family, r, n) for n in (m, m + 1, m + 2))
                D = lambda z: a[z][2]
                D1 = lambda z: b[z][2]
                U = lambda z: op(family, r, m, "u", z)
                V = lambda z: op(family, r, m, "v", z)
                U1 = lambda z: op(family, r, m + 1, "u", z)
                V1 = lambda z: op(family, r, m + 1, "v", z)
                for z, (deg, label, d) in a.items():
                    assert not linear(D, d)
                    assert sum(map(abs, d.values())) <= 3
                    assert all(a[y][0] == deg - 1 and not a[y][1] & ~label for y in d)
                    assert linear(V1, U(z)) == linear(U1, V(z))
                    for f in (U, V):
                        assert all(
                            b[y][0] == deg and not b[y][1] & ~label for y in f(z)
                        )
                        assert linear(D1, f(z)) == linear(f, d)
                        assert sum(map(abs, f(z).values())) <= 4
                for mask in range(8):
                    cases += 1
                    sub = lambda cells: {
                        z: v for z, v in cells.items() if not v[1] & ~mask
                    }
                    A, B, C = map(sub, (a, b, c))
                    for i in range(3):
                        assert (
                            sum(
                                (1, -2, 1)[j] * sum(v[0] == i for v in group.values())
                                for j, group in enumerate((A, B, C))
                            )
                            == 0
                        )
                    assert all(
                        any(f(y) == plus(z) for y in B for f in (U1, V1)) for z in C
                    )
                    primitive([V(z) for z in A])
                    rem = removed(family, r, m, mask)
                    rem1 = removed(family, r, m + 1, mask)
                    assert all(set(v) <= A.keys() for v in rem.values())
                    primitive(rem.values())
                    for sup in range(8):
                        if not mask & ~sup:
                            big = removed(family, r, m, sup)
                            assert all(big[z] == v for z, v in rem.items())
                    if family != "C":
                        for z, v in rem.items():
                            i = int(z[1:])
                            want = (
                                {}
                                if z[0] == "x"
                                else plus(
                                    rem[f"y{i}"],
                                    {j: -w for j, w in rem[f"f{i}"].items()},
                                )
                                if z[0] == "K"
                                else rem[f"x{i}"]
                            )
                            assert linear(D, v) == want
                            assert linear(U, v) == rem1[f"{z[0]}{i + 1}"]
                            assert linear(V, v) == rem1[z]
                    elif rem:
                        assert all(
                            set(f(z)) <= rem1.keys() for z in rem for f in (U, V)
                        )
                        primitive([D(z) for z in rem if D(z)])
                    if m == 0:
                        rows = Counter(v[0] for v in A.values())
                        rows.subtract(a[next(iter(v))][0] for v in rem.values())
                        pre = tuple(rows[i] for i in range(3))
                        if mask == 7 and family != "C":
                            pivots = (["RR"] if family == "B" else []) + (
                                ["r1"] if r == 1 else []
                            )
                            primitive(list(rem.values()) + [D(z) for z in pivots])
                            rows[1] -= len(pivots)
                        if family == "C" and r < 3 and rows[0] > 1:
                            assert rows[1] == 1 and set(D("c1").values()) == {1, -1}
                            rows[0] -= 1
                        if family != "C":
                            assert max(rows.values(), default=0) <= 2
                        if family == "C" and r < 3:
                            assert max(rows.values(), default=0) <= 1
                        output.append("".join(str(v) for v in pre))
                if m == 0:
                    assert len(a) <= {"A": 8, "B": 10, "C": 6}[family]
                    assert len(b) <= {"A": 13, "B": 15, "C": 12}[family]
                    print(
                        f"{family}{r} raw counts at m=0,1: {len(a):2d}, {len(b):2d}.",
                        end=" ",
                    )
            print("After removal, before pivots, by mask 0..7:", *output)
    print("Passed", cases, "state/mask/segment cases")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without optimization to enable checks")
    run()

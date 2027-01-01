"""Independent exact checks of the original and two simplified segment models."""

from collections import Counter


def vector(*pairs):
    out = Counter()
    for name, coeff in pairs:
        out[name] += coeff
    return {k: v for k, v in out.items() if v}


def plus(*xs):
    return vector(*[(k, v) for x in xs for k, v in x.items()])


def scale(x, n):
    return {k: v * n for k, v in x.items() if v * n}


def transform(x, f):
    return plus(*(scale(f(k), v) for k, v in x.items()))


def item(name, index=-1, coeff=1):
    return {(name, index): coeff}


class State:
    def __init__(self, family, residue, m):
        self.family, self.residue, self.m = family, residue, m
        l = self.l = int(residue == 1)
        p = self.p = l + m
        self.by_name = {}
        A = family == "A"

        def cell(name, index, deg, label, dx=None):
            assert (name, index) not in self.by_name
            self.by_name[(name, index)] = deg, label, dx or {}

        for i in range(0 if A else l, p + 1):
            cell("x", i, 0, 2 if A and i == 0 and l else 0)
        for i in range(1 if A else l, p + 1):
            prev = {} if not A and i == l else item("x", i - 1, -1)
            cell("a", i, 1, 3 if A else 1, plus(item("x", i), prev))
        for i in range(int(residue != 2), p + 1):
            cell("b", i, 1, 5 if A else 2, item("x", i))
        for i in range(1, p + 1 + int(not A)):
            if not A and l and i == 1:
                cell("g", i, 1, 5)
            else:
                cell("g", i, 1, 6 if A else 4, item("x", i - 1))
        for i in range(1, p + 1):
            cell("r", i, 2, 7, plus(item("a", i), item("b", i, -1), item("g", i)))
        if A:
            cell("M", -1, 1, 3, item("x", p))
            cell("N", -1, 1, 6, item("x", p))
        else:
            cell("L", -1, 1, 6, item("x", l))
            cell("R", -1, 1, 3, item("x", p))
            cell("h", -1, 2, 7, plus(item("a", l), item("L", -1, -1)))
            cell("z", -1, 2, 7, plus(item("g", p + 1), item("R", -1, -1)))
        for key, (deg, mask, dx) in self.by_name.items():
            assert not self.d(dx)
            for below in dx:
                d0, label, _ = self.by_name[below]
                assert d0 == deg - 1 and not label & ~mask
        self.bases = {}

    def d(self, x):
        return transform(x, lambda k: self.by_name[k][2])

    def move(self, x, side):
        def image(key):
            name, i = key
            p, l = self.p, self.l
            if self.family == "A" and side == "v":
                if name == "M":
                    return plus(item("M"), item("a", p + 1, -1))
                if name == "N":
                    return item("g", p + 1)
            if self.family == "B":
                if side == "v":
                    if name == "R":
                        return plus(item("b", p + 1), item("a", p + 1, -1))
                    if name == "z":
                        return item("r", p + 1)
                else:
                    if name == "a" and i == l:
                        return plus(item("a", l), item("a", l + 1))
                    if name == "L":
                        return plus(item("L"), item("b", l + 1), item("g", l + 1, -1))
                    if name == "h":
                        return plus(item("h"), item("r", l + 1))
                    if l and key == ("g", 1):
                        return plus(item("g", 2), item("a", 1, -1))
            return item(name, i + int(i >= 0 and side == "u"))

        return transform(x, image)

    def pairs(self, U, version):
        # Each top listed here comes together with its old boundary.
        p, l = self.p, self.l
        selected = []
        if self.family == "A":
            if U == 7 or (version == 2 and U == 3):
                for i in range(p + 1):
                    selected.append(
                        plus(
                            item("M"), *(item("a", j, -1) for j in range(i + 1, p + 1))
                        )
                    )
            if U == 7 and version == 2:
                selected.extend(item("r", i) for i in range(1, p + 1))
        else:
            for i in range(l, p + 1):
                if U & 1:
                    selected.append(plus(*(item("a", j) for j in range(l, i + 1))))
                elif U & 6 == 6:
                    selected.append(
                        plus(
                            item("L"),
                            *(
                                plus(item("b", j), item("g", j, -1))
                                for j in range(l + 1, i + 1)
                            ),
                        )
                    )
                if U == 7:
                    selected.append(
                        plus(item("h"), *(item("r", j) for j in range(l + 1, i + 1)))
                    )
            if U == 7 and version == 2:
                selected.append(item("z"))
                if l:
                    selected.append(item("r", 1))
        return selected + [self.d(x) for x in selected]

    def rows(self, U):
        # Ordered sequences of surviving basis cells for version 2.
        p, l, r = self.p, self.l, self.residue
        first = int(r != 2)

        def cells(kind, start, end):
            return [item(kind, i) for i in range(start, end + 1)]

        V = cells("x", l, p)
        H = cells("b", first, p)
        if self.family == "A":
            W = cells("x", 0, p)
            G = cells("g", 1, p) + [item("N")]
            return {
                0: [V],
                1: [V],
                4: [V],
                2: [W],
                3: [],
                5: [V, H],
                6: [W, G],
                7: [([item("b", 0)] if r == 2 else []) + G],
            }[U]
        G = cells("g", 1, p + 1)
        T = cells("g", l + 1, p + 1)
        return {
            0: [V],
            1: [],
            2: [V, H],
            4: [V, T],
            3: [H + [item("R")]],
            5: [G],
            6: [([item("b", l)] if r else []) + T],
            7: [([item("b", 0)] if r == 2 else []) + G],
        }[U]

    def build_basis(self, U, version):
        # Reduce the selected submodule by integral unit pivots only.
        pivots = {}

        def reduced(x):
            for k, basis in pivots.items():
                if x.get(k, 0):
                    x = plus(x, scale(basis, -x[k]))
            return x

        selected = self.pairs(U, version)
        allowed = {k for k, (_, mask, _) in self.by_name.items() if not mask & ~U}
        rows = self.rows(U)
        keep = {k for row in rows for x in row for k in x} if version == 2 else set()
        for x in selected:
            assert set(x) <= allowed
            residual = reduced(x)
            opts = [k for k, v in residual.items() if abs(v) == 1 and k not in keep]
            assert opts, (
                self.family,
                self.residue,
                self.m,
                U,
                version,
                x,
                residual,
                keep,
            )
            k = opts[0]
            pivots[k] = scale(residual, residual[k])
        if version == 2:
            assert set(pivots) | keep == allowed
            assert sum(len(row) for row in rows) == len(keep)
            for row in rows:
                assert len(row) - self.m in ({0, 1} if self.residue == 0 else {1, 2})
            assert len(
                set(self.by_name[next(iter(row[0]))][0] for row in rows if row)
            ) == sum(bool(row) for row in rows)
        if self.m == 0 and version == 1:
            counts = Counter(self.by_name[k][0] for k in allowed - set(pivots))
            if U == 7:
                assert (
                    tuple(counts[d] for d in range(3))
                    == {
                        "A": [(0, 1, 0), (0, 3, 1), (0, 2, 0)],
                        "B": [(0, 2, 1), (0, 4, 2), (0, 3, 1)],
                    }[self.family][self.residue]
                )
                if self.family == "B":
                    assert reduced(self.d(item("z")))[("R", -1)] == -1
                    counts[1] -= 1
                if self.l:
                    assert reduced(self.d(item("r", 1)))[("b", 1)] == -1
                    counts[1] -= 1
            assert max(counts.values(), default=0) <= 2
        self.bases[U, version] = reduced


def check():
    maps = quotients = 0
    for family in "AB":
        for residue in range(3):
            states = [State(family, residue, m) for m in range(10)]
            for m in (0, 1):
                assert (
                    len(states[m].by_name) <= ({"A": (8, 13), "B": (10, 15)}[family][m])
                )
            for state in states:
                for U in range(8):
                    for version in (1, 2):
                        state.build_basis(U, version)
            for s, t in zip(states, states[1:]):
                for key, (deg, mask, dx) in s.by_name.items():
                    cell = {key: 1}
                    for side in "uv":
                        y = s.move(cell, side)
                        assert t.d(y) == s.move(dx, side)
                        assert all(
                            t.by_name[k][0] == deg and not t.by_name[k][1] & ~mask
                            for k in y
                        )
                        maps += 1
                    assert t.move(s.move(cell, "u"), "v") == t.move(
                        s.move(cell, "v"), "u"
                    )
                for U in range(8):
                    for version in (1, 2):
                        for x in s.pairs(U, version):
                            for V in range(8):
                                if not U & ~V:
                                    assert not s.bases[V, version](x)
                            for side in "uv":
                                assert not t.bases[U, version](s.move(x, side))
                        quotients += 1
                    for row, row2 in zip(s.rows(U), t.rows(U)):
                        for j, x in enumerate(row):
                            for side in "uv":
                                assert (
                                    t.bases[U, 2](s.move(x, side))
                                    == row2[j + int(side == "u")]
                                )
    print(
        "A/B checks passed:",
        maps,
        "chain images and",
        quotients,
        "mask/quotient instances",
    )


def components(word, U):
    runs = []
    for j, c in enumerate(word):
        if c & U:
            if not runs or runs[-1][-1] + 1 != j:
                runs.append([])
            runs[-1].append(j)
    return runs


def check_paths():
    base = {1: [4], 2: [1, 2], 3: [2, 4, 1]}
    block = {1: [1, 2, 4], 2: [4, 1, 2], 3: [2, 4, 1]}
    counts = 0
    for k in (1, 2, 3):
        for m in range(25):
            word = base[k] + block[k] * m
            larger = word + block[k]
            n = m + int(k == 3)
            for U in range(1, 7):
                runs = components(word, U)
                expected = {1: {4, 5, 6}, 2: {1, 2, 3, 5, 6}, 3: {3}}[k]
                assert len(runs) == n + int(U in expected)
                new = components(larger, U)
                for j, run in enumerate(runs):
                    for shift in (0, 1):
                        assert all(y + 3 * shift in new[j + shift] for y in run)
                if k == 3:
                    for V in range(1, 7):
                        if U & ~V:
                            continue
                        full = components(word, V)
                        for j, run in enumerate(runs):
                            assert all(
                                y in full[j + int(U == 1 and V == 3)] for y in run
                            )
                    transitions = Counter(
                        (a, b) for a, b in zip(word, word[1:]) if a & U and b & U
                    )
                    for (a, b), size in transitions.items():
                        assert size == m + int((a, b) != (1, 2))
                counts += 1
    print("C checks passed:", counts, "proper nonempty restrictions")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without optimization to enable checks")
    check()
    check_paths()

"""Count the old cells on each mask and the private upper pivots at segment zero."""

from collections import Counter


def old(name, r, m):
    cells = {}
    pivots = {}

    def add(tag, q, l):
        assert tag not in cells
        cells[tag] = (q, l)

    if name == "C":
        k = r + 1 + 3 * m
        word = [1 << ((k + i + 1) % 3) for i in range(k)]
        for i, a in enumerate(word):
            add(("v", i), 0, a)
            if i:
                add(("e", i), 1, a | word[i - 1])
        add("t", 1, 7)
        return cells, pivots
    lo = int(r == 1)
    p = lo + m
    for i in range(0 if name == "A" else lo, p + 1):
        add(("v", i), 0, 2 if name == "A" and not i and lo else 0)
    for i in range(1 if name == "A" else lo, p + 1):
        add(("a", i), 1, 3 if name == "A" else 1)
    for i in range(0 if r == 2 else 1, p + 1):
        add(("b", i), 1, 5 if name == "A" else 2)
    for i in range(1, p + 1 + (name == "B")):
        add(("g", i), 1, 6 if name == "A" else (5 if lo and i == 1 else 4))
    for i in range(1, p + 1):
        add(("r", i), 2, 7)
        pivots["r", i] = ("b", i)
    if name == "A":
        add("mu", 1, 3)
        add("nu", 1, 6)
    else:
        for side, mask in [("L", 6), ("R", 3)]:
            add(side, 1, mask)
            add("r" + side, 2, 7)
            pivots["r" + side] = side
    assert len(set(pivots.values())) == len(pivots)
    assert all(cells[t] == (2, 7) and cells[s][0] == 1 for t, s in pivots.items())
    return cells, pivots


def check():
    limits = {"A": (8, 13, 4), "B": (10, 15, 3), "C": (6, 12, 2)}
    for name, (a, b, cap) in limits.items():
        totals = []
        for r in range(3):
            S, pivots = old(name, r, 0)
            T, _ = old(name, r, 1)
            totals.append((len(S), len(T)))
            assert len(S) <= a and len(T) <= b
            for mask in range(8):
                n = Counter(q for q, l in S.values() if l & mask == l)
                if name == "C" and mask == 7:
                    # This is the acyclic subcomplex being removed for C.
                    continue
                if mask == 7:
                    n[1] -= len(pivots)
                    assert n[1] == {"A": (2, 4, 3), "B": (2, 3, 3)}[name][r]
                if name == "C":
                    assert n[1] <= 1 and n[0] <= 2
                elif mask != 7:
                    assert n[1] <= 3
                assert max([0] + list(n.values())) <= cap
        print(name, totals, "per-degree cap after simplifications", cap)
    for M in range(1, 100):
        for k in range(6 * M + 1, 6 * M + 10):
            assert (2 * k) // 3 >= 4 * M and (k - 1) // 3 >= 2 * M
    print("all masks and residues passed")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without optimization to enable checks")
    check()

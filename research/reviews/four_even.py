"""Additional checks for the four-row referee note. Reads the local certificate."""

from pathlib import Path
import sys
from itertools import combinations_with_replacement
from collections import Counter

folder = Path(__file__).resolve().parents[2] / "experiments" / "verification"
sys.path.insert(0, str(folder))
import check_four_row_even_second as ev  # noqa: E402


def require(x, tag):
    if not x:
        raise ArithmeticError(tag)


def direct(cells, word):
    d = sum(1 << i for i, a in enumerate(word) if a == "D")
    p = sum(1 << i for i, a in enumerate(word) if a == "P")
    dic = {}
    ranks = Counter()
    piv = {}
    for t in range(16):
        if t & ~p:
            continue
        for i, g in enumerate(cells):
            if g.used & (d | t):
                continue
            k = g.size + bin(t).count("1")
            ranks[k] += 1
            dic[i, t] = 1 << len(dic)
    for i, t in dic:
        g = cells[i]
        k = g.size + bin(t).count("1")
        z = sum(dic[j, t] for j, v in g.boundary.items() if v % 2)
        z += sum(dic[i, t ^ a] for a in (1, 2, 4, 8) if a & t)
        while z:
            j = z.bit_length() - 1
            if j not in piv:
                piv[j] = z
                ranks[k] -= 1
                ranks[k - 1] -= 1
                break
            z ^= piv[j]
    return max((k for k in ranks if ranks[k]), default=None)


def recompute():
    v = ev.Verification()
    v.verify_residuals()
    raw = 0
    for i in ev.ROOTS:
        seen = v.branches(i, ev.WIDTH[i])[1]
        for s, j in seen:
            c = v.extra.get(j, v.states[j])
            f = ev.profile(c, 0)
            for w in ev.WORDS:
                x = direct(c, w)
                require(
                    x is None and w not in f or x is not None and 2 * x == f.get(w),
                    (j, w, x, f.get(w)),
                )
                raw += 1
    print("Independent direct terminal profiles", raw, flush=True)
    require(all(g.size >= 0 for a in v.states for g in a), "negative cell")
    require(all(s >= 0 for l in v.transitions.values() for s, j in l), "negative shift")
    print(
        "Disc and E models",
        [[(g.size, g.used, g.boundary) for g in v.states[i]] for i in ev.ROOTS],
    )
    # Direct scalar recurrence comparison, with deficit represented by size.
    values = {}

    def val(i, j, n, k):
        if n < 0:
            return 0
        return values.get((min(i, j), max(i, j), n, k), 0)

    for n in range(201):
        for i, j in combinations_with_replacement(ev.ROOTS, 2):
            for d in range(n % 2, 3, 2):
                k = (ev.POTENTIAL[i] + ev.POTENTIAL[j] + 3 * n - d) // 2
                if n < ev.LENGTH[i] + ev.LENGTH[j]:
                    z = v.grid(i, j, n).get(k, 0)
                else:
                    z = sum(
                        a * val(p, j, n - u, k - s)
                        for (u, s, p), a in v.returns[i].items()
                    )
                    z += sum(
                        b * val(i, q, n - w, k - t)
                        for (w, t, q), b in v.returns[j].items()
                    )
                    z -= sum(
                        a * b * val(p, q, n - u - w, k - s - t)
                        for (u, s, p), a in v.returns[i].items()
                        for (w, t, q), b in v.returns[j].items()
                    )
                require(z >= 0, (i, j, n, k, z))
                values[i, j, n, k] = z
    num = [
        0,
        0,
        6,
        58,
        306,
        1380,
        3839,
        4259,
        -3772,
        -8986,
        -2017,
        2265,
        246,
        -282,
        80,
        26,
    ]
    a = [val(0, 0, 2 * m, 3 * m - 1) for m in range(101)]
    print("First eleven even second coefficients", a[1:12], flush=True)
    for shift in [(1, -1)] * 3 + [(1, 1)] * 2 + [(1, -1, -1)] * 3:
        a = [
            sum(s * a[i - j] for j, s in enumerate(shift) if j <= i)
            for i in range(len(a))
        ]
    require(a == num + [0] * (len(a) - len(num)), a[:20])
    print("Recurrence agrees with claimed rational function through length 200.")


if __name__ == "__main__":
    recompute()

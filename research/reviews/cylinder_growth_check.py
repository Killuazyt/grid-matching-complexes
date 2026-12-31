"""Independent sanity checks for the three-column section in the growth proof."""

from collections import Counter
from itertools import combinations
from string import ascii_lowercase

E = dict(
    zip(
        ascii_lowercase,
        ["01", "12", "03", "14", "25", "34", "45", "36", "47", "58", "67", "78", "09"],
    )
)


def matching(w):
    return len(set("".join(E[x] for x in w))) == 2 * len(w)


def mask(w):
    return sum(1 << (int(x) - 6) for x in "".join(E[c] for c in w) if x in "678")


def d(w):
    return {w[:i] + w[i + 1 :]: (-1) ** i for i in range(len(w))}


def normalize(w):
    return "".join(sorted(w)), (-1) ** sum(u > v for u, v in combinations(w, 2))


def refl(w):
    swap = str.maketrans("012345678", "210543876")
    return "".join(
        next(y for y in E if set(E[x].translate(swap)) == set(E[y])) for x in w
    )


def section(s):
    out = Counter()
    for word in (
        "+cek-aek-bgk+agk+bck-cei+aei+bhi-ahi-bci+bgh-agh".replace("+", " +")
        .replace("-", " -")
        .split()
    ):
        w = word[1:] if s == 3 else refl(word[1:])
        u, a = normalize(w)
        assert matching(u) and mask(u) & ~s == 0
        out[u] += a * (-1 if word[0] == "-" else 1)
    total = Counter()
    for w, a in out.items():
        for u, b in d(w).items():
            total[u] += a * b
    assert not any(total.values())
    return out


def verify():
    proj = {3: {"agk": 1}, 6: {"cgl": 1, "bcl": -1}}
    for s, p in proj.items():
        assert all(mask(w) & s == s for w in p)
        for w in combinations(E, 4):
            w = "".join(w)
            if matching(w):
                assert sum(p.get(u, 0) * a for u, a in d(w).items()) == 0
        for t in proj:
            z = section(t)
            assert sum(z[u] * a for u, a in p.items()) == int(s == t)
    print("Cycles, cochains, labels and identity verified.")


def paths(nmax=60):
    # Weight is the excess of the accumulated translation.
    states = Counter({("J", 3, 0, 0): 1, ("J", 6, 0, 0): 1})
    seq = []
    for n in range(3, nmax + 1):
        out = Counter()
        new = Counter()
        for (b, s, r, j), q in states.items():

            def step(a, c=0, k=0, l=0, m=1):
                assert m >= 0
                if m:
                    new[a, c, k, j + l - 1] += m * q

            if b == "J":
                if s in (6, 7):
                    out[j] += q
                if s == 7:
                    step("A")
                else:
                    step("J", 9 - s, l=1)
                    step("D", s)
            elif b in ("A", "B", "C"):
                step(b, k=r + 1, l=1)
                if b == "A":
                    for c in (3, 6):
                        step("J", c, l=2, m=(2 * r + 2) // 3)
                if b == "B":
                    step("C", l=2, m=2 * ((2 * r + 2) // 3))
                if b == "C":
                    step("J", 7, l=2, m=2 * r // 3)
            elif b == "D":
                step("E", s, l=2)
            elif b == "E":
                step("G")
                step("J", s, l=1)
            elif b == "G":
                step("B", l=1)
                step("C", l=2)
        seq.append(out)
        states = new
    # Verify the displayed generating function by cross multiplication.
    Q = [1]

    def product(a, b):
        D = [0] * (len(a) + len(b) - 1)
        for i, u in enumerate(a):
            for j, v in enumerate(b):
                D[i + j] += u * v
        return D

    L = [1, -1, 0, -1, 1]
    U = [1, -1, 0, -1]
    for a in [L, L, L, U]:
        Q = product(Q, a)
    R = [0] * 10 + [2, 2, 2, 8, 10, 6, 2]
    # (1+x)QF - t(1+x)RF = x^3(1+x)L^3 + t R L
    data = Counter()
    for n, out in enumerate(seq, 3):
        for j, v in out.items():
            for l, c in enumerate(product([1, 1], Q)):
                data[n + l, j] += v * c
            for l, c in enumerate(product([1, 1], R)):
                data[n + l, j + 1] -= v * c
    for l, c in enumerate(product(product(L, L), product(L, [1, 1]))):
        data[l + 3, 0] -= c
    for l, c in enumerate(product(L, R)):
        data[l, 1] -= c
    assert all(v == 0 for (n, j), v in data.items() if n <= nmax)
    assert [seq[i - 3][1] for i in (10, 11, 12)] == [2, 6, 14]
    print("All multiplicities verified through", nmax)


if __name__ == "__main__":
    verify()
    paths()

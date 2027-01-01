"""Finite coefficient audit and comparison of two independent computations.
Run python3 verify.py without -O.  Optional arguments are positive lengths.
"""

import sys
from collections import Counter
from contextlib import redirect_stdout
from io import StringIO

import direct
import row


def pars(k):
    s = (2 * k + 2) // 3
    return (2 * k + 1) // 3, s, s + 1, 2 * k // 3


def vector(i, k):
    """Normalized signed label counts obtained from the generator lists."""
    p, s, b, c = pars(k)
    l = int(k % 3 == 1)
    if i == 1:
        return [-(p + 1 - l), 0, -l, p + 1, 0, s, p + 1, -p]
    if i == 6:
        return [-(p + 1 - l), p + 1 - l, s, 1, p + 1 - l, l, 1, -p - 2]
    if i == 7 and k:
        w = [0] * 8
        colors = (1, 2, 4)
        word = [colors[((1, 2, 0)[k % 3] + j) % 3] for j in range(k)]
        for a in word:
            w[a] += 1
        for a, h in zip(word, word[1:]):
            w[a | h] -= 1
        w[7] -= 1
        return w
    data = {
        0: {7: 1},
        2: {3: 1},
        3: {0: -1, 4: 1, 3: 1, 7: -1},
        4: {5: 1, 6: 1, 7: -1},
        5: {0: -1, 1: 1, 2: 1, 6: 1, 7: -1},
        7: {3: 1, 7: -1},
    }
    return [data[i].get(j, 0) for j in range(8)]


def weights(i, k):
    p, s, b, c = pars(k)
    return [
        (1, 1, -1, 1),
        (-p, p + 2, -b, b),
        (0, 1, -1, 0),
        (-1, 0, 0, 0),
        (-1, 0, -1, 0),
        (-1, 0, -1, -1),
        (-p - 2, -p, -b, -b),
        (-1, -s, 0, -c - 1),
    ][i]


def U(i, j):
    return int(i + j >= 7) - int((i, j) in ((1, 6), (6, 1), (4, 4)))


def finite():
    child = ((1,), (1, 2), (3, 2), (4,), (5, 2), (6, 7), (6, 7), (7, 0))
    actual = {
        (j, i, z)
        for j, kids in enumerate(child)
        for i in range(8)
        for z in kids
        if (i + z) // 8 + int(z == 0) != U(i, j)
    }
    assert actual == {
        (1, 6, 2),
        (2, 5, 2),
        (4, 4, 5),
        (4, 3, 2),
        (4, 5, 2),
        (5, 1, 7),
        (6, 1, 7),
        (7, 0, 7),
    }
    odd = {
        (s, t): sum((-1) ** len(z) for z in direct.centers(s, t))
        for s in range(8)
        for t in range(8)
    }
    vec = []
    for i in range(8):
        family = i in (1, 6, 7)
        for k in range(3 if family else 1):
            v = vector(i, k)
            terms = [v]
            if family:
                slope = [x - y for x, y in zip(vector(i, k + 3), v)]
                terms.append(slope)
                for u in range(10):
                    assert [x + u * z for x, z in zip(v, slope)] == vector(i, k + 3 * u)
            for w in terms:
                vec.extend([(i, w), (i, [w[direct.twist(j)] for j in range(8)])])
        for k in range(101 if family else 1):
            w = vector(i, k)
            observed = (w[7], w[3] + w[6] + w[7], -sum(w), w[5] + w[7] - w[0] - w[2])
            assert observed == weights(i, k)
    for i, a in vec:
        for j, b in vec:
            x = sum(a[s] * b[t] for s in range(8) for t in range(8) if s | t == 7)
            y = sum(a[s] * b[t] * odd[s, t] for s in range(8) for t in range(8))
            assert (-1) ** ((i + j) // 8) * x >= 0
            assert (-1) ** (1 + U(i, j)) * y >= 0
    print(
        "Checked",
        len(actual),
        "discrepant triples and",
        len(vec) ** 2,
        "coefficients in each parity.",
    )


def paths(limit):
    history = [Counter({(0, 0, 0): 1})]
    for m in range(limit):
        nxt = Counter()
        for (i, k, j), h in history[-1].items():
            p, s, b, c = pars(k)
            transitions = [
                [(1, 0, 1)],
                [(1, k + 1, 1), (2, 0, 2 * s)],
                [(3, 0, 1), (2, 0, 1)],
                [(4, 0, 1)],
                [(5, 0, 1), (2, 0, 1)],
                [(6, 0, 1), (7, 0, 1)],
                [(6, k + 1, 1), (7, 0, 2 * s)],
                [(7, k + 1, 1), (0, 0, c)],
            ][i]
            for z, l, mult in transitions:
                if mult:
                    nxt[z, l, j + int(z == 0)] += h * mult
        history.append(nxt)
    return history


def predict(n, history):
    m, eps = divmod(n, 2)
    ranks = Counter()
    for (i, k, j), h in history[n].items():
        b = pars(k)[2]
        ranks[n + j] += h * [1, b, 1, 0, 1, 1, b, 0][i]
    ret = {g: {} for g in "RCH"}
    for g in "CH":
        trace, defect = Counter(), Counter()
        for (i, k, j), h in history[m].items():
            s = int(i >= 4 + eps)
            z = h * weights(i, k)[2 * eps + int(g == "H")]
            trace[n + 2 * j + s] += (-1) ** (m + j + eps + s) * z
            defect[n + 2 * j + s] += abs(z)
        for q in sorted(set(trace) | set(ranks)):
            x, y = trace[q], defect[q]
            e = q - n
            j = e // 2
            special = g == "C" and eps == 0 and e % 2 == 0
            expected = (
                2 * history[m][0, 0, j] - (-1) ** (m + j) * x if special else abs(x)
            )
            assert y == expected
            assert (y > abs(x)) == (special and j >= 1 and m >= 10 * j + 2)
            assert abs(x) <= y <= ranks[q] and (ranks[q] - y) % 2 == 0
            if ranks[q]:
                ret[g][q] = x, y
    ranks = {q: v for q, v in sorted(ranks.items()) if v}
    for q, d in ranks.items():
        x = (-1) ** n if q == n and n % 3 != 2 else 0
        ret["R"][q] = x, abs(x)
        c, h = ret["C"][q][0], ret["H"][q][0]
        for i in (-1, 1):
            for j in (-1, 1):
                z = d + i * x + j * c + i * j * h
                assert z >= 0 and z % 4 == 0
    return ranks, ret


def fixed_counts(n, g, history):
    """Predicted fixed-space ranks in matching sizes for n >= 2."""
    assert n >= 2
    if g == "R":
        return {2 * (n // 3): 1} if n % 3 != 2 else {}
    m, eps = divmod(n, 2)
    f = Counter()
    for (i, k, j), mult in history[m].items():
        weight = weights(i, k)[2 * eps + int(g == "H")]
        if weight:
            f[m + j + int(weight < 0)] += mult * abs(weight)
    return dict(f)


def check(targets):
    finite()
    history = paths(max(max(targets), 150))
    predicted = [predict(n, history) for n in range(len(history))]
    for n, (_, data) in enumerate(predicted[2:], 2):
        for g in "RCH":
            f = fixed_counts(n, g, history)
            assert all(i < n for i in f)
            assert sum(f.values()) == sum(delta for tau, delta in data[g].values())
            assert sum((-1) ** i * h for i, h in f.items()) == sum(
                (-1) ** q * x for q, (x, y) in data[g].items()
            )
    print(
        "Path identities, fixed supports and all four rational multiplicities checked through",
        len(history) - 1,
    )
    with redirect_stdout(StringIO()):
        actual = direct.check(targets)
        reflected = row.check(min(max(targets), 24))
    for n, (r, data) in sorted(actual.items()):
        p, expected = predicted[n]
        assert r == p
        for g in "CH":
            assert data[g] == expected[g]
        print("Agreed in all sizes for n =", n)
    for n, data in reflected.items():
        expected = predicted[n][1]["R"]
        assert all(
            data.get(q, (0, 0)) == expected.get(q, (0, 0))
            for q in set(data) | set(expected)
        )
    print("Transported row checks through", max(reflected))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without optimization to enable checks")
    lengths = set(map(int, sys.argv[1:])) or {
        1,
        2,
        3,
        4,
        5,
        10,
        11,
        12,
        13,
        15,
        20,
        21,
        24,
        25,
        30,
        31,
        44,
    }
    check(lengths)

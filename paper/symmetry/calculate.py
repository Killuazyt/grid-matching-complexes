"""Exact calculations for open three-row grids. Only the Python standard library.

The command line reports reduced dimensions. The functions indexed by q use
size = dimension + 1, including q = 0 for the empty face.
"""

from collections import Counter
from functools import lru_cache
from typing import NamedTuple
import argparse


def trim(a):
    n = len(a)
    while n and not a[n - 1]:
        n -= 1
    return tuple(a[:n])


def shift(a, h=1, c=1):
    return trim((0,) * h + tuple(c * x for x in a))


def add(*terms):
    out = [0] * max(map(len, terms))
    for p in terms:
        for i, val in enumerate(p):
            out[i] += val
    return trim(out)


def mul(*terms):
    p = (1,)
    for term in terms:
        if not term or not p:
            return ()
        out = [0] * (len(p) + len(term) - 1)
        for i, a in enumerate(p):
            for j, b in enumerate(term):
                out[i + j] += a * b
        p = trim(out)
    return p


L = (1, -1, 0, -1, 1)
D = (1, -1, 0, -1)
S = (0, 1, 1)
P = mul(L, (1, 0, 1), (1, -2, 1, 0, 3, -3, 1, 1, 2))
Q = mul(L, L, L, D)
R = shift((1, 1, 1, 4, 5, 3, 1), 10, 2)


def moment(g, eps, k):
    """State order is J7, A, J3, D, E, G, B, C."""
    p, s, c = (2 * k + 1) // 3, (2 * k + 2) // 3, 2 * k // 3
    b = s + 1
    if g == "C":
        if eps:
            return (-1, -b, -1, 0, -1, -1, -b, 0)
        return (1, -p, 0, -1, -1, -1, -p - 2, -1)
    if eps:
        return (1, b, 0, 0, 0, -1, -b, -c - 1)
    return (1, p + 2, 1, 0, 0, 0, -p, -s)


def numerator(g, eps, stat, par):
    """Coefficient of t^par in Q times the contribution before any return."""

    def weight(i, k):
        w = moment(g, eps, k)[i]
        phase = int(i >= 4 + eps)
        if stat == "trace":
            return w * (-1) ** (phase + eps) if phase == par else 0
        if stat == "fixed" and g == "C":
            phase = int(eps or i != 0)
        return abs(w) if phase == par else 0

    def series(i):
        # L times a state series. Values in each residue have a common increment.
        if i not in (1, 6, 7):
            return shift(L, 0, weight(i, 0))
        a = [weight(i, k) for k in range(12)]
        b = mul(a, L)[:12]
        assert not any(b[4:])
        return trim(b[:4])

    j, a, h, d, e, v, b, c = map(series, range(8))
    base = mul(L, L, D, add(j, shift(a)))
    interior = add(h, shift(d), shift(e, 2), shift(v, 3), shift(add(b, c), 4))
    result = add(base, shift(mul(S, L, interior), 2, 2), shift(mul(S, S, c), 7, 4))
    assert len(result) <= 17
    return result


def expand(start, limit, step=1, sign=1):
    """start is the tuple of numerator columns. Divide by Q-sign*t^step R."""
    columns = []
    for j in range(step * (limit // 10) + len(start)):
        v = [0] * (limit + 1)
        a = start[j] if j < len(start) else ()
        for i in range(limit + 1):
            c = a[i] if i < len(a) else 0
            if j >= step:
                c += sign * sum(
                    b * columns[j - step][i - k]
                    for k, b in enumerate(R)
                    if b and k <= i
                )
            c -= sum(b * v[i - k] for k, b in enumerate(Q) if b and k and k <= i)
            v[i] = c
        columns.append(v)
    return columns


def column(data, h):
    return Counter({j: v[h] for j, v in enumerate(data) if v[h]})


class Lattice(NamedTuple):
    trivial: int
    sign: int
    regular: int

    @property
    def trace(self):
        return self.trivial - self.sign

    @property
    def delta(self):
        return self.trivial + self.sign

    @property
    def rank(self):
        return self.delta + 2 * self.regular


class Result(NamedTuple):
    action: dict
    fixed: dict
    quotient: dict


@lru_cache(maxsize=4)
def tables(limit):
    result = {}
    ranks = expand((P,), limit)
    for g in "CH":
        for eps in range(2):
            for stat in ("trace", "delta", "fixed"):
                a = tuple(numerator(g, eps, stat, j) for j in range(2))
                result[g, eps, stat] = expand(
                    a,
                    limit // 2,
                    1 if stat == "fixed" else 2,
                    -1 if stat == "trace" else 1,
                )
    return ranks, result


def orbit(n, g, action, fixed):
    # Integral groups of the orbit space: (free rank, number of order-two factors).
    if n == 1:
        return {1: (1, 0)} if g == "C" else {}
    assert all(q < n for q in fixed)
    torsion = Counter()
    output = {}
    zero = Lattice(0, 0, 0)
    for q in range(max(action) + 4):
        a = action.get(q, zero)
        free = a.regular + a.trivial
        t = (
            torsion[q - 2]
            + fixed.get(q - 2, 0)
            - a.trivial
            - action.get(q - 1, zero).sign
        )
        assert t >= 0 and (q < max(action) or t == 0), (n, g, q, free, t)
        torsion[q] = t
        binary = (
            a.regular
            + sum(z for k, z in fixed.items() if k <= q - 2)
            - sum(x.delta for k, x in action.items() if k < q)
        )
        assert binary == free + t + torsion[q - 1]
        if free or t:
            output[q] = (free, t)
    return output


def calculate(n, g, limit=None):
    """Return all three calculations for a given length and involution."""
    if n < 1 or g not in ("R", "C", "H") or (limit is not None and limit < n):
        raise ValueError("Use n >= 1, R/C/H, and limit >= n")
    ranks, data = tables(limit or n)
    dims = column(ranks, n)
    m, eps = divmod(n, 2)
    if g == "R":
        nonempty = n % 3 != 2
        fixed = {2 * (n // 3): 1} if nonempty else {}
        trace = Counter({0: (-1) ** n * int(nonempty)})
        delta = Counter({0: int(nonempty)})
    else:
        trace = column(data[g, eps, "trace"], m)
        if m % 2:
            trace = Counter({j: -a for j, a in trace.items()})
        delta = column(data[g, eps, "delta"], m)
        fixed = {m + j: v for j, v in column(data[g, eps, "fixed"], m).items()}
    assert sum(delta.values()) == sum(fixed.values())
    assert all(
        j in dims or not trace[j] and not delta[j] for j in set(trace) | set(delta)
    )
    action = {}
    for e, d in dims.items():
        u, v = delta[e], trace[e]
        a = Lattice((u + v) // 2, (u - v) // 2, (d - u) // 2)
        assert a.trace == v and a.rank == d and a.delta == u and min(a) >= 0
        assert (u > abs(v)) == (
            g == "C" and not eps and e > 0 and e % 2 == 0 and n >= 10 * e + 4
        )
        action[n + e] = a
    return Result(action, fixed, orbit(n, g, action, fixed))


def report(n, g, limit):
    a, f, o = calculate(n, g, limit)
    print(f"n={n}   {g}    (reduced homology, dimensions)")
    print("dim  rank  trace  delta  trivial  sign  regular")
    for q, x in a.items():
        print(q - 1, x.rank, x.trace, x.delta, *x)
    print("fixed ranks", {q - 1: v for q, v in f.items()})
    print("orbit groups (rank, copies of Z/2)", {q - 1: v for q, v in o.items()})


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Assertions must be enabled")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("length", type=int, nargs="+")
    parser.add_argument("--action", choices=list("RCH"))
    args = parser.parse_args()
    for n in args.length:
        for g in args.action or "RCH":
            report(n, g, max(args.length))

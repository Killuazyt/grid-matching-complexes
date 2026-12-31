"""Verify the exact series identities and compare two expansions with chain data.

This script only uses the Python 3.9+ standard library. The mathematical
proof of the state transitions is in research/proofs/graded-series.md.
"""
from collections import Counter
import csv
from pathlib import Path


def require_equal(a, b, label):
    if a != b:
        raise ArithmeticError((label, a, b))


def mul(*polys):
    """Dense integer polynomials, coefficient of x^0 first."""
    out = [1]
    for factor in polys:
        product = [0]*(len(out)+len(factor)-1)
        for i, a in enumerate(out):
            for j, b in enumerate(factor):
                product[i+j] += a*b
        out = product
    return out


def add(*polys):
    out = [0]*max(map(len, polys))
    for factor in polys:
        for i, a in enumerate(factor):
            out[i] += a
    while len(out) > 1 and not out[-1]:
        out.pop()
    return out


def shifted(k, poly, scalar=1):
    return [0]*k + [a*scalar for a in poly]


def polynomials():
    """Form the theorem's polynomials and check the cleared identities."""
    L = mul([1, -1], [1, 0, 0, -1])
    D = [1, -1, 0, -1]
    P = mul(L, [1, 0, 1], [1, -2, 1, 0, 3, -3, 1, 1, 2])
    Q = mul(L, L, L, D)
    R = shifted(10, [1, 1, 1, 4, 5, 3, 1], 2)

    # S=L*s, B=L*b, C=L*c in the notation of Section 7.
    S = [0, 1, 1]
    B = add(S, [1, 0, 0, -1])
    C = shifted(1, S)
    p1 = mul(L, L, add(L, shifted(1, B)), D)
    p2 = shifted(2, mul(L, S, add(mul([1, 0, 1, 1], L), shifted(4, B))), 2)
    require_equal(add(p1, p2), P, "numerator")
    require_equal(shifted(7, mul(S, C, add(L, shifted(1, S, 2))), 2),
                  R, "coefficient of -t")
    require_equal(Q[0], 1, "constant coefficient")
    require_equal(mul(P, [1, -2, 0, -2, 4, 2, 1]), mul(L, add(Q, R)),
                  "Euler specialization")
    return P, Q, R


def series(limit):
    """Expand P / (Q - t R) without truncating the t degree."""
    P, Q, R = polynomials()
    table = []
    for n in range(limit+1):
        row = Counter()
        if n < len(P):
            row[0] = P[n]
        for poly, delta, sign in [(Q, 0, -1), (R, 1, 1)]:
            for i in range(1, min(n+1, len(poly))):
                if poly[i]:
                    for j, b in table[n-i].items():
                        row[j+delta] += sign*poly[i]*b
        table.append({j: b for j, b in row.items() if b})
        yield {n+j-1: b for j, b in table[-1].items()}


def transitions(name, k):
    """Return name, new index, degree shift and multiplicity. Merge reflections."""
    if name == "A":
        return [("A", k+1, 1, 1), ("J3", 0, 2, 2*((2*k+2)//3))]
    if name == "B":
        return [("B", k+1, 1, 1), ("C", 0, 2, 2*((2*k+2)//3))]
    if name == "C":
        return [("C", k+1, 1, 1), ("J7", 0, 2, (2*k)//3)]
    return {
        "J7": [("A", 0, 0, 1)],
        "J3": [("D", 0, 0, 1), ("J3", 0, 1, 1)],
        "D": [("E", 0, 2, 1)],
        "E": [("G", 0, 0, 1), ("J3", 0, 1, 1)],
        "G": [("B", 0, 1, 1), ("C", 0, 2, 1)],
    }[name]


def state_expansion(limit):
    """Iterate the direct sums and read the ordinary homology of each state."""
    current = {("J7", 0, 0): 1}
    for n in range(limit+1):
        following = Counter()
        ranks = Counter()
        for (name, k, shift), copies in current.items():
            if name in ("A", "B"):
                ranks[shift] += copies*(1+(2*k+2)//3)
            elif name == "G":
                ranks[shift] += copies
            elif name in ("E", "J3", "J7"):
                ranks[shift-1] += copies
            for target, index, extra, count in transitions(name, k):
                if count:
                    following[target, index, shift+extra] += copies*count
        yield dict(ranks)
        current = following


def check():
    path = Path(__file__).resolve().parents[1] / "results" / "component-ranks.csv"
    reference = {0: {-1: 1}}
    with path.open() as stream:
        data = csv.reader(stream)
        require_equal(next(data), ["n", "dimension", "rank"], "column names")
        for line in data:
            n, i, rank = map(int, line)
            row = reference.setdefault(n, {})
            if n < 1 or rank < 1 or i in row:
                raise ValueError(line)
            row[i] = rank
    limit = max(reference)
    if limit < 150:
        raise ValueError("expected the stored 150-column calculation")
    for n, (closed, states) in enumerate(zip(series(limit), state_expansion(limit))):
        require_equal(closed, states, ("transition expansion", n))
        require_equal(closed, reference[n], ("edge chains", n))
    require_equal(n, limit, "final length")
    print("OK. Polynomial identities, state expansion and integral chain table"
          f" agree through {limit} columns.")


if __name__ == "__main__":
    check()

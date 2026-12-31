"""Integral ranks for a three-row strip with any of the 41 conditions per end.

The command line takes a positive length >= 2 and the two boundary codes.
Omit both codes for the ordinary strip. Outputs reduced dimension and rank.
Python 3.9+, standard library and check_full_boundaries.py.
"""
from collections import Counter
from functools import cache

from check_full_boundaries import (
    State, advance, conditions, initial, matrix, second, support,
)


def parse(code):
    s, f = code.split("/")
    z = int(s), frozenset(int(x) for x in f)
    if z not in set(conditions()):
        raise ValueError("unknown boundary condition")
    return z


def countbits(mask):
    return bin(mask).count("1")


@cache
def outcomes(x):
    """Return triples (state, size translation, positive multiplicity)."""
    result = []
    for y, r in sorted(advance(x)):
        k = x.k
        multiplicity = 1
        if ((x.kind in "Aa" and y.kind == "J") or
                (x.kind in "Bb" and y.kind == "C")):
            multiplicity = (2*k+2)//3
            if x.kind.islower():
                multiplicity += int(k % 3 == 0)
        if x.kind == "C" and y.kind == "J":
            multiplicity = 2*k//3
        if x.kind == "P" and y.kind == "J":
            multiplicity = k-sum((k+i) % 3 == 0 for i in range(k+1))
        if multiplicity <= 0:
            raise ArithmeticError(("bad multiplicity", x, y))
        result.append((y, r, multiplicity))
    return tuple(result)


def step(terms):
    new = Counter()
    for (x, r), count in terms.items():
        for y, t, m in outcomes(x):
            new[y, r+t] += m*count
    return new


def start(z):
    """Weighted second column, counting duplicate copies in the initial table."""
    s, f = z
    p = sum(a for a in (1, 2, 4) if a in f)
    if len(f) == 2**countbits(p):
        return step(Counter(initial(7 ^ s, p)))
    result = Counter(second(s, f))
    if s in (3, 6):
        result[State("A"), 1] += 1
    if s == 7 and len(f) == 6 and 5 in f:
        result[State("C", 1, 3 in f), 2] += 1
    return result


@cache
def terminal(x, z):
    """A state restriction is supported in at most one degree, hence Euler suffices."""
    degrees = support(x, *z)
    if len(degrees) > 1:
        raise ArithmeticError(("several terminal degrees", x, z))
    if not degrees:
        return ()
    d = next(iter(degrees))
    s, family = z
    rank = sum((-1)**(d+i+countbits(h)) for i, u, _ in matrix(x).values()
               for h in family if not (u & ~s or u & h))
    if rank <= 0:
        raise ArithmeticError(("terminal degree", x, z))
    return ((d, rank),)


def finish(terms, right):
    result = Counter()
    for (x, r), count in terms.items():
        for d, rank in terminal(x, right):
            result[d+r-1] += count*rank
    return dict(sorted(result.items()))


def ranks(n, left="7/0", right="7/0"):
    if type(n) is not int or n < 2:
        raise ValueError("expected a strip length at least two")
    terms = start(parse(left))
    for _ in range(n-2):
        terms = step(terms)
    return finish(terms, parse(right))


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("length", type=int)
    parser.add_argument("left", nargs="?", default="7/0")
    parser.add_argument("right", nargs="?", default="7/0")
    args = parser.parse_args()
    print(ranks(args.length, args.left, args.right))

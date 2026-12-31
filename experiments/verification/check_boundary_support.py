"""Finite certificate for exact support under all 41 x 41 boundary choices.

Use check_full_boundaries.py for the transition supports and the
binary terminal matrix calculations. See the proof for the reasons
that the truncation and the age reduction are exact.
"""
from check_full_boundaries import State, advance, conditions, second, support
from functools import cache


FULL = State("J", 7)


def code(z):
    return str(z[0]) + "/" + "".join(map(str, sorted(z[1])))


EXPECTED_COST = {
    "0/0": 11, "1/0": 8, "1/01": 4, "2/0": 9, "2/02": 6,
    "3/0": 3, "3/01": 1, "3/02": 1, "3/012": -1, "3/0123": -1,
    "4/0": 8, "4/04": 4, "5/0": 5, "5/01": 2, "5/04": 2,
    "5/014": 0, "5/0145": 0, "6/0": 3, "6/02": 1, "6/04": 1,
    "6/024": -1, "6/0246": -1, "7/0": 0, "7/01": -3, "7/02": -2,
    "7/012": -5, "7/0123": -6, "7/04": -3, "7/014": -4,
    "7/024": -5, "7/0124": -5, "7/01234": -6, "7/0145": -6,
    "7/01245": -6, "7/012345": -8, "7/0246": -6, "7/01246": -6,
    "7/012346": -7, "7/012456": -8, "7/0123456": -9, "7/01234567": -8,
}


def costs(z):
    # Stop a path as soon as its first J_7 has appeared at or after column two.
    terms = second(*z)
    first = []
    for h in range(2, 32):
        first.extend(h-10*(r-h) for x, r in terms if x == FULL)
        terms = {(y, r+t) for x, r in terms if x != FULL for y, t in advance(x)}
    # Start at J_7 and do not allow another J_7.
    terms = {(FULL, 0)}
    last = []
    for h in range(22):
        last.extend(h-10*(r+a-h) for x, r in terms for a in support(x, *z))
        terms = {(y, r+t) for x, r in terms for y, t in advance(x) if y != FULL}
    return min(first), min(last)


def simplify(x, delta):
    if x.kind == "K":
        return x, delta
    epsilon = -int(x.kind in "ABabDGYZQ")
    if delta-epsilon > 4:
        return None
    if x.kind in "ABabCP" and x.k >= 7:
        x = State(x.kind, 4+(x.k-4) % 3, x.reflected)
    return x, delta


@cache
def move(terms):
    values = {simplify(y, d+t-1) for x, d in terms for y, t in advance(x)}
    return frozenset(values-{None})


@cache
def low_support(terms, z):
    return frozenset(d+a for x, d in terms for a in support(x, *z) if d+a <= 3)


def initial_vector(ends):
    return tuple(frozenset(simplify(x, r-2) for x, r in second(*z)) for z in ends)


def certify():
    ends = tuple(conditions())
    if len(ends) != 41 or set(map(code, ends)) != set(EXPECTED_COST):
        raise ArithmeticError("incorrect list of boundary conditions")
    cost = {z: EXPECTED_COST[code(z)] for z in ends}
    for z in ends:
        if costs(z) != (cost[z], cost[z]):
            raise ArithmeticError(("cost", z, costs(z)))
    print("Both cost calculations agree for all 41 ends")
    vector = initial_vector(ends)
    reference = {}
    saved = None
    for n in range(2, 68):
        if n == 64:
            saved = vector
        if n == 67 and vector != saved:
            raise ArithmeticError("low-state period")
        if n >= 4:
            empty = 0
            for u, terms in zip(ends, vector):
                for v in ends:
                    d = low_support(terms, v)
                    if not d:
                        empty += 1
                        continue
                    if d != frozenset(range(min(d), max(d)+1)):
                        raise ArithmeticError(("gap", n, u, v, d))
                    if 7 <= n <= 9:
                        reference[u, v, n % 3] = min(d)
                    if n >= 10:
                        bottom = reference[u, v, n % 3]
                        top = min(3, (n-cost[u]-cost[v])//10)
                        if d != frozenset(range(bottom, top+1)):
                            raise ArithmeticError(("support", n, u, v, d, bottom, top))
            if empty != {4: 70, 5: 18, 6: 4}.get(n, 0):
                raise ArithmeticError(("empty count", n, empty))
        vector = tuple(map(move, vector))
    print("No gaps through excess three, all lengths 4 through 67")
    print("Verified simultaneous state equality at lengths 64 and 67")
    print("Verified exact top and bottom formulas for 10 through 67 at low excess")


if __name__ == "__main__":
    certify()

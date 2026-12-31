"""One-column certificates for the four-row support and all link bounds.

Run with Python 3.9 or later. Only the standard library is used.
"""
from collections import Counter
from functools import lru_cache
from itertools import combinations, product


WORDS = ["".join(w) for w in product("RDP", repeat=4)]
UPPER = dict(zip(WORDS, [
     0, -1,  0, -1, -2, -1,  0, -1,  1,
    -1, -2, -1, -2, -3, -2, -1, -2,  0,
     0, -1,  1, -1, -1,  0,  1,  0,  1,
    -1, -2, -1, -2, -3, -2, -1, -1,  0,
    -2, -3, -1, -3, -3, -2, -1, -2, -1,
    -1, -1,  0, -2, -2, -1,  0, -1,  0,
     0, -1,  1, -1, -1,  0,  1,  0,  1,
    -1, -2,  0, -2, -2, -1,  0, -1,  0,
     1,  0,  1,  0, -1,  0,  1,  0,  2,
]))
LOWER = dict(zip(WORDS, [
     1,  2,  0,  2,  3,  1,  1,  2,  0,
     2,  4,  1,  4,  4,  3,  1,  2,  1,
     1,  2,  0,  1,  2,  1,  1,  1,  0,
     2,  3,  2,  4,  5,  3,  2,  2,  2,
     3,  5,  3,  4,  5,  3,  2,  3,  2,
     2,  2,  0,  2,  3,  2,  1,  2,  0,
     0,  2,  0,  1,  3,  0,  0,  0,  0,
     1,  3,  0,  3,  3,  1,  1,  2,  0,
     0,  2,  0,  1,  2,  0,  0,  0, -1,
]))
SPLITS = [(("R", "R", 0), ("D", "D", 1)),
          (("D", "P", 0), ("P", "R", 0))]


def require(condition, *details):
    if not condition:
        raise ArithmeticError(details)


def column(word, other="RRRR"):
    """Vertices 0..3 are the column, 4..7 and 8..11 are possible leaves."""
    rows = [i for i in range(4) if word[i] != "D" and other[i] != "D"]
    edges = [(i, i+1) for i in rows if i+1 in rows]
    for side, offset in [(word, 4), (other, 8)]:
        edges.extend((i, i+offset) for i in rows if side[i] == "P")
    return tuple(edges)


@lru_cache(None)
def support(edges):
    """Sphere sizes for a forest, using the leaf rule. Empty output means a cone
    or another contractible complex. Size zero means the empty matching alone.
    """
    if not edges:
        return frozenset([0])
    degrees = Counter(v for e in edges for v in e)
    leaf = next(v for v in degrees if degrees[v] == 1)
    centre = next(x for e in edges if leaf in e for x in e if x != leaf)
    out = set()
    for e in edges:
        if centre in e and leaf not in e:
            rest = tuple(f for f in edges if set(f).isdisjoint(e))
            out.update(1+k for k in support(rest))
    return frozenset(out)


def fixed(word, with_seam):
    """All matchings fixed in the first column and, optionally, across the cut."""
    edges = list(column(word))
    if with_seam:
        edges.extend((i, i+12) for i, x in enumerate(word) if x != "D")
    for size in range(5):
        for chosen in combinations(edges, size):
            occupied = {v for e in chosen for v in e}
            if len(occupied) == 2*size:
                left = "".join("D" if i in occupied else word[i] for i in range(4))
                right = "".join("D" if i+12 in occupied else "R" for i in range(4))
                yield left, right, size


def replace(word, i, letter):
    return word[:i]+letter+word[i+1:]


@lru_cache(None)
def accepts(left, other, right, free, budget, upper):
    """Existential choice of a row and split, universal check of both branches."""
    if not free:
        sizes = support(column(left, other))
        if upper:
            return all(2*q-3+UPPER[right] <= budget for q in sizes)
        return all(4-3*q+LOWER[right] <= budget for q in sizes)
    for i in free:
        rest = tuple(j for j in free if j != i)
        for split in SPLITS:
            if all(accepts(left, replace(other, i, a), replace(right, i, b),
                           rest, budget-(2 if upper else -3)*h, upper)
                   for a, b, h in split):
                return True
    return False


def check():
    require((UPPER["RRRR"], LOWER["RRRR"]) == (0, 1), "ordinary weights")
    cases = Counter()
    for word in WORDS:
        for q in support(column(word)):
            require(2*q-3 <= UPPER[word], "upper base", word, q)
        for left, _, f in fixed(word, False):
            for q in support(column(left)):
                require(4-3*(q+f) <= LOWER[word], "lower base", word, left, f, q)
            cases["base"] += 1
        for left, right, f in fixed(word, True):
            free = tuple(i for i in range(4) if left[i] != "D")
            if f == 0:
                require(accepts(left, "RRRR", right, free, UPPER[word], True),
                        "upper step", word)
                cases["upper"] += 1
            require(accepts(left, "RRRR", right, free, LOWER[word]+3*f, False),
                    "lower step", word, left, right, f)
            cases["lower"] += 1
    print(f"OK. {cases['upper']} upper steps, {cases['base']} one-column link cases,"
          f" {cases['lower']} link steps.")


if __name__ == "__main__":
    check()

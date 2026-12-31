"""Compare complete boundary ranks with direct integral calculations."""
from collections import Counter

from boundary_ranks import State, conditions, finish, start, step
from crosscheck_full import extend, raw, terminal
from check_full_boundaries import exceptional_four
from boundary_ranks import ranks


def return_check(n):
    hit = State("J", 7)
    terms = Counter({(hit, 0): 1})
    actual = [0]
    for h in range(1, n+1):
        terms = step(terms)
        result = 0
        for x, r in list(terms):
            if x == hit:
                if r != h+1:
                    raise ArithmeticError("incorrect shift on the first return")
                result += terms.pop((x, r))
        actual.append(result)
    # Multiply the return series by (1-x)^3 (1-x^3)^3 (1-x-x^3).
    for factor in ([[1, -1]]*3 + [[1, 0, 0, -1]]*3 + [[1, -1, 0, -1]]):
        actual = [sum(a*actual[i-j] for j, a in enumerate(factor) if i >= j)
                  for i in range(n+1)]
    expected = [0]*10+[2, 2, 2, 8, 10, 6, 2]+[0]*(n-16)
    if actual != expected:
        raise ArithmeticError("return numerator")
    print("Verified first-return numerator through degree", n)


def short_checks():
    for u, w, z, _ in exceptional_four():
        maps = int(w in ("6/0", "3/0"))
        mask = int(z.split("/")[0])
        h, = set(z.split("/")[1]) - set(w.split("/")[1])
        shifted = {i+bin(int(h)).count("1"): r for i, r in
                   ranks(4, u, str(mask ^ int(h))+"/0").items()}
        expected = 1+3*maps
        if (ranks(4, u, w), ranks(4, u, z), shifted) != (
                {2: 1, 3: 1}, {2: 1, 3: 1+expected}, {3: expected}):
            raise ArithmeticError(("length-four rank check", u, w, z))
    print("Verified six exceptional length-four Betti tables")
    for n in range(7, 10):
        for s in range(8):
            z = str(7 ^ s)+"/0"
            bottom = min(ranks(n, z, z))+bin(s).count("1")-n+1
            if bottom != int(s == 7):
                raise ArithmeticError(("seam lower excess", n, s, bottom))
    print("Verified the 24 initial seam lower excesses")


def main():
    short_checks()
    return_check(80)
    ends = tuple(conditions())
    tests = 0
    for left in ends:
        cells = raw(*left)
        terms = start(left)
        for n in range(2, 9):
            cells = extend(cells)
            for right in ends:
                actual = terminal(cells, *right, counts=True)
                predicted = finish(terms, right)
                if actual != predicted:
                    raise ArithmeticError((left, right, n, actual, predicted))
                tests += 1
            terms = step(terms)
    print("Complete integral Betti tables agree in", tests, "cases")


if __name__ == "__main__":
    main()

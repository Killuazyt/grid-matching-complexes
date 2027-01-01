"""Finite check of the unlabelled bases in Proposition 4.1, independent of Lean.

Use Python 3 with no additional packages. The general argument is in report.md.
"""
from collections import Counter


def combine(*terms):
    out = Counter()
    for sign, vector in terms:
        for name, coeff in vector.items():
            out[name] += sign * coeff
    return {name: coeff for name, coeff in out.items() if coeff}


def unit(name):
    return {name: 1}


def require(condition, info):
    if not condition:
        raise ArithmeticError(info)


def check_basis(names, vectors, case):
    """Check absolute determinant one by exact fraction-free elimination."""
    keys = list(names)
    n = len(keys)
    require(len(vectors) == n and len(set(keys)) == n, (case, "size"))
    require(all(set(v) <= set(keys) for v in vectors), (case, "unknown key"))
    rows = [[v.get(key, 0) for key in keys] for v in vectors]
    prior = 1
    for i in range(n):
        pivot = next((j for j in range(i, n) if rows[j][i]), None)
        require(pivot is not None, (case, "dependent", i))
        rows[i], rows[pivot] = rows[pivot], rows[i]
        a = rows[i][i]
        for j in range(i + 1, n):
            b = rows[j][i]
            for m in range(i + 1, n):
                value, rem = divmod(a * rows[j][m] - b * rows[i][m], prior)
                require(rem == 0, (case, "nonexact division"))
                rows[j][m] = value
        prior = a
    require(abs(prior) == 1, (case, "absolute determinant", abs(prior)))


def check_ab(family, k):
    case = family, k
    p, r = (2 * k + 1) // 3, k % 3
    first = int(family == "B" and r == 1)
    vertices = list(range(first, p + 1))
    v = {i: unit(i) if i in vertices else {} for i in range(p + 1)}
    d1 = {}
    relations = []
    for i in range(1, p + 1):
        d1["a", i] = combine((1, v[i]), (-1, v[i - 1]))
        d1["b", i] = v[i]
        d1["g", i] = v[i - 1]
        relations.append({("a", i): 1, ("b", i): -1, ("g", i): 1})
    if r == 2:
        d1["b", 0] = v[0]
    if family == "A":
        d1["mu"] = d1["nu"] = v[p]
        a = [{"mu": 1, **{("a", j): -1 for j in range(i + 1, p + 1)}}
             for i in range(p + 1)]
        g = [unit(("g", i + 1)) for i in range(p)] + [unit("nu")]
    else:
        if first == 0:
            d1["a", 0] = v[0]
        d1["g", p + 1] = v[p]
        d1["L"] = v[first]
        d1["R"] = v[p]
        relations.extend([{("a", first): 1, "L": -1},
                          {("g", p + 1): 1, "R": -1}])
        a = [{("a", j): 1 for j in range(first, i + 1)} for i in range(p + 1)]
        g = [unit(("g", i + 1)) for i in range(p + 1)]
    cycles = [combine((1, g[i]), (-1, a[i])) for i in range(p + 1)]
    if r == 2:
        cycles.append(combine((1, unit(("b", 0))), (-1, a[0])))
    require(len(cycles) == (2 * k + 2) // 3 + 1, (case, "rank"))
    lifts = [a[i] for i in vertices]
    check_basis(d1, relations + cycles + lifts, case)

    def boundary(chain):
        return combine(*[(coeff, d1[name]) for name, coeff in chain.items()])

    require(all(not boundary(x) for x in relations + cycles), (case, "cycle"))
    require([boundary(x) for x in lifts] == [unit(i) for i in vertices], (case, "lift"))


def check_c(k, anchor):
    # k=0 has its own two-term definition with a single unit differential.
    n = max(k, 1)
    edges = [{i: 1, i - 1: -1} for i in range(1, n)]
    check_basis(range(n), edges + [unit(anchor)], ("C", k, anchor))


if __name__ == "__main__":
    for k in range(31):
        for family in ("A", "B"):
            check_ab(family, k)
        for anchor in range(max(1, k)):
            check_c(k, anchor)
    print("Passed 62 A/B cases and 466 C cases, including every path anchor through k=30.")

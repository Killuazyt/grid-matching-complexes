"""Check the desuspension table for all 41 x 41 terminal pairs.

Python 3.9+ standard library. Work in the size grading. The proof
establishes torsion freeness, so binary ranks give exact supports.
"""
from functools import cache
from typing import NamedTuple


class State(NamedTuple):
    kind: str
    k: int = 0
    reflected: bool = False


def reverse(mask):
    return 4*(mask & 1) + (mask & 2) + (mask >> 2)


def mirror(x):
    if x.kind == "J":
        return State("J", reverse(x.k))
    if x.kind == "K":
        return State("K", 8*reverse(x.k//8) + reverse(x.k % 8))
    return State(x.kind, x.k, not x.reflected)


def initial(deleted, pendant):
    """Distinct summands (state, shift) of the first column."""
    if deleted & pendant:
        raise ValueError("overlapping masks")
    if not deleted and not pendant:
        return {(State("A"), 0)}
    if deleted in (1, 4) and not pendant:
        return {(State("C", 1, deleted == 1), 0)}
    if not deleted and pendant in (1, 4):
        out = {(State("D", 0, pendant == 1), 0)}
    elif deleted == 7:
        out = {(State("J", 7), 0)}
    else:
        out = {(State("K", 8*deleted+pendant), 0)}
    for v in (3, 6):
        if v & deleted or not v & pendant:
            continue
        y = State("C", 0, v == 6) if pendant & ~v else State("J", v | deleted)
        out.add((y, 1))
    return out


@cache
def base_advance(x):
    """Ignore positive multiplicities in the transition list."""
    if x.reflected:
        return {(mirror(y), r) for y, r in advance(mirror(x))}
    t, k = x.kind, x.k
    if t == "K":
        u, p = divmod(k, 8)
        return {(y, r+bin(p).count("1")) for y, r in initial(p, 7 ^ u ^ p)}
    if t == "J":
        if k == 7:
            return {(State("A"), 0)}
        return {(State("D", 0, k == 6), 0), (State("J", reverse(k)), 1)}
    if t == "D":
        return {(State("E"), 2)}
    if t == "E":
        return {(State("G"), 0), (State("J", 3), 1)}
    if t == "G":
        return {(State("B"), 1), (State("C"), 2)}
    if t in "ABC":
        out = {(State(t, k+1), 1)}
        if t == "A" and k:
            out |= {(State("J", v), 2) for v in (3, 6)}
        if t == "B" and k:
            out |= {(State("C", 0, r), 2) for r in (False, True)}
        if t == "C" and k >= 2:
            out.add((State("J", 7), 2))
        return out
    raise ValueError(x)


@cache
def matrix(x):
    """Dictionary mapping a generator to (degree, mask, boundary support)."""
    if x.reflected:
        return {g: (i, reverse(u), b) for g, (i, u, b) in matrix(mirror(x)).items()}
    t, k = x.kind, x.k
    c = {}

    def put(g, i, u, *terms):
        c[g] = i, u, frozenset(terms)

    if t == "K":
        u, p = divmod(k, 8)
        for h in range(8):
            if not h & ~p:
                put(h, bin(h).count("1"), u | h, *(h ^ a for a in (1, 2, 4) if h & a))
    elif t == "J":
        put("j", 0, k)
    elif t in ("D", "G"):
        put("v", 0, 0)
        for a in ((4, 3) if t == "D" else (1, 2, 6)):
            put(a, 1, a, "v")
        put("r", 2, 7, *((4, 3) if t == "D" else (1, 6)))
    elif t == "E":
        put(5, 0, 5)
        put(6, 0, 6)
        put("r", 1, 7, 5, 6)
    elif t in ("C", "P"):
        if k == 0:
            put(0, 0, 3)
        for i in range(k):
            put(i, 0, 1 << ((k+int(t == "C")+i) % 3))
            if i:
                put(("e", i), 1, c[i-1][1] | c[i][1], i-1, i)
        put("r", 1, 7, 0)
    elif t in ("Y", "Z", "Q"):
        put("x", 0, 0)
        for i in ((1, 4, 3, 6) if t == "Z" else (1, 2, 4, 3, 6)):
            put(i, 1, i, "x")
        put("l", 2, 7, 1, 6)
        put("r", 2, 7, 4, 3)
        put("last", 2, 5 if t == "Q" else 7, 1, 2 if t == "Y" else 4)
    elif t == "F":
        put(2, 0, 2)
        put(5, 0, 5)
        put("r", 1, 7, 2, 5)
    elif t in "ABab":
        a = t.upper() == "A"
        p = (2*k+1+int(t.islower()))//3
        k += 2*int(t.islower())
        lo = int(k % 3 == 1)
        for i in range(0 if a else lo, p+1):
            put(i, 0, 2 if a and i < lo else 0)
        for i in range(1, p+1):
            put(("a", i), 1, 3 if a else 1, *(j for j in (i-1, i) if j in c))
        for i in range(int(k % 3 != 2), p+1):
            put(("b", i), 1, 5 if a else 2, i)
        for i in range(1, p+1 if a else p+2):
            if i-1 in c:
                put(("g", i), 1, 6 if a else 4, i-1)
            else:
                put(("g", i), 1, 5)
        for i in range(1, p+1):
            put(("r", i), 2, 7, ("a", i), ("b", i), ("g", i))
        if a:
            put("mu", 1, 3, p)
            put("nu", 1, 6, p)
        else:
            if not lo:
                put(("a", 0), 1, 1, 0)
            put("L", 1, 6, lo)
            put("R", 1, 3, p)
            put("lr", 2, 7, ("a", lo), "L")
            put("rr", 2, 7, ("g", p+1), "R")
    else:
        raise ValueError(x)
    return c


def conditions():
    for s in range(8):
        for code in range(1, 256, 2):
            family = frozenset(h for h in range(8) if code & (1 << h))
            if any(h & ~s for h in family):
                continue
            if all(h ^ a in family for h in family for a in (1, 2, 4) if h & a):
                yield s, family


@cache
def support(x, s, family):
    data = {}
    for h in family:
        for g, (i, u, bd) in matrix(x).items():
            if u & ~s or u & h:
                continue
            boundary = {(v, h) for v in bd}
            boundary |= {(g, h ^ a) for a in (1, 2, 4) if h & a}
            data[g, h] = i+bin(h).count("1"), boundary
    ids = {g: i for i, g in enumerate(data)}
    ranks = [0]*9
    dims = [0]*8
    basis = {}
    for g, (i, bd) in data.items():
        dims[i] += 1
        square = set()
        col = 0
        for y in bd:
            j, dy = data[y]
            if j+1 != i:
                raise ArithmeticError((x, g, y))
            square ^= dy
            col ^= 1 << ids[y]
        if square:
            raise ArithmeticError("nonzero differential squared")
        while col:
            k = col.bit_length()
            if k in basis:
                col ^= basis[k]
            else:
                basis[k] = col
                ranks[i] += 1
                break
    return {i for i in range(8) if dims[i] > ranks[i]+ranks[i+1]}


@cache
def advance(x):
    if x.reflected:
        return {(mirror(y), r) for y, r in advance(mirror(x))}
    t, k = x.kind, x.k
    pair = {(State("C", 1, r), 2) for r in (False, True)}
    if t == "Y":
        return {(x, 1)} | pair
    if t == "Z":
        return {(State("F"), 2)} | pair
    if t == "F":
        return {(State("Q"), 0)}
    if t == "Q":
        return {(State("Z"), 1)} | pair
    if t == "P":
        return {(State("P", k+1), 1), (State("J", 7), 2)}
    if t == "a":
        return {(State(t, k+1), 1), (State("J", 3), 2), (State("J", 6), 2)}
    if t == "b":
        return {(State(t, k+1), 1), (State("C"), 2), (State("C", 0, True), 2)}
    return base_advance(x)


def second(s, f):
    p = sum(a for a in (1, 2, 4) if a in f)
    if len(f) == 2**bin(p).count("1"):
        return {(y, r+t) for x, r in initial(7 ^ s, p) for y, t in advance(x)}
    pair = {(State("C", 1, r), 2) for r in (False, True)}
    if s in (3, 6):
        return {(State("A"), 1), (State("J", s), 2)}
    if s == 5:
        return {(State("a"), 1)}
    if p in (3, 6):
        bases = {(State("G", 0, p == 6), 0), (State("J", p), 1)}
        return {(y, r+t) for x, r in bases for y, t in advance(x)}
    if p == 5:
        return advance(State("B"))
    pairs = f & {3, 5, 6}
    if not pairs:
        return advance(State("b"))
    if pairs == {5}:
        return advance(State("Q"))
    if len(pairs) == 1:
        return {(State("Y", 0, 6 in pairs), 1), (State("C", 1, 3 in pairs), 2)}
    if pairs == {3, 6}:
        return pair | {(State("P", 1), 2)}
    if len(pairs) == 2:
        return pair | {(State("J", 7), 3)}
    return pair | {(State("J", 7), 3), (State("A"), 2)}


def code(z):
    return str(z[0]) + "/" + "".join(map(str, sorted(z[1])))


def exceptional_four():
    # The last component of a tuple records the sole possible relative
    # degree after translating the smaller strip by the new face size.
    return {
        ("1/0", "7/012", "7/0123", 3), ("2/0", "7/012", "7/0123", 3),
        ("2/0", "7/024", "7/0246", 3), ("4/0", "7/024", "7/0246", 3),
        ("3/01", "6/0", "6/04", 3), ("6/04", "3/0", "3/01", 3),
    }


def main():
    right = list(conditions())
    left = {(s, f): second(s, f) for s, f in right}
    pred = {z: [w for w in right if w != z and not w[0] & ~z[0] and w[1] <= z[1]]
            for z in right}
    if (len(left), len(right), sum(1+len(v) for v in pred.values())) != (41, 41, 579):
        raise ArithmeticError("condition count")
    expected = {
        4: [(1, 1), (3, 3), (4, 4), (5, 5)],
        5: [(3, 2), (4, 4), (5, 5), (6, 6)],
        6: [(4, 3), (5, 5), (6, 6), (7, 7)],
        7: [(5, 4), (6, 6), (7, 7), (8, 8)],
        8: [(6, 6), (7, 7), (9, 8), (9, 9)],
    }
    exceptions = set()
    for n in range(2, 9):
        if n >= 4:
            maxima = {}
            for u, states in left.items():
                degrees = {z: {r+a-1 for x, r in states for a in support(x, *z)}
                           for z in right}
                for z, dims in degrees.items():
                    if not dims:
                        continue
                    d = min(dims)
                    prev = max((j for w in pred[z] for j in degrees[w]), default=-1)
                    if d >= 2 and max(dims) > 2*d-1:
                        raise ArithmeticError(("object range", u, z))
                    for w in pred[z]:
                        if d < 2 or max(degrees[w], default=-1) <= 2*d-2:
                            continue
                        if (n, d, degrees[w], dims) != (4, 2, {2, 3}, {2, 3}):
                            raise ArithmeticError(("arrow range", n, u, w, z))
                        if z[0] != w[0] or len(z[1]-w[1]) != 1:
                            raise ArithmeticError(("unexpected new faces", u, w, z))
                        h, = z[1]-w[1]
                        reduced = (z[0] ^ h, frozenset({0}))
                        relative = {i+bin(h).count("1") for i in degrees[reduced]}
                        if relative != {3}:
                            raise ArithmeticError(("relative degree", u, w, z))
                        exceptions.add((code(u), code(w), code(z), 3))
                    a, b = maxima.get(d, (-1, -1))
                    maxima[d] = max(a, max(dims)), max(b, prev)
            if maxima != dict(zip(range(n-3, n+1), expected[n])):
                raise ArithmeticError((n, maxima))
            print(n, [maxima[d] for d in sorted(maxima)])
        left = {a: {(y, r+t) for x, r in g for y, t in advance(x)} for a, g in left.items()}
    if exceptions != exceptional_four():
        raise ArithmeticError(("exceptional arrows", exceptions))
    print("Six exceptional length-four arrows have relative support {3}")


if __name__ == "__main__":
    main()

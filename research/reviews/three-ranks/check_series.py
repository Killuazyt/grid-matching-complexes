"""Independent arithmetic checks for the three-row transitions. Python 3.8+."""
from collections import Counter

N = 100
if not __debug__:
    raise RuntimeError("Run without -O")


def product(*factors):
    out = [1]
    for factor in factors:
        new = [0] * (len(out) + len(factor) - 1)
        for i, a in enumerate(out):
            for j, b in enumerate(factor):
                new[i+j] += a*b
        out = new
    return out


def val(f, x):
    return sum(a*x**i for i, a in enumerate(f))


L = product([1, -1], [1, 0, 0, -1])
P = product(L, [1, 0, 1], [1, -2, 1, 0, 3, -3, 1, 1, 2])
Q = product(L, L, L, [1, -1, 0, -1])
R = [0]*10 + [2, 2, 2, 8, 10, 6, 2]
# Each side has degree at most 20. Evaluations are exact over the integers.
for x in range(21):
    l, p, q, r = (val(f, x) for f in (L, P, Q, R))
    h, s, b = 1-x-x**3, x+x**2, 1+x+x**2-x**3
    assert q == l**3*h
    assert p == l*(l*h*(l+x*b) + 2*x**2*s*((1+x**2+x**3)*l+x**4*b))
    assert r == 2*x**8*s**2*(l+2*x*s)
    assert p*(1-2*x-2*x**3+4*x**4+2*x**5+x**6) == l*(q+r)


def moves(X, k, hand):
    """Destination, index, orientation, absolute shift and multiplicity."""
    s = (2*k+2)//3
    if X == "J":
        yield "A", 0, 0, 0, 1
    if X in ("A", "B"):
        yield X, k+1, hand, 1, 1
        for side in (hand, 1-hand):
            yield ("U" if X == "A" else "C"), 0, side, 2, s
    if X == "U":
        yield "D", 0, hand, 0, 1
        yield "U", 0, 1-hand, 1, 1
    if X == "D":
        yield "E", 0, hand, 2, 1
    if X == "E":
        yield "G", 0, hand, 0, 1
        yield "U", 0, hand, 1, 1
    if X == "G":
        yield "B", 0, hand, 1, 1
        yield "C", 0, hand, 2, 1
    if X == "C":
        yield "C", k+1, hand, 1, 1
        yield "J", 0, 0, 2, (2*k)//3


def signed_column(prev):
    """Signed matchings with an extra minus sign for each column."""
    out = Counter()
    for S, a in prev.items():
        for H in range(8):
            for V in (0, 3, 6):
                if not (S & H or H & V):
                    out[H | V] += a*(-1)**(1 + bin(H).count("1") + bool(V))
    return out


def coeff(op, data, n, j):
    return sum(a*data[n-i, j] for i, a in enumerate(op))


# Keep the path length, total shift and number of positive-time returns independent.
paths = Counter({("J", 0, 0, 0, 0): 1})
signed = Counter({7: 1})
ranks, visits = Counter(), Counter()
for n in range(N+1):
    nxt = Counter()
    for (X, k, hand, shift, j), a in paths.items():
        if X not in ("D", "C"):
            q = shift + (X in ("A", "B", "G"))
            assert q == n+j
            ranks[n, q-n] += a*(1+(2*k+2)//3 if X in ("A", "B") else 1)
        if X == "J":
            visits[n, j] += a
        for Y, i, side, add, copies in moves(X, k, hand):
            if copies:
                nxt[Y, i, side, shift+add, j+(Y == "J")] += a*copies
    assert sum(signed.values()) == sum((-1)**j*ranks[n, j] for j in range(n+1))
    for data, numerator in ((ranks, P), (visits, Q)):
        for j in range(-1, n+2):
            expected = 0 <= 10*j <= n and (data is ranks or j > 0 or n == 0)
            assert (data[n, j] > 0) == expected
            rhs = numerator[n] if j == 0 and n < len(numerator) else 0
            assert coeff(Q, data, n, j) == rhs + coeff(R, data, n, j-1)
        if n % 10 == 0:
            assert data[n, n//10] == 2**(n//10)
    k, residue = divmod(n, 10)
    if residue == 1:
        assert ranks[n, k] == 2**k*(1+5*k)
        assert visits[n, k] == 2**k*(5*k)
    paths, signed = nxt, signed_column(signed)

for n, b0, b1, b2, euler in [(3, 5, 0, 0, 5), (7, 55, 0, 0, 55),
        (9, 163, 0, 0, 163), (10, 273, 2, 0, 271), (11, 444, 12, 0, 432),
        (16, 4191, 2822, 0, 1369), (17, 6352, 6672, 0, -320),
        (20, 21394, 68696, 4, -47298)]:
    assert [ranks[n, j] for j in range(3)] == [b0, b1, b2]
    assert b0 - b1 + b2 == euler

# Augmented matching boundaries over F_2 on small grids, with no state input.
def mod_two(n):
    edges = [(1<<i) | (1<<j) for i in range(3*n) for j in (i+1, i+3)
             if j < 3*n and (j == i+3 or i%3 != 2)]
    layer, down = {0: 0}, 0  # face bitset -> covered vertices, outgoing rank
    while layer:
        following = {}
        for face, mask in layer.items():
            for e in range(face.bit_length(), len(edges)):
                if not mask & edges[e]:
                    following[face | (1<<e)] = mask | edges[e]
        rows = {face: i for i, face in enumerate(layer)}
        pivots = {}
        for face in following:
            col = sum(1 << rows[face ^ (1<<i)] for i in range(face.bit_length())
                      if face & (1<<i))
            while col and col.bit_length() in pivots:
                col ^= pivots[col.bit_length()]
            if col:
                pivots[col.bit_length()] = col
        yield len(layer) - down - len(pivots)
        layer, down = following, len(pivots)


for n in range(7):
    assert list(mod_two(n)) == [ranks[n, q-n] for q in range(3*n//2+1)]

# Link lists at width three, using the paper's row-major edge notation.
seen = "47 89 12 56".split()
for line in ["14 89 56", "23 47 89 56 14", "25 47 89 14", "36 47 89 12 14 25",
             "45 89 12 23 36", "58 47 12 14 23 36", "69 47 12 14 23 25 45 58",
             "78 12 56 14 23 25 36 45 69"]:
    edge, *link = line.split()
    assert link == [v for v in seen if set(v).isdisjoint(edge)]
    reached = {link[0]}
    for _ in link:
        reached |= {v for v in link if any(set(v).isdisjoint(w) for w in reached)}
    assert len(reached) == len(link)
    seen.append(edge)
assert set(seen) == ({str(i)+str(i+1) for i in range(1, 10) if i%3} |
                     {str(i)+str(i+3) for i in range(1, 7)})

# All four residues for the strip length and both parities of the matching number.
for length in range(10, 101):
    m, h = 3*length//2, (3*length+3)//2
    for r in range(4):
        a, c = length+(r-1)//2, (m+r-1)//2-1
        gap = a+c+2-(h+r-1)
        assert gap == (length+3)//4-2 + (length%2 == 0) + (m%2 == 0 and r%2 == 1)
        assert gap > 0 and (gap == 1) == (length == 11 and r%2 == 0)

print("All checks passed. Each line gives length, rank coefficients, and terminal J counts.")
for n in (0, 1, 2, 3, 9, 10, 11, 12, 17, 20, 30):
    print(n, *([data[n, j] for j in range(n//10+1)] for data in (ranks, visits)))

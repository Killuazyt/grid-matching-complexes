"""Compare the equality criterion with the full augmented face boundary.

Sampling is supplementary. This uses no contraction onto the star cluster.
Python 3.9+, standard library.
"""

from collections import Counter, defaultdict
from itertools import combinations, product
from random import Random

from pentagon import require


def subtract(c, factor, u, prime):
    for r, b in u.items():
        a = (c.get(r, 0) - factor * b) % prime
        if a:
            c[r] = a
        else:
            c.pop(r, None)


def extend(pivots, c, prime):
    while c:
        r = max(c)
        if r not in pivots:
            factor = pow(c[r], -1, prime)
            pivots[r] = {s: a * factor % prime for s, a in c.items()}
            return
        subtract(c, c[r], pivots[r], prime)


def boundary(sigma):
    return {sigma[:i] + sigma[i + 1 :]: (-1) ** i for i in range(len(sigma))}


def orientation(seq):
    return (-1) ** sum(a > b for a, b in combinations(seq, 2))


def criterion(adj, F, r):
    groups = defaultdict(set)
    for x, neigh in enumerate(adj):
        B = frozenset(neigh & F)
        if len(B) == r:
            groups[B].add(x)
    parts = []
    for B, unused in groups.items():
        while unused:
            C = {unused.pop()}
            while True:
                new = {x for x in unused if C - adj[x]}
                if not new:
                    break
                unused -= new
                C |= new
            parts.append((B, C))

    def covers(remaining):
        if not remaining:
            yield []
        else:
            for B, C in parts:
                if min(remaining) in B and B <= remaining:
                    for tail in covers(remaining - B):
                        yield [(B, C)] + tail

    for choice in covers(F):
        if not all(
            any(y in C or C <= neigh for _, C in choice) for y, neigh in enumerate(adj)
        ):
            continue
        cycle = {}
        for b in product((0, 1), repeat=len(choice)):
            sel = tuple(min(part[bit]) for part, bit in zip(choice, b))
            cycle[tuple(sorted(sel))] = orientation(sel) * (-1) ** sum(b)
        yield cycle


def compare(adj, p, r):
    # Labels 0,...,rp-1 denote the disjoint edges.
    F = set(range(r * p))
    cycles = list(criterion(adj, F, r))
    faces = [()]
    for k in range(p + 1):
        lower = faces
        faces = [
            face + (x,)
            for face in lower
            for x in range(face[-1] + 1 if face else 0, len(adj))
            if adj[x].isdisjoint(face)
        ]
    allowed = set(lower)
    for c in cycles:
        require(set(c) <= allowed, "missing simplex")
        check = Counter()
        for face, coef in c.items():
            check.update({s: coef * a for s, a in boundary(face).items()})
        require(not any(check.values()), "not closed")
    for prime in (2, 5):
        down = {}
        up = {}
        for sigma in lower:
            extend(down, boundary(sigma), prime)
        for sigma in faces:
            extend(up, boundary(sigma), prime)
        expected = len(lower) - len(down)
        require(expected - len(up) == len(cycles), "rank mismatch", p, r, adj)
        for c in cycles:
            extend(up, c.copy(), prime)
        require(len(up) == expected, "basis mismatch")
    return len(cycles)


def samples():
    rng = Random(2039)
    totals = Counter()
    for r in (2, 3, 4):
        for p in range(1, 4):
            B = [set(range(i * r, (i + 1) * r)) for i in range(p * r)]
            for j in range(200):
                edges = B.copy()
                for i in range(p):
                    # One planted transversal and sometimes an alternative.
                    for t in range(1 + rng.randrange(2)):
                        edges.append({min(e) + t for e in B[i * r : i * r + r]})
                for k in range(rng.randrange(6)):
                    if rng.randrange(5) == 0:
                        edges.append(rng.choice(edges))
                    else:
                        edges.append(set(rng.sample(range(p * r * r + 2), r)))
                adj = [set() for _ in edges]
                for a, b in combinations(range(len(edges)), 2):
                    if edges[a] & edges[b] and (j % 2 == 0 or rng.randrange(4)):
                        adj[a].add(b)
                        adj[b].add(a)
                s = compare(adj, p, r)
                totals[(r, p, s > 0)] += 1
    for r, p in product((2, 3, 4), (1, 2, 3)):
        require(totals[(r, p, True)] and totals[(r, p, False)], "both outcomes")
        print("r, p, positive out of 200:", r, p, totals[(r, p, True)])


def affine_plane(q):
    # Direct finite check over prime fields and F_4 = F_2[u]/(u^2+u+1).
    field = range(q)
    if q == 4:

        def mul(x, y):
            z = (x if y & 1 else 0) ^ (x << 1 if y & 2 else 0)
            return z ^ 7 if z & 4 else z

        def add(x, y):
            return x ^ y
    else:

        def mul(x, y):
            return (x * y) % q

        def add(x, y):
            return (x + y) % q

    words = [
        (x,) + tuple(add(y, mul(x, t)) for t in field)
        for x, y in product(field, repeat=2)
        if y != mul(x, x)
    ]
    for a, b in combinations(words, 2):
        require(sum(x == y for x, y in zip(a, b)) == 1, "intersect exactly once")
    masks = [
        sum(1 << j for j, w in enumerate(words) if w[i] == t)
        for i, t in product(range(q + 1), field)
    ]
    target = (1 << len(words)) - 1
    for selected in combinations(masks, q - 1):
        covered = 0
        for m in selected:
            covered |= m
        require(covered != target, "short cover")
    sizes = [max(Counter(col).values()) for col in zip(*words)]
    require(sizes.count(q - 1) == (2 if q == 4 else 1), "directions")
    print("field size, matching numbers after deletion:", q, sizes)


if __name__ == "__main__":
    samples()
    for q in (3, 4, 5):
        affine_plane(q)

"""Classify matching complexes of graphs on at most seven vertices.

Standard library, Python 3.9+. The graph orbits are generated directly.
The simplification uses only tree contraction, cyclic free reduction
and cancellation of a generator occurring once in a relator. Every
nonempty reduced presentation is tested against one of two explicit
CW models. The full argument is in first-homotopy.md.
"""

from collections import Counter
from itertools import combinations, permutations, product

VERTICES = tuple(range(7))
EDGES = tuple(combinations(VERTICES, 2))
BIT = {frozenset(e): 1 << j for j, e in enumerate(EDGES)}
ACTIONS = tuple(
    tuple(BIT[frozenset((p[u], p[v]))] for u, v in EDGES)
    for p in permutations(VERTICES)
)


def require(condition, detail):
    if not condition:
        raise ArithmeticError(detail)


def orbit(edges):
    ids = [EDGES.index(e) for e in edges]
    return {sum(action[i] for i in ids) for action in ACTIONS}


def representatives():
    seen = bytearray(1 << len(EDGES))
    for mask in range(len(seen)):
        if seen[mask]:
            continue
        edges = [e for i, e in enumerate(EDGES) if mask & (1 << i)]
        images = orbit(edges)
        require(mask == min(images), ("orbit minimum", mask))
        for image in images:
            require(not seen[image], ("orbit overlap", image))
            seen[image] = 1
        yield mask, edges[::-1]
    require(all(seen), "missed a graph")


def special_masks():
    j = list(product(range(3), range(3, 6))) + [(i, 6) for i in [0, 1, 3, 4]]
    copies = orbit(j)
    require(len(copies) == 630, "J orbit")
    tori = {}
    for k in range(4):
        edges = (
            list(product(range(3), range(3, 7))) + list(combinations(range(3), 2))[:k]
        )
        tori[min(orbit(edges))] = 3 * k
    bipyramid = list(product(range(5), range(5, 7)))
    bipyramid.extend([(0, 1), (1, 2), (2, 3), (3, 4), (0, 4)])
    tori[min(orbit(bipyramid))] = 0
    require(len(tori) == 5, "torus orbits")
    return copies, tori


def inverse(word):
    return tuple(-letter for letter in reversed(word))


def cyclic_reduction(word):
    stack = []
    for letter in word:
        if stack and stack[-1] == -letter:
            stack.pop()
        else:
            stack.append(letter)
    start, stop = 0, len(stack)
    while start < stop and stack[start] == -stack[stop - 1]:
        start += 1
        stop -= 1
    return tuple(stack[start:stop])


def presentation(edges):
    """Collapse a spanning forest and orient the edges by their indices."""
    pairs = [
        (i, j)
        for i, j in combinations(range(len(edges)), 2)
        if set(edges[i]).isdisjoint(edges[j])
    ]
    pair_set = set(pairs)
    triples = [
        (i, j, k)
        for i, j in pairs
        for k in range(j + 1, len(edges))
        if (i, k) in pair_set and (j, k) in pair_set
    ]
    components = [{i} for i in range(len(edges))]
    letters = {}
    for i, j in sorted(pairs, key=lambda p: p[1]):
        left, right = components[i], components[j]
        if left is right:
            letters[i, j] = (len(letters) + 1,)
        else:
            left.update(right)
            for k in right:
                components[k] = left
            letters[i, j] = ()
    count = len({id(c) for c in components})
    if triples:
        require(count == 1, ("triangle in disconnected complex", edges))
    generators = {x for w in letters.values() for x in w}
    relators = [
        letters[i, j] + letters[j, k] + inverse(letters[i, k]) for i, j, k in triples
    ]
    require(len(generators) == len(pairs) - len(edges) + count, "forest")
    return generators, relators, count, len(edges) - len(pairs) + len(triples)


def cancel(generators, words):
    """Solve one attaching word and substitute into all remaining words."""
    while True:
        freq = Counter(abs(x) for w in words for x in w)
        # Tie breaks use the given relator and letter order.
        choices = (
            (len(w), freq[abs(x)], i, j)
            for i, w in enumerate(words)
            for j, x in enumerate(w)
            if sum(abs(y) == abs(x) for y in w) == 1
        )
        best = min(choices, default=None)
        if best is None:
            return len(generators), words
        _, _, i, j = best
        w = words.pop(i)
        x = w[j]
        generators.remove(abs(x))
        rest = w[j + 1 :] + w[:j]
        substitution = {x: inverse(rest), -x: rest}
        words = [
            cyclic_reduction(y for a in u for y in substitution.get(a, (a,)))
            for u in words
        ]


def classify(edges):
    generators, words, count, chi = presentation(edges)
    rank, words = cancel(generators, words)
    require(chi == count - rank + len(words), "Euler characteristic")
    active = [w for w in words if w]
    if not active:
        return "free", rank, len(words)
    if len(active) == 1:
        w = active[0]
        if len(w) == 4 and w[0] == -w[2] and w[1] == -w[3] and abs(w[0]) != abs(w[1]):
            return "torus", rank - 2, len(words) - 1
    used = {abs(x) for w in active for x in w}
    require(len(used) == 1, ("mixed final relators", edges, active))
    require(
        all(len(set(w)) == 1 and len(w) % 3 == 0 for w in active), ("powers", edges)
    )
    require(any(len(w) == 3 for w in active), ("no cubing relator", edges))
    return "Moore", rank - 1, len(words) - 1


def main():
    copies, tori = special_masks()
    counts = Counter()
    moore = Counter()
    for mask, edges in representatives():
        model, r, s = classify(edges)
        contains = any(mask & j == j for j in copies)
        require((model == "Moore") == contains, ("J test", mask))
        require((model == "torus") == (mask in tori), ("torus test", mask))
        if model == "torus":
            require((r, s) == (tori[mask], 0), ("torus extras", mask, r, s))
        if model == "Moore":
            moore[r, s] += 1
        counts[model] += 1
    require(counts == {"free": 999, "Moore": 40, "torus": 5}, counts)
    print("Graph orbits", sum(counts.values()))
    print("Types", dict(sorted(counts.items())))
    print(
        "Moore cases by additional (circles, two-spheres)", dict(sorted(moore.items()))
    )


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Check nonabelian fundamental groups of actual two-skeleta by presentation reductions."""
from collections import Counter, defaultdict
from heapq import heappop, heappush
from itertools import combinations
from check import boards, cells, grid, integral, literal, short
import sys


def inverse(w):
    return [-g for g in reversed(w)]


def reduce_cyclic(word):
    s = []
    for g in word:
        if not g:
            continue
        if s and s[-1] == -g:
            s.pop()
        else:
            s.append(g)
    while s and s[0] == -s[-1]:
        s = s[1:-1]
    return s


def simplify(n_gen, relators):
    """Only use cyclic/free reduction and substitution from a defining relation."""
    stack = []
    occurs = defaultdict(set)
    present = {}

    def insert(w):
        w = tuple(reduce_cyclic(w))
        if not w or w in present:
            return
        present[w] = True
        for a, k in Counter(map(abs, w)).items():
            occurs[a].add(w)
            if k == 1:
                heappush(stack, (len(w), a, w))

    def remove(w):
        del present[w]
        for g in w:
            occurs[abs(g)].discard(w)

    for word in relators:
        insert(word)
    while stack:
        l, a, w = heappop(stack)
        if w not in present:
            continue
        remove(w)
        n_gen -= 1
        i = next(i for i, g in enumerate(w) if abs(g) == a)
        after = list(w[i+1:] + w[:i])
        sub = after if w[i] < 0 else inverse(after)
        repl = {a: sub, -a: inverse(sub)}
        for v in list(occurs[a]):
            remove(v)
            insert([h for g in v for h in repl.get(g, [g])])
    return n_gen, list(present)


def pi(n, F):
    edges = [(r | (8 << j)) << (3*max(0, n-1)) for r, j in cells(F)] + grid(n)
    # Contract a spanning tree in every connected component. Pooling the
    # presentations gives the free product of the component groups.
    root = list(range(len(edges)))

    def component(a):
        while root[a] != a:
            a = root[a]
        return a

    gen = {}
    ng = 0
    for i, j in combinations(range(len(edges)), 2):
        if edges[i] & edges[j]:
            continue
        p, q = component(i), component(j)
        if p != q:
            root[p] = q
            gen[i, j] = 0
        else:
            ng += 1
            gen[i, j] = ng
    rels = ([gen[i, j], gen[j, k], -gen[i, k]] for i, j, k in combinations(range(len(edges)), 3)
            if (i, j) in gen and (j, k) in gen and (i, k) in gen)
    return simplify(ng, rels)


def test(n, q):
    count = 0
    for F in boards(q):
        h = (short(n, F) if n else integral(literal(n, F)))[0]
        num, rels = pi(n, F)
        if n <= 1 and F == (7, 7, 7, 7):
            assert num == 2+6*n and len(rels) == 1, (n, F, num, rels)
            a, b, c, d = rels[0]
            assert a == -c and b == -d and abs(a) != abs(b)
        else:
            assert num == h.get(2, 0) and not rels, (n, F, num, rels, h)
        count += 1
    print('Presentation n=%d, <=%d columns, %d boards' % (n, q, count), flush=True)


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError("Run without optimization to enable checks")
    if len(sys.argv) > 1:
        test(int(sys.argv[1]), int(sys.argv[2]))
    else:
        for n, q in [(0, 7), (1, 7), (2, 6), (3, 5), (4, 3)]:
            test(n, q)

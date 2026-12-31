"""Construct the Hamiltonian bipartite completion in research/proofs/high-girth.md.

Call host(n, edges, r, g, order, epsilon) on a simple graph with vertices
0..n-1. A ValueError means that the input conditions or sufficient size
checks failed. No imports beyond the Python 3.9 standard library are needed.
"""

from dataclasses import dataclass


def check(ok, *details):
    if not ok:
        raise ValueError(*details)


def pairs(xs):
    return zip(xs, xs[1:])


def cycles(edges):
    """Decompose an undirected 2-factor."""
    adj = {}
    for a, b in edges:
        adj.setdefault(a, []).append(b)
        adj.setdefault(b, []).append(a)
    while adj:
        start = next(reversed(adj))
        p = -1
        i = start
        cycle = []
        while True:
            cycle.append(i)
            a, b = adj.pop(i)
            p, i = i, (b if a == p else a)
            if i == start:
                break
        yield cycle


@dataclass
class Host:
    neighbors: list
    colors: list
    cycle: list
    paths: list
    original_order: int
    prefix: int
    shift: int
    epsilon: int
    matching_switches: int
    cycle_switches: int


class Builder:
    def __init__(self, r, g):
        check(r >= 3 and g >= 6, "degree and girth")
        self.r = r
        self.g = g
        self.ball = 1 + r * sum((r - 1) ** i for i in range(g - 2))
        self.colors = []
        self.adj = []
        self.swaps = 0
        self.merges = 0

    def vertex(self, color):
        x = len(self.adj)
        self.colors.append(color)
        self.adj.append(set())
        return x

    def link(self, x, y):
        check(self.colors[x] != self.colors[y] and x not in self.adj[y], "edge", x, y)
        check(len(self.adj[x]) < self.r and len(self.adj[y]) < self.r, "degree", x, y)
        self.adj[x].add(y)
        self.adj[y].add(x)

    def unlink(self, x, y):
        self.adj[x].remove(y)
        self.adj[y].remove(x)

    def close(self, x):
        visited = {x}
        layer = {x}
        for _ in range(self.g - 2):
            layer = set().union(*(self.adj[v] for v in layer)) - visited
            visited.update(layer)
            if not layer:
                break
        return visited

    def join(self, a, b):
        """Add a matching. Existing edges in other matchings stay in place."""
        check(len(a) == len(b) > 3 * self.ball, "matching size", len(a))
        rest = dict.fromkeys(b)
        used = {}
        for x in a:
            block = self.close(x)
            y = next((v for v in rest if v not in block), None)
            if y is None:
                y = next(iter(rest))
                block.update(self.close(y))
                c, d = next(
                    (c, d) for c, d in used.items() if c not in block and d not in block
                )
                self.unlink(c, d)
                self.link(c, y)
                self.link(x, d)
                used[c] = y
                used[x] = d
                self.swaps += 1
            else:
                self.link(x, y)
                used[x] = y
            del rest[y]
        return used

    def core(self, h, k):
        """Return the two parts and two disjoint perfect matchings."""
        check(h >= 2 ** (k - 2) * (3 * self.ball + 2), "core size", h, k)
        if k == 2:
            a = [self.vertex(0) for _ in range(h)]
            b = [self.vertex(1) for _ in range(h)]
            first = list(zip(a, b))
            second = list(zip(a, b[1:] + b[:1]))
            for x, y in first + second:
                self.link(x, y)
            return a, b, first, second
        a, b, p, q = self.core(h // 2, k - 1)
        c, d, f, l = self.core((h + 1) // 2, k - 1)
        if h % 2:
            close = self.close(c[-1])
            v = next(v for v in d if v not in close)
            self.link(c[-1], v)
            self.join(a, [w for w in d if w != v])
            self.join(b, c[:-1])
        else:
            self.join(a, d)
            self.join(b, c)
        return a + c, b + d, p + f, q + l

    def hamilton(self, fixed, last):
        """Only the edges of last (between V and W) may be switched."""
        groups = {}
        for cycle in cycles(fixed + list(last.items())):
            xs = [x for x in cycle if x in last]
            check(xs, "cycle without a second-core edge")
            groups[xs[0]] = xs
        while len(groups) > 1:
            key = next(reversed(groups))
            if 2 * len(groups[key]) > len(last):
                key = next(iter(groups))
            small = groups.pop(key)
            a = small[-1]
            b = last[a]
            near = self.close(a) | self.close(b)
            other, c = next(
                (k, c)
                for k, group in groups.items()
                for c in group
                if c not in near and last[c] not in near
            )
            d = last[c]
            self.unlink(a, b)
            self.unlink(c, d)
            self.link(a, d)
            self.link(c, b)
            last[a], last[c] = d, b
            if len(small) > len(groups[other]):
                small, groups[other] = groups[other], small
            groups[other].extend(small)
            self.merges += 1
        (result,) = cycles(fixed + list(last.items()))
        return result

    def complete(self, forest, n, epsilon, shift):
        m = len(self.adj)
        h = self.r * (m // 2) - sum(map(len, self.adj)) // 2
        s = len(forest)
        check(self.colors.count(0) == self.colors.count(1), "unbalanced")
        check(
            3 * self.ball < s and 3 * s <= 2 * h and h > 9 * self.ball,
            "path system",
            s,
            h,
        )
        check(sorted(x for f in forest for x in f) == list(range(m)), "coverage")
        chosen = [[], []]
        unused = [[], []]
        fixed = []
        ends = [0] * m
        for f in forest:
            fixed.extend(pairs(f))
            ends[f[0]] += 1
            ends[f[-1]] += 1
        for x in range(m):
            side = self.colors[x]
            deficit = self.r - len(self.adj[x])
            check(ends[x] <= deficit, "missing incidence", x)
            for j in range(deficit):
                v = self.vertex(1 - side)
                self.link(x, v)
                if j < ends[x]:
                    chosen[side].append(v)
                    fixed.append((x, v))
                else:
                    unused[side].append(v)
        check(all(len(t) == s for t in chosen), "endpoint balance")
        u, wp, p, q = self.core(h, self.r - 1)
        w, up, f, _ = self.core(h, self.r - 1)
        fixed.extend(f)
        fixed.extend(p)
        # Omit one q edge in each alternating cycle before choosing s.
        qmap = dict(q)
        excluded = {next(x for x in comp if x in qmap) for comp in cycles(p + q)}
        extra = [(x, y) for x, y in q if x not in excluded][:s]
        check(len(extra) == s, "short core")
        fixed.extend(extra)
        inner = [set(xs) for xs in zip(*extra)]
        v = chosen[0] + unused[0]
        vp = chosen[1] + unused[1]
        left = []
        for i, part in enumerate((u, wp)):
            edges = self.join(unused[i], [x for x in part if x not in inner[i]])
            left.append(edges)
            fixed.extend(edges.items())
        vw = self.join(v, w)
        vpup = self.join(vp, up)
        fixed.extend(vpup.items())
        cycle = self.hamilton(fixed, vw)
        for i in (0, 1):
            left[i].update(self.join(chosen[i], sorted(inner[i])))
        for _ in range(self.r - 3):
            self.join(v, vp)
        path_triples = [(left[0][x], x, vw[x]) for x in v]
        path_triples.extend((vpup[x], x, left[1][x]) for x in vp)
        return Host(
            self.adj,
            self.colors,
            cycle,
            path_triples,
            n,
            m,
            shift + 2 * h,
            epsilon,
            self.swaps,
            self.merges,
        )


def host(n, edges, r, g, order, epsilon=None):
    edges = [tuple(sorted(e)) for e in edges]
    check(
        edges
        and len(edges) == len(set(edges))
        and all(0 <= x < y < n for x, y in edges),
        "simple graph",
    )
    if epsilon is None:
        epsilon = (order - n) % 3
    check(order % 2 == 0 and (order - n - epsilon) % 3 == 0, "order or shift residue")
    b = Builder(r, g)
    forest = []

    def divide(xs):
        while len(xs) >= 12:
            forest.append(xs[:6])
            xs = xs[6:]
        check(6 <= len(xs) <= 11, "interval")
        forest.append(xs)

    def path(k, side=0, closed=False):
        f = [b.vertex((side + i) % 2) for i in range(k)]
        for x, y in pairs(f):
            b.link(x, y)
        if closed:
            b.link(f[-1], f[0])
            divide(f)
        else:
            forest.append(f)

    arms = [[] for _ in range(n)]
    for _ in range(n):
        b.vertex(0)
    lo = max(g, 64)
    L = lo + (4 - lo) % 6
    for x, y in edges:
        xs = [b.vertex(j % 2) for j in range(1, L)]
        for i, j in pairs([x] + xs + [y]):
            b.link(i, j)
        if len(arms[x]) < 2:
            arms[x].append(xs.pop(0))
        if len(arms[y]) < 2:
            arms[y].append(xs.pop())
        divide(xs)
    for i, near in enumerate(arms):
        forest.append(near[:1] + [i] + near[1:])
    imbalance = b.colors.count(0) - b.colors.count(1)
    for _ in range(abs(imbalance)):
        path(3, int(imbalance > 0))
    shift = len(edges) * ((L - 1) // 3) + abs(imbalance)
    if epsilon >= 0:
        for _ in range(epsilon):
            path(4)
        shift += epsilon
    else:
        k = lo + (2 - lo) % 6
        for _ in range(-epsilon):
            path(k, closed=True)
        shift += (-epsilon) * ((k + 1) // 3)
    m = len(b.adj)
    diff = order - m - 6 * (r * (m // 2) - sum(map(len, b.adj)) // 2)
    check(diff >= 0 and diff % 6 == 0, "insufficient or incompatible order")
    d = 3 * r - 4
    pairs3 = (diff // 6) % d
    copies6 = (diff // 6 - pairs3 * (d + 1)) // d
    check(copies6 >= 0, "insufficient order for padding")
    for _ in range(pairs3):
        path(3)
        path(3, 1)
    for _ in range(copies6):
        path(6)
    shift += 2 * (pairs3 + copies6)
    result = b.complete(forest, n, epsilon, shift)
    check(
        len(result.neighbors) == order == n + 3 * result.shift + epsilon,
        "wrong final order",
    )
    return result

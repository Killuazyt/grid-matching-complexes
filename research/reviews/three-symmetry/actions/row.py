"""Independent finite row check. Run python3 row.py 24.
No labelled states or table of row actions enter this algorithm.
"""

import sys
from collections import Counter

from direct import addto, compress, expand, insert, toggle_bits, twist


def apply(cols, v):
    ans = {}
    for i, a in v.items():
        addto(ans, cols[i], a)
    return ans


def components(d, r, live):
    """Strong components for bidirectional boundary edges and directed action."""
    out = {i: set() for i in live}
    inv = {i: set() for i in live}
    for i in live:
        out[i].update(d[i])
        out[i].update(r[i])
        for j in d[i]:
            out[j].add(i)
    for i, targets in out.items():
        for j in targets:
            inv[j].add(i)
    seen, post = set(), []

    def visit(root):
        seen.add(root)
        for i in out[root]:
            if i not in seen:
                visit(i)
        post.append(root)

    for i in sorted(live):
        if i not in seen:
            visit(i)
    while post:
        s = post.pop()
        if s not in seen:
            continue
        acc, stack = [], [s]
        seen.remove(s)
        while stack:
            i = stack.pop()
            acc.append(i)
            for j in inv[i]:
                if j in seen:
                    seen.remove(j)
                    stack.append(j)
        yield sorted(acc)


def exchanged(d, r, part):
    """If true, the two color classes are subcomplexes exchanged by r."""
    part = set(part)
    colors = {min(part): 0}
    stack = [min(part)]
    graph = {i: [] for i in part}
    for i in part:
        for j in d[i]:
            graph[i].append((j, 0))
            graph[j].append((i, 0))
        for j in r[i]:
            if j in part:
                graph[i].append((j, 1))
    while stack:
        i = stack.pop()
        for j, a in graph[i]:
            val = colors[i] ^ a
            if j in colors:
                if colors[j] != val:
                    return False
            else:
                colors[j] = val
                stack.append(j)
    assert len(colors) == len(part)
    return True


class Transport:
    def __init__(self, ix, old):
        self.r = []
        for h, v, i in ix:
            k = bin(h).count("1")
            eps = (-1) ** (k * (k - 1) // 2)
            self.r.append({ix[twist(h), twist(v), j]: eps * a for j, a in old[i]})
        self.parts = []

    def cancel(self, a, b, d, incoming, live):
        r = self.r
        for t in incoming[a] - {b}:
            addto(r[t], r[b], -d[t][a] * d[b][a])
        for t in live - {a, b}:
            if a in r[t]:
                addto(r[t], d[b], -r[t][a] * d[b][a])
            r[t].pop(b, None)
        r[a] = r[b] = None

    def change(self, i, v, live):
        if v == {i: 1}:
            return
        assert abs(v[i]) == 1
        self.r[i] = apply(self.r, v)
        w = v.copy()
        addto(w, {i: -1})
        for j in live:
            if i in self.r[j]:
                addto(self.r[j], w, -self.r[j][i] * v[i])

    def collect(self, degree, label, d, live):
        r = self.r
        for i in live:
            assert apply(r, d[i]) == apply(d, r[i])
            assert all(
                degree[i] == degree[j] and label[j] | twist(label[i]) == twist(label[i])
                for j in r[i]
            )
        for part in components(d, r, live):
            if exchanged(d, r, part):
                continue
            t = min(degree[i] for i in part)
            ix = {i: k for k, i in enumerate(part)}
            key = tuple(
                (
                    degree[i] - t,
                    label[i],
                    tuple(sorted((ix[j], a) for j, a in d[i].items())),
                )
                for i in part
            )
            act = tuple(
                tuple(sorted((ix[j], a) for j, a in r[i].items() if j in ix))
                for i in part
            )
            self.parts.append((t, key, act))


def step(key, act):
    ix, degree, label, d = expand(key)
    tr = Transport(ix, act)
    tuple(compress(degree, label, d, tr))
    return tr.parts


def boundary_trace(mat, cols, p):
    """Trace of mat on the span of cols over F_p."""
    piv = {}
    for col in cols:
        v = {j: a % p for j, a in col.items() if a % p}
        while v:
            k = max(v)
            if k in piv:
                addto(v, piv[k], -v[k])
                v = {j: a % p for j, a in v.items() if a % p}
            else:
                c = pow(v[k], -1, p)
                piv[k] = {j: a * c % p for j, a in v.items()}
                break
    trace = 0
    for i, col in piv.items():
        v = {j: a % p for j, a in apply(mat, col).items() if a % p}
        while v:
            k = max(v)
            if i == k:
                trace += v[k]
            addto(v, piv[k], -v[k])
            v = {j: a % p for j, a in v.items() if a % p}
    return len(piv), trace % p


def evaluate(key, act):
    p = 1000003
    d, r = [dict(col) for q, s, col in key], [dict(col) for col in act]
    assert 2 * len(d) < p
    levels = sorted(set(q for q, s, col in key))

    def bits(v):
        return toggle_bits(i for i, a in v.items() if a % 2)

    boundary_dim, trace = Counter(), Counter()
    for q in levels:
        boundary_dim[q], trace[q] = boundary_trace(
            r, [d[i] for i, (t, _, _) in enumerate(key) if t == q], p
        )
    for q in levels:
        basis = [i for i, (t, _, _) in enumerate(key) if t == q]
        total = sum(r[i].get(i, 0) for i in basis)
        tau = (total - trace[q] - trace[q + 1] + p // 2) % p - p // 2
        piv, bdry = {}, {}
        for i, (t, _, _) in enumerate(key):
            if t == q + 1:
                insert(bdry, bits(d[i]))
        assert len(bdry) == boundary_dim[q + 1]
        fixed = bdry.copy()
        for i in basis:
            v, w, u = bits(d[i]), bits(r[i]) ^ (1 << i), bits(apply(r, r[i])) ^ (1 << i)
            while v:
                k = v.bit_length()
                if k not in piv:
                    piv[k] = (v, w, u)
                    break
                a, b, c = piv[k]
                v, w, u = v ^ a, w ^ b, u ^ c
            if not v:
                assert not insert(bdry, u)
                insert(fixed, w)
        assert len(piv) == boundary_dim[q]
        h = len(basis) - len(piv) - len(bdry)
        defect = h - 2 * (len(fixed) - len(bdry))
        assert abs(tau) <= defect <= h and (tau - defect) % 2 == 0
        if h:
            yield q, h, tau, defect


def check(limit):
    sys.setrecursionlimit(50000)
    active = [(0, ((0, 7, ()),), (((0, 1),),))]
    data = {}
    for n in range(1, limit + 1):
        active = [(t + u, b, f) for t, key, act in active for u, b, f in step(key, act)]
        trace, upper = Counter(), Counter()
        for t, key, act in active:
            for q, h, tau, delta in evaluate(key, act):
                trace[t + q] += tau
                upper[t + q] += delta
        assert all(upper[q] == abs(trace[q]) for q in upper)
        data[n] = {q: (trace[q], upper[q]) for q in sorted(upper)}
        print(
            n,
            "kept",
            len(active),
            "cells",
            sum(len(a) for u, a, b in active),
            "nonzero (trace,defect)",
            {q: v for q, v in data[n].items() if v[1]},
            flush=True,
        )
    return data


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without optimization to enable checks")
    check(int(sys.argv[1]) if len(sys.argv) > 1 else 24)

"""Finite equality tests using the local edge bounds.

Requires Python 3.9+, standard library. This checks products with several
cycle factors. It uses the incidence estimate on the ambient graph and on the
codimension-one boundary faces, without the propagation argument.
"""

from itertools import product
from collections import defaultdict


def matching(sides):
    vertices = list(product(*(range(abs(b)) for b in sides)))
    n = len(vertices)
    assert n % 3 == 0 and any(b < 0 for b in sides)
    index = {v: i for i, v in enumerate(vertices)}

    def step(x, j, sign):
        r = x[j] + sign
        if sides[j] > 0 and not 0 <= r < sides[j]:
            return None
        return x[:j] + (r % abs(sides[j]),) + x[j + 1 :]

    # The first n options leave a vertex unmatched. Every other option
    # selects an actual edge. We must choose one option per vertex.
    choices = [1 << i for i in range(n)]
    constraints = defaultdict(list)
    edges = []
    for i, x in enumerate(vertices):
        for j, _ in enumerate(sides):
            y = step(x, j, 1)
            if y is None:
                continue
            k = index[y]
            edge = n + len(edges)
            edges.append((i, k))
            choices[i] |= 1 << edge
            choices[k] |= 1 << edge
            for a in (step(x, j, -1), step(y, j, 1)):
                if a is not None:
                    constraints[edge].append(1 << index[a])
            # In an extreme hyperface the endpoint matched out of
            # that face has all its neighbours in the face unmatched.
            if sides[j] > 0:
                for end in (x, y):
                    if end[j] not in (0, sides[j] - 1):
                        continue
                    for direction in range(len(sides)):
                        if direction == j:
                            continue
                        for sign in (-1, 1):
                            z = step(end, direction, sign)
                            if z is not None:
                                constraints[edge].append(1 << index[z])
            for h in range(len(sides)):
                if h == j:
                    continue
                for sign in (1, -1):
                    p, q = step(x, h, sign), step(y, h, sign)
                    if p is not None:
                        constraints[edge].append((1 << index[p]) | (1 << index[q]))

    # Simultaneous exclusions for matching and independence.
    ban = choices[:]
    for i, k in edges:
        ban[i] |= 1 << k
        ban[k] |= 1 << i
        ban.append(choices[i] | choices[k])
    candidates = [0] * (n + len(edges))
    for a, clauses in constraints.items():
        c = 0
        for mask in clauses:
            if mask & (mask - 1) == 0:
                c |= mask
        candidates[a] = c

    def solve(live, need, selected):
        pending = []
        best = 0
        count = 10**6
        for clause in need:
            if clause & selected:
                continue
            options = clause & live
            if not options:
                return None
            pending.append(options)
            w = bin(options).count("1")
            if w < count:
                count, best = w, options
        if not pending:
            return selected if bin(selected >> n).count("1") == n // 3 else None
        while best:
            bit = best & -best
            best ^= bit
            i = bit.bit_length() - 1
            new = live & ~ban[i]
            if candidates[i] & ~(selected | new):
                continue
            hit = solve(new, pending + constraints[i], selected | bit)
            if hit is not None:
                return hit
        return None

    answer = solve((1 << len(ban)) - 1, choices, 0)
    if answer is None:
        return False
    covered = set()
    for j, (u, v) in enumerate(edges, n):
        if (answer >> j) & 1:
            if covered & {u, v}:
                raise ArithmeticError("not disjoint")
            covered.update((u, v))
    if len(covered) != 2 * n // 3 or any(not covered & set(e) for e in edges):
        raise ArithmeticError("size or maximality")
    return True


if __name__ == "__main__":
    for sides in [
        (3, -4, -4),
        (3, -4, -5),
        (3, -5, -5),
        (3, -5, -6),
        (3, -4, -7),
        (2, 3, -4, -5),
        (6, -4, -5),
        (3, -4, -4, -5),
    ]:
        good = matching(sides)
        cycles = [abs(s) for s in sides if s < 0]
        if good != (all(c % 2 == 0 for c in cycles) or any(c % 3 == 0 for c in cycles)):
            raise ArithmeticError(sides)
        print(sides, good, flush=True)

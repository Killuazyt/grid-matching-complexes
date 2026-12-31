"""Independent, small plane-grid check with literal path-triple covers."""

from collections import Counter
from itertools import combinations, permutations
from pathlib import Path
import re


def rim(triple):
    edges = Counter()
    for i, j in triple:
        a, b, c, d = (i, j), (i + 1, j), (i + 1, j + 1), (i, j + 1)
        for x, y in [(a, b), (b, c), (c, d), (d, a)]:
            edges[tuple(sorted((x, y)))] += 1
    external = [e for e in edges if edges[e] == 1]
    degree = Counter(v for e in external for v in e)
    assert len(external) == len(degree) == 8 and set(degree.values()) == {2}
    # Check connectedness as well. A disjoint pair of squares is not a cycle.
    reached = {min(degree)}
    for _ in range(7):
        for edge in external:
            if reached.intersection(edge):
                reached.update(edge)
    assert reached == set(degree)
    return set(degree)


def block(m, n):
    return {(i, j) for i in range(1, m + 1) for j in range(1, n + 1)}


def valid_tri(faces):
    return (
        sum(abs(u[0] - v[0]) + abs(u[1] - v[1]) == 1 for u, v in combinations(faces, 2))
        == 2
    )


def check_cover(cover, vertices):
    todo = set(vertices)
    for x, y, z in cover:
        assert all(
            abs(a[0] - b[0]) + abs(a[1] - b[1]) == 1 for a, b in [(x, y), (y, z)]
        )
        for v in (x, y, z):
            todo.remove(v)
    assert not todo


def orbit(t, m=4, n=5):
    return sorted(
        {
            tuple(sorted((m - i if a else i, n - j if b else j) for i, j in t))
            for a in (False, True)
            for b in (False, True)
        }
    )


def rank(triples, m, n):
    basis = {}
    for tri in triples:
        row = [int(v in tri) for v in sorted(block(m - 1, n - 1))]
        for i in range(len(row)):
            x = row[i]
            if x:
                if i not in basis:
                    basis[i] = [(a * x) % 3 for a in row]
                    break
                row = [(a - x * b) % 3 for a, b in zip(row, basis[i])]
    return len(basis)


def parse_indices(s):
    return tuple((int(i), int(j)) for i, j in re.findall(r"(\d)(\d)", s))


def check_geometry():
    doc = (
        Path(__file__).resolve().parents[2] / "research/proofs/grid-area.md"
    ).read_text(encoding="utf-8")
    large, small = [], []
    for line in doc.splitlines():
        if r"\times5$ | $" not in line:
            continue
        label, fp, pp = [x.strip(" $") for x in line.split("|")[1:-1]]
        m = int(label[0])
        n = 5
        f = parse_indices(fp)
        paths = [parse_indices(item) for item in pp.split(r"\quad")]
        assert valid_tri(f) and set(f) <= block(m - 1, n - 1)
        assert len(rim(f)) == 8
        check_cover(paths, block(m, n) - rim(f))
        if m == 4:
            small += orbit(f)
        if m == 7:
            large.append(f)
    assert len(large) == 1 and len(small) == 16
    print("4x5 witnesses and their reflections", len(small), "rank", rank(small, 4, 5))
    assert rank(small, 4, 5) == 11
    large += small + [tuple((i + 3, j) for i, j in f) for f in small]
    print("7x5 shifted witnesses and bridge", len(large), "rank", rank(large, 7, 5))
    assert rank(large, 7, 5) == 23


def sign(w):
    return (-1) ** sum(i > j for i, j in combinations(w, 2))


def check_signs():
    # In K4, evaluate a component difference by the sign quotient,
    # choosing X=1,Y=-1,Z=0 on the three components.
    weights = {(0, 1): 1, (2, 3): 1, (0, 2): -1, (1, 3): -1, (0, 3): 0, (1, 2): 0}
    for a, b, c, d in permutations(range(4)):
        assert (
            weights[tuple(sorted([a, b]))]
            - weights[tuple(sorted([b, c]))]
            - sign((a, b, c, d))
        ) % 3 == 0
    for k in range(1, 18):
        u = 0
        v = 3 * k + 1
        triples = list(range(1, 3 * k + 1))
        div = Counter()
        for t in range(k):
            a, b, c = triples[3 * t : 3 * t + 3]
            rest = triples[: 3 * t] + triples[3 * t + 3 :]
            for x, y, w, coeff in [(a, b, c, 1), (b, c, a, -1)]:
                value = -sign([u, v, x, y] + rest + [w]) * (-1) ** t * coeff
                div[x] += value
                div[y] -= value
        assert all(div[w] % 3 == 1 for w in triples)
    print("Sign quotient on K4 and all triple positions for k=1..17 verified.")


if not __debug__:
    raise RuntimeError("Use ordinary Python")
if __name__ == "__main__":
    check_geometry()
    check_signs()

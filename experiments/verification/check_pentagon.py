"""Finite checks for the transfer theorem. Run with Python 3.9+."""

from collections import Counter
from itertools import combinations, product

from pentagon import F, replace, require
from check_cubic import integral
from plane_faces import reduced, homology


def local():
    names = dict(zip("abcdefghij", map(set, F)))
    faces = []
    for k in range(5):
        faces.append(
            [
                "".join(s)
                for s in combinations(names, k)
                if len(set().union(*(names[e] for e in s))) == 2 * k
            ]
        )
    require(list(map(len, faces)) == [1, 10, 28, 20, 1], "face counts")
    for v, link in [("a", ["cj", "dh", "hi", "hj"]), ("e", ["bi", "cg", "gi", "hi"])]:
        require([s.replace(v, "") for s in faces[3] if v in s] == link, "link", v)
        require(
            {s.replace(v, "") for s in faces[2] if v in s} == set("".join(link)),
            "vertices",
            v,
        )
        require(not any(v in s for s in faces[4]), "tree dimension")
    require("ae" not in faces[2], "independent deletions")
    require(
        all(
            "f" in s or "a" in s or "e" in s or "".join(sorted(s + "f")) in faces[k + 1]
            for k, layer in enumerate(faces)
            for s in layer
        ),
        "cone",
    )
    circle = "acebda"
    require(
        set(s for s in faces[2] if max(s) <= "e")
        == {"".join(sorted(s)) for s in zip(circle, circle[1:])},
        "circle",
    )

    def omega(a, b):
        return int(b + a in ("be", "bi", "fi")) - int(a + b in ("be", "bi", "fi"))

    require(sum(omega(a, b) for a, b in zip(circle, circle[1:])) == 1, "period")
    for a, b, c in faces[3]:
        if omega(a, b) + omega(b, c) + omega(c, a):
            require({5, 6, 7} <= names[a] | names[b] | names[c], "cocycle", a, b, c)
    for mask, count in enumerate([0, 4, 3, 3, 3, 3, 2, 1]):
        ports = {5 + i for i in range(3) if mask & (1 << i)}
        sub = [e for e in F if not ports.intersection(e)]
        _, ds = reduced(sub)
        require(
            homology(ds) == ({2: count} if count else {}, {}), "local homology", mask
        )
    print("Pentagon, links, cone, cocycle, and all eight deletions verified.")


def subdivision_count(n, edges):
    # Compare two descriptions of the model before suspending by the n circles.
    # In the first, enumerate independent sets in the subdivided graph.
    h = []
    for j, (v, w) in enumerate(edges):
        p = n + 3 * j
        h.extend([(v, p), (p, p + 1), (p + 1, p + 2), (p + 2, w)])
    adj = [0] * (n + 3 * len(edges))
    for v, w in h:
        adj[v] |= 1 << w
        adj[w] |= 1 << v

    def counts(left):
        if not left:
            return Counter({0: 1})
        v = left.bit_length() - 1
        rest = left ^ (1 << v)
        out = counts(rest)
        out.update({j + 1: x for j, x in counts(rest & ~adj[v]).items()})
        return out

    direct = counts((1 << len(adj)) - 1)
    # In the second, allow the cone vertex exactly at untouched vertices.
    model = Counter()
    for parts in product((0, 1, 2, 4, 5), repeat=len(edges)):
        touched = set()
        k = 0
        for (v, w), part in zip(edges, parts):
            if part & 1:
                touched.add(v)
            if part & 4:
                touched.add(w)
            k += bin(part).count("1")
        for mask in range(1 << (n - len(touched))):
            model[k + bin(mask).count("1")] += 1
    require(direct == model, "subdivision enumerators")
    return direct


def main():
    local()
    # Each input has reduced homology Z^rank in degree zero.
    for n, edges, rank in [
        (2, [(0, 1)], 1),
        (3, [(0, 1), (1, 2)], 1),
        (3, [(0, 1), (1, 2), (2, 0)], 2),
        (4, [(0, 1), (0, 2), (0, 3)], 1),
    ]:
        N, J, shift = replace(n, edges)
        require(
            len(J) == 10 * n + 3 * len(edges) and N == 8 * n + 2 * len(edges), "counts"
        )
        require(max(Counter(v for e in J for v in e).values()) <= 3, "degree")
        require(len(set(tuple(sorted(e)) for e in J)) == len(J), "simple")
        counts = subdivision_count(n, edges)
        require(
            -sum((-1) ** k * c for k, c in counts.items()) == (-1) ** len(edges) * rank,
            "Euler",
        )
        free, torsion = integral(J)
        require(free.get(shift + 1, 0) >= rank, "summand", edges)
        if n == 2:
            _, ds = reduced(J)
            require(homology(ds) == (free, torsion), "full faces on two blocks")
        print(n, edges, "shift", shift, "all sizes", free, torsion)


if __name__ == "__main__":
    main()

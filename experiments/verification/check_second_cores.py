"""Verify and list the simple subgraph obstructions to torsion in H_2.

Requires the compiled second_nine.cpp and second_ten.cpp. Their --cores
outputs are obtained afresh. Use --write PATH to regenerate the table.
All masks use index v(v-1)/2+u for the edge {u,v} with u<v.
"""

import argparse
import subprocess
from collections import Counter
from functools import lru_cache
from itertools import combinations
from pathlib import Path

from check_first_homotopy import representatives
from plane_faces import homology, reduced


def require(ok, detail):
    if not ok:
        raise ArithmeticError(detail)


def size(bits):
    return bin(bits).count("1")  # noqa: FURB161 (support Python 3.9)


def indices(mask):
    while mask:
        bit = mask & -mask
        yield bit.bit_length() - 1
        mask ^= bit


@lru_cache(None)
def edges(n):
    return tuple((u, v) for v in range(n) for u in range(v))


def edge_set(n, mask):
    return [edges(n)[j] for j in indices(mask)]


def edge_mask(pairs):
    return sum(1 << (v * (v - 1) // 2 + u) for u, v in pairs)


def adjacency(n, mask):
    rows = [0] * n
    for u, v in edge_set(n, mask):
        rows[u] |= 1 << v
        rows[v] |= 1 << u
    return rows


def relabel(graph, order):
    return sum(
        1 << k
        for k, (i, j) in enumerate(edges(len(order)))
        if graph[order[i]] >> order[j] & 1
    )


@lru_cache(maxsize=30000)
def canonical(n, mask):
    """Individualize one vertex at a time after equitable refinement."""
    graph = adjacency(n, mask)

    def search(parts):
        while True:
            out = []
            for part in parts:
                if part & (part - 1) == 0:
                    out.append(part)
                    continue
                groups = {}
                for v in indices(part):
                    code = tuple(size(x & graph[v]) for x in parts)
                    groups[code] = groups.get(code, 0) | (1 << v)
                out.extend(groups[c] for c in sorted(groups))
            if len(out) == len(parts):
                break
            parts = out
        if len(parts) == n:
            return relabel(graph, [p.bit_length() - 1 for p in parts])
        _, k = min((size(x), k) for k, x in enumerate(parts) if x & (x - 1))
        tried = []
        images = []
        for v in indices(parts[k]):
            # Transposing two vertices with identical adjacency to all
            # others preserves the graph and the current ordered partition.
            if any((graph[v] ^ graph[w]) & ~((1 << v) | (1 << w)) == 0 for w in tried):
                continue
            tried.append(v)
            images.append(
                search(parts[:k] + [1 << v, parts[k] ^ (1 << v)] + parts[k + 1 :])
            )
        return min(images)

    return search([(1 << n) - 1])


J = edge_mask(
    [(i, j) for i in range(3) for j in range(3, 6)] + [(i, 6) for i in (0, 1, 3, 4)]
)
JOIN = canonical(10, J | edge_mask([(7, 8), (8, 9)]))


def exception():
    """Line graph of K_{3,3} with a single edge subdivided once."""
    source = [(i, j) for i in range(3) for j in range(3, 6) if (i, j) != (0, 3)]
    source.extend(((0, 6), (3, 6)))
    return canonical(
        10, edge_mask((i, j) for i, j in edges(10) if set(source[i]) & set(source[j]))
    )


def find_j(graph, short=False):
    """Find two shores and an apex for J or J minus one apex edge."""
    n = len(graph)
    for left in combinations(range(n), 3):
        a, b, c = left
        right = graph[a] & graph[b] & graph[c]
        if size(right) < 3:
            continue
        for apex in range(n):
            if apex in left:
                continue
            allowed = right & ~(1 << apex)
            if size(allowed) < 3:
                continue

            def misses(v, apex=apex):
                return not (graph[apex] >> v & 1)

            x, y, z = sorted(left, key=misses)
            i, j, k = sorted(indices(allowed), key=misses)[:3]
            if not (misses(y) or misses(i) or (not short and misses(j))):
                return x, y, z, i, j, k, apex
    return None


def witness_after_new_vertex(mask, point):
    """A new neighbour of point produces P3 disjoint from an actual J."""
    graph = adjacency(9, mask)
    for w in indices(graph[point]):
        keep = [v for v in range(9) if v not in (point, w)]
        if find_j(adjacency(7, relabel(graph, keep))):
            return True
    return False


def contains_join(mask):
    graph = adjacency(10, mask)
    for center in range(10):
        for i, j in combinations(indices(graph[center]), 2):
            keep = [v for v in range(10) if v not in (i, j, center)]
            if find_j(adjacency(7, relabel(graph, keep))):
                return True
    return False


def contract(graph, parts):
    out = []
    for part in parts:
        adjacent = 0
        for i in indices(part):
            adjacent |= graph[i]
        out.append(
            sum(1 << k for k, q in enumerate(parts) if q != part and q & adjacent)
        )
    return out


def partitions(graph, parts, goal):
    """Generate partitions into connected sets by all edge contractions."""
    if len(parts) == goal:
        yield parts
        return
    adj = contract(graph, parts)
    for i, j in edges(len(parts)):
        if adj[i] >> j & 1:
            yield from partitions(
                graph,
                parts[:i] + (parts[i] | parts[j],) + parts[i + 1 : j] + parts[j + 1 :],
                goal,
            )


def find_minor(graph):
    # Our candidates are connected. Unused vertices of any minor model
    # can therefore be absorbed into branch sets without losing contacts.
    start = tuple(1 << i for i in range(len(graph)))
    seen = set()
    for parts in partitions(graph, start, 7):
        if parts in seen:
            continue
        seen.add(parts)
        order = find_j(contract(graph, parts), short=True)
        if order:
            return tuple(parts[i] for i in order)
    return ()


def connected(graph, vertices):
    seen = vertices & -vertices
    while True:
        added = seen
        for v in indices(seen):
            added |= graph[v] & vertices
        if added == seen:
            return seen == vertices
        seen = added


def shortest_subdivision(graph):
    """Three left points and three disjoint connected right branch sets."""
    n = len(graph)
    for order in range(6, n + 1):
        for nodes in combinations(range(n), order):
            support = sum(1 << x for x in nodes)
            if any(size(graph[x] & support) < 2 for x in nodes):
                continue
            branch = [x for x in nodes if size(graph[x] & support) >= 3]
            for left in combinations(branch, 3):
                points = tuple(1 << i for i in left)
                rest = support ^ sum(points)
                sets = []
                part = rest
                while part:
                    if (
                        size(part) <= order - 5
                        and all(graph[i] & part for i in left)
                        and connected(graph, part)
                    ):
                        sets.append(part)
                    part = (part - 1) & rest
                for x, y, z in combinations(sets, 3):
                    if not (x & y or x & z or y & z):
                        require((x | y | z) == rest, "nonminimal support")
                        return points + (x, y, z)
    raise ArithmeticError("missing K3,3 subdivision")


# An integer lift of a universal F_3 cocycle on M(K_10).
ENDS = [(1 << i) | (1 << j) for i, j in edges(10)]
BLOCKS = [(1 << (i // 2)) | (1 << (j // 2)) for i, j in edges(10)]


def weight(triple):
    i, j, k = triple
    if (BLOCKS[i] | BLOCKS[j] | BLOCKS[k]) != 31 or any(
        size(BLOCKS[h]) != 2 for h in triple
    ):
        return 0
    s = (-1) ** size((ENDS[i] | ENDS[j] | ENDS[k]) & 0b1010101010)
    for a, b in ((i, j), (j, k), (k, i)):
        shared = BLOCKS[a] & BLOCKS[b]
        if shared:
            odd = 2 * (shared.bit_length() - 1) + 1
            return -s if ENDS[b] >> odd & 1 else s
    raise ArithmeticError("no shared block")


def matchings(mask, used=0, slots=4):
    if not slots:
        yield ()
        return
    while mask:
        bit = mask & -mask
        mask ^= bit
        i = bit.bit_length() - 1
        if ENDS[i] & used:
            continue
        for rest in matchings(mask, used | ENDS[i], slots - 1):
            yield i, *rest


def equations(mask):
    for face in matchings(mask):
        row = {face[:i] + face[i + 1 :]: (-1) ** i for i in range(4)}
        value = sum(c * weight(t) for t, c in row.items())
        require(value % 3 == 0, ("cocycle", face))
        yield row, value // 3


def detects(mask):
    """Non-liftability of the cocycle to Z/9 via sparse elimination over F_3."""
    pivots = {}
    for row, constant in equations(mask):
        r = {t: c % 3 for t, c in row.items()}
        while r:
            j = min(r)
            if j not in pivots:
                pivots[j] = r, constant % 3
                break
            other, c = pivots[j]
            # A nonzero residue modulo three is its own inverse.
            factor = r[j] * other[j] % 3
            for t, b in other.items():
                r[t] = (r.get(t, 0) - factor * b) % 3
                if not r[t]:
                    del r[t]
            constant = (constant - c * factor) % 3
        else:
            if constant % 3:
                return True
    return False


def nine_cases(lines):
    require(lines.pop() == "totals 1044 28711 1631170 7335 136", "nine totals")
    positive = set()
    labels = Counter()
    for line in lines:
        tag, value = line.split()
        mask = int(value)
        labels[tag] += 1
        require(0 <= mask < 1 << 36, line)
        if tag == "pending":
            _, matrices = reduced(edge_set(9, mask))
            _, torsion = homology(matrices)
            require(torsion.get(3), ("pending", mask))
        positive.add(canonical(9, mask))
    require(labels == {"torsion": 7335, "pending": 136}, labels)
    require(len(positive) == 221, "nine types")
    leaves = set()
    for mask in positive:
        for j in indices(((1 << 36) - 1) ^ mask):
            require(canonical(9, mask | (1 << j)) in positive, ("addition", mask, j))
        if all(canonical(9, mask ^ (1 << j)) not in positive for j in indices(mask)):
            leaves.add(mask)
    require(
        Counter(map(size, leaves)) == {24: 1, 25: 2, 26: 1, 27: 3, 28: 3}, "nine leaves"
    )
    for mask in leaves:
        require(find_j(adjacency(9, mask)), ("J", mask))
        for i in range(9):
            require(witness_after_new_vertex(mask, i), ("tenth point", mask, i))
    return leaves


def ten_cases(lines):
    require(
        lines[:2] == ["templates 960 2400 320", "counts 1044 12478 278059"],
        "ten prefix",
    )
    hist = [7006237, 7949301, 160174, 9887, 5321, 2563, 1464, 619, 165]
    expected = ["graphs 15345026 cores 15135731"] + [
        f"{i} {k}" for i, k in enumerate(hist)
    ]
    require(lines[-10:] == expected, "ten counts")
    lines = lines[2:-10]
    require(len(lines) == 355, "ten terminals")
    leaves = set()
    for line in lines:
        tag, value, rank = line.split()
        mask = int(value)
        require(tag == "core" and rank == "1" and 0 <= mask < 1 << 45, line)
        leaves.add(canonical(10, mask))
    require(
        Counter(map(size, leaves))
        == {15: 1, 16: 17, 17: 43, 18: 30, 19: 81, 20: 48, 21: 7},
        "ten leaves",
    )
    return leaves


def encode(parts):
    return ",".join("".join(map(str, indices(p))) for p in parts) or "-"


def certificate(nine, ten):
    full = (1 << 45) - 1
    check = Counter(x for _, x in equations(full))
    require(check == {0: 4405, 1: 160, -1: 160}, check)
    require(homology(reduced(edges(10))[1])[1] == {3: (3,)}, "K10")
    require(JOIN not in ten, "unexpected join")
    exception_mask = exception()
    require(exception_mask in ten, "exception not found")
    subdivisions = Counter()
    totals = Counter()
    lines = ["n\tmask\tedges\ttype\tminimal\tbeta2\tbeta3\tJminus\tK33\tpairs"]
    for n, masks in ((9, nine), (10, ten | {JOIN})):
        for mask in sorted(masks, key=lambda m: (size(m), m)):
            graph = adjacency(n, mask)
            kind = "nine" if n == 9 else ("join" if mask == JOIN else "ten")
            minimal = kind != "ten" or not contains_join(mask)
            totals[kind, minimal] += 1
            pairs = edge_set(n, mask)
            ranks, torsion = homology(reduced(pairs)[1])
            require(
                torsion == {3: (3,)} and set(ranks) <= {3, 4},
                ("homology", mask, ranks, torsion),
            )
            if n == 10:
                require(detects(mask), ("lift", mask))
            if kind == "ten":
                require(connected(graph, 1023), ("disconnected core", mask))
                model = find_minor(graph)
                require(
                    bool(model) == (mask != exception_mask), ("J-minus minor", mask)
                )
                sub = shortest_subdivision(graph)
                subdivisions[sum(map(size, sub)) - 6] += 1
            else:
                order = find_j(graph)
                require(order, ("direct J", mask))
                model = tuple(1 << i for i in order)
                sub = model[:6]
            edge_string = " ".join(f"{a}{b}" for a, b in pairs)
            row = (
                n,
                mask,
                len(pairs),
                kind,
                int(minimal),
                ranks.get(3, 0),
                ranks.get(4, 0),
                encode(model),
                encode(sub),
                edge_string,
            )
            lines.append("\t".join(map(str, row)))
    require(
        totals
        == {
            ("nine", True): 10,
            ("join", True): 1,
            ("ten", True): 224,
            ("ten", False): 3,
        },
        totals,
    )
    require(subdivisions == {0: 16, 1: 64, 2: 94, 3: 52, 4: 1}, subdivisions)
    print("Subdivisions in the ten-point list", dict(sorted(subdivisions.items())))
    print("Minimal simple graphs", sum(k for (_, ok), k in totals.items() if ok))
    print("Unique ten-point exception to J-minus", exception_mask)
    return "\n".join(lines) + "\n"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("nine", type=Path, help="compiled second_nine.cpp")
    parser.add_argument("ten", type=Path, help="compiled second_ten.cpp")
    parser.add_argument(
        "--write", type=Path, metavar="PATH", help="write the regenerated table"
    )
    args = parser.parse_args()
    data = "".join(f"{mask}\n" for mask, _ in representatives())

    def collect(executable):
        result = subprocess.run(
            [str(executable.resolve()), "--cores"],
            input=data,
            text=True,
            stdout=subprocess.PIPE,
            check=True,
        )
        return result.stdout.splitlines()

    table = certificate(nine_cases(collect(args.nine)), ten_cases(collect(args.ten)))
    if args.write:
        args.write.write_bytes(table.encode("ascii"))
    else:
        expected = (
            Path(__file__).resolve().parents[1] / "certificates" / "second-cores.tsv"
        )
        require(expected.read_bytes() == table.encode("ascii"), "certificate mismatch")


if __name__ == "__main__":
    main()

"""Independent finite checks of the board formulas using raw integral chains.

Run with Python 3.8 or later. There are no external dependencies or data files.
"""
from collections import Counter
from functools import lru_cache
from itertools import combinations, combinations_with_replacement
from math import prod


def bits(mask):
    while mask:
        x = mask & -mask
        yield x
        mask -= x


def matchings(edges):
    ends = [(1 << x) | (1 << y) for x, y in edges]
    levels = [[]]

    def visit(start, used, face, q):
        if q == len(levels):
            levels.append([])
        levels[q].append(face)
        for i in range(start, len(ends)):
            if not (used & ends[i]):
                visit(i + 1, used | ends[i], face | (1 << i), q + 1)

    visit(0, 0, 0, 0)
    return levels


def boundary(face):
    return {face ^ x: (-1 if j % 2 else 1) for j, x in enumerate(bits(face))}


def add(a, u, b, v):
    out = {k: a * z for k, z in u.items()} if a else {}
    if b:
        for k, z in v.items():
            w = out.get(k, 0) + b * z
            if w:
                out[k] = w
            else:
                out.pop(k, None)
    return out


def echelon(columns):
    """Unimodular column elimination. A unit minor certifies saturated image."""
    pivots = {}
    for col in columns:
        while col:
            r = max(col)
            if r not in pivots:
                pivots[r] = col
                break
            p = pivots[r]
            q, rem = divmod(col[r], p[r])
            col = add(1, col, -q, p)
            if rem:
                # Swap, then keep reducing at this row by the Euclidean algorithm.
                pivots[r], col = col, p
    return len(pivots), prod(abs(col[r]) for r, col in pivots.items())


def homology(edges):
    levels = matchings(edges)
    ranks = [0]
    for faces in levels[1:]:
        r, minor = echelon(boundary(face) for face in faces)
        assert minor == 1, (edges, r, minor)
        ranks.append(r)
    ranks.append(0)
    return +Counter({q - 1: len(level) - ranks[q] - ranks[q + 1]
                     for q, level in enumerate(levels)})


def k7():
    # In the connected 1-skeleton, a spanning tree identifies the cycle
    # lattice with all integer vectors on the 85 non-tree edges.
    levels = matchings(list(combinations(range(7), 2)))
    parent = {v: v for v in levels[1]}

    def root(v):
        while v != parent[v]:
            v = parent[v]
        return v

    non_tree = set()
    for f in levels[2]:
        a, b = (root(v) for v in bits(f))
        if a == b:
            non_tree.add(f)
        else:
            parent[a] = b
    assert len(non_tree) == 85
    rows = ({f: a for f, a in boundary(t).items() if f in non_tree} for t in levels[3])
    assert echelon(rows) == (85, 3)


def graph(n, board):
    # n = 0 means that the board is tested alone.
    edges = [(3 * c + r, 3 * c + r + 1) for c in range(n) for r in range(2)]
    edges += [(3 * c + r, 3 * c + r + 3) for c in range(n - 1) for r in range(3)]
    base = max(n - 1, 0) * 3
    edges += [(base + r, base + 3 + j) for j, mask in enumerate(board)
              for r in range(3) if mask & (1 << r)]
    return edges


def phi(a, b):
    return max(0, max(len(a) - 1, 0) * max(len(b) - 1, 0) - len(a & b))


@lru_cache(None)
def rho(board):
    if len(board) <= 4:
        return int(board == (7,) * 4)
    rows = [{j for j, m in enumerate(board) if m & r} for r in (1, 2, 4)]
    choices = {r for r in range(3) if 1 << r in board}
    if not choices:
        choices = {r for r in range(3) if len(rows[r]) == max(map(len, rows))}
    answers = set()
    for r in choices:
        a, b = [rows[i] for i in range(3) if i != r]
        answers.add(sum(phi(a - {j}, b - {j}) for j in rows[r]) - phi(a, b))
    assert len(answers) == 1
    return answers.pop()


def prediction(n, board):
    # Rook counts by used row set via a column recurrence.
    ways = Counter({0: 1})
    for col in board:
        old = ways.copy()
        for s, count in old.items():
            for t in bits(col & ~s):
                ways[s | t] += count

    def chi(labels):
        return sum((-1) ** (i + bin(s).count('1')) * count
                   for i, masks in enumerate(labels) for mask in masks
                   for s, count in ways.items() if not (s & mask))

    support = sum(r for r in (1, 2, 4) if ways[r])
    pair = any(ways[s] for s in (3, 5, 6))
    iso = sum(1 for i, m in enumerate(board) if m & 2
              and all(j == i or not (u & 5) for j, u in enumerate(board)))
    out = Counter()

    def three_levels(labels, h1, h3):
        out[n - 1] += h1
        out[n] += chi(labels) + h1 + h3
        out[n + 1] += h3

    k = n - 1
    p = (2 * k + 1) // 3
    s = (2 * k + 2) // 3
    ell = int(k % 3 == 1)
    a = ([2 * ell] + [0] * p, [3, 6] * (p + 1) + [5] * s, [7] * p)
    retained = s + 1 if not pair else int(
        support in (3, 6) or (support == 5 and k % 3 == 2))
    three_levels(a, retained + (iso if k % 3 == 0 else 0), (p + 1 - ell) * rho(board))
    if n >= 3:
        for r in (1, 4):
            copies = 1 if n == 3 else 3
            out[n - 1] += copies * int(ways[r] == 0)
            out[n] += copies * max(0, ways[r] - 1)
    if n == 4:
        for r in (1, 4):
            three_levels(([0], [r, 7 - r], [7]), 0, rho(tuple(sorted(board + (r,)))))
    assert min(out.values()) >= 0
    return +out


def check_links():
    old = ['47', '89', '12', '56']
    links = {'14': '89 56', '23': '47 89 56 14', '25': '47 89 14',
             '36': '47 89 12 14 25', '45': '89 12 23 36', '58': '47 12 14 23 36',
             '69': '47 12 14 23 25 45 58', '78': '12 56 14 23 25 36 45 69'}
    for e, expected in links.items():
        vertices = [f for f in old if set(f).isdisjoint(e)]
        assert vertices == expected.split()
        reached = {vertices[0]}
        for _ in vertices:
            reached |= {f for f in vertices if any(set(f).isdisjoint(g) for g in reached)}
        assert reached == set(vertices)
        old.append(e)
    assert len(old) == 12


def main():
    k7()
    check_links()
    print('K7 torsion and all eight links verified.', flush=True)
    boards = grids = 0
    for size in range(8):
        for board in combinations_with_replacement(range(1, 8), size):
            assert homology(graph(0, board))[2] == rho(board), board
            boards += 1
            if size <= 5 or len(set(board)) == 1:
                for n in range(1, 5):
                    actual = homology(graph(n, board))
                    expected = prediction(n, board)
                    assert actual == expected, (n, board, actual, expected)
                    grids += 1
        print('Through', size, 'columns:', boards, 'boards,', grids, 'augmented grids.', flush=True)


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError("Run without optimization to enable checks")
    main()

"""Integral based complexes for the independent grid computations.

A chain complex is a list of (degree, mask, boundary) triples. Every boundary
is a sparse dictionary mapping a basis index to its integer coefficient.
Only equality of masks permits a pivot in the labelled reduction.
"""

from collections import Counter


def check(C):
    """Check the grading, mask inclusions, and the integral identity d² = 0."""
    for i, (q, mask, boundary) in enumerate(C):
        square = Counter()
        for j, coefficient in boundary.items():
            degree, face_mask, face_boundary = C[j]
            assert degree == q - 1 and not face_mask & ~mask
            for k, value in face_boundary.items():
                square[k] += coefficient * value
        assert not any(square.values()), (i, square)


def reduce(C):
    """Quotient by pairs with differential coefficient ±1 and identical masks.

    If d(i) = w*j + u, eliminate i and substitute j = -w*u. A matching
    sign is essential. Rows index the live columns containing a given cell.
    """
    degrees = [q for q, _, _ in C]
    masks = [s for _, s, _ in C]
    columns = [dict(d) for _, _, d in C]
    rows = [set() for _ in C]
    pivots = []
    for i, col in enumerate(columns):
        for j, coefficient in col.items():
            rows[j].add(i)
            if masks[i] == masks[j] and abs(coefficient) == 1:
                pivots.append((i, j))
    while pivots:
        i, j = pivots.pop()
        if columns[i] is None or columns[j] is None or abs(columns[i].get(j, 0)) != 1:
            continue
        sign = columns[i].pop(j)
        rows[j].remove(i)
        for a in sorted(rows[j]):
            col = columns[a]
            multiple = col.pop(j) * sign
            for k, v in columns[i].items():
                new = col.get(k, 0) - multiple * v
                if not new:
                    rows[k].remove(a)
                    del col[k]
                else:
                    rows[k].add(a)
                    col[k] = new
                    if masks[a] == masks[k] and abs(new) == 1:
                        pivots.append((a, k))
        for k in columns[i]:
            rows[k].remove(i)
        for k in columns[j]:
            rows[k].remove(j)
        for a in rows[i]:
            del columns[a][i]
        rows[i] = rows[j] = columns[i] = columns[j] = None
    keep = [i for i, col in enumerate(columns) if col is not None]
    index = {j: i for i, j in enumerate(keep)}
    return [
        (degrees[i], masks[i], {index[k]: v for k, v in columns[i].items()})
        for i in keep
    ]


def ins(C, edge):
    """Insert a single edge, oriented after the older matching."""
    result = list(C)
    added = {}
    for i, (_, mask, _) in enumerate(C):
        if not edge & mask:
            added[i] = len(added) + len(C)
    for i in added:
        degree, mask, d = C[i]
        boundary = {added[j]: value for j, value in d.items()}
        boundary[i] = (-1) ** degree
        result.append((degree + 1, mask | edge, boundary))
    return result


def prep(C, remain):
    """Forget all labels except the selected bits."""
    return [(q, mask & remain, d) for q, mask, d in C]


def restr(C, upper, lower=-1):
    """Unlabelled absolute restriction or quotient of nested restrictions."""
    assert lower == -1 or not lower & ~upper
    keep = [
        i
        for i, (_, mask, _) in enumerate(C)
        if not mask & ~upper and (lower == -1 or mask & ~lower)
    ]
    index = {j: i for i, j in enumerate(keep)}
    return [
        (C[i][0], 0, {index[j]: a for j, a in C[i][2].items() if j in index})
        for i in keep
    ]


def hom(C, upper=7, lower=-1):
    """Return free ranks only after exhausting all integral boundary entries."""
    residual = reduce(restr(C, upper, lower))
    if any(d for _, _, d in residual):
        examples = [d for _, _, d in residual if d][:6]
        raise AssertionError(
            ("Nonunit residual block", len(residual), upper, lower, examples)
        )
    return Counter(q for q, _, _ in residual)


def column(C, n, order=0):
    """Append column n directly as graph edges.

    Old rows have bits 1,2,4 and new rows have bits 8,16,32. The only
    possible edges are the two new verticals and three row horizontals.
    An old endpoint can be forgotten immediately after its horizontal.
    """
    edges = [[8 | 16, 16 | 32], [1 | 8, 2 | 16, 4 | 32] if n > 1 else []]
    if order:
        edges = [group[::-1] for group in edges[::-1]]
    for edge in sum(edges, []):
        C = reduce(prep(ins(C, edge), 63 ^ (edge & 7)))
    C = [(q, s >> 3, d) for q, s, d in C]
    check(C)
    return C


def raw(n):
    """Enumerate the entire matching basis without intermediate cancellations."""
    C = [(0, 0, {})]
    for j in range(n):
        for edge in [24, 48] + ([9, 18, 36] if j else []):
            C = ins(C, edge)
        C = [(q, s >> 3, d) for q, s, d in C]
    return C

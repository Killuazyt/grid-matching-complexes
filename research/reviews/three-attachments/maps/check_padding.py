"""Check both chain maps of the integral module proof on finite prefixes.

The test includes intermediate indices that are absent from the original
transition paths. It compares actual indices to the companion state builders.
"""
from collections import Counter
from argparse import ArgumentParser
from check_images import State, minus, family
from check_targets import model


def build(kind, residue, m):
    lo = int(residue == 1)
    n = lo + m
    if kind == 'C':
        k = (residue or 3) + 3*m
        return model('C', k)
    out = State(kind, 1)
    start = 0 if kind == 'A' else lo
    for i in range(start, n+1):
        out.add(0, f'v{i}', 2 if i < lo else 0)
    for i in range(1, n+1):
        a = minus(f'v{i}', f'v{i-1}' if i > start else {})
        g = {f'v{i-1}': 1} if i > start else {}
        out.add(1, f'a{i}', 3 if kind == 'A' else 1, a)
        out.add(1, f'b{i}', 5 if kind == 'A' else 2, f'v{i}')
        out.add(1, f'g{i}', 6 if kind == 'A' else (4 if g else 5), g)
        out.add(2, f'r{i}', 7, {f'a{i}': 1, f'b{i}': -1, f'g{i}': 1})
    if residue == 2:
        out.add(1, 'b0', 5 if kind == 'A' else 2, 'v0')
    if kind == 'A':
        out.add(1, 'm', 3, f'v{n}')
        out.add(1, 'n', 6, f'v{n}')
    else:
        if not lo:
            out.add(1, 'a0', 1, 'v0')
        out.add(1, f'g{n+1}', 4, f'v{n}')
        out.add(1, 'L', 6, f'v{lo}')
        out.add(1, 'R', 3, f'v{n}')
        out.add(2, 'rL', 7, minus(f'a{lo}', 'L'))
        out.add(2, 'rR', 7, minus(f'g{n+1}', 'R'))
    if m % 2 == int(residue == 2):
        k = 3*(m//2)+residue
        assert out.cells == family(kind, k).cells, (kind, residue, m, k)
    return out


def maps(kind, residue, m, source):
    lo = int(residue == 1)
    n = lo + m
    names = [name for level in source.cells for name in level]
    u = {name: {name: 1} for name in names}
    v = {name: {name: 1} for name in names}
    for name in names:
        if name[1:].isdigit():
            index = int(name[1:]) + (3 if kind == 'C' else 1)
            u[name] = {f'{name[0]}{index}': 1}
    if kind == 'C':
        u['sink'] = {'sink': 1, 'p1': 1, 'p2': 1, 'p3': 1}
    elif kind == 'A':
        v['m'] = {'m': 1, f'a{n+1}': -1}
        v['n'] = {f'g{n+1}': 1}
    else:
        u[f'a{lo}'] = {f'a{lo}': 1, f'a{lo+1}': 1}
        u['L'] = {'L': 1, f'b{lo+1}': 1, f'g{lo+1}': -1}
        u['rL'] = {'rL': 1, f'r{lo+1}': 1}
        if lo:
            u['g1'] = {'g2': 1, 'a1': -1}
        v['R'] = {f'b{n+1}': 1, f'a{n+1}': -1}
        v['rR'] = {f'r{n+1}': 1}
    return u, v


def apply(mapping, vector):
    out = Counter()
    for key, val in vector.items():
        for other, coeff in mapping[key].items():
            out[other] += coeff*val
    return {key: val for key, val in out.items() if val}


def check(kind, residue, through):
    count = 0
    source = build(kind, residue, 0)
    uv = maps(kind, residue, 0, source)
    previous_counts = None
    for m in range(through+1):
        target = build(kind, residue, m+1)
        nxt = maps(kind, residue, m+1, target)
        counts0 = Counter((j, mask) for j, cells in enumerate(source.cells)
                          for mask, _ in cells.values())
        counts1 = Counter((j, mask) for j, cells in enumerate(target.cells)
                          for mask, _ in cells.values())
        if previous_counts is not None:
            all_keys = set(previous_counts) | set(counts0) | set(counts1)
            assert all(counts1[k]-counts0[k] == counts0[k]-previous_counts[k]
                       for k in all_keys)
        previous_counts = counts0
        for j, cells in enumerate(source.cells):
            dest = target.cells[j]
            bd = {name: col for name, (mask, col) in dest.items()}
            achieved = set()
            right_pivots = Counter(y for x in cells for y in uv[1][x])
            for z, (mask, dz) in cells.items():
                for f in uv:
                    image = f[z]
                    assert all(y in dest and dest[y][0] | mask == mask
                               for y in image), (kind, residue, m, z, image)
                    assert apply(bd, image) == apply(f, dz), (
                        kind, residue, m, z, image, f)
                    if len(image) == 1:
                        ((y, coeff),) = image.items()
                        if coeff == 1 and dest[y][0] == mask:
                            achieved.add(y)
                assert apply(nxt[0], uv[1][z]) == apply(nxt[1], uv[0][z]), (
                    kind, residue, m, z)
                assert any(abs(coeff) == 1 and right_pivots[y] == 1
                           for y, coeff in uv[1][z].items())
                count += 1
            if m >= 1:
                assert achieved == set(dest), (
                    kind, residue, m, j, set(dest)-achieved)
        source, uv = target, nxt
    return count


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError("Run without optimization to enable checks")
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('--through', type=int, default=50)
    arg = parser.parse_args()
    total = sum(check(kind, residue, arg.through) for kind in 'ABC'
                for residue in range(3))
    print(f'Nine families through segment {arg.through}, '
          f'{total} old generators. Chain, mask, commutation, pivot, '
          'coverage and affine count checks passed.')

"""Lift the two published mod-two calculations to signed Morse matrices.

Run with the path to the compiled check_three_prior.cpp binary as sole argument.
The expected digests belong to SCOPE-20261018-c4be8d96c6fd. That record
contains the binary matrices only. We construct the integers from the
grid, then reduce modulo two and check the exact serialization.
"""
from hashlib import sha256
from pathlib import Path
from subprocess import check_output
from sys import argv

BINARY = {
    'ascending':  '82663163495ffa968da35680e19ba31f35a279c4e786506ad2b0dc0556d2369b',
    'descending': '3db9c6720dc73ef182e15c0a7f622bf1658700b83f53a028afcf62a1b3eada48',
}


# Ascending original edge indices orient the simplices in both orders.
# The full integer digest uses a decimal source mask, single spaces, all
# decimal entries in increasing target-mask order and one LF per line.
INTEGRAL = {
    'ascending':  '5fe85ca9a46a76034fbbb1c9887026eb830c8532c51cfc4070671fb5f73ebc46',
    'descending': '05921029c0c5f473bb5509863e3ed2674d7eb20dbce1cdf5d6a754baa63f0f60',
}


def verify_face(f, k):
    edges = [(u, v) for u in range(30) for v in (u+10, u+1)
             if v < 30 and v//10 - u//10 + abs(v % 10 - u % 10) == 1]
    assert len(edges) == 47 and 0 <= f < 1 << len(edges)
    subset = [e for i, e in enumerate(edges) if f & (1 << i)]
    assert len(subset) == k and len({v for e in subset for v in e}) == 2*k


def parse(output):
    first, targets, *lines = output.splitlines()
    assert first == 'faces 47177097'
    label, *nums = targets.split()
    assert label == 'targets'
    faces = list(map(int, nums))
    assert faces == sorted(set(faces))
    for f in faces:
        verify_face(f, 10)
    columns = []
    binary = []
    integral = []
    last = -1
    for line in lines:
        key, *entries = line.split()
        verify_face(int(key), 11)
        assert int(key) > last
        last = int(key)
        v = {}
        for entry in entries:
            i, x = map(int, entry.split(':'))
            assert 0 <= i < len(faces) and x and i not in v
            v[i] = x
        columns.append(v)
        values = [v.get(i, 0) for i in range(len(faces))]
        integral.append(key + ' ' + ' '.join(map(str, values)) + '\n')
        row = ''.join(str(x % 2) for x in values)
        binary.append(key + ' ' + row + '\n')
    return len(faces), columns, ''.join(binary).encode('ascii'), ''.join(integral).encode('ascii')


def eliminate(columns):
    """Find a unimodular minor and verify that the residual block is zero."""
    ncols = len(columns)
    while any(columns):
        candidates = ((len(v), j, i) for j, v in enumerate(columns)
                      for i, x in v.items() if abs(x) == 1)
        choice = min(candidates, default=None)
        if choice is None:
            raise ValueError('Unresolved nonzero integral block')
        _, j, i = choice
        pivot = columns.pop(j)
        for v in columns:
            if i not in v:
                continue
            coeff = v[i] * pivot[i]
            for row, z in pivot.items():
                v[row] = v.get(row, 0) - coeff * z
                if not v[row]:
                    del v[row]
            assert i not in v
        # Now the pivot row has no other nonzeros. Integer row operations
        # clear the rest of the pivot column without changing other columns.
    return ncols - len(columns)


def check_minor(columns):
    """A second check on the descending matrix, using a specified minor."""
    assert [i+1 for i, v in enumerate(columns) if not v] == [4, 19]
    indexes = [64,89,91,111,83,82,84,92,85,95,96,97,98,103,
               116,124,125,139,140,152,153,154,160,164,256,257,288,262]
    a = [[v.get(j-1, 0) for j in indexes] for v in columns if v]
    assert len(a) == len(set(indexes)) == len(indexes) == 28
    # Fraction-free elimination, with an exact check on each division.
    sign = prev = 1
    for k in range(len(a)-1):
        t = next(i for i in range(k, len(a)) if a[i][k])
        if t != k:
            a[t], a[k] = a[k], a[t]
            sign *= -1
        for i in range(k+1, len(a)):
            for j in range(k+1, len(a)):
                value = a[k][k]*a[i][j] - a[i][k]*a[k][j]
                a[i][j], r = divmod(value, prev)
                assert not r
            a[i][k] = 0
        prev = a[k][k]
    assert sign * a[-1][-1] == -1
    print('Descending certificate: zero rows 4 and 19, 28 by 28 minor -1')


def run(binary):
    for order, digest in BINARY.items():
        data = check_output([str(Path(binary).resolve()), order], text=True)
        n, columns, binary_data, signed_data = parse(data)
        assert sha256(signed_data).hexdigest() == INTEGRAL[order]
        assert sha256(binary_data).hexdigest() == digest
        m = len(columns)
        peak = max(abs(x) for v in columns for x in v.values())
        if order == 'descending':
            check_minor(columns)
        rank = eliminate(columns)
        assert n - rank == 273 and m - rank == 2
        print(order, 'matrix over Z', m, 'by', n, 'max abs', peak,
              'unit pivots', rank, 'zero residual, binary and integral digests OK')
        print('Reduced integral ranks in degrees 9 and 10:', n-rank, m-rank)


if __name__ == '__main__':
    if not __debug__ or len(argv) != 2:
        raise SystemExit('Run with assertions enabled and one executable path')
    run(argv[1])

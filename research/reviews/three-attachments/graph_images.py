#!/usr/bin/env python3
"""Compute the old image and the target using the grid and arbitrary new columns of contacts.

An exterior pattern is a sequence of three-bit masks, one per outside
vertex. The outside vertices form an independent set. The input graph
has no named terminal states. All coefficients are integers. An incomplete
unit-pivot elimination stops the test instead of reporting a rank.
"""
import argparse
from collections import Counter, defaultdict
from functools import lru_cache
from itertools import combinations_with_replacement, permutations, product
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "three-finite"))
from arrow.check_rows import coefficients, eliminate, successor, unpack  # noqa: E402
from verify import rational  # noqa: E402


def labels(masks):
    """The support mask and whether there are two disjoint contact edges."""
    rows = 0
    for mask in masks:
        rows |= mask
    pair = sum(bool(m) for m in masks) >= 2 and (rows & (rows - 1)) != 0
    return rows, pair


@lru_cache(None)
def exterior(masks):
    """Each nonzero entry chooses one row at this external vertex."""
    pos = [[0] + [r for r in (1, 2, 4) if mask & r] for mask in masks]
    result = []
    for seq in product(*pos):
        chosen = tuple((i, row) for i, row in enumerate(seq) if row)
        if len({row for _, row in chosen}) != len(chosen):
            continue
        faces = [(chosen[:i]+chosen[i+1:], (-1)**i) for i in range(len(chosen))]
        result.append((chosen, sum(seq), faces))
    return result


@lru_cache(None)
def old(shape):
    G = unpack(shape)
    cells = Counter()
    cols = defaultdict(dict)
    for z, (q, _, col) in G.items():
        cells[q] += 1
        cols[q][z] = col.copy()
    return G, cells, Counter({q:len(eliminate(C)) for q,C in cols.items()})


@lru_cache(None)
def calculate(shape, masks):
    """Old cycles minus those landing in the enlarged boundary image."""
    G, grid, before = old(shape)
    cells, all_matrices, relative = Counter(), defaultdict(dict), defaultdict(dict)
    for face, support, faces in exterior(masks):
        for z, (q, label, col) in G.items():
            if support & label:
                continue
            k = q + len(face)
            cells[k] += 1
            # Orient the exterior simplex before the grid.
            ds = {(face,x): (-1)**len(face)*a for x,a in col.items()}
            ds.update({(f,z): a for f,a in faces})
            all_matrices[k][face,z] = ds
            if face:
                relative[k][face,z] = {e:b for e,b in ds.items() if e[0]}
    ranks = Counter({k:len(eliminate(D)) for k,D in all_matrices.items()})
    quo = Counter({k:len(eliminate(D)) for k,D in relative.items()})
    beta = {q: cells[q]-ranks[q]-ranks[q+1] for q in cells}
    image = {q: grid[q]-before[q]-ranks[q+1]+quo[q+1] for q in grid}
    if any(t < 0 for t in beta.values()) or any(
            a < 0 or a > min(beta[q], grid[q]-before[q]-before[q+1])
            for q,a in image.items()):
        raise ArithmeticError((shape, masks, beta, image))
    return tuple((q,a) for q,a in image.items() if a), tuple((q,a) for q,a in beta.items() if a)


def expected(N):
    """Check the predicted series including the one-neighbor exceptions."""
    predicted = coefficients(N)
    powers = {j:(d,b) for j,d,b in rational(N)}
    out = defaultdict(int)
    for n in range(1,N+1):
        for j,(d,b) in powers.items():
            q = n+j
            out[n,(0,False),q] = b[n]
            for rows in (1,2,3,4,5,6,7):
                ordinary = predicted.get((n,rows,q),0)
                out[n,(rows,True),q] = ordinary
                if rows in (1,2,4):
                    out[n,(rows,False),q] = ordinary
                    continue
                correction = 0
                for k in range(n):
                    a = 1 + (2*k+2)//3
                    prior = int(rows in (3,6)) + int(rows==5 and k%3==2)
                    correction += (a-prior) * d[n-k-1]
                out[n,(rows,False),q] = ordinary + correction
    return out


def run(N, length):
    tests = list(combinations_with_replacement(range(8), length))
    described = sum(len(set(permutations(p))) for p in tests)
    assert described == 8**length
    want = expected(N)
    pieces = Counter({(((0,0,()),), 0): 1})
    for n in range(1, N+1):
        next_pieces = Counter()
        for (shape,shift), count in pieces.items():
            for new,extra in successor(shape, n == 1):
                next_pieces[new,shift+extra] += count
        pieces = next_pieces
        targets = set()
        for masks in tests:
            im, betti = Counter(), Counter()
            for (shape,shift),count in pieces.items():
                a,b = calculate(shape, masks)
                for k,m in a:
                    im[k+shift] += count*m
                for k,m in b:
                    betti[k+shift] += count*m
            ref = {q:want[n, labels(masks), q] for q in range(1,2*n+1)
                   if want[n, labels(masks), q]}
            if im != ref:
                raise ArithmeticError((n,masks,im,ref))
            targets.add(tuple(sorted(betti.items())))
            if n in (10,11,12) and masks in ((0,)*(length-2)+(1,4),
                                              (0,)*(length-2)+(3,4)):
                print(" n",n,"pattern",masks,"image",dict(sorted(im.items())),
                      "target",dict(sorted(betti.items())),flush=True)
        print(f"n={n:2d}  integral tests={len(tests)}  distinct targets={len(targets)}", flush=True)
    print(f"All {N*len(tests)} integral tests passed. Covers {N*described} labelled cases.")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Checks must be enabled")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--through", type=int, default=12)
    parser.add_argument("--vertices", type=int, choices=range(2,6), default=3)
    opt = parser.parse_args()
    run(opt.through,opt.vertices)

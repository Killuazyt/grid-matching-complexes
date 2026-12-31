"""Recompute horizontal, vertical and full identities for all lengths.

The six frozen programs only supply the candidate matrices. All operations
below on the read-out coefficients use uncompressed, direct sums and products
of the independent automata of verify_words.py.
"""
from collections import Counter, namedtuple
from functools import lru_cache

from reader_common import insist
from verify_words import (EMPTY, check, counts, length_filter, marks, plus, prod,
                          read, same, scale)
import states
import horizontal
import vertical
from blocks import Audit

Frame = namedtuple("Frame", "large small F G L")
stats = Counter()


def capture(family, r):
    frames = {}
    original = check.check_retraction
    impl = horizontal.check_retraction

    def receive(a, big, little, f, g, h, name):
        frames[name] = Frame(big, little, f, g, h)
        original(a, big, little, f, g, h, name)

    check.check_retraction = horizontal.check_retraction = receive
    try:
        check.proof(family, r)
    finally:
        check.check_retraction, horizontal.check_retraction = original, impl
    insist(set(frames) == {"horizontal", "full"}, "missing output stages")
    return frames


def condition(family, r):
    if family == "C":
        return length_filter(2, 3, (r+1) % 3)
    return length_filter(2 if r == 0 else 3)


def read_blocks(mat):
    return {ij: read(w) for ij, w in mat.items()}


def support(model, degree=None, label=None):
    result = {}
    for t, levels in model.mask.items():
        if degree is None or model.degree[t] == degree:
            for m, x in levels.items():
                if label is None or m == label:
                    result[t, t] = plus(result.get((t, t), EMPTY), read(x))
    return result


def add(*terms):
    total = {}
    for term in terms:
        for key, a in term.items():
            total[key] = plus(total.get(key, EMPTY), a)
    return total


@lru_cache(4096)
def compose(a, b):
    return prod(a, b, False)


def times(A, B):
    terms = {}
    for (i, j), a in A.items():
        for (k, ell), b in B.items():
            if j == k:
                terms[i, ell] = plus(terms.get((i, ell), EMPTY), compose(a, b))
    return terms


@lru_cache(4096)
def compare(a, b, guard):
    # The order of factors in the pointwise product is immaterial.
    same(prod(guard, a, True), prod(guard, b, True), "block identity")


def test(a, b, guard, name):
    stats["block_tests"] += 1
    try:
        compare(a, b, guard)
    except AssertionError as err:
        raise AssertionError(name) from err


def equal(lhs, rhs, guard, name):
    stats["matrix_identities"] += 1
    for key in lhs.keys() | rhs.keys():
        test(lhs.get(key, EMPTY), rhs.get(key, EMPTY), guard, (name, key))


def typed(mat, target, source, shift, guard, name, filtered=True):
    left, right = support(target), support(source)
    for (i, j), w in mat.items():
        stats["map_blocks"] += 1
        insist(i in target.degree and j in source.degree, name, i, j)
        if target.degree[i] - source.degree[j] != shift:
            test(w, EMPTY, guard, (name, "degree", i, j))
        test(compose(left.get((i, i), EMPTY), w), w, guard, (name, "target", i, j))
        test(compose(w, right.get((j, j), EMPTY)), w, guard, (name, "source", i, j))
        if filtered:
            for out, a in target.mask[i].items():
                for inp, b in source.mask[j].items():
                    if (out | inp) != inp:
                        test(compose(compose(read(a), w), read(b)), EMPTY, guard,
                             (name, "filtration", i, j, out, inp))


def verify(frame, guard, filtered=True):
    X, Z, F, G, L = frame
    d, e, s, p, h = map(read_blocks, (X.d, Z.d, F, G, L))
    typed(d, X, X, -1, guard, "d", filtered)
    typed(e, Z, Z, -1, guard, "e", filtered)
    typed(s, X, Z, 0, guard, "F", filtered)
    typed(p, Z, X, 0, guard, "G", filtered)
    typed(h, X, X, 1, guard, "L", filtered)
    equal(times(d, d), {}, guard, "d squared")
    equal(times(e, e), {}, guard, "e squared")
    equal(times(d, s), times(s, e), guard, "dF")
    equal(times(p, d), times(e, p), guard, "dG")
    equal(times(p, s), support(Z), guard, "GF")
    equal(add(times(s, p), times(h, d), times(d, h)), support(X), guard, "FG+dL+Ld")
    equal(times(h, s), {}, guard, "LF")
    equal(times(p, h), {}, guard, "GL")
    equal(times(h, h), {}, guard, "LL")
    stats["retractions"] += 1


def width(output, family, r, guard):
    # A full-label filling is sufficient. It need not preserve each mask.
    insist(all(q in (1, 2, 3) for q in output.degree.values()), "wrong range")
    equal(support(output, 3), support(output, 3, 7), guard, "top labels")
    if family == "C":
        equal(support(output, 3), {}, guard, "path width")
    full = states.models(family, r)[2]
    h = read_blocks(states.homotopy(family, (r+1) % 3, full, 7))
    low = support(output, 1)
    lift = times(h, low)
    typed(lift, output, output, 1, guard, "bottom filling", False)
    equal(times(read_blocks(output.d), lift), low, guard, "bottom surjection")


def terminal(model, family, r, guard):
    expected = {}
    if family != "C":
        # r=0 omits the first coordinate, r=1 omits the last, r=2 has all.
        if r == 2:
            w = marks("ID")
        else:
            w = plus(marks("ID"), scale(marks("FIRST" if r == 0 else "LAST"), -1))
        expected["v", "v"] = w
    equal(support(model, label=0), expected, guard, "ordinary homology basis")
    equal(support(model, 1, 0), expected, guard, "ordinary homology grading")


def vertical_isomorphism(family, r, guard):
    # Check both directions of M directly. For this stage there is no
    # homotopy term. In particular FG must already be the identity.
    _, z, y = states.models(family, r)
    audit = (Audit("independent", 2, 3, (r+1) % 3) if family == "C"
             else Audit("independent", 2 if r == 0 else 3))
    w, b, m, inv = vertical.vertical(audit, family, r, z, y)
    verify(Frame(w, b, m, inv, {}), guard)
    stats["vertical_isomorphisms"] += 1


def run(family, r):
    guard = condition(family, r)
    frames = capture(family, r)
    for frame in frames.values():
        verify(frame, guard)
    terminal(frames["horizontal"].small, family, r, guard)
    width(frames["full"].small, family, r, guard)
    vertical_isomorphism(family, r, guard)


if __name__ == "__main__":
    for family in "ABC":
        for residue in range(3):
            run(family, residue)
    print(dict(sorted(stats.items())))
    print(dict(sorted(counts.items())))

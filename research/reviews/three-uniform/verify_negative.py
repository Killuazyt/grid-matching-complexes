"""Negative controls. Mutate copies or wrappers in memory, never source files."""
from copy import copy
from unittest.mock import patch

from reader_common import insist
from verify_retractions import capture, condition, verify
from verify_models import describe, raw
from verify_words import words, check
from blocks import Audit, Blocks
import horizontal

rejected = 0


def expect(name, kind, text, test):
    global rejected
    try:
        test()
    except kind as err:
        insist(text in str(err), "unexpected reason for rejection", name, str(err))
        print("rejected", name, "via", text)
        rejected += 1
    else:
        raise AssertionError(("missed negative control", name))


def frozen(frame):
    check.check_retraction(Audit("mutant", 2), *frame, "mutant")


def cone(t):
    return isinstance(t, tuple) and len(t) == 2 and isinstance(t[1], tuple)


def change_vertical_sign(matrix):
    return Blocks(((i, j), -w if cone(i) and cone(j) else w)
                  for (i, j), w in matrix.items())


def main():
    frame = capture("A", 0)["full"]
    guard = condition("A", 0)
    verify(frame, guard)

    # This ordinary change of basis is allowed as unlabelled algebra. It
    # interchanges incomparable labels and must be rejected by a filtered test.
    swap = {("y", 3): ("y", 6), ("y", 6): ("y", 3)}
    f = Blocks(((i, swap.get(j, j)), x) for (i, j), x in frame.F.items())
    g = Blocks(((swap.get(i, i), j), x) for (i, j), x in frame.G.items())
    wrong = frame._replace(F=f, G=g)
    verify(wrong, guard, filtered=False)
    print("accepted swapped extras when forgetting the filtration")
    expect("swapped extras, frozen", ArithmeticError, "labels", lambda: frozen(wrong))
    expect("swapped extras, independent", AssertionError, "filtration",
           lambda: verify(wrong, guard))

    # A_54 has p=36, so the following defect is invisible at every other N.
    exact38 = words.lengths(38) - words.lengths(39)
    f = Blocks(frame.F)
    key = ((0, "g"), "v")
    insist(f[key].entry(38, 0, 1) == 1)
    f[key] = f[key] + f[key].hadamard(exact38)
    wrong = frame._replace(F=f)
    expect("N=38 only, frozen", ArithmeticError, "nonzero series", lambda: frozen(wrong))
    expect("N=38 only, independent", AssertionError, "dF", lambda: verify(wrong, guard))

    wrong = frame._replace(L=change_vertical_sign(frame.L))
    expect("wrong homotopy sign, frozen", ArithmeticError, "FG+dL+Ld", lambda: frozen(wrong))
    expect("wrong homotopy sign, independent", AssertionError, "FG+dL+Ld",
           lambda: verify(wrong, guard))

    large = copy(frame.large)
    large.d = change_vertical_sign(large.d)
    wrong = frame._replace(large=large)
    expect("wrong cone boundary, frozen", ArithmeticError, "d^2",
           lambda: Audit("mutant", 2).complex(large, "raw"))
    expect("wrong cone boundary, independent", AssertionError, "d squared",
           lambda: verify(wrong, guard))
    expect("wrong cone boundary, manuscript", AssertionError, "boundary",
           lambda: raw(describe("A", 0, "input"), True).compare(large, guard, "raw"))

    # Simultaneously flip the representative and left inverse at the
    # 4-to-1 edge. The leading isomorphism survives, but the path sign fails.
    old_reps = horizontal.representatives

    def edge_sign(fam, r, x, z, H):
        i, b = old_reps(fam, r, x, z, H)
        return ((-1)*i, (-1)*b) if H == 5 else (i, b)
    with patch.object(horizontal, "representatives", edge_sign):
        expect("path H=5 orientation", ArithmeticError, "chain map", lambda: check.proof("C", 0))

    # Replace the old U=6 special filling for residue zero by the ordinary one.
    old_h = horizontal.homotopy

    def ordinary(fam, r, x, U):
        return old_h(fam, 1 if U == 6 else r, x, U)
    with patch.object(horizontal, "homotopy", ordinary):
        expect("B exceptional filling", ArithmeticError, "chain map", lambda: check.proof("B", 0))

    # A word with two row marks cannot be found by the diagnostic search on
    # matrix entries. A genuine full-word check still detects the nonzero term.
    duplicate = words.machine(3, {2}, [(0, 3, 1), (1, 2, 2)])
    expect("spurious duplicate row mark", ArithmeticError, "nonzero series",
           lambda: Audit("mutant", 2).zero(duplicate))
    print("negative checks passed:", rejected)


if __name__ == "__main__":
    main()

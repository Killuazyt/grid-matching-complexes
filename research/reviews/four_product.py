"""Extra independent tests for the odd second-sphere proof.

Run from the repository root with Python 3.10 or later.
Uses the project's certified state reader and column transfer. Checks
disc multiplicities independently by restrict-then-project over F2.
"""

from collections import Counter
from pathlib import Path
import sys

directory = Path(__file__).resolve().parents[2] / "experiments" / "verification"
sys.path.insert(0, str(directory.resolve()))
from check_four_row_even_second import (
    Verification,
    WIDTH,
    POTENTIAL,
    ROOTS,
    D_EXCEPTION,
    extend,
    degree_ranks,
    require,
)
from check_four_row_top_spheres import DISKS
from check_four_row_odd_second_spheres import disc_multiplicity


def reduce_vector(columns, vector):
    while vector:
        p = vector.bit_length() - 1
        if p not in columns:
            break
        vector ^= columns[p]
    return vector


def add_pivot(columns, vector):
    v = reduce_vector(columns, vector)
    if v:
        columns[v.bit_length() - 1] = v


def independently_over_f2(cells, degree, mask):
    # An alternative description. First quotient the proper sublevels
    # by the incoming differentials B. Then impose F b = 0 by row-wise
    # elimination on F, carrying the full boundary vector through.
    high = [g for g in cells if g.size == degree + 1]
    indices = {
        i: j
        for j, (i, g) in enumerate(
            (i, g) for i, g in enumerate(cells) if g.size == degree
        )
    }
    supported = sum(
        (1 << indices[i])
        for i, g in enumerate(cells)
        if i in indices and g.used & mask == mask
    )
    prohibited = sum(
        (1 << indices[i])
        for i, g in enumerate(cells)
        if i in indices and g.used & ~mask
    )
    span = {}
    raw = []
    for g in high:
        v = sum(1 << indices[i] for i, a in g.boundary.items() if a & 1)
        if g.used != 15:
            add_pivot(span, v & supported)
        raw.append(v)
    before = len(span)
    seen = {}
    for v in raw:
        while v & prohibited:
            p = (v & prohibited).bit_length() - 1
            if p in seen:
                v ^= seen[p]
            else:
                seen[p] = v
                break
        else:
            add_pivot(span, v & supported)
    return len(span) - before


def main():
    v = Verification()
    ends = {}
    for i in ROOTS:
        _, residual = v.branches(i, WIDTH[i])
        for (s, j), count in residual.items():
            c = 2 * s - 3 * WIDTH[i] - POTENTIAL[i]
            if j in D_EXCEPTION.values():
                require(j == D_EXCEPTION[i] and count == 1, "disc input")
                v.returns[i] = Counter()
                v.add_disc_return(i)
                j, c = -j, c - 3
            require(ends.setdefault(j, c) == c, "ambiguous offset")
    require(len(ends) == 72, "number of residual types")

    # Preserve multiplicities here, including all repeated Y blocks.
    parts = Counter((s, j) for s, j in v.transitions[97] if j not in ROOTS)
    print("Group 97 nonreturns", dict(parts), flush=True)
    total = {m: Counter() for m in (3, 12, 15)}
    for (shift, j), count in parts.items():
        x = v.states[j]
        for _ in range(3):
            x = extend(x)
        for mask in total:
            for k, b in degree_ranks(x, mask).items():
                total[mask][k + shift] += count * b
    print("Y at age three", total, flush=True)
    require(total[15] == {6: 2, 7: 1360}, "full exceptional ranks")
    require(total[3] == total[12] == {6: 346, 7: 6}, "restricted exceptional ranks")

    tests = 0
    new = Counter()
    for j, c in ends.items():
        target = v.states[j] if j >= 0 else v.extra[-j]
        earlier = {}
        for h in range(5):
            if (3 * h - c - 3) % 2 == 0:
                t = (3 * h - c - 3) // 2
                for i, mask in DISKS.items():
                    got = independently_over_f2(target, t, mask)
                    want = disc_multiplicity(target, t, mask)
                    require(got == want, "disc projection", j, h, mask, got, want)
                    if h == 0:
                        earlier[i] = got
                    if h == 4:
                        got -= earlier[i]
                    require(got >= 0, "new multiplicity")
                    new[h] += got
                    tests += 1
            if h < 4:
                target = extend(target)
    require(new == {0: 14, 1: 82, 2: 28, 3: 52, 4: 8}, "new counts")
    print("Disc projection tests", tests, "new copies", dict(sorted(new.items())))

    for i in DISKS:
        target = v.states[i]
        for h in range(1, 5):
            target = extend(target)
            if h in (2, 4):
                for j, m in DISKS.items():
                    value = independently_over_f2(target, 3 * h // 2, m)
                    require(value == (i == j and h == 4), "disc descendant")
    print("All eight comparisons on descendants verified.")


def control_tests():
    """Check that the two obstructions can actually reject input."""
    from check_four_row_pairs import Cell, check
    from four_row_product import check_product, coefficients

    def must_reject(a, reason):
        for c in a:
            check(c)
        try:
            check_product(a, [[Cell(3, 0, {})]], 8)
        except ArithmeticError as error:
            if error.args == ((reason,),):
                return
            raise
        raise AssertionError("expected failed criterion")

    # dx=dy=t-w, dt=dw=u-v.  The coefficient of u in d^2 x
    # is zero but there are two individual nonzero paths.
    must_reject(
        [
            [
                Cell(i, 0, {} if i == 3 else {2 * i - 8: 1, 2 * i - 7: -1})
                for i in (3, 4, 5)
                for _ in range(2)
            ]
        ],
        "left path",
    )
    # A zero differential on a pair of generators two degrees
    # apart still admits a same-factor attaching obstruction.
    must_reject([[Cell(5, 0, {})], [Cell(3, 0, {})]], "pair coefficients")
    # Conversely, the two contributions here cancel integrally.
    a = [Cell(5, 0, {})]
    b = [Cell(3, 0, {})]
    z = {(0, 0): {0: 1}, (0, 1): {0: -1}}
    c = {(0, 0): {0: 3}, (0, 1): {0: 3}}
    require(coefficients(a, b, z, c) == 1, "signed cancellation")
    print("Control tests verified.")


if __name__ == "__main__":
    control_tests()
    main()

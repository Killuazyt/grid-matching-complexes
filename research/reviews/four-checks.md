# Checking the four-row bounds and splittings

**Internal verification, 31 December 2026.** This documents two
computations with different inputs and organizations, and the
geometric points that connect them to the proofs. There has been
no review by an external human referee.

## What the local certificate proves

The [support argument](../proofs/four-row-support.md) branches at
one of the four seam edges. Rule 1 has no degree shift. Its second
branch is the cofiber of the first branch in the original complex.
For a link with the remote endpoint already occupied the absent
second branch of Rule 0 may be discarded. The extra isolated leaf
of Rule 1 then has no effect on matchings. This is why the universal
estimate over the local branches suffices even before the rest of
the fixed matching is known.

The two integer arrays use different scales. The homology upper bound
uses twice the size, the link estimate three times the size. The
active shifts of one are charged with corresponding opposite signs
in the two tests. At a forest with contractible complex no finite
constraint remains. An edgeless forest instead contributes size zero.
The [first checker](../../experiments/verification/check_four_row_support.py)
searches the small decision trees with the proposed weights as a
budget. The [second checker](four_checker.py) reads the displayed
matrices in the proof. It computes augmented integral homology by
direct unit elimination on all 256 possible local forests, and searches
all 8,192 cached states for the optimal worst terminal value. The
forest argument in the proof gives connectivity from the wedge
decompositions. Computing homology alone would not prove that step.

Each implementation confirmed the 81 upper steps, 464 initial link
tests and 1,744 link steps. The second checker found equality in 81,
33 and 348 of these tests respectively. These are finite inductive
certificates applying to every length.

## Pairings and forbidden patterns

Both checks gave pairings $1,1,-1,-1$ on the one-, two-, three- and
four-column witnesses, before changing the sign of the last one.
The two-column cycle supports a sphere. Both disc attachment orders
in the [splitting proof](../proofs/four-row-splitting.md) have exactly
the claimed intersections. For the two-block and many-block splittings
one needs the whole last column covered and the first differing block
to exclude all off-diagonal terms. Covering the terminal column is
insufficient on its own. Maximality within each block is used as well.

For the [strict inequality at the even top](../proofs/four-row-top.md),
the first checker uses the two pattern summands and subtracts the
ordinary polynomials of shorter grids after shifting them. The other
checker **forbids both patterns directly** in the full face set.
Across the sixteen five-column cases the latter processed 625,677
faces. It eliminated 312,706 integral pairs in triangular order,
leaving 265 critical faces. It tests the chain equation on every
face. Forty more unit pairs leave zero differential in every case.
All polynomial coefficients and final strict bounds match the
displayed table. The number of faces includes the empty face once
in each case.

The separate [longer table](../../experiments/results/four-row-ranks.csv)
was reproduced by a third run of integral edge attachments through
thirteen columns, with alternating sums compared to a signed matching
transfer. These data are used in the [short-length corollary](../proofs/four-row-short.md).
They play no role in the all-length bounds or in the geometric gluing
lemma.

## Reproduction

Run the first set using Python 3.9 or higher and the second with
Python 3.10 or higher, all with the standard library.

~~~sh
python3 experiments/verification/check_four_row_support.py
python3 experiments/verification/check_four_row_cycles.py
python3 experiments/verification/check_four_row_top.py
python3 research/reviews/four_checker.py
~~~

The first set was tested on CPython 3.9.6 and 3.12.14, the second on
3.12.14. The second takes the Markdown notes as input so edits to
the mathematical tables can be detected. It accepts three optional
paths in order for the support, top-rank and splitting notes.

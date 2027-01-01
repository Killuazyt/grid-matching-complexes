# Next steps

For the [coefficient problem](../paper/profiles), try to characterize
the least total rows for several consecutive drops. Compare all
thresholds in Proposition 7.1, including $m=0$, before designing a
new construction. Keep affine data free.

For [attached paths and triangles](../paper/tails), distinguish
retractions in graded homology, natural maps in the based homotopy
category and strictly commuting maps. Test additional four-vertex
tails, keeping the full Boolean lattice when counting minimal cells.

For [maximal cochains](../paper/markers) seek an all-length formula for
$n=10j+4$. At $j=1$ the difference is 52. The empirical seam ranks
$38,46,46,52$ count only pairs with the whole triple of horizontal
edges present. They do not give a decomposition by joins.

The [symmetry paper](../paper/symmetry) leaves the joint integral
Klein four-group action and the orbit space by both mirrors open.
Any proposed common signed basis must confront the obstruction at
length four. Preserve the [source comparison](../docs/three-row-audit/symmetry.md)
and the individual equivariant tests.

For the first manuscript, keep the responses to the reviews of
[the original](../research/reviews/three-row-ade4516/response.md)
and the [22-page revision](../research/reviews/three-row-736c636/response.md)
and [evidence on priority](../docs/three-row-literature.md) with the
paper. SCOPE settled the negative answer and the first failure before
this project. Credit [He](../docs/three-row-audit/wrs) for the integral
family and the perimeter cycle. Future searches should target prior proofs for all lengths,
including proofs in terms of independence complexes of line graphs.
Record any new report against the precise version reviewed. The full
homotopy proof is still open to independent human scrutiny.

To improve the [periodic bound](../research/reviews/three-row-interaction/periods/report.md)
$15+\lceil8M/19\rceil$ for simple joins, compare all three maps
including the shifted connecting map. Use the [reconstructed submissions](../research/reviews/three-row-cutoff)
for earlier line references. The [shorter bound](../paper/uniform.tex)
uses row and column cuts. See the [scope of its independent review](../research/reviews/three-row-interaction)
and retain the proof at `f2c3644` for comparison.

Check future revisions of the direct proof against the fixed
tables and exact §12 replay at `a4c1f95`. Keep the reports referring to
their own snapshots. See [earlier and related work](../docs/three-row-audit/exterior.md)
for the scope of the fixed-attachment claims.

For the effective proof and the retraction diagram keep the
[reviewed proposals](../research/reviews/three-effective) apart from revisions.
Use the free theta basis in length two, treat length three without
assuming all levels simply connected and use fixed homotopy inverses
on one-sphere summands. The four-cycle in §11 rules out a general
extension to arbitrary fixed tails. Classify smaller tails separately.
For §9, compare actual grid examples with the upper bounds in
[the uniform calculation](../paper/uniform.tex). The lower example
for arbitrary coefficient matrices does not realize a grid.

For the [formalized integral classification](../research/proofs/grid-homology.md)
preserve the distinction between checking the hypotheses of
the realization argument and constructing actual maps of spaces.
The grid equivalence, all iterations and integral quotient are now
checked. A next application on chains would be an explicit all-length
formula for the induced homology maps between the eight sublevels.

## Further research

1. Extend [the decision tree](../research/proofs/rectangle-depth.md)
   to three or more nontrivial path factors. A planar turn may
   acquire extra neighbours in the new direction. Check this
   middle-vertex condition before trying the counting argument.
   The [layer verifier](../research/proofs/strip-depth.md) handles
   small cross-sections and is useful for testing sharper claims.
   The [tube lemma](../research/proofs/two-layer.md) now handles
   $2\times(3a+2)\times n$. The missing family with a two-vertex
   factor and no divisible side has both other lengths $1\bmod 3$.
   The [facet bound](../research/proofs/saturation.md) alone does not
   imply the link estimates. Try a $2\times4$ terminal block.
2. Use the [complete graph and chessboard manuscript](../paper/complete)
   and [source comparison](../docs/complete-graphs.md). At one step
   beyond the chessboard threshold compare the two projected
   inductions with the full group. Their intersection gives the
   $(m+n)d$ lower bound when $x+y=p+1$. Test whether the quotient
   vanishes using the two exceptional residues in §18.4. Independently
   test the case $t\ge xy$, $p\ge x+y$ for the presence of torsion.
   At a complete graph try the first shift in §18.5. Is the image
   of the cuts the whole elementary part? Test the flow model one
   degree higher and on grid inclusions. Preserve the separate
   noncomputational proof of the bottom groups.
3. Four rows. Extend the pair method to longer lengths. Look for
   a computable range of positive slopes in the [growing-deficit estimates](../research/proofs/four-row-moving-pole.md).
   Test for additional sphere factors past the square-root transition.
   Resolve the open bottom ranks at $3q+2$ and extend the
   [straight-cylinder retraction](../research/proofs/four-row-straight-integral.md)
   to larger planar products. Investigate sphere retractions
   on tori, whose drawings need not admit the planar sweep.
   The [seam calculation](../paper/four) now gives the first
   growth term for a given primary type as soon as one finds
   its first appearance on the separated pair or ordinary strip.
   Compute more values of the separated minimum, including
   the eight full seams outside the [sixteen examples](../research/proofs/four-row-moore-growth.md).
   For reversed seams, explain the order-nine classes at length
   nine by a smaller presentation and test their propagation.
   At length 24 all groups
   are free. Find sphere representatives in dimension 33 by studying
   maps at a cut. Unrestricted simultaneous reversal of all pivots
   does not preserve the sufficient obstruction test.
   The obstruction to a geometric realization is a gap of two
   or more from the lowest homology of a target sublevel.
4. For [three-row cylinders](../paper/cylinders) determine whether
   the geometric maps between the wedges in Section 13 have
   nontrivial unstable components. Try circumference 21 or a
   parametric proof of primitivity of their matrices. For open
   strips, determine which inclusions are *simultaneously*
   coordinate maps and whether both endpoints can vary at once.
   The one-fixed-end degree-matrix result is complete.
5. Formalize [the nonvanishing argument](../research/proofs/sign-runs.md)
   in Lean, starting with the transfer polynomial and the mod 18 table.
   Work from the shifted sequence $b_k=a_{k-1}$ to avoid negative indices.
   The sign distribution and sharp window have written proofs.
   Investigate similar nonvanishing and sign phenomena on cylinders.
6. Quantify the [pentagon construction](../research/proofs/universality.md).
   The [logarithmic upper bound](../research/proofs/logarithmic-torsion.md)
   is sharp in order for almost all primes. Close the remaining linear versus quadratic gap for the
   [general annihilator](../research/proofs/annihilator-lex.md).
   Determine the first torsion size for the small uniform
   capacities excluded by the [threshold proof](../research/proofs/capacity-threshold.md).
   Use the near-complete graph formula for the range of primes
   possible at equality. Both [planar orders](../research/proofs/capacity-realization.md)
   are already sharp up to constants.
   Extend the [planar reduction](../research/proofs/planar-reduction.md)
   to test the first appearance of planar two-torsion. See the
   [minimality theorem](../research/proofs/planar-census.md). For [grid links](../research/proofs/box-links.md)
   minimize the width admitting arbitrary torsion. Direct inclusion
   in the full matching complex kills every reduced class.
7. Preserve the short proof of the counterexample and the longer
   classification as logically separate arguments. Test any further
   simplification against the [two mathematical audits](../research/reviews).
   For changes to the manuscript rerun `make paper` and inspect the
   typeset pages. No external submission or outreach is authorized.

8. Determine the free ranks in the [odd bottom groups](../research/proofs/odd-structure.md).
   The [torsion count](../research/proofs/odd-rank.md) is known.
   The [certificate](../research/proofs/odd-certificate.md) decides
   nonvanishing without these ranks. Seek a direct counting rule and
   a computer-free proof of the exponent in the ten-vertex case.

9. Improve the [suspension thresholds](../research/proofs/suspension.md)
   in the absence of a degree bound. Investigate connected
   independence complexes of claw-free graphs which cannot arise
   even from multigraph matchings. The parallel-copy torus example
   separates only the simple connected classes.

10. Decide which cyclic orders can occur for $H_3$ at matching
    number five. Use [the four-dimensional splitting](../research/proofs/second-homotopy.md)
    to separate this from questions about the Hopf invariant.
    Seek a smaller test of the [second-degree bound](../research/proofs/second-torsion.md)
    on nine vertices. For planar graphs the [finite list](../research/proofs/second-cores.md)
    excludes torsion in the first two degrees. Determine the
    least planar annihilator in degree three.

11. For [Hamiltonian graphs with logarithmic girth](../research/proofs/high-girth.md)
    close the gap between $N/\log N$ and $N$ for the inner exponent.
    The present construction subdivides each edge of a wall. Look for
    many overlapping witnesses whose short circuits have already
    been eliminated.

12. Determine whether the $2^k$ marked spheres exhaust the bottom
    group for [alternating closures](../research/proofs/alternating-rows.md).
    The first two ranks are $2,4$. Keep the simultaneous splitting
    over all subsets in one direction distinct from a statement
    about two directions at once.

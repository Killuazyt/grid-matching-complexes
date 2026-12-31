# Review of the four-row splittings and finite classification

**Internal verification, 31 December 2026.** The geometric arguments
were checked separately from the code by more than one AI agent.
The following records the main points that need verification.
No human peer review has taken place.

## Finite input and the two gluing methods

Both sides of each of the 121 transitions were checked over the
integers. In particular the two matrix products are identities,
both maps respect the labels and both commute with the boundary.
For a translation with unchanged differential on the left,
moving the shift $r$ outside the tensor uses the sign
$(-1)^{r|y|}$ on $x\otimes y$. Exchanging the factors uses the
graded sign with the seam still first. These are the signs needed
to change pivot order by interchanging the inputs.

The [first calculation](../proofs/four-row-pairs.md) introduces
the crossing edges one at a time, then tensors on disjoint labels.
The [second calculation](../lemmas/union-seam.md) removes the entire
star cluster and tensors on full label unions, then diagonalizes
the boundary matrices separately. The two outputs agree for every
pair, including acyclic ones. Their sums coincide with the separate
one-sided strip table for all lengths through thirteen. A third
comparison uses the signed matching count at all twenty lengths.

## Top classes

For a two-label disc the first adjustment is made inside the low
sublevel. The boundary sphere becomes null in the full target by
injectivity of Hurewicz. Pinching into the interior uses surjectivity
one degree higher and takes place with full label. In the latter
surjectivity proof an arbitrary epimorphism from a free degree-$b$
group suffices. The boundary of the relative lift in the homotopy
of the wedge has zero Hurewicz image, thus is zero.

The [independent disc test](four_discs.py) reads the path data
and recomputes all sublevel and gap ranks with different pivots.
For the gaps it forms the tensor product first and adds the four
crossings in a different order. Both signs give ranks two and one
in sizes five and six. It uses the same verified decomposition
matrices for the path counts. In the [top proof](../proofs/four-row-top-spheres.md)
the two initial spheres of dimension two contribute four degrees,
and the augmented construction one more. The six-column reservation
on the right separates every continuation of a width-four start
from the selected width-six starts. With that choice fixed the
left lengths are forced by reduction modulo four. The remaining
counts of 80 and 82 are already correct at lengths 13 and 15.
Full rank here implies equality because the groups being counted
are a direct summand.

For the retraction, vanishing relative integral homology from $d$
upward gives zero relative cohomology strictly above $d$ for every
coefficient group. The wedge is simply connected and has zero
homotopy groups below $d$. These give all the hypotheses of the
extension criterion. The product cells off the wedge have dimension
strictly greater than that of the domain.

## Bottom projection

The [cube lemma](../proofs/four-row-bottom-lift.md) needs the full
intersection of the two lower-label unions, giving a CW inclusion
$Q_R Y^0\to Q_R Y^1$ and quotient $Q_M Y$. The comparison with
relative homotopy is stable because both connectivities in
Hatcher's Proposition 4.28 grow by at least one under suspension.
The chain comparison uses graded splittings by labels and contraction
of a nonempty cube in each proper-label graded piece.

The rotation formula with $\max(u,v)$ agrees on the four sides
of the double cone. Its double-cone cell maps into a space of lower
dimension on that cell, giving the stated cellular chain projection.
Cellular approximation and the mapping cylinder argument apply in
each sublevel separately. The block transpose has the negative
differential on the shifted source of the resulting cone. The
domain orientation correction in §3 turns complementary deletion
signs into the usual alternating signs. These steps realize a map
from the whole model, without realizing individual algebraic
projection matrices.

The check uses all current states in the minimum target degree,
including those with no selected cells. The first run finds 35
instances of width zero and 182 of width one, repeating the set and
residue at 28 from 22. The [second run](four_lift.py) uses actual
shifted degrees and a different 61-state system. It repeats at 35
from 29 with 44 and 231 cases respectively. Both check the terminal
homology condition. The Freudenthal bound on the final map includes
the equality $6q+1=8q-1$ at $q=1$.

**[COMPUTATIONAL]** In exploratory variants with initial weights
zero and minus one, the second method encountered width two from
lengths five and seven respectively. This fails a sufficient lifting
condition. It gives no evidence of a nontrivial attaching map.

## The finite classification

The [geometric pair criterion](../proofs/four-row-geometric-pairs.md)
is tested against the complete target sublevel at every expansion.
In the source skeleton the $(p-1)$-cycles have no ambiguity from
boundaries. In the target the chain to match is $a(x)+h(dx)$.
The state-31 two-step expansion requires no realization at the
intermediate stage. The whole final column is retained at states
31 and 97 where specified. The smallest raw degree and the smallest
shift are both zero. Two initial three-spheres give the total
suspension shift seven.

The exceptional length-19 pair has a split injection in degree 24
before shifting. The whole grid projects to its bottom spheres by
the independently established stable projection. Postcomposing with
two integral coordinates on this wedge gives the required map on
the exceptional pair. Its cofiber has homology in two consecutive
degrees and the connecting map supplies the missing representatives
after one further suspension. This reasoning never assumes the
finite classification to derive the projection. The small case
$n=2$ has connectivity at least one and $n=1$ is separate.

## An independent route for thirteen

The [Steenrod square calculation](../proofs/four-row-sq2.md) uses
the same sparse integral elimination as the one-sided strip table,
with a pivot observer for both chain maps. It is independent of the
two-sided basis file and geometric lifting. The parity convention
for the omissions swaps the two copies of the same cochain in
[Medina-Mardones, Definition 7](https://arxiv.org/pdf/2105.08025#page=8).
The reverse traversal uses the residual pivot column, the forward
traversal the pivot row. Both are needed to evaluate the operation
on genuine simplices. The control tests the identity square and
a nonzero second square on a suspended product of projective planes.
The grid has 43 input and 2,141 output coordinates. All entries
vanish. In the detection argument restrict to the extension by one
top cell before projecting to a single Hopf component. The quotient
is then an isomorphism on top cohomology and the bottom class extends.

## Reproduction

~~~sh
make check-four
make check-four-pairs
make check-four-compare
make check-four-square
python3 research/reviews/four_discs.py
python3 research/reviews/four_lift.py
~~~

The last two commands need Python 3.10+ with assertions. All
other commands use Python 3.9+ and only the standard library.

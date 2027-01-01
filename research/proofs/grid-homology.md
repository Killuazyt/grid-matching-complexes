# From matchings to the integral homology formula

**[FORMALIZED]** In [GridTheorem.lean](../../formalization/lean/GridTheorem.lean)
the declaration `GridPresentation.classification` takes no hypotheses.
Write $q$ for the number of edges in a matching. At length $n\ge1$
it proves

$$
\widetilde H_{q-1}(\mathcal M(P_3\square P_n);\mathbb Z)
 \cong \mathbb Z^{f(q-n,n)}
\quad\text{for every integer }q.
$$

The statement encodes the left side as finite sums of graph matchings
modulo the signed deletion boundary. It proves existence and uniqueness
of the coefficient function $f$ as follows. Set $f(j,n)=0$ for $n<0$.
Act on the second coordinate by $xu(n)=u(n-1)$. For all integers
$j,n$ the equation is

$$
 Q(x)f(j,-)=P(x)\mathbf 1_{j=0}\delta_0+R(x)f(j-1,-),
$$

where $\delta_0$ is supported at $n=0$ with value 1 and
$P,Q,R$ are the [three polynomials of Theorem 1.1](../../paper/introduction.tex).
This is the coefficient form of $F=P/(Q-tR)$ with $t$ marking $j$.
Since $Q(0)=1$ and $R(0)=0$, no condition at $j=-\infty$ is needed.
For $n\ge0$ the proof gives $f(j,n)\ge0$ and the quotient has
more than one element exactly when $0\le10j\le n$. The contribution
of $n=0$ is the empty matching in size zero.

| Further declaration in `GridPresentation` | Conclusion |
|---|---|
| `quotient_exact` | Two cycle expressions represent the same class precisely when their coefficient difference is a boundary. |
| `integral` | The rank is also the integer returned by the recursive transition count. |
| `support` and `single` | Nonzero sizes are $n,\ldots,n+\lfloor n/10\rfloor$. Only size $n$ occurs exactly for $n<10$. |
| `at_ten` | At ten columns there are free groups of ranks 273 and 2 in sizes 10 and 11, and no other nonzero groups. |
| `top` | At $10k$ columns the group in size $11k$ is free of rank $2^k$. |

The result in size 11 at ten already contradicts the proposed
single sphere dimension. Knowing all these groups leaves a separate
topological question. The [realization argument in §6](../../paper/geometry.tex)
proves the wedge equivalence. Lean checks its [local degree and filling
conditions](column-windows.md). It does not construct the spaces, maps,
or homotopies of that argument.

The [independent review](../reviews/three-grid) gives the
[direct coefficient-function formulation](../reviews/three-grid/Direct.lean)
and proves the [group axioms](../reviews/three-grid/GroupChecks.lean).
Run `make check-three-grid-lean` to include those supplements
and the rechecker, or use the shorter commands below.

## What is being quotiented

Read [ColumnEdges](../../formalization/lean/ColumnEdges.lean),
[ColumnBoundary](../../formalization/lean/ColumnBoundary.lean) and
[GridPresentation](../../formalization/lean/GridPresentation.lean)
to inspect the definitions, without running the table generator.

1. A vertex is in a row of `Fin 3` and a column from 1 to $n$.
   An edge is a pair at Manhattan distance one in increasing coordinate
   order. `orientation` verifies that exactly one order is admitted.
   Each edge in a matching has this form and distinct entries must
   have disjoint endpoints.
2. A face uses one order of its edges. Read verticals from right to
   left, then horizontals from left to right, breaking ties by row.
   This order is inherited by every subface.
   [`GridPresentation.complete`](../../formalization/lean/GridOrder.lean) supplies a unique legal order
   for every matching up to permutation. The coefficient from $l$ to
   $t$ is the sum of $(-1)^i$ over the zero-based indices $i$ such
   that deleting entry $i$ of $l$ gives exactly $t$. In particular a
   singleton maps to the empty face with coefficient $+1$.
3. A chain is a finite list of pairs of an integer and a face.
   `Valid n q` checks every term, including those with coefficient
   zero. Repetitions add. Every legal integral chain has such an
   expression. `Cycle n q` requires the boundary coefficient at
   **every** list to be zero. For cycles $c,c'$ the relation
   `Equivalent` asks for a valid chain $z$ of size $q+1$ with
   $\partial z(t)+c'(t)=c(t)$ for all $t$.
4. `H n q` is the quotient of cycle expressions by this relation.
   Lean's general `Quot` can force additional identifications when
   given an arbitrary relation. `quotient_exact` proves the converse
   to the quotient rule in this instance. The theorem
   [is_cycle_boundary](../../formalization/lean/GridQuotient.lean)
   supplies a cycle representing the boundary of any valid chain.
   `FreeOfRank n q r` asks for an addition on classes that sends
   concatenation to addition, and an additive bijection onto
   `Fin r → Int`. These conditions determine the addition and imply
   all abelian group laws by injectivity and surjectivity.

## How the proof reaches those definitions

**Two presentations of the same chains.** There are $24^n$ ambient
words, from eight choices of incoming horizontal rows and three
vertical choices at each column. The one empty word has artificial
label 7 to prohibit incoming edges in the first column. Thereafter
the label records precisely which last vertices are occupied. Invalid
words are forced to have coefficient zero. Each legal face occurs
once. The [face and matrix comparison](../reviews/three-bridge/supplement.md)
proves the full graded boundary formula, including the zero on
the empty face. [GridChains](../../formalization/lean/GridChains.lean)
reads lists into arrays and writes arrays as finite lists. It proves
that the differential agrees, that cycles correspond in both directions
and that reading after writing recovers every array.
[GridQuotient](../../formalization/lean/GridQuotient.lean) transfers
the basis through this surjective map with the exact boundary relation.

**A common retraction at eight levels.** For labelled integer
arrays $X,Y$, the assertion [`Retr X Y`](../../formalization/lean/ColumnSpace.lean)
supplies additive $F:X\to Y$, $G:Y\to X$ and $K:Y\to Y$. The same
maps work for all eight masks and all degrees. On the relevant
homogeneous chains $F,G$ are chain maps of degree zero, $K$ has
degree one, and

$$
 GF=1_X,\qquad FG+dK+Kd=1_Y .
$$

[ColumnTRetr](../../formalization/lean/ColumnTRetr.lean) carries this
assertion through a fresh column $T$. The two horizontal terms in
the homotopy formula cancel by parity. The new vertical cones use
the negative homotopy. This is precisely where a calculation of
ordinary terminal ranks alone would be insufficient.

**The local calculation.** A block is a state with an accumulated
shift and reflection. [ColumnNext](../../formalization/lean/ColumnNext.lean)
proves the retraction from $T$ of that block to the entire list
of its children. The [table certificates](column-certificate.md),
the [next-input comparisons](column-iteration.md) and the
[signed change of coordinates](../reviews/three-bridge/transport.md)
are used here. The numerical codes are interpreted by explicit
inverse maps on the allowed coordinates. The proof covers the
singleton cases and all indices of all three families.
[GridIntegral](../../formalization/lean/GridIntegral.lean) supplies
the checked inputs `evidence` and `all_models` and obtains `all_steps`.

**Induction on the length.** Start with the one-cell block $J_7$
in size zero. Write $L_n$ for the list of terminal occurrences
after $n$ steps. Occurrences with identical data retain distinct
addresses. [ColumnIteration](../../formalization/lean/ColumnIteration.lean)
joins the retractions for each element of $L_n$, distributes the
column over this sum and composes with the previous retraction
after applying $T$. The unconditioned theorem
`ThreeColumnData.grid_retraction` therefore holds simultaneously
at every cutoff for every length.

**Passage to groups.** At the full mask, $G$ is surjective on
cycles by $GF=1$. If $Gv-Gw=du$ for cycles $v,w$, then
$v-w=d(Fu+Kv-Kw)$. This supplies the reverse implication needed
to transport a basis in [ColumnClasses](../../formalization/lean/ColumnClasses.lean).
[ColumnLengths](../../formalization/lean/ColumnLengths.lean) splits
the list and uses the [integral terminal bases](terminal-homology.md)
at the translated degrees. [ColumnRanks](../../formalization/lean/ColumnRanks.lean)
and [ThreeRanks](../../formalization/lean/ThreeRanks.lean) identify
the coefficient function. No choice of field or bounded range of
lengths enters the conclusion.

## Reproduction

Use Lean 4.37.1 and Python 3.9 or later. Run in the repository root.

~~~sh
make check-three-tables-lean
~~~

The [runner](../../experiments/verification/three_cutoff/replay_lean.py)
writes source into an empty temporary directory and compiles it with
one worker. It generates proof terms for the fifteen tables and
fifteen model comparisons, then builds the final modules. The
declarations at the end of `GridTheorem.lean` print their axioms.
The only ones reported are `propext`, `Classical.choice` and
`Quot.sound`. The numerical decisions use kernel reduction. The
proof needs neither Mathlib nor the empirical checks. Allow tens
of minutes and keep the final output.

For an additional replay of the declarations reachable from
`GridTheorem`, use the command below **instead** of the make target.
This runs the complete build and then `leanchecker -v --fresh GridTheorem`
with one thread. The second pass uses the same Lean kernel.
It is a consistency check on the compiled imports. It cannot
independently validate the meanings of the definitions.

~~~sh
python3 -B experiments/verification/three_cutoff/replay_lean.py --recheck
~~~

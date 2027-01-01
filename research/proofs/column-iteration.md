# Connecting one reduced column to the next inputs

**[FORMALIZED]** The kernels of the checks below are in
[the Lean directory](../../formalization/lean). The running example is
a physical occurrence of $B_k$. Its output consists of a copy of
$B_{k+1}$ with translation one and two families of translated $C_0$
copies. Some copies have equal state, shift and reflection. They still
have distinct positions in the direct sum.

## Why the next input needs a proof

An equivalence for a named state alone would not identify the
matrices being iterated. The reduction uses numerical output codes
of the present state, in table Z or B. The next step consumes X
codes of the new states. They come from different tables.

1. [ColumnHandoff](../../formalization/lean/ColumnHandoff.lean)
   compares the output dictionary with the next input dictionaries.
   The main part retains its position. Each other part records an
   occurrence at an active position and sends its own generators to
   position zero of that occurrence. The check includes the translation
   and the reflected mask. When the next position range grows, the one
   additional position cannot have live X coordinates.
2. [ColumnNoDrop](../../formalization/lean/ColumnNoDrop.lean)
   proves that every signed term in the comparison has an encoding.
   The equation in `signed_rows` is a permutation of lists, before
   cancellation or multiplication by any vector.
3. [ColumnTuple](../../formalization/lean/ColumnTuple.lean)
   and [ColumnBlocks](../../formalization/lean/ColumnBlocks.lean)
   give mutually inverse additive maps on the allowed arrays. They
   respect homogeneous degree and commute with the differential.
   They apply at all eight cutoffs with the same maps. The two
   directions restrict their inputs to their respective levels.
4. [ColumnCopies](../../formalization/lean/ColumnCopies.lean)
   proves that the position list has no repetitions before names are
   substituted and gives the prescribed multiset after substitution.
   The physical occurrence list `iter n` is a permutation of the
   weight list `grid n` for every $n$.
   [ColumnList](../../formalization/lean/ColumnList.lean) and
   [ColumnEnumerate](../../formalization/lean/ColumnEnumerate.lean)
   give the inverse coordinate changes between slot and list indices,
   including their levels and differentials.

## Two signs

Use the increasing order of the chosen horizontal rows. For $h$ such
rows the translation by $r$ changes the deletion signs by $(-1)^r$.
Reversing their order contributes the sign of $h(h-1)/2$ transpositions.
Thus a reflected column with translation $r$ has multiplier

$$
 (-1)^{rh+\binom h2}.
$$

Without reflection omit the second term. Swapping the two vertical
lanes under a reflection requires no additional sign in this convention.
The [transport proof](../../formalization/lean/ColumnTransport.lean)
works with arbitrary signed lists, checks the permutation on deletions
and compares the named generators. The [vector version](../../formalization/lean/ColumnTransportVectors.lean)
proves conjugacy for the differential, the allowed supports and
the grading. It covers both the size and the cellular translations.
[ColumnTransportRows](../../formalization/lean/ColumnTransportRows.lean)
identifies individual Y matrix coefficients with the named model.
[ColumnTransportTables](../../formalization/lean/ColumnTransportTables.lean)
checks transport on those arrays and on their vertical cones as well.

## The group at the last step

Let $L_n$ be the physical occurrence list. In degree $q$ take the
product of cycle groups of its states in degrees $q$ minus the
respective translations. Two elements are related when the difference
in **each** coordinate is a boundary there. The list is finite.
[ColumnSum](../../formalization/lean/ColumnSum.lean) proves that the
quotient carries the addition of cycles and is additively isomorphic to
$\mathbb Z^{b(n,q-n)}$, where $b$ is the [rank recurrence](normalized-ranks.md).
It uses the actual [terminal calculation](terminal-homology.md) on
each state. The proof concatenates bases with explicit inverse
restrictions and proves that equality of coordinates is exactly the
boundary relation before descending to the quotient.

The [assembly](../../formalization/lean/ColumnComplete.lean) supplies
the checked tables to `next_inputs`, `move_column` and `state_sum`.
These statements concern the local identifications and the terminal
sum. The [full proof on grid matchings](grid-homology.md) now
carries a retraction through a further column and identifies the
resulting differential with simplicial deletion. The homotopy type
still requires the argument on spaces in §6.

## Running the checks

~~~sh
make check-three-tables-lean
make check-three-bridge-review
~~~

The second target is an [independent finite comparison](../reviews/three-bridge)
using a dump of the tables. It runs on its own with Lean 4.37.1 and
Python 3.9 or later. The two checks have different scopes.

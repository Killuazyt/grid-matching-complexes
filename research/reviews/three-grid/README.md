# Independent reading of the integral theorem

[Report](report.md) · [Grid definitions](../../../formalization/lean/GridPresentation.lean) · [Final theorem](../../../formalization/lean/GridTheorem.lean) · [Guide](../../proofs/grid-homology.md)

An AI reader received the Lean sources and the replay driver,
without earlier reviews, auxiliary test programs or the paper.
These files match [revision a4c1f95](https://github.com/Killuazyt/grid-matching-complexes/tree/a4c1f959755d0620c84222775880f20cf976a251).
Line references to the driver refer to that revision. The review
checks what the theorem says. The reader used existing compiled
imports to test the additional declarations. The complete build
from source is a separate check.

## Independent calculations

**[COMPUTATIONAL]** Both programs import only `Std`. Use Lean
4.37.1 from the repository root.

~~~sh
make check-three-grid-review
~~~

[Small.lean](Small.lean) constructs all faces through length five
and reduces the integer boundary with horizontal edges first.
[Morse.lean](Morse.lean) uses a different edge numbering and a
recursive pairing of the augmented face poset. At length ten
it leaves the following chain groups.

| Size | Generators | Rank of outgoing differential | Rank of homology |
|---:|---:|---:|---:|
| 10 | 364 | 0 | 273 |
| 11 | 94 | 91 | 2 |
| 12 | 1 | 1 | 0 |

Both calculations check for nonunit residuals and terminate with
an error on failed assertions. The original output commands have
been extended to compare each result with the expected ranks.
The arguments justifying these algorithms are written in the
report. Running a computation with `#eval` does not turn it into
a formal proof.

## Checks on the statement

**[FORMALIZED]** [Direct.lean](Direct.lean) gives a second
presentation in integer coefficient functions on matching
coordinates, tests the edge and disjointness conventions and
derives a surjective additive map on cycles whose fibers are
exactly the homology classes. It states the result in simplicial
dimension. [GroupChecks.lean](GroupChecks.lean) proves the
abelian group laws, uniqueness of the induced addition and
equivalence of the boundary relation. [Probe.lean](Probe.lean)
prints the definitions and further axioms. These files import
the theorem they test.

~~~sh
make check-three-grid-lean
~~~

This takes longer than `make check-three-tables-lean`. It
rebuilds the whole proof with both readers' [column supplements](../three-bridge)
and the three files above, then passes `GridTheorem` and its
imports through `leanchecker --fresh`. The three reading files
and the column supplements import earlier results. They are
checked during compilation and are outside the reverse import
closure of the final theorem. The rechecker uses Lean's kernel.
It is not a second proof system.

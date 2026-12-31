# Independent check of the direct ten-column argument

[Full report](report.md) · [Finite verifier](audit.py) · [Current proof](../../proofs/ten-column-witness.md)

A fresh AI reviewer received only the [short note](https://github.com/Killuazyt/grid-matching-complexes/blob/dcec81f7bc0b07bf42d1cace95d4e40346ce59a7/research/proofs/ten-column-witness.md),
its Lean source and the Python generator, without the manuscript or
the other reports. The verdict was no substantive error and three
minor clarifications. This was an internal review. See also the
[reviews of the full paper](../three-row-ade4516) and the [earlier
solution](../../../docs/three-row-audit).

The report is keyed to [revision dcec81f](https://github.com/Killuazyt/grid-matching-complexes/tree/dcec81f7bc0b07bf42d1cace95d4e40346ce59a7).
The note now specifies the edgeless convention at both uses and
the endpoints of the arc in the mapping cone. The rules for `Cells`
now enforce the 47-bit bound at each step. The previous derivations
already had this property, as the independent set-based check confirms.
The reviewer also proved mutual exclusion of distinct markers,
which gives a diagonal pairing for every fixed dimension.

## Reproduction on the current files

Run from the repository root with Python 3.9 or newer and assertions
enabled. The first command includes Lean 4.37.1. The second uses only
the Python standard library.

~~~sh
make check-threshold-lean
make check-threshold-review
~~~

The second command makes a temporary copy of the emitted formal
proof and checks each mask as a set of endpoint pairs. It parses
the edge table, the oriented summands in the Lean source and the
generated cone and split steps. In preparing the review for publication
we replaced fixed source line slices by searches for the corresponding
definitions and added checks of the coverage totals.

| Test | Result |
|---|---|
| Each signed ten-cycle | 6,912 distinct terms, every one of the 38,016 boundary coordinates zero |
| Markers | $2\times2$ identity pairing |
| Lengths 3 through 38 | 10,186 words, 6,046,065 equal-width pairs, both directions excluded |
| Arbitrary graphs with at most four extra vertices | 266,377 choices including all sets of joining edges |
| Deletion proof terms | 656 splits and 417 cones |
| Matching count at ten with the empty matching | 47,177,097 |

These checks test the geometry, sign convention, finite upper bound
and construction of the witness. The statements for arbitrary
lengths and arbitrary graphs follow by the arguments in the note.

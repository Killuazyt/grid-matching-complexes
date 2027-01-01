# Independent test of the change of tables

**[COMPUTATIONAL]** An AI reviewer wrote [a Lean export](Dump.lean)
and a [separate Python interpretation](independent.py). From the
repository root run `make check-three-bridge-review`. Lean compiles
up to `ColumnSum` in a fresh temporary directory. The program reads
only the export. It defines its own paper complexes, horizontal and
vertical extensions, matrices for the boundary comparison, predicted
child lists and matching complexes. The export supplies numerical
codes, symbols, signed arrows, copy addresses, the proposed dictionary
and occurrence lists. The test shares this input with the formal proof.

* The five exceptional states and the three indexed families at
  $0,\ldots,12,34,35,36$ give 53 inputs. There are 15,138 cells,
  67,661 signed entries and 681 occurrences. All sixteen matrix
  relations pass. For 47 inputs all children are also sampled.
  On each of these the actual output matches the entire direct sum,
  including the degrees, signs and reflected masks.
* For $1\le n\le5$ the raw grid complexes have 3, 22, 131, 823 and
  5,096 cells including the empty matching. For each of the 27
  comparable mask pairs the maps on homology agree in rank in
  every degree over both $\mathbb F_2$ and $\mathbb F_3$.
  For $A\subseteq B$ the code subtracts from $\dim Z_q(A)$ the
  rank of $d_{q+1}(B)$ minus the rank after projecting to $B/A$.
  That difference counts the boundaries of $B$ lying in $A$.
* The exported lists through ten columns reproduce the expected
  support and give 273 and 2 at sizes ten and eleven for length ten.

The last test uses the terminal ranks. It does not enumerate the
ten-column grid. The tests of inclusion ranks at small lengths
cannot identify an arbitrary diagram of groups up to isomorphism.
See [the all-index proofs](../../proofs/column-iteration.md).

## Additional checks and their scope

Two separate AI readers worked on the passage to the complete
chain proof. Both used already compiled prerequisites in testing
their additions. These reports describe the scope **at the step
each reader worked on**. For the final assembly and fresh build
see [the full integral theorem](../../proofs/grid-homology.md).

* The [first report](report.md) identifies which implications
  were still missing at the output-to-input step. The
  [supplement](supplement.md) verifies the graph and the complete
  augmented chain boundary. [Check.lean](Check.lean) and
  [Probes.lean](Probes.lean) print the principal declarations and
  dependencies.
* The [second report](transport.md) follows shifts, reflection,
  the eight masks and the two orientations to the actual array
  coordinates. [Application.lean](Application.lean) checks the
  two final applications and an extra formula for entries of
  the section. This formula is independent of the homology proof.

To check the small supplemental files as well, use a directory
with the compiled imports from the full build. The
[runner](../../../experiments/verification/three_cutoff/replay_lean.py)
has a `--emit` option for keeping sources. Compile them in the
order described in [the guide](../../../formalization/lean/README.md#all-column-tables).
Then from the repository root, with `LEAN_PATH` pointing to
that directory, run

~~~sh
for name in Check Probes Application; do
  lean -j1 -DElab.async=false -DwarningAsError=true "research/reviews/three-bridge/$name.lean" || exit 1
done
~~~

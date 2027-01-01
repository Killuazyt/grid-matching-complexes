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

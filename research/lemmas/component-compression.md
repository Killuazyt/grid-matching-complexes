# Reusing exact direct summands at the cut

**[PROVED, algorithm]** The [edge calculation](edge-verification.md)
can be accelerated by splitting and reusing equal labelled summands.
The algorithm is valid at any finite length for which all final
differentials reduce to zero. It does not assume that only finitely many
types will ever occur.

**[COMPUTATIONAL]** The [table](../../experiments/results/component-ranks.csv)
gives all nonzero reduced integral homology ranks of $M_n$ for
$1\le n\le150$. Each reported group is free abelian. The calculation
preserves integral chain equivalence and halts if it cannot certify a
zero residual differential. No inaccessible row is assumed to vanish
by an extrapolation of the small cases.

## Splitting rule

Just after completing a column, retain the occupied subset of its three
vertices as boundary labels. On the current basis form the undirected
graph joining $s$ and $t$ for every nonzero coefficient of $t$ in
$d s$. Its connected components partition the basis into a direct sum
of labelled chain complexes. This graph refers to the differential
matrix, not to the underlying rectangular grid.

An edge attachment to the direct sum splits as the direct sum of the
attachments. Indeed the compatible subcomplex is selected independently
inside each summand, and the differential of the cone respects each
piece. Forgetting endpoint bits preserves this decomposition. Further
contractions may therefore be carried out separately on each summand.
This claim does not require the pivot selection on a disconnected
matrix to coincide with that in a single summand.

Renumber each component's cells in their current relative order and
subtract its minimum size from all its sizes. Retain the subtracted
integer as an offset. Keep every matrix coefficient, including signs,
with its renumbered row index, and every boundary label. Two identical
tuples have the same future computation up to translation of sizes.
Here translation leaves the displayed matrices unchanged. It commutes
with every step because $d(e x)=x-e\,d x$ has no sign depending on the
old size. Sizes in each block are restored by adding its offset at the
end. An intermediate normalized block may have a generator of size zero.

The [implementation](../../experiments/scripts/strip_components.py)
uses exact equality of tuples including the order of entries in each
sparse column. A different order can miss a reuse opportunity without
causing an incorrect identification. No heuristic isomorphism test
or numerical approximation enters the equality check.

## Iteration and output

Start with the two vertical edges of one column. At each later step
identify the old column with bits $1,2,4$ and the next with $8,16,32$.
Install crossing edges in top-to-bottom order and release each old
endpoint when its edge has been installed. Add the upper and lower
vertical edges of the new column and identify its three bits with
$1,2,4$. Split into components again.

If a block with offset $a$ occurs $u$ times and its expansion gives
$v$ copies of a block with offset $b$, add $uv$ copies with offset
$a+b$ to the next list. For a terminal calculation independently
forget all labels on one copy of each block, contract and require a
zero differential. A surviving generator at normalized size $k$ and
offset $a$ contributes to reduced degree $k+a-1$. This proves by
induction that the compressed calculation returns the integral homology
of the original strip whenever the checks succeed.

The [driver](../../experiments/verification/check_components.py) checks
against both uncompressed edge orders through 22 using their stored
expected ranks. It also checks the signed Euler recurrence, the degree
support and the top ranks at multiples of 10. These tests are applied
after computing the answer. They do not select which degrees to keep.

~~~sh
python3 experiments/verification/check_components.py --through 150 > experiments/results/component-ranks.csv
~~~

The standard-library run through 150 took about 10 seconds and 215 MiB
peak resident memory on one local arm64 CPU core with CPython 3.12.14.
The output uses one row per nonzero group. The uncompressed verifier
provides a separate check that does not rely on component reuse.

# Independent review of the planar calculations

This internal AI review covers the census through eleven vertices and
the integer algorithm. The degree-two reduction and the order-twelve
run in the [census proof](../proofs/planar-census.md) are separate.

## 1. Census input and reduction to a minimum-degree test

I checked `planar_scan.cpp` against the source used by the census.
The files initially compared byte for byte. The final repository copy
raises two abort thresholds, 100,000 cells to 300,000 and order 40
to 62. Every census pass using the stricter thresholds follows
identical arithmetic in the final version. In the local version 5.8 guide for
[plantri](https://users.cecs.anu.edu.au/~bdm/plantri/), the section
on `-p` without `-b` specifies simple plane graphs. With `-c1m2`
the connectivity lower bound is one and the degree lower bound is two.
The implementation in `polytope_dispatch` uses three-connected
triangulations in its first phase, then edge deletion with these
requested bounds in its second phase. An omitted edge-count constraint
uses lower bound zero. The `-g` option prints graph6 without an
embedding or a header. Counts are counts of **embedded** isomorphism
classes. Repetition after forgetting the embedding causes no problem
for a universal vanishing assertion. Abstract isomorphism class counts
would require a separate identification step.

The reduction to the indicated family is valid for all simple planar
graphs. A disjoint union gives the tensor product of augmented
complexes. If all proper components have free integral homology, so
does the whole by integral Künneth. Isolated vertices do nothing. For
a leaf $a$ with neighbour $b$, matchings using no edge at $b$ other
than possibly $ab$ form a cone. Its quotient gives a wedge, over all
edges $bc\ne ba$, of suspensions of matching complexes on deleting
$b,c$. An empty remaining realization contributes a zero-sphere.
An isolated edge component makes the matching complex contractible.
This excludes disconnected graphs and graphs with a leaf from a
minimal counterexample. Through three vertices the claim follows
directly, including the triangle with three isolated matching vertices.

The checked single-part counts for orders four through ten are
$3,11,68,647,8702,142450,2612178$. All have no residual differential.
The order-eleven run is divided into 48 parts. All 48 parts have
completed. I checked the residue and modulus in each generator log,
the graph count against the scanner log, identical completion and
scanner records, and an empty unresolved-output file. All checks
passed also for the seven smaller orders. The order-eleven total is
$51,286,080$ with zero residual differentials.
The mathematical use of the generator relies on its published
enumeration specification. I did not reprove the generator itself.

## 2. Integer scanner

**Graph encoding.** The graph6 parser reads the upper triangle column
by column, most significant bit first. It checks the short-input size,
the six-bit characters, order at most 62 and, in census mode, the
expected order, minimum degree and connectivity. Unused trailing bits
do not affect the graph. The generator emits valid graph6 values.
The frontier heuristic visits only unseen vertices, taking a fresh
component if necessary. Reversal is a permutation.

**Inductive model.** Before adding $j$, each vertex incident to an
unseen vertex is still labelled if occupied. Thus for an edge $jb$ to
a seen neighbour the permitted old cells are exactly those with bit
$b$ clear. They are closed under the differential. A matching uses at
most one of the newly installed edges. The program creates one
suspended copy of that subcomplex for each neighbour and uses
$d(sx)=x-s(dx)$. The old cells are common to the cones. The mask
`keep` is the union of neighbour sets of all vertices still unseen
after $j$ and releases precisely irrelevant occupancy information.
It is applied to the old cells only after every copy has been built.

The construction respects each labelled chain homotopy equivalence.
In particular a map preserving occupied subsets restricts to every
allowed old subcomplex and commutes with inclusion. Its extensions
on suspended generators have the same coefficients, and a homotopy
extends with opposite sign there. This proves the induction even
when the input to a step is a previously reduced chain model.

**Simultaneous pivots.** Each selected upper cell $j$ has a specified
lower pivot row $r$. The arrays `p,s` make all these generators
distinct. A candidate column meeting an earlier selected lower row
is rejected. Marking all rows of every accepted column in `u`
prevents a later selected lower row from meeting any earlier column.
Consequently the matrix on the selected lower rows and selected upper
columns is diagonal with entries $\pm1$. The algorithm allows a
boundary to contain an upper generator selected at a different size.
This is harmless. The selected $j$ and $dj$ form a free contractible
subcomplex with primitive generators by the diagonal test. In its
quotient every upper generator is zero and every selected lower row
equals minus its sign times the surviving entries of its pivot
column. These simultaneous substitutions are exactly the sparse
updates in the program. They preserve the labels because the two
pivot labels are equal. The same argument works on every sublevel.

**Storage and arithmetic.** The pivot columns are untouched while
surviving columns are updated. Input boundary indices are unique and
the marked dense accumulator preserves this invariant, including
zero cancellations. Each touched mark is reset at the end of its
column. Compaction only moves a cell to an earlier slot after all
updates have read the original indices. The old cell count is at
most 300,000 once a step completes, so before the next check it is
at most 18,600,000, within the signed 32-bit index range. All bit
indices are at most 62, and nonzero arguments are used for trailing
zero counts. Every new potentially large coefficient is computed by
checked multiplication and subtraction. The additional rejection of
the most negative signed value protects absolute values, multiplication
by $-1$ and edge-cone negation. Counts on the given census are far
below the signed 64-bit limit. An oversized or inconsistent input
terminates with failure. A nonzero remaining boundary is reported
as unresolved and makes census mode fail. Therefore a successful
zero-residual scan certifies free integral homology.

## 3. Reproduction and cross-checks

I used Clang C++17 with `-O1 -g -fno-omit-frame-pointer`,
`-fsanitize=address,undefined` and
`-fno-sanitize-recover=all`. The four positive examples in
`check_planar.py` reproduced in all three scanner orders with no
sanitizer error. The Python calculation, including both lexicographic
orders of the full-face alternative and the three scanner runs, took
2.16 seconds and a peak of 69,369,856 bytes after compilation.

An additional independent test, `research/reviews/scan_independent.py`,
generated the 9,432 plane inputs of orders three through eight.
It enumerated matching tuples by extension in increasing edge order,
formed the full signed incidence columns, streamed them through
unit pivots and used exact Smith form in python-flint for any
remaining column system. It compared the complete Betti ranks
to the scanner in all three orders. Every comparison passed,
with 3.21 seconds elapsed and 291,946,496 bytes peak resident size
including the sanitizer. The public version takes the paths to plantri 5.8 and to the compiled
scanner as its two positional arguments. It uses python-flint 0.9.0.

For the four positive examples, the rotation-system argument gives
a closed orientable surface by pairing the directed sides with
opposite orientation. The explicitly checked vertex-link cycles
and connectivity identify the surface by Euler characteristic.
The full-face greedy matching is acyclic. On a directed cycle, take
the earliest edge added on an upward step. At its later removal both
incident faces would have been free before that edge was considered,
forcing an upward pairing there. The triangular elimination is
therefore valid over the integers. The residual Smith factors and
ranks, and their passage to a Moore space and spheres using Hurewicz
and Whitehead, agree with the proof.

One shorter connectivity proof uses a matching of five edges, which
exists from $|V|-\alpha\ge9$. In the flag matching complex the
intersections of the closed stars of any subfamily are the closed
star of its simplex. Their union is contractible by the nerve lemma.
Any matching of size at most two is disjoint from at least one of
the five edges, so the union contains the entire one-skeleton.
Cellular approximation proves simple connectivity.

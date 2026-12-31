# A bipartite four-row graph with Moore spaces of order nine

**[PROVED, computer-assisted]** Let $T$ have vertices $(i,j)$,
$1\le i\le4$, $1\le j\le9$, the ordinary grid edges, and four
extra edges $(i,9)(5-i,1)$. Thus $T$ has 36 vertices and 63 edges.
It is bipartite by the parity of $i+j$. Its two outer rows have
degree three and its two inner rows degree four.

Write $M(a,d)=S^d\cup_a e^{d+1}$ for the Moore space defined by
a degree-$a$ attachment. Then
$$
 \boxed{\displaystyle
 M(T)\simeq
 \bigvee^{3} S^{11}\vee
 \bigvee^{3764} S^{12}\vee
 \bigvee^{27}M(3,11)\vee
 \bigvee^{2}M(9,11).}
 \tag{1}
$$
All matchings are allowed. In particular the integral homology in
dimension 11 has two **direct summands** of order nine. Field
dimensions alone would not distinguish these from order three.

## 1. Integral proof of the groups

Use augmented simplicial chains, with $k$ the number of matching
edges, so that a generator of size $k$ has dimension $k-1$.
The [integer verifier](../../experiments/verification/check_four_row_nine.py)
checks the complete list
$$
 H_k^{\rm size}=
 \begin{cases}
 \mathbb Z^3\oplus(\mathbb Z/3)^{27}\oplus(\mathbb Z/9)^2 & k=12,\\
 \mathbb Z^{3764} & k=13,\\
 0 & \text{otherwise}.
 \end{cases}
 \tag{2}
$$

Here are the reductions used in the check.

1. For a block, mark the vertices still needed for future incidences.
   A basis label consists of the marked vertices covered by the
   matching. Add an edge $e$ by coning on all labels avoiding both
   endpoints, with $d(ez)=z-e\,dz$. Between steps forget unused
   vertices and cancel integral unit pivots between generators of equal
   label. This is the [labelled chain reduction](../lemmas/edge-verification.md).
   The operations preserve the labelled chain homotopy type.
2. For the first presentation use **two** open blocks of widths 2
   and 7 and keep both outside columns of each. There are two cuts,
   one straight and one reversed. The eight edges to be added are
   disjoint. Use their [union quotient](../lemmas/union-seam.md).
   For any original pair of faces the available new edges form a
   simplex. When nonempty it has acyclic augmented chains. Filtering
   by the original size therefore kills the subcomplex of faces with
   at least one available edge, including their copies with new edges.
   The quotient retains one tensor generator exactly when all eight
   pairs have at least one endpoint occupied. This rule applies to the
   reduced block models by labelled chain equivalence.
3. Use the usual tensor boundary, with sign $(-1)^{|x|}$ on the right
   boundary of $x\otimes y$. On Python 3.12.14 the quotient in this
   presentation has 197,023 cells and 1,515,389 incidences before the
   last two cancellation passes. Check $d^2=0$. In the first pass
   prioritize pivots preserving right size, by using a label of that
   many initial bits. Then drop this label and cancel further units.
4. Compute all invariant factors of each remaining differential by the
   [integer diagonalization](four-row-closures.md#verification).
   If a boundary matrix has rank $r_k$, the free rank in size $k$ is
   the cell count minus $r_k+r_{k+1}$. The nonunit factors of the
   boundary from size $k+1$ are exactly the torsion factors in size
   $k$, since the quotient by homology in this cokernel is free.
   Compare every group, including vanishing, to (2).
5. Repeat with **one** open strip of width 9, reversing the row
   order in the sweep. Keep both ends until the final quotient by
   the four seam tests. No intermediate tensor product is used.
   This agrees in every size. These checks share the elementary cone,
   unit pivot and integer diagonalization routines.

## 2. Verification modulo 27

A [third presentation](../reviews/four_mod27.py) cuts at widths
4 and 5. The initial blocks use the same elementary edge operations.
The [C++17 calculation](../reviews/four_mod27.cpp) constructs the
tensor quotient and uses a separate sparse elimination over
$\mathbb Z/27$. Its nonzero elementary divisors are shown for each
outgoing matrix.

| Size | Columns | Units | Valuation one | Valuation two |
|---:|---:|---:|---:|---:|
| 10 | 10 | 0 | 0 | 0 |
| 11 | 11,007 | 10 | 0 | 0 |
| 12 | 75,736 | 10,997 | 0 | 0 |
| 13 | 122,644 | 64,707 | 27 | 2 |
| 14 | 65,354 | 54,144 | 0 | 0 |
| 15 | 11,822 | 11,210 | 0 | 0 |
| 16 | 621 | 612 | 0 | 0 |
| 17 | 9 | 9 | 0 | 0 |

At modulus $m=27,9,3$, select a submatrix of unit pivots that
is diagonal. A new pivot column avoids previous pivot rows, and its
pivot row avoids all previous pivot columns. Thus one Schur complement
removes the selected block by invertible operations. For each remaining
column subtract its original pivot entries times the corresponding
normalized pivot columns. When no unit remains, divide the entries
and modulus by three and advance the valuation. This is valid since
invertible changes over the smaller ring lift to invertible changes
over the larger one, and multiplication by three identifies the
smaller additive group with the ideal of multiples of three.
Discard zero columns. This proves the elementary-divisor interpretation
of the table.

All entries in a modular product are nonnegative residues below 27,
with multiplication of at most three factors before reduction.
The input indices, dimensions, pair count and number of incidences
have explicit bounds in the program. The largest permitted pair count
is below $10^8$. The modular calculation by itself cannot exclude
torsion at other primes or factors divisible by 27. The integral
calculation supplies those exclusions for the homology.

## 3. Realizing the homotopy type

The matching complex is simply connected by the
[eight-edge argument](four-row-cyclic-bottom.md#4-connectivity).
By (2) and Hurewicz it is 10-connected. Choose maps of 11-spheres
representing the generators in (2). On each torsion generator the
degree-three or degree-nine multiple is nullhomotopic, again by
Hurewicz. Extend those maps to the corresponding Moore spaces.
The Hurewicz map in degree 12 is onto by the
[one-above-bottom argument](four-row-top-spheres.md#1-a-disc-with-two-labels),
which also covers a nonfree bottom group. Choose the remaining sphere
maps from a basis in that degree. Their wedge induces an integral
homology isomorphism between simply connected CW complexes, hence a
homotopy equivalence. This proves (1). $\square$

The same argument and the [short table](four-row-closures.md) give
$M(3,4)\vee\bigvee^{39}S^5$ and
$M(3,8)\vee\bigvee^{925}S^9$ for reversed seams of lengths 4 and 7.

## Verification commands

Run `make check-four-nine` with Python 3.9+ and a C++17 compiler,
or run just the integral proof with the standard library.

~~~sh
python3 experiments/verification/check_four_row_nine.py
~~~

The two integral calculations together took about 51 seconds with
Python 3.12.14 and less than 400 MiB peak resident memory. The same
groups were also obtained with Python 3.9.6. All reductions are
recomputed from the graph. No pivot lists or precomputed ranks are
required.

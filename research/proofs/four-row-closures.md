# Three-torsion in short twisted four-row grids

**[PROVED, computer-assisted]** For $n\ge3$ start from the
four-row open grid $P_4\square P_n$. In the straight closure add
$(i,n)(i,1)$ for $1\le i\le4$, giving $P_4\square C_n$. In the
twisted closure add $(i,n)(5-i,1)$ instead. The vertices stay
distinct. Use ordinary matching complexes and reduced integral
homology. The following table lists all nonzero groups, writing
$k:a$ for $\mathbb Z^a$ in **dimension $k-1$**, with finite groups
indicated explicitly.

| $n$ | Straight | Twisted |
|---:|---|---|
| 3 | $4:41$ | $4:19$ |
| 4 | $5:2,\ 6:27$ | $5:\mathbb Z/3,\ 6:39$ |
| 5 | $7:141,\ 8:5$ | $7:164$ |
| 6 | $8:95,\ 9:42$ | $8:34,\ 9:31$ |
| 7 | $9:2,\ 10:869$ | $9:\mathbb Z/3,\ 10:925$ |

In particular the twisted examples at lengths four and seven cannot
be wedges of spheres. They do not settle the corresponding question
for open rectangles. Both order-three groups are in the degree
$\lceil(4n-4)/3\rceil$ and contain a spherical generator mapping
nontrivially to the complete graph. Indeed the initial rectangle
is a spanning subgraph, so the [detection theorem](detection.md)
gives such a map from a sphere. Its order in the twisted closure
is three by the table.

## Verification

Run the [two calculations](../../experiments/verification/check_four_row_closures.py)
using Python 3.9 or later with no third-party modules.

~~~sh
python3 experiments/verification/check_four_row_closures.py
~~~

For each graph check that the $7n$ edges are distinct. One calculation
installs all edges by [ordinary edge cones](../lemmas/edge-verification.md),
including the four final crossings. The second builds only the open
grid in reversed row order, retaining both end labels. It takes the
quotient by matches missing both vertices of any seam pair. The
[union rule](../lemmas/union-seam.md) applies also to these four edges
within one graph. For any matching of internal edges the possible
crossings form a simplex, acyclic in augmented chains when nonempty.
Filtering by the number of internal edges proves the quotient
equivalence. The two calculations share the integral cone and
unit-pivot code. They use no strip rank formulas.

For the remaining differential in each size $k$ the verifier
diagonalizes its integer matrix. Swap a nonzero entry into the first
position and make it positive. Reduce the remaining first-column
entries modulo this pivot by row operations. If a nonzero remainder
occurs, the next smallest pivot is smaller. Once the column is
clear, reduce the first row by column operations. With row and
column clear, if an entry in the remaining block is indivisible by
the pivot, add its row to the first row and repeat. The new remainder
again forces a smaller pivot. Otherwise record the pivot and pass
to the remaining block. These operations are unimodular and give
the checked invariant factors in divisibility order.

The rank of homology in size $k$ is the number of generators there
minus the ranks of the outgoing and incoming differentials.
The torsion is given by the nonunit invariant factors of the
incoming differential since the cokernel modulo homology is the
image of the outgoing differential, which is free. Both calculations
check every entry and every omitted degree in the table. No claim
about longer lengths follows from this finite calculation alone.

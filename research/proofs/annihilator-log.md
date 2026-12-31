# A logarithmic improvement for unrestricted graphs

**[PROVED, internal review]** Use the notation of
[Explicit common torsion annihilators](annihilator-upper.md).
In particular $p=i+1$, capacities $d\ge1$ are arbitrary and loops
and parallel edges are allowed. There is an absolute constant $C$
such that
$$
 \log_2\log_2\max(2,b_i)\le C\,p^3/\log(p+1).                 \tag{1}
$$
Here and below $\log$ means the natural logarithm. The previous
explicit bound remains available in every degree. We prove (1)
by reducing the number of exterior vertices to $O(p^2/\log p)$.

The later [ranking argument](annihilator-rankings.md) gives a
stronger upper bound. This route also splits the labelled chains
of a board, with a [linear degree criterion](annihilator-rows.md)
available for that purpose.

## 1. A labelled calculation on a bipartite graph

Call the two shores rows and columns. Use the augmented $d$-matching
chains in size grading. Label each matching by its row-degree vector
$q$, so the size is $|q|=\sum q_a$. Use only rows which occur in
the graph. Write $\partial_a$ for the component of the boundary
deleting an edge from row $a$. Then
$$
 \partial_a^2=0,\qquad
 \partial_a\partial_b=-\partial_b\partial_a\quad(a\ne b).
$$
These follow by deleting two edges in the two orders. In particular
a cycle in a single label is killed by every $\partial_a$.

For each label $q$ let $D(q)$ be the following labelled chain
complex. It has one generator in each label $q+1_J$, where $J$
is a subset of the rows with $q_a<d$. Its boundary is the signed
deletion of an element of $J$, ordered by the rows and with an
overall factor $(-1)^{|q|}$. Thus it is the complex of a separate
leaf at each of these rows, shifted by $|q|$, with an initial
occupancy of $q$. The term "label-preserving" below means exact
preservation of the degree vector.

Let $k\ge1$ and $u=k(k+2)$. Suppose the columns are partitioned
into two sets $P,Q$ and in **each** set the row neighbourhoods
satisfy
$$
 |N(W)|\ge \min\{(k+1)|W|,\ |W|+u\}
                   \quad\text{for every set of rows }W.              \tag{2}
$$

**Lemma.** Under (2) the integral labelled chain complex splits
as a direct sum of copies of $D(q)$ for $|q|\le k$ and a
label-preserving direct summand with no chains in sizes $\le k$.

**Proof.** First, every cycle of label $q$, $j=|q|\le k$, is a
sum of cycles of that label each avoiding all columns of some
matching covering the entire row set. The matching can depend
on the summand. For $j=0$, use Hall's theorem in $Q$.

For $j>0$, let $T$ be the support of $q$, of size at most $j$.
Restrict to the rows in $T$. The disjoint-block argument of
[§2 of the basic bound](annihilator-upper.md#2-arbitrary-graphs),
with $p$ replaced by $j$, works directly on cycles in these chains.
Each map preserves row labels on every nonzero image, since edges
are replaced within their rows and a repeated edge gives zero.
Expansion of the product of differences expresses a cycle itself
as a signed sum of cycles on smaller column sets. By induction they
are supported on at most
$$
 j(|T|+1)+|T|\le j(j+2)\le u
$$
columns. Fix such a cycle and denote its column support by $A$.

In $P$ choose $j+1$ matchings covering $T$ with mutually disjoint
column sets $R_1,\ldots,R_{j+1}$. Hall's theorem applies to $j+1$
copies of each row of $T$ by (2), since $|T|\le k$. In $Q$ we
want $j+1$ matchings covering **all** rows, whose column sets
$F_1,\ldots,F_{j+1}$ are disjoint on $A$. To do this give each
column in $Q\cap A$ one slot and each remaining column of $Q$
$j+1$ slots. Every row requires $j+1$ slots. For any row set
$W$, either it has at least $(k+1)|W|$ neighbouring columns
or at least $|W|+u$, in which case at least $|W|$ are outside
$A$. Both give enough slots. By Hall's theorem assign them.
After forgetting the slot numbers, the resulting bipartite
multigraph has row degrees $j+1$ and column degrees at most $j+1$.
It splits into $j+1$ matchings covering all the rows. Indeed pad
the shores to equal size and add edges with multiplicities to
make it regular, then take off perfect matchings by Hall.

For each $\nu$ collapse all edges of the $T$-board in columns
$$
 R_\nu\cup(F_\nu\cap A)
$$
to the chosen $R_\nu$ representative in their respective rows.
The maps are simplicial for every capacity, since row degrees
cannot increase and each used column in the affected set receives
just one representative. Their affected column sets are disjoint.
There are $j+1$ such maps, so the product of their differences
from the identity kills size $j$. Expand it on our cycle. Every
nonempty composite gives a cycle missing $F_\nu$ for each index
$\nu$ of the composite. Indeed the input uses only $A$, all
columns in $F_\nu\cap A$ are vacated and all new columns lie in
$P$. This proves the stated cycle assertion.

A cycle $z$ avoiding a full matching with representative edges
$e_a$ gives a label-preserving chain map $D(q)\to C$ by sending
the generator indexed by $J$ to
$$
 z\wedge\bigwedge_{a\in J} e_a.
$$
All resulting faces are legal, since the columns are new and
distinct and each selected row has spare capacity. The signs are
those of $D(q)$. Adding these maps proves that **any** cycle of
label $q$ is the image of the bottom generator by such a chain map.

Extract the summands in increasing size. Suppose the current
labelled direct summand $L$ has no chains below size $j$. Every
element of $L_q$ for $|q|=j$ is a cycle in the original complex.
For an integral basis of $L_q$, take the preceding maps and
compose with the projection from the original complex to $L$.
They give a map from a sum of copies of $D(q)$ which on the
bottom generators is the chosen basis.

Here is an explicit left inverse, also for $d>1$. For a coordinate
functional $\lambda$ on $L_q$ and $J=\{a_1<\cdots<a_h\}$ send
$x\in L_{q+1_J}$ to the coefficient
$$
 (-1)^{jh}\lambda(\partial_{a_h}\cdots\partial_{a_1}x)
$$
on the $J$-generator, and use zero on all other labels. This is
a chain map. Deleting $a_\ell$ first costs $(-1)^{\ell-1}$ by
anticommutation, in addition to the suspension sign. Any deletion
from outside the indicated cube that could enter it would have
to lower a coordinate from $q_a+2$ to $q_a+1$, and then
$\partial_a^2=0$ applies. Such a deletion cannot enter from
$q_a+1$ to $q_a$ at a row with $q_a=d$.

For all labels of size $j$ these projections and inclusions are
mutually inverse on the indicated direct sum. Their composite is
the identity on bottom generators, which determines the composite
on every higher generator by applying the successive partial
deletions to its possible target coordinates. In detail, any
coordinate in a target copy is read by deleting its set $J$ to
obtain its bottom coefficient. On a different source cube of the
same bottom size the result is zero unless the source has the
same set $J$ of added rows, forcing equality of bottom labels.
Thus the kernel of the projection gives a new labelled direct
summand with zero chains through size $j$. All bases exist over
the integers since the groups are subgroups of free abelian groups.
This proves the lemma. $\square$

## 2. Extracting a block

For all sufficiently large $p$, put $k=\lfloor\log p\rfloor$
and $L=16384p$. Suppose a bipartite graph has at most $4p$ rows
and at least $p^{3/2}$ columns, with no empty column. Then some
$2L$ columns admit a partition into sets $P,Q$ of $L$ each
satisfying (2) for every row that occurs on these columns.

To see this, at each stage with $m$ remaining columns, delete
any nonempty set $W$ of $h$ rows and all its remaining neighbours
if their number is less than
$$
 m\min\{1/2,128h\log p/L\}.
$$
Since $1-t\ge e^{-2t}$ for $0\le t\le1/2$, the final column
count is at least
$$
 p^{3/2}\exp(-256\cdot4p\log p/L)=p^{3/2-1/16}.
$$
Thus at least $2L$ remain for large $p$. No discarded row was
incident to any remaining column. Select two disjoint uniform
samples of $L$ columns by taking the first two blocks of a random
permutation. For each nonempty surviving row set $W$, the size
$Y$ of its neighbourhood in either sample has mean
$$
 \mu\ge\min\{L/2,128h\log p\}.
$$
The bound $\Pr(Y<\mu/2)\le e^{-\mu/8}$ follows directly by
assigning weights $1/2$ to neighbours and $1$ otherwise. The
mean product on a uniform sample without replacement is at
most the $L$-th power of the mean weight, since averaging any
two weights at fixed sum does not decrease the elementary
symmetric polynomial. Hence
$\mathbb E2^{-Y}\le(1-\mu/(2L))^L\le e^{-\mu/2}$, giving the
bound by Markov's inequality.

The sum of failure bounds over both samples and all nonempty
row sets is at most
$$
 2\left(2^{4p}e^{-L/16}+
 \sum_{h=1}^{4p}\binom{4p}{h}p^{-16h}\right)<1
$$
for large $p$. In a successful pair of samples,
$Y\ge\min\{L/4,64h\log p\}$. This implies (2), since
$L/4\ge4p+k(k+2)$ and $64\log p\ge k+1$.

## 3. Gluing and counting

Use [§1 of the basic bound](annihilator-upper.md#1-three-elementary-reductions).
There are at most $4p$ rows in the cover, at most $2p$ looped
vertices set aside, and at most $p$ additional parallel edges.
The remaining columns are independent and meet only the rows.
Extract disjoint blocks by §2 above until fewer than $p^{3/2}$
columns remain. The row sets occurring on the blocks may overlap.

The augmented chains on the full graph are the subcomplex of
the tensor product of the block chains with the chains of the
remaining edges obtained by bounding total occupancy at each row
by $d$. Every direct summand and every map in §1 preserves the
row labels, so the direct sums still apply after imposing these
bounds. In each tensor summand contributing in size $p$, at
most $p/(k+1)$ blocks use the residual summand of the lemma.
Replace each such residual summand by its entire block. The
old summand remains a labelled chain direct summand of the
enlarged one.

All other blocks supply copies of $D(q)$. These amount to a
total shift $s\le p$, reductions of the row capacities by a
vector of total size $s$, and some number of separate leaves
per row. As in [§4 of the basic bound](annihilator-upper.md#4-planar-graphs-of-arbitrary-capacity),
an exterior change of basis at every row reduces the leaves to
at most one per row, with further shifts and capacity reductions
of total size at most $p-s$ for contributing terms. No extra
edge multiplicities were created.

Thus it is enough to test graphs with $O(p)$ rows, $O(p)$
exceptional vertices, at most
$$
 p^{3/2}+2Lp/(k+1)=O(p^2/\log p)
$$
other columns, at most $p$ additional parallel edges and the
indicated shifts and capacity reductions. Labelling all slots
gives $2^{O(p^3/\log p)}$ choices including the extra data,
and each graph has $O(p^3/\log p)$ edges. The product of the
torsion orders in the indicated sizes annihilates all original
torsion, since subgroups and direct sums preserve common
annihilators. The Hadamard bound of
[§5 of the basic bound](annihilator-upper.md#5-size-of-the-products)
gives (1). $\square$

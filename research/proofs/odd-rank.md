# Simultaneous splittings at odd matching number

**[PROVED, computer-assisted for the small inputs]** Let $G$ be a finite loopless multigraph with
$\nu(G)=2k+1$, $k\ge1$, and fix any maximum matching $F$. All edges,
including parallel copies, are distinguished. Write
$R_W=G-V(W)$ for a matching $W$. We ignore all isolated vertices
when describing components of $R_W$. Put
$$
  T(G)=\operatorname{Tors}\widetilde H_k(M(G);\mathbb Z)
$$
at matching number $2k+1$. Its rank below means dimension over
$\mathbb F_3$ by the [integral structure theorem](odd-structure.md).

A **square component** is a graph on four vertices containing
a four-cycle, allowing any diagonals and repeated edges.
Let $\mathcal P$ consist of the matchings
$W\subseteq E(G)\setminus F$ of size $w\le k-1$ such that

* $\nu(R_W)=2(k-w)+1$, and
* $R_W$ is the disjoint union of square components and one graph
  $D$ of order seven and matching number three, or of order ten
  and matching number five, with $T(D)\ne0$.

In the second item the indicated order and matching number refer
to $D$ in both alternatives. Such a $D$ is connected. This is
clear at order seven from the first homology classification.
At order ten every component has a perfect matching. In a
disconnected positive example the first allowed homology would
require an odd component with torsion and all other components
even by the join formula. An odd matching number one gives a
free degree-zero group, and at matching number three a component
with a perfect matching has order six and no first torsion.
Thus the decomposition into $D$ and the square components is
unambiguous.

By [the detection result](odd-splitting.md#4-a-geometric-test-for-torsion),
every nonzero element of $T(G)$ has nonzero image under a map
$q_W$ with $W\in\mathcal P$. Indeed a detecting certificate of
type (B) has one small graph with torsion, as all first groups
of even square components are free. The present definition only
needs this implication. It does not require the paths in the
small-graph test.

## 1. A common wedge decomposition

Let $U_F$ be the contractible union of the closed stars of $F$
in $M(G)$, and put $X=M(G)/U_F$. The non-basepoint cells of
$X$ are the matchings containing no member of $F$ and meeting
every member of $F$. We refer to these as relative faces.

Take $W\in\mathcal P$ and let $F_W$ consist of the members of $F$
disjoint from $W$. Counting gives
$$
  2(k-w)+1\le |F_W|\le\nu(R_W)=2(k-w)+1.
$$
Hence the edges of $W$ each meet two members of $F$, all $2w$
members distinct. The other endpoints of these members of $F$
are distinct and missed by $F_W$. Among the nonisolated vertices
of $R_W$ the matching $F_W$ misses at most one, by the component
orders. For every $e\in W$ we may therefore choose $f_e\in F$
meeting $e$ and having its other endpoint isolated in $R_W$.

Suppose a relative face $\sigma$ contains $W$. Every edge in
$\sigma-W$ belongs to $R_W$. Removing $e\in W$ leaves a
matching disjoint from $f_e$, since its endpoint on $e$ can
no longer be occupied, its other endpoint is isolated in $R_W$,
and $W-\{e\}$ avoids both. Thus $\sigma-\{e\}$ belongs to
$U_F$. It follows that every relative subface of $\sigma$
still contains $W$.

Consequently the set
$$
         \mathcal S(\sigma)=\{W\in\mathcal P:W\subseteq\sigma\}
$$
is the same for a relative face and every relative subface.
For each set of certificates $\mathcal S$ take the corresponding
cells together with the basepoint of $X$, obtaining a subcomplex
$X_{\mathcal S}$. There is an actual finite wedge decomposition
$$
                 X=\bigvee_{\mathcal S}X_{\mathcal S}.
                 \tag{1}
$$
In particular this is simultaneous in all dimensions. For any
matching $U$ which is a union of members of $\mathcal P$, let
$X[U]$ be the subwedge of cells containing $U$ together with the
basepoint. If a proposed union fails to be a matching, set $X[U]$
equal to the point. Projection to $X[U]$ acts diagonally on
relative cells, retaining precisely the cells containing $U$.
These projections commute and the product of two is the projection
associated to the union. For the empty union take the identity.

For $1\le u=|U|\le k$ and $U$ a matching, the set $F_U$ of
members of $F$ disjoint from $U$ has at least $2(k-u)+1$
members. Relative faces containing $U$ are exactly
$U\cup\tau$ for $\tau$ outside $U_{F_U}$ in $M(R_U)$.
All faces obtained by omitting an edge of $U$ go to the basepoint,
by the preceding argument for a member of $\mathcal P$
containing the omitted edge. Thus $X[U]$ is homeomorphic to
$$
 \frac{\Delta(U)*M(R_U)}
 {(\partial\Delta(U)*M(R_U))\cup(\Delta(U)*U_{F_U})}
 \ \cong\ \Sigma^u\big(M(R_U)/U_{F_U}\big).
 \tag{2}
$$
In the second homeomorphism record the individual weights of the
$u$ vertices of $U$ and the total remaining weight, giving a
$u$-simplex with its entire boundary collapsed. Normalize the
remaining coordinates to a point of the second factor whenever
that weight is positive. The quotient collapses also all points
where that factor is based, giving exactly the smash product.
When $u=1$, the term $\partial\Delta(U)*M(R_U)$ is $M(R_U)$.
For $u=0$ use $X[\varnothing]=X$.

Under (2) the homology projection to $X[U]$ is $q_U$ in first
allowed degree up to suspension orientation. This follows by
writing $U$ first in the relative lists and deleting it. The case
$\mathcal S=\varnothing$ of (1) has torsion-free degree $k$, by
detection. These conclusions use actual homotopy decompositions
before passing to homology.

## 2. Intersections and the upper intervals

Consider a nonempty collection of members of $\mathcal P$ and
their union $U$. We claim that
$$
  \operatorname{Tors}\widetilde H_k(X[U])\ne0
          \quad\Longleftrightarrow\quad U\in\mathcal P.
          \tag{3}
$$
If $U$ is not a matching, or has size greater than $k+1$, the
left side is zero. At size $k+1$ there is at most one cell of
dimension $k$. Any cell of dimension $k+1$ in this subwedge
has that face exactly once with coefficient $\pm1$. Thus the
group is free even in this boundary case.

For $u\le k$ use (2). Nonzero torsion forces
$\nu(R_U)=2(k-u)+1$, since larger even matching number gives a
free first group or vanishing, and larger odd matching number gives
vanishing. In particular $u\le k-1$. Fix a member $W$ of the
collection and examine the removal of $U-W$ in $R_W$. Each
edge removal here means deleting both endpoints. Within any
component with $l$ removed edges the matching number drops by
at most $2l$. Equality must hold separately in every component
because it holds for the sum.

In a square there is at most one removal, and its two remaining
vertices must be nonadjacent. Thus one can remove precisely a
copy of a diagonal with its opposite diagonal absent. The removed
diagonal cannot be used in the restricted perfect matching
$F_W$. Conversely, any such choice leaves only isolated vertices
in that component. More intrinsically the removable edge is one
whose complementary pair of vertices does not span any edge.
This description is independent of the chosen spanning four-cycle
and excludes both directions when both diagonals are present.

From the seven-vertex $D$ no removal can occur. Any removal
would leave matching number at most one under the equality just
proved, with torsion-free first allowed homology. The remaining
square factors cannot supply torsion. From a ten-vertex $D$ at
most one removal can occur for the same reason. A single removal
of $e$ leaves matching number three. Torsion requires that
$D-V(e)$ have seven nonisolated vertices supporting a copy of $J$
by the first-degree classification. The eighth vertex is isolated.
Such an $e$ cannot lie in the restricted perfect matching of
$D$, since the remaining four matched edges would survive.
This proves that the new remaining graph again has the form
required in $\mathcal P$. Conversely, for every member of
$\mathcal P$ formula (2) and the integral join formula give
nonzero torsion. This proves (3).

In fact, for any fixed $W\in\mathcal P$, all larger members
containing $W$ are obtained by the independent choices just
described. In each square choose no edge or one copy of the
unpaired diagonal. In a ten-vertex component choose no edge or
one edge $e$ with $D-V(e)$ of type $J$, counting copies separately.
In a seven-vertex component make no further choice. The necessity
follows by applying the argument to $W\subseteq U$. Sufficiency
follows because the chosen components are disjoint, the new edges
are outside $F$, and each selected edge reduces its component's
matching number by exactly two and leaves precisely the required
residual form. Hence the upper interval is a product of these
one-step choices.

Every summand in (1) with nonzero degree-$k$ torsion now has a
unique largest active member $U\in\mathcal P$. Indeed take
the union of its nonempty set of active certificates. This union
is a matching, and the summand lies in $X[U]$. By (3) the union
is itself a member of $\mathcal P$, so the active set is exactly
$\{W\in\mathcal P:W\subseteq U\}$. It follows that the rank of
the part unique to $W$ is the rank for $X[W]$ less the sum of
the unique ranks for its strict supersets. This is an equality
of ranks of actual direct summands, also when parallel edges are
present.

## 3. A nonnegative counting formula

For a seven-vertex component $D$ in the definition of $\mathcal P$
put $\rho(D)=1$. For a ten-vertex one set
$$
 \rho(D)=t(D)-\#\{e\in E(D):D-V(e)\text{ is of type }J\}.
 \tag{4}
$$
Here $t(D)$ is the second-torsion rank. The count includes every
parallel copy. Type $J$ means exactly seven nonisolated vertices
after simplification with a copy of the graph $J$ in the
[first degree theorem](first-torsion.md). Both quantities in (4)
can be computed on the simplification without changing their
**difference**, by [the duplication formula](second-cores.md#1-reductions-and-an-exact-large-graph-formula).
Only a bounded graph calculation is needed, regardless of $k$
or multiplicities.

Let $a(W)$ be the number of square components in $R_W$ whose
underlying simple graph is $K_4$, and denote its distinguished
component by $D_W$. Then
$$
 \boxed{\displaystyle
 \dim_{\mathbb F_3} T(G)=
       \sum_{W\in\mathcal P} 2^{a(W)}\rho(D_W).}                \tag{5}
$$
In particular $\rho(D)\ge0$. The right hand side is independent of
the choice of $F$. The membership tests on $D$ are finite subgraph
tests by [the obstruction theorem](odd-obstructions.md).

**Proof.** In a square component $C$ the vertices of $M(C)$ can
be grouped by the three ways of partitioning four vertices into
two pairs. Each possible pairing contributes a complete bipartite
graph of copies on the two sides. For an absent side this is just
a set of isolated vertices. At least two of the pairings have
both sides present. Hence the reduced zero-th rank is
$$
 c(C)=2^{[C_{\rm simple}=K_4]}+r(C),
$$
where $r(C)$ is the number of edge copies whose complementary
pair is absent. If the last pairing has both sides present,
there are three connected components. Otherwise the two connected
components and $r(C)$ isolated vertices give the stated rank.

The rank for $X[W]$ is $t(D_W)\prod_C c(C)$, using $t=1$ for
a seven-vertex $D_W$. On the upper interval of $W$ take the
sum of the proposed weights $2^{a(V)}\rho(D_V)$ over $V\supseteq W$.
For each square the option of no further choice contributes
$2^{[C_{\rm simple}=K_4]}$. Each of the $r(C)$ ways to remove a
diagonal contributes one and eliminates this square. For a
ten-vertex $D$ we have the option of weight $\rho(D)$, together
with one option of weight one for every occurrence counted in
(4). The sum is exactly $t(D)$. A seven-vertex $D$ contributes
one. These choices are independent by §2. The sum on the whole
upper interval is therefore exactly the rank for $X[W]$.

Downward induction from maximal members shows that each proposed
weight equals the actual rank of the unique summand for that
member in (1). This proves nonnegativity, including (4) by taking
$G=D$ and $W$ empty. Detection now proves (5). $\square$

For example, choose $J$ and $k-1$ disjoint squares. Each square
with both diagonals contributes a factor of two. Each with just
one diagonal of multiplicity $m$ contributes $m+1$ through the
option of keeping the square and the $m$ ways of deleting that
diagonal. These factors also follow directly from the join formula.
The theorem applies without any assumption that $G$ itself is a
disjoint union of small graphs. The [test program](../../experiments/verification/check_odd_rank.py)
compares (5) against integer boundaries of entire graphs.

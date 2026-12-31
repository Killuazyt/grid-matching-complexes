# Equality in the line graph connectivity bound

**[PROVED, internal review]** This note addresses the first two
questions of [Haxell, Narins and Szabó, §5](https://arxiv.org/pdf/1401.0169v3#page=24)
(HNS). It also gives the rank, a basis, and a splitting in the first possible
degree. See the [link counterexamples](ryser-links.md) for the third
question and [the source comparison](../../docs/line-graphs.md) for scope.

## 1. A criterion involving only incidence and connected components

Let $H$ be a finite $r$-uniform hypergraph, $r\ge2$, allowing repeated
edges. The graph $J$ is **any** subgraph of the simple line graph
$L(H)$. Write $X=I(J)$ for its independence complex. In particular
$X=M(H)$ for $J=L(H)$. Fix $F\subseteq V(J)$ consisting of $rp$
pairwise disjoint hyperedges, $p\ge1$. They must be disjoint in $H$
even when adjacencies have been omitted in $J$.

For $x\in V(J)$ put $D(x)=N_J(x)\cap F$. For an $r$-subset $B$ of
$F$ form the graph

$$
R_B=\overline{J[\{x:D(x)=B\}]}.
$$

Thus vertices of $R_B$ meet each member of $B$ once, and its edges
are pairs that may be used together in $X$. For the full line graph
the latter condition means disjointness. Make the following choices.

1. Partition $F$ into $p$ blocks $B_i$ of size $r$.
2. For each $i$ choose the vertex set $C_i$ of one connected component
   of $R_{B_i}$. An empty graph gives no choice.
3. Keep the choice if

$$
  \forall y\in V(J)\setminus\bigcup_i C_i,\quad
  \exists i\quad C_i\subseteq N_J(y). \tag{1}
$$

Count the choices as unordered families, and let $s$ be their number.
All steps are finite graph tests.

**Theorem 1.** With integral coefficients,

$$
\operatorname{conn} X\ge p-2,\qquad
\widetilde H_{p-1}(X)=\mathbb Z^s,\qquad
\operatorname{conn} X=p-2 \ \Longleftrightarrow\ s>0.
$$

Here $\operatorname{conn}$ means homotopy connectivity, with value
$-2$ for the empty space, $-1$ for a nonempty disconnected space and
$\infty$ for a contractible complex. For $p=2$ the fundamental group
is free of rank $s$. In each retained choice select any $x_i\in C_i$
and any $f_i\in B_i$. The boundary of the cross-polytope

$$
 \{x_1,f_1\}*\cdots *\{x_p,f_p\}
$$

where each two-point set is discrete, lies in $X$. Its fundamental
cycles, one per choice with arbitrary orientations, form an integral
basis in the indicated degree. For $p=1$ use the difference of points.

For $J=L(H)$ take any maximum matching for $F$. If $\nu(H)$ is positive
and divisible by $r$, this characterizes exact equality in
$\operatorname{conn} M(H)\ge\nu(H)/r-2$. A nonintegral right hand
side cannot be an equality. With no edges the complex has empty
realization and equality holds. The rounded bound when $r$ does
not divide the matching number is a separate question.

### Proof

Let $U$ be the union of the closed stars in $X$ of all $f\in F$. This is [Barmak's star cluster](https://arxiv.org/pdf/1007.0418#page=5).
The intersection for any nonempty subset of $F$ is the star of that
subset, since $X$ is flag and $F$ is a face. All these stars are
cones. The nerve is a simplex, so $U$ is contractible. In particular
the CW quotient $X/U$ has the homotopy type of $X$. A face $\sigma$
lies outside $U$ precisely when

$$
 \bigcup_{x\in\sigma} D(x)=F. \tag{2}
$$

Each $D(x)$ has size at most $r$, since the members of $F$ are
disjoint. Thus every relative face has at least $p$ vertices. This
also proves the lower bound $\lceil |F|/r\rceil-2$ for arbitrary
nonempty matchings. For the rest of the proof use $|F|=rp$.

Equality in the size estimate forces a partition into $r$-sets, with
one transversal $x_i$ per block. It uses exactly one vertex in each
edge of $B_i$ and all its vertices are thereby accounted for. Hence
any two choices in distinct blocks are disjoint in $H$ and compatible
in $X$. In particular the choices within a fixed partition are
independent. Order blocks by their least elements in a fixed order
on $F$ and orient the size-$p$ faces by this order.

A size-$(p+1)$ face with at least one relative size-$p$ facet is the
extension of such a tuple by $y$. Deleting $x_i$ instead of $y$
leaves a relative facet exactly when $D(y)\supseteq B_i$, equivalently
$D(y)=B_i$. This can happen for at most one $i$. In that case we may
order $y$ immediately after $x_i$, and the two induced terms have
opposite signs. They identify tuples differing in one coordinate
by an edge of $R_{B_i}$. Every such replacement gives a relation
because the other coordinates are disjoint from this entire block.
With no second relative facet the tuple is set to zero.

After the identifications the classes are precisely the products of
components $\prod_i C_i$. Within such a product a tuple is set to
zero exactly by a compatible extension from outside $\bigcup_i C_i$.
Indeed an extension from a chosen component permits replacement, and
an extension from another component of the same block would be
incompatible with the chosen vertex in that block. There is an
outside vertex compatible with a whole tuple if and only if for
each $i$ it is compatible with at least one element of $C_i$. The
choices are independent. This proves (1) and the rank formula in the
relative complex, hence also for reduced homology. The stated cycle
has just one facet outside $U$ and maps to the assigned generator.

For $p=1$ reduced degree zero tests connectedness. For $p=2$ collapsing
$U$ gives one vertex, with a loop per relative edge. A triangle gives
a trivial word, a single letter, or a word identifying two directed
loops, by the same signed facet analysis. This gives precisely the
claimed free group. For $p\ge3$ the quotient has no cells in dimensions
$1,\ldots,p-2$ and Hurewicz identifies the first possible homotopy
group with the homology just computed. This proves the equivalence in
all cases. $\square$

## 2. What splits geometrically

For each retained choice $c$ put $K_{c,i}=I(J[C_i])$, and let
$Y_c=\prod_i |K_{c,i}|$. Each factor is nonempty and path connected
since its one-skeleton is $R_{B_i}[C_i]$. Remove from $X$ the
size-$p$ faces in the retained classes and all their cofaces. The
remaining subcomplex $X_0$ contains $U$.

**Theorem 2.** $X_0$ is $(p-1)$-connected. For $p\ge2$ there is a
homotopy equivalence

$$
 |X|\simeq |X_0|\ \vee\ \bigvee_c
 \left(S^{p-1}\vee\Sigma^{p-1}Y_c\right).
$$

For $p=1$ there is instead the disjoint union of $|X_0|$ and the
$Y_c$. In particular for the full line graph of a *simple graph*
and $p\ge2$, the extra summands are just $s$ spheres $S^{p-1}$.

**Proof.** The relations on the remaining generators are unchanged.
A removed size-$(p+1)$ face can only have relative size-$p$ facets
in a single retained class. Apply the last paragraph of the proof
of Theorem 1 to $X_0/U$.

The join $K_c=\mathop{*}_i K_{c,i}$ lies in $X$ by disjointness
between blocks. Every coface of a size-$p$ face of class $c$ lies
in $K_c$ by (1). Conversely every face of $K_c$ using each factor
contains such a tuple. Its other faces miss a block and hence lie
in $U$. In particular distinct joins meet only in $U$. Collapsing
$U$ splits off each join with its missing-factor subcomplex collapsed.
For $p\ge2$ use join weights in the standard simplex. The quotient is

$$
 (\Delta^{p-1}\times Y_c)/(\partial\Delta^{p-1}\times Y_c)
 \cong S^{p-1}\wedge(Y_c)_+ ,
$$

where the plus adds a disjoint basepoint. For one suspension this is
the unreduced suspension with poles identified. Identifying the two
points in a path connected CW complex adds a circle up to homotopy
by the homotopy pushout, and the other suspensions preserve wedges.
For $p=1$ the missing-factor subcomplex has empty realization and
each $Y_c$ is a whole component. This explains the two formulations.
Finally, between two disjoint edges of a simple graph any transversal
has at most one disjoint transversal, so $K_{c,i}$ is a point or a
closed interval. $\square$

## 3. The graph theorem

**Theorem 3.** Let $G$ be a finite loopless multigraph. Exact equality

$$
 \operatorname{conn} M(G)=\nu(G)/2-2
$$

holds if and only if there is a family of pairwise vertex-disjoint
copies of $P_4$ and $C_4$ such that every edge of $G$

* is incident to an interior vertex of a selected path, or
* has both ends in the vertex set of a single selected cycle.

The copies need not be induced. In particular both diagonals of a
selected square are allowed. Every such family has size $\nu(G)/2$.
In the equality case it can be chosen to contain any prescribed maximum
matching, two opposite or outer edges per member.

**Proof.** In the forward direction use that matching in Theorem 1.
A singleton $C_i=\{x\}$ gives a path with middle edge $x$. A
nonsingleton component contains two disjoint transversals, giving a
square. Every edge in the component is internal to those four
vertices. Any other edge required by (1) to meet every transversal
of that component has to meet both disjoint ones, so is internal
as well. This accounts for every edge.

Conversely choose the outer or opposite edges as $F$. A matching
can use at most two edges per selected path via its middle vertices
and at most two internal to each square. Thus $F$ is maximum. Use
the middle edge of each path as a singleton component. A disjoint
transversal would join its two leaves and violate the covering
condition. In a square use the component of the other two opposite
edges, which consists of them and their parallel copies. Every
internal edge outside that component meets both opposite edges
and all their copies. Parallel copies of a path middle edge meet
the chosen one. Condition (1) follows and Theorem 1 applies. For the
empty graph take the empty family. $\square$

This reduces to [HNS Theorem 1.5](https://arxiv.org/pdf/1401.0169v3#page=5)
in the bipartite case. For example $K_4$ has equality with three
components in its matching complex. Omitting the diagonals from
the second alternative would exclude this example.

**Arbitrary $J$.** The necessity in [HNS Theorem 3.3](https://arxiv.org/pdf/1401.0169v3#page=10)
also follows. If $C_i$ contains two geometrically disjoint
transversals, use their square as before. In a bipartite graph all
internal edges are parallel to square edges. Otherwise every pair
in $C_i$ intersects. Use any $x\in C_i$ as a path middle edge.
The other elements of $C_i$ meet an interior vertex and are
$J$-adjacent to each member of $B_i$ by definition of $D$. The
edges accounted for by (1) at this path are $J$-adjacent to $x$,
so they too are at home there in the terminology of HNS. Every
required incidence within a chosen path or cycle is an adjacency
in $J$ since it is between a transversal and an edge of its block.
For a criterion in both directions with omitted adjacencies use (1).

## 4. Counting example

Take a graph $A$ on $2p$ vertices and attach one new leaf at each
vertex. Use the pendant edges as $F$. A block can be used precisely
when its original two vertices span an edge of $A$, and has a
unique transversal for simple $A$. Each perfect matching of $A$
now satisfies (1) and these are all the possibilities. Thus the
bottom rank is the number of perfect matchings in $A$. More generally
for a simple $r$-uniform $A$ on $rp$ vertices attach $r-1$ private
vertices per vertex to make a pendant $r$-edge. The identical
argument counts perfect hypergraph matchings.

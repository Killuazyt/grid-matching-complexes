# Reducing a vertex-minimal graph with torsion

**[PROVED, internal review]** Throughout, a matching is an ordinary
matching. The arguments are valid in the planar class or, more
generally, any minor-closed family in the parts which use only
minor operations. The enumeration below uses the planarity of an
added edge at a vertex of degree two.

Suppose every simple planar graph with fewer than $n$ vertices has
torsion-free integral matching homology in every degree. The same
then holds for loopless planar multigraphs of smaller order. In fact
adding a parallel copy of $ab$ wedges on the suspension of
$M(G-a-b)$, since the base is in the cone of the old edge $ab$.
Induct on the number of extra copies. Isolated vertices have no
effect. All chains below are augmented, with size $k$ in degree $k$
representing dimension $k-1$. In particular the edgeless graph has
a single free generator in size zero.

**Theorem.** To test all simple planar graphs of order $n$ for
torsion it suffices to test

* all connected simple planar graphs of order $n$ and minimum degree
  at least three, and
* for $4\le m<n$, all connected simple planar graphs $H$ of order
  $m$ and minimum degree at least three. For each selection of
  $n-m$ distinct edges **keep** the edges and add one vertex
  adjacent just to the endpoints of each selected edge.

Moreover, if no graph in the second list has torsion, every
order-$n$ simple planar graph with torsion is on the first list.
Representatives of all plane embeddings may be used, with repetitions
of abstract graphs allowed.

## 1. Leaves, splits and twin vertices

Disconnected graphs are harmless by the join formula and integral
Künneth, since the factors have free homology. If a vertex is a leaf,
collapse the star of its edge. Each other edge at the opposite
endpoint gives the suspension of its link as a wedge summand. The
links come from smaller graphs. Indeed no two of the competing edges
can coexist and each link lies in the collapsed star.

Here are two further reductions. If $D$ has two distinct marked
vertices $a,b$, write $D/ab$ for the graph identifying them, dropping
any resulting loop and retaining parallel copies. There is an equality
of complexes on the inherited edge labels

$$
 M(D/ab)=M(D-a)\cup M(D-b).                                      \tag{1}
$$

A matching on the right uses at most one of the two vertices and
does not use the edge between them. The intersection is $M(D-a-b)$.
Denote the augmented chains of the two pieces and their intersection
by $A,B,C$ respectively. The cone of the difference of the two
inclusions $C\longrightarrow A\oplus B$ computes the chains of
(1) up to quasi-isomorphism, by the short exact sequence for a union.

**Adjacent vertices of degree two.** Let $x,y$ be adjacent vertices
of degree two with other neighbours $a,b$ and put $D=G-x-y$.
Take the quotient by the contractible closed star of the edge $xy$.
The relative chains are precisely the chains with a factor $ax$,
$yb$ or both. If $a\ne b$, these are
$$
 A[1]\oplus B[1]\oplus C[2]
$$
with the additional differential from $C$ given by the two inclusions
with opposite signs. Indeed the boundary of the ordered pair of
special edges is their difference. This is the suspension of the
preceding cone up to signs. Hence its homology is the shifted
homology of $M(D/ab)$. The graph $D/ab$ is a planar multigraph
minor by contracting the path from $a$ to $b$. If $a=b$ the pair
term is absent and both singleton terms use $M(D-a)$. In either
case the homology is free.

**Two vertices of degree two with identical neighbours.** Let
$x,y$ now be nonadjacent with the same distinct neighbours $a,b$.
Put $D=G-x-y$. We may again identify $a,b$ in $D$ by contracting
a path through $x$ after removing $y$.

The local matching complex on the four edges consists of two
disjoint intervals, with ordered endpoint pairs
$(a x,b y)$ and $(a y,b x)$. Keep the first interval including
the empty generator. Replace the two vertices of the second
interval by their differences from the corresponding vertices
of the first. Replace the second oriented 1-simplex by its
difference from the first. These are unimodular changes of basis
preserving the sets of occupied vertices among $a,b$. Thus they
remain valid after adjoining the edges of $D$, ordering the four
local edges first. The retained summand gives exactly $D$ with a
single pendant edge at each of $a,b$, already dealt with by the
leaf argument. The difference summand has the complex of the last
display with the same signed inclusions, since the endpoint
differences have zero augmentation. This proves freeness.

## 2. Completing all remaining vertices of degree two

If $x$ has neighbours $a,b$ and $ab$ is absent, add $ab$. This is
planar by drawing close to $a,x,b$. The base of the cone introduced
by this addition is $M(G-a-b)$, and is in the star of $ax$ in $M(G)$
since $x$ is isolated after deleting $a,b$. Hence

$$
 M(G+ab)\simeq M(G)\vee\Sigma M(G-a-b).                           \tag{2}
$$

For a nonempty link this follows by the null attachment, with
the empty case adding an isolated point. By the smaller-order
hypothesis, adding or deleting $ab$ has no effect on the presence
of torsion.

Now take a graph of order $n$ with torsion. The set $X$ of its
vertices of degree two is independent, and the associated unordered
pairs of neighbours are distinct by Section 1. None of the pair
endpoints belongs to $X$. Add the missing edges between each such
pair to obtain $G^+$ and call the set of **all** these pair edges
$F$, including those present originally. Formula (2) applies one
edge at a time. The graph $G^+-F$ still has torsion. For each
$v\notin X$ its degree in $G^+-F$ equals its degree in
$H=G^+-X$, since the lost edges at $v$ are in bijection with its
neighbours in $X$. This degree is at least three. Otherwise $v$
had a neighbour in $X$ (its degree in $G^+$ was at least three)
and $G^+-F$ would have a leaf or adjacent degree-two vertices.
The degree is positive in that case. Also $H$ is connected, since
a passage through any vertex of $X$ can be replaced by its pair
edge.

When $X$ is nonempty, $G^+$ is exactly the decoration of this
core $H$ by the selected edges $F$. It has torsion by (2). This
proves the reduction. There is **no** lower degree condition on
$H-F$. In the degree comparison above it is $G^+-F$ that still
contains all the vertices of $X$. $\square$

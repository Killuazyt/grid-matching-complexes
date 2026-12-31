# Smaller tests for torsion by eliminating faces in order

**[PROVED, internal review]** Write $p=i+1\ge1$ and let $d\ge1$ be
an integer. Give each vertex $v$ of a finite multigraph $G$ an
integer capacity $d_v\ge d$. A loop counts twice. Write
$M_{\mathbf d}(G)$ for the simplicial complex of edge sets respecting
the capacities and $M_d(G)$ for equal capacities. Edges are
distinguished. Use augmented integral chains graded by face size.
Thus size $p$ gives reduced homology in dimension $i$.

Let $b_{i,d}$ be the least positive common torsion annihilator in
degree $i$ at constant capacity $d$. Use superscripts $\mathrm{pl}$
for planar and $\mathrm{sp}$ for simple planar, with **simple**
excluding loops and parallel edges. Set
$L(b)=\log_2\log_2\max(2,b)$ and $x=p/d$.

**Theorem.** The following bounds hold.
$$
 L(b_{i,d})\le600x^2,\qquad
 L(b_{i,d}^{\mathrm{pl}})\le380x,\qquad
 L(b_{i,d}^{\mathrm{sp}})\le2280p/d^2 .                         \tag{1}
$$
In each case **one and the same integer** within the bound works
for all assignments $d_v\ge d$, including unequal capacities.
In particular the least uniform $b_i$ of
[Ai, Ramos and Shi, Question 8.1](https://arxiv.org/pdf/2611.27657v2#page=25)
satisfies $L(b_i)\le600(i+1)^2$. There is no dependence on a
finite enumeration in this proof. The quantities on the right
bound the double logarithm. The actual annihilator is a finite
product specified below.

For equal capacities, as $p/d$ or $p/d^2$ respectively tends to
infinity, the two planar bounds are sharp in order, with absolute
constants. In fact a single planar bipartite graph in the class
has a torsion element of the corresponding double exponential order.
See [the constructions](capacity-realization.md). A quadratic
versus linear gap in $p/d$ remains for unrestricted multigraphs.

## 1. A small vertex cover or vanishing

Remove individually forbidden edges. Greedily take a maximal
family $A$ of pairwise vertex-disjoint edges, allowing loops.
Its set of endpoints is a vertex cover $R$ of size $r$. A loop
has just one endpoint here. If $rd/2>2p$ there is no homology
in size $p$.

Indeed for each face $\sigma$ of size at most $p$, restrict the
complex to $\sigma\cup A$. A non-loop edge of $A$ is a cone
point if both its endpoints are below capacity in $\sigma$.
A loop of $A$ is a cone point if its endpoint has at least two
unused slots there. This follows by adjoining the edge to an
arbitrary face of the restriction, since no other edge of $A$
uses one of its endpoints. Failure of these sufficient tests
would cost at least $d$ incidences per non-loop edge and
$d_v-1\ge d/2$ per loop (a retained loop has $d_v\ge2$).
The total available is at most $2p$. Thus each restriction
is a cone. The restrictions are nested on subfaces. Starting
at the empty face, fill the cycle $\sigma-h\partial\sigma$
within the assigned cone to define $h\sigma$. This gives a chain
homotopy from the augmented identity to zero through size $p$.

Hereafter $r\le4p/d$. Call a vertex **constrained** if its
degree in the entire remaining graph exceeds its own capacity.
Every vertex outside $R$ is loopless and all its neighbours lie
in $R$. Let the $N$ constrained vertices outside $R$ be columns,
and the vertices of $R$ rows. Edges from rows to columns are
called board edges.

## 2. A map for a single initial segment

Suppose
$$
                         Nd>2p+r .                            \tag{2}
$$
We prove that the identity on size-$p$ homology is a signed
sum of maps factoring through proper subgraphs with the same
capacities. Order the edges so that all board edges at a given
row occur consecutively. Give faces the increasing orientation
and order size-$p$ faces lexicographically by their increasing
lists.

Fix one such face $\sigma=(s_1<\cdots<s_p)$. We will fix every
edge of $\sigma$. For column $c$ let $k_c$ count these fixed
edges there. Give that column $d_c-k_c$ slots, allowing zero.
At row $a$ split the board edges **outside** $\sigma$ into
$k_a+1$ ordered intervals cut by its $k_a$ board edges in
$\sigma$. Empty intervals are allowed. Both $\sum_c k_c$ and
$\sum_a k_a$ equal the number of board edges in $\sigma$.

Start with every column present. At each row with a remaining
board edge outside $\sigma$, take as its choices the columns of
the first interval still containing such an edge. Seek an assignment
of one choice per such row to a slot of its chosen column. If no
assignment exists, Hall's theorem gives a row set $A'$ with choice
union $D$ such that
$$
                 \sum_{c\in D}(d_c-k_c)<|A'|.
$$
Discard all columns in $D$ for purposes of the assignment and
repeat. Each row in $A'$ loses its whole current interval.
It can be charged at most $k_a+1$ times. Since discarded sets
are disjoint, the total number discarded is at most
$$
       \frac{\sum_c k_c+\sum_a(k_a+1)}{d}\le\frac{2p+r}{d}.
$$
This also handles full columns. Each current choice set is nonempty,
so the process terminates. By (2) a nonempty set $Y$ of columns
remains upon success.

In each assigned row choose one actual edge from its first
remaining interval to its assigned column. Replace every board
edge outside $\sigma$ from that row into $Y$ by this edge.
Fix all other edges, including all edges in discarded columns.
The result is a simplicial self-map $f_\sigma$. Degrees cannot
increase at rows. Each column in $Y$ has at most $k_c$ fixed
edge images and at most $d_c-k_c$ further images. Its original
degree was strictly greater than $d_c$, so some edge is absent
from the image. Thus $f_\sigma$ factors through deletion of an
edge.

If $\tau=(e_1<\cdots<e_p)$ precedes $\sigma$, take the first
difference $e_j<s_j$. The common prefix is fixed. The image
of $e_j$ is still below $s_j$, since any change is within its
row to the same interval or an earlier one, and the board edges
of that row are consecutive. Unless there is a repeated image
the new set contains the common prefix and at least $j$ edges
below $s_j$. Its sorted list is lexicographically earlier than
$\sigma$. Repeated images give the zero chain.

Write the faces as $\sigma_1,\ldots,\sigma_m$ in order. The map
$1-f_{\sigma_j\#}$ sends the span of the first $j$ into the
span of the first $j-1$. Hence, acting from the right first,
$$
       (1-f_{\sigma_1\#})\cdots(1-f_{\sigma_m\#})=0
                          \quad\text{in size }p .             \tag{3}
$$
We may assume $m>0$. Every factor is a chain map. On homology
expand the product and move the identity term to the other side.
Each other term factors through a proper subgraph. In particular
the group is a **direct summand** of a finite direct sum of
proper subgraph groups, by assembling the factorizations and
putting the signs on the return maps. This uses no common ranking,
commutation or simultaneous triangularity of the maps.

Induct on the number of edges. It now suffices to treat graphs
whose set $B$ of constrained vertices has size
$$
           |B|\le r+N\le4p/d+(2p+4p/d)/d\le10p/d.             \tag{4}
$$
Each deletion preserves simplicity or planarity whenever present.
All bounds apply afresh to the smaller graphs.

## 3. Forcing saturation and removing multiplicities

Any edge entirely outside $B$ is a cone point. Otherwise all
vertices outside $B$ impose no restrictions. One can split their
incident edges off at that end to separate leaves without changing
the complex. Let $C\subseteq B$ consist of vertices with at least
one such edge and put $A=B\setminus C$.

Choose one designated leaf edge for every $c\in C$. When $C$
is nonempty the union of their closed stars is contractible.
Each nonempty intersection is the closed star of the corresponding
set, since the chosen edges use distinct constrained vertices
and may be added together whenever they may be added individually.
The nerve is a simplex. The faces outside this union omit all
designated edges and **saturate every vertex of $C$**.

In a surviving face let $P$ be all its edges incident with $C$.
Removing any edge of $P$ puts the face inside the union. Thus for
each feasible choice of $P$ saturating $C$ and omitting the
designated edges there is a separate relative chain summand.
It is the complex on $G[A]$ with capacities decreased by the
incidences of $P$, shifted in size by $|P|$. Put those edges
first for the orientation. In the quotient space this is a wedge
of the $|P|$-fold suspensions, since the join of the simplex on
$P$ with the residual complex has its entire boundary-simplex
join collapsed. For the residual complex with just the empty
face use a sphere of dimension $|P|-1$, including the convention
for zero-spheres. When $C$ is empty simply use $P=\varnothing$.
In a summand contributing to size $p$,
$$
                         d|C|\le2|P|\le2p .                    \tag{5}
$$

For simple planar input, every vertex of $A$ originally has
degree at least $d+1$ in the simple planar graph on $B$.
Consequently $(d+1)|A|\le6(|A|+|C|)$. For $d\ge7$ this gives
$|A|\le12p/(d(d-5))\le42p/d^2$. For $d\le6$ use (4).
In either case $|A|\le60p/d^2$.

In the remaining graph replace the basis of each parallel family
$e_1,\ldots,e_h$ in the integral exterior algebra on edges by
$$
             e_1,\quad e_2-e_1,\quad\ldots,\quad e_h-e_1 .
$$
The augmented differential is the derivation sending each
original edge to one. The new difference vectors are closed.
The basis change and its inverse preserve the number chosen from
each parallel class, and therefore preserve all restrictions
on degrees, including the double cost of each loop. Fixing a
subset of difference vectors gives a direct chain summand with a
shift by their number and a reduction of capacities by their
incidences. Omit infeasible choices. At most one edge per pair
and one loop per vertex now remain. We can also cap each residual
capacity at its degree in this graph. There is no need to count
the number of identical summands for an annihilator.

## 4. Counting finite tests

Pad to $n=\lfloor10p/d\rfloor$ vertices by isolates, or use
$n=\lfloor60p/d^2\rfloor$ for simple planar input. Take one
representative for each graph in the relevant class on $n$
vertices with no repeated edge, allowing single loops in the
multigraph cases. For each vertex allow all capacities from
zero through its degree. Include all sizes from zero through
the number of edges. Take the product of the orders of the
torsion subgroups in all these tests, with the empty product
equal to one. Sections 1–3 prove that this annihilates every
group claimed in (1). This also covers $n=0$, when there is no
possible torsion.

For general input put $m=n(n+1)/2$. There are at most $2^m$
labelled graphs. Since $\prod_v(1+\deg v)\le2^{2m}$ and there
are at most $m+1\le2^m$ sizes, at most $2^{4m}$ tests are
needed. The rank of a boundary is at most $2^m$. The torsion
order divides any nonzero maximal rank minor by Smith normal
form, since the next image is free. By Hadamard its logarithm
is at most $2^m\log_2(m+1)\le2^{2m}$ for $m\ge1$. Thus $L$ of
the product is at most $6m\le600x^2$.

For plane graphs use the [ordered spanning tree count](annihilator-upper.md#4-planar-graphs-of-arbitrary-capacity),
at most $2^{17n}$ unlabelled simple planar graphs. There are at
most $2^n$ choices of loops. Now $m=4n$ bounds the number of
edges. Capacities and sizes cost at most $2^{3m}$ choices.
The resulting bound on $L$ is $18n+5m=38n$, proving both
planar assertions.

## 5. Computing the least annihilator itself

The larger test family of Section 4 suffices for the upper bound.
For uniform capacity one can compute the **least** common
annihilator using only actual uniform-capacity inputs.

In a graph for which (4) holds, keep the graph on $B$ together
with its edges to the exterior. A parallel class on $B$ needs
only one representative and at most $p$ extra copies. The
same rule works for the family of all exterior edges at a
given vertex of $B$. Jointly across all these families at most
$p$ extra copies suffice. Indeed if there are $p+1$ extras,
use one map per such edge identifying it with the representative
and fixing everything else. The maps are simplicial, since
the exterior degrees are unconstrained even in the full graph.
They commute and a size-$p$ face misses some moved edge. Thus
the product of their differences from the identity vanishes
in size $p$. Expand as in (3), inducing on fewer edges.
All reduced graphs are actual subgraphs. In particular the
argument preserves simplicity, planarity, and membership in any
subgraph-closed class.

There are now at most $n(n+1)/2+n+p$ edges with
$n=\lfloor10p/d\rfloor$ from (4), and at most $2n+p$ nonisolated
vertices, counting at most $n+p$ exterior ends. Take the lcm of
the **exponents** of torsion in size $p$ at the given capacity
over graphs of these two bounded sizes in the required class.
The result is exactly the least common annihilator. The empty
lcm is one. In a subgraph-closed class one needs only membership
in the class on the finite list. For a single integer working
at all constant capacities it suffices to take $1\le d\le2p+1$,
since every set of at most $p+1$ edges is allowed at larger
capacity. This last procedure has looser size bounds than (1)
but uses neither shifts nor changed capacities.

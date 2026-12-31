# No second homology torsion at capacities greater than one

**[PROVED, computer-assisted]** Let $G$ be a finite
undirected graph, allowing loops and parallel edges. A loop
contributes two to the degree. Let $M_d(G)$ consist of all sets of
edges with degree at most $d$ at each vertex.

**Theorem.** For every $d\ge2$ the group $H_2(M_d(G);\mathbb Z)$ is
free abelian. Consequently the second common torsion annihilator in
[Ai, Ramos and Shi, Theorem 1.6(ii)](https://arxiv.org/pdf/2611.27657v2#page=4)
is determined by ordinary matching complexes alone.

Throughout this proof, a triple denotes a face of size three and
thus a two-simplex. The torsion in second homology is the torsion of
the cokernel of the boundary from quadruples to triples, since
the image of the next boundary is free abelian. We also use this
observation for relative chains and one dimension lower.

## 1. Removing parallel copies

Allow temporarily a nonnegative capacity $d_v$ specified at each
vertex. Ignore individually forbidden edges. If two edges have
identical endpoints, the link of either is contained in the star of
the other in the deletion. Indeed one can use the other edge in its
place unless it is already present. Restoring a duplicate therefore
adds the suspension of its link up to homotopy, by the cone
attachment. An empty link just adds a point. In particular first
homology torsion is unaffected by parallel copies for any capacities.

For second homology it is enough to prove that the links encountered
when adding duplicates have torsion-free first homology. The link
uses the original capacities diminished by the contributions of the
selected edge, so we need the following three cases. When studying
first homology of these links, again suppress parallel copies.

**All capacities at least two.** Let $U$ be the union of the closed
stars of all the loops. When nonempty it is contractible. In fact the
remaining loops are at distinct vertices, so simultaneous addition
is allowed whenever each can be added separately. Each intersection
is the star of the corresponding set of loops. The complementary
description of the complex is $U\cup L$, where $L$ is the induced
complex on the ordinary edges, meaning the nonloops.

The one-skeleton of $L$ is complete. Any missing triangle consists of
three edges at one graph vertex of capacity two. Since the ordinary
edges are simple, each pair of the three shares just that vertex.
Any ordinary edge avoiding the common vertex cones off the missing
triangle boundary. Thus $L$ is either empty, simply connected or a
graph, the last case covering all edges through one vertex of
capacity two. On collapsing $U$ when present, $L$ is taken modulo
a subcomplex. A graph gives a graph after this identification.
For simply connected $L$, collapsing each component of that
subcomplex separately preserves simple connectivity by van Kampen.
Identifying the resulting points with each other adds free
generators only. These arguments include disjoint $U,L$ by treating
components separately. In particular the first homology is free.

**Diminishing the capacity at one loop.** For $d=2$ a vertex of
capacity zero is deleted and for $d\ge4$ all remaining capacities
are at least two. For $d=3$ one vertex $v$ has capacity one and
all others have capacity three. The same description $U\cup L$
applies. The two-skeleton of $L$ agrees with that of the join of a
discrete set of edges through $v$ and the simplex on all remaining
edges. Thus $L$ is simply connected when there is an edge avoiding
$v$, and discrete otherwise. The same quotient argument applies.

**Diminishing both ends of an ordinary edge.** Only $d=2$ remains.
Write the two ends as $u,v$. They have capacity one and the
ordinary edge $e=uv$ is still present, since a duplicate was
selected. All other capacities are two. After simplifying the
link, collapse the union of the closed stars of $e$ and all loops.
This union is contractible by the same intersection argument,
since none of the loops is at $u,v$.

Write $A_i=ui$, $B_j=vj$ for the other edges through these
vertices, and $D$ for the ordinary edges avoiding both. The only
possible relative one-cells are
$$
 a_{i,h}=[A_i,h],\quad b_{j,h}=[B_j,h]\quad(h\in D),\qquad
 z_{ij}=[A_i,B_j].
$$
Treat any pair absent from the relative group as zero. A triangle
$A_i,h,k$ identifies $a_{i,h}$ and $a_{i,k}$. This triangle is
present for distinct $h,k\in D$ unless **both** meet $i$. The
corresponding statement holds for the $b$'s. A triangle
$A_i,B_j,h$ gives
$$
                z_{ij}+b_{j,h}-a_{i,h}=0 .                 \tag{1}
$$
All such triangles exist for $i\ne j$, and for $i=j$ exactly when
$h$ avoids $i$. These are all possible relative relations. A
triangle already in the collapsed union gives the zero equation.

If $D$ is empty we are done. When some $h\in D$ avoids $i$,
the first type of relation makes all $a_{i,k}$ equal, possibly
zero. This also holds trivially when $D$ is a singleton. If
$|D|\ge2$, at most one vertex $i$ is met by every edge of $D$.
For such an exceptional $i$, any available $B_j$ with $j\ne i$
makes all $a_{i,h}$ equal by (1), since all the $b_{j,h}$ are
already equal. If no such $B_j$ exists, there are no equations
involving the exceptional $a$'s and they give only free generators.
The same reasoning applies to an exceptional $b$ family.

After these identifications, each $z_{ij}$ has at most one
distinct equation (1). Eliminate it if present. If $z_{ij}=0$
the equation only identifies or kills a generator. The cokernel
is free. This proves that restoring any parallel copy contributes
no second homology torsion. From now on assume a simple set of
ordinary edges and at most one loop per vertex.

## 2. Capacities at least three

If $d\ge5$ all quadruples exist, so second homology vanishes.
For $d=4$ all triples exist. A missing quadruple consists of
a loop and three ordinary edges at the same vertex. If an edge
avoids that vertex, it cones off the whole boundary, since the
other endpoints of the three ordinary edges are distinct.
Boundaries of all quadruples generate the two-cycles of the
complete two-skeleton, so in this case there is no second
homology. The exceptional case has all edges at one vertex.
Then the ordinary edges span the full three-skeleton of a simplex
and the loop cones off just their one-skeleton. The second homology
is free by the cone sequence.

For $d=3$ with no loops the only missing quadruples are four-edge
stars. Their boundaries are coned off as above unless all edges
have a common endpoint. In the latter case the complex has
dimension at most two.

With loops present collapse their union of stars $U$ as in §1.
The relative faces are precisely the ordinary faces having at
least two incidences at every looped vertex. More than three
looped vertices leave no relative triple. Exactly three require
the unique triangle of ordinary graph edges on these vertices,
if present. Its boundary presentation in degree two has at most
one row with entries $0,\pm1$.

If there are two looped vertices $u,v$, every relative triple
has the form $[uv,ux,vy]$ in this orientation. Any quadruple has
at most two such subfaces. Two occur only by varying the second or
third edge, so the signs are opposite. Thus its relations only
identify or kill generators.

For one looped vertex $u$, write $A$ for the ordinary edges at
$u$ and $D$ for the ordinary edges elsewhere. If $D$ is empty
there are no quadruples. Otherwise the relative triples are triples
in $A$ or pairs in $A$ together with one member of $D$. For a
fixed pair in $A$ all choices in $D$ are identified by the boundary
of the corresponding quadruple with two edges of each kind.
The quadruple is legal since distinct members of $A$ have
distinct other endpoints. Every triple in $A$ can be eliminated
using its quadruple with any member of $D$. These equations are
identical after the preceding identifications. There are no other
relations. This proves freeness for $d\ge3$.

## 3. Degree two and ordinary matching number at least three

Let $\mu$ denote the matching number of the ordinary edges.
For $d=2$ and $\mu\ge3$, choose three disjoint ordinary edges.
The union of their closed stars in $M_2(G)$ is contractible,
since all simultaneous additions on distinct endpoint sets are
independent. A relative triple must exclude each chosen edge
and saturate at least one endpoint of each. Its six incidences
therefore give degree exactly two on one endpoint of each
chosen edge and no other incidences. The only possibilities
are a graph triangle on those three vertices or three loops,
one at each of them. The alternative of two ordinary parallel
edges is excluded by simplification.

A quadruple can have at most one relative graph triangle, since
two edges of a triangle determine the third. No quadruple has
both types of relative subface. Two triples of loops in a
quadruple can differ only by the choice of a loop at opposite
ends of one chosen edge. Order the loops by their chosen edge.
Then the relation has opposite signs. Again every relation
identifies two generators, kills one, or is empty.

## 4. Degree two and a two-vertex cover

For $d=2$, collapse $U$ from §1 when loops exist. We then use
the ordinary chains modulo all faces missing some looped vertex.
In the absence of loops this means the usual ordinary chains in
the degrees under consideration.

Suppose the ordinary edges have a vertex cover $\{u,v\}$. Let
$A$ consist of the edges at $u$ other than $uv$ and define $B$
at $v$ similarly. The possible edge $uv$ occurs in no legal
quadruple because it leaves only one more incidence at each
of $u,v$. Ignore triple rows involving it, which have zero
entries. Every remaining triple uses both sides, and a quadruple
uses two edges from each side. No vertex away from $u,v$ has
ordinary degree exceeding two.

Let $T$ be the set of looped vertices outside $\{u,v\}$. A row
survives exactly when its three edges cover $T$, since both
$u,v$ are already met. A column not covering $T$ contributes
only zero entries, so we may use every ordinary quadruple
after this row selection. If $|T|>3$ no rows survive.
If $|T|=3$ orient the triple rows by the order of the covered
vertices of $T$. A quadruple either contributes at most one
entry or hits one vertex twice and each other one once. In the
second case it gives opposite signs in its two surviving rows.
This proves freeness in these cases.

Suppose $|T|\le2$. For a finite set $P$ write $K_P$ for the
complete graph on $P$, regarded as a one-dimensional cell
complex. If either side is empty there are no quadruples.
Otherwise put
$$
 X=K_A\times K_B,\qquad
 Y=\bigcup_{t\in T} K_{A-t}\times K_{B-t},
$$
where $A-t$ removes the edge to $t$ if available. The boundary
under consideration is exactly the cellular boundary
$C_2(X,Y)\to C_1(X,Y)$ up to changing row signs and inserting
zero columns. Indeed a square is a pair on each side. Ordering
the $A$ edges before the $B$ edges gives the simplicial boundary
$\partial A_{\rm pair}\otimes B_{\rm pair}
+A_{\rm pair}\otimes\partial B_{\rm pair}$. Negating all rows
of type two $A$ edges and one $B$ edge gives the product boundary.
Only cells covering $T$ survive relatively.

It suffices to check that the image of $H_1(Y)$ in $H_1(X)$ is
primitive, by the exact sequence and freeness in degree zero.
Each nonempty product in $Y$ is connected and the intersection
of two such products is connected or empty. Mayer–Vietoris
therefore says that their first homology groups generate the
image. Under $H_1(X)=H_1(K_A)\oplus H_1(K_B)$ these images
split by factor. In each factor the relevant groups are the
cycle groups of at most two induced complete subgraphs. Their
intersection graph is connected or empty, so their sum is the
cycle group of their union. The cycle group of any subgraph
is primitive in that of the full graph, since the quotient
embeds in the free group on the omitted edges. This proves the
claim.

## 5. The remaining degree-two graphs

Discard isolated vertices. Graph components with edges give
nonempty join factors. With at least two such factors, degree-two
homology of the join is free, by the integral join formula and
freeness in degrees zero and one from §1. We may assume that
the ordinary graph is connected. A separate component consisting
only of one loop would already give a cone.

If there are at most five vertices we use the finite check below.
For order at least six, assume $\mu\le2$. By the
[Tutte–Berge formula](https://www.cs.mcgill.ca/~ytamit/files/proof-tutte-berge.pdf#page=1)
there is a set $S$ with
$$
 |S|+\sum_{C\ \mathrm{component\ of}\ G-S}
          \lfloor |V(C)|/2\rfloor\ \le\ 2
$$
in the ordinary graph. This set is nonempty. For $|S|=2$ we have
a two-vertex cover. For $S=\{u\}$ the components are singletons
apart from at most one edge or connected three-vertex graph.
An edge or three-vertex path is covered by one vertex and so
also gives §4. We are left only with a triangle, a vertex $u$
joined to a subset of the triangle vertices, and leaves attached
at $u$.

If more than two of these leaves carry loops then there are no
ordinary relative triples after collapsing $U$, since at most two
leaves can be hit using edges through $u$. We may also reduce to
at most three unlooped leaves. For four such leaves choose one
of their edges as keeper and map each of the other three edges
separately to that keeper, fixing every other edge. Each resulting
simplicial map $f_j$ is allowed because the new leaf is unlooped
and degree at $u$ cannot increase. These maps commute. Every
simplex misses at least one of the three moved edges, so on
simplicial chains
$$
                 \prod_{j=1}^3(1-f_{j\#})=0.
$$
Thus the identity on homology is a signed sum of maps through
graphs with fewer leaves. In particular if those graphs have
torsion-free second homology, each term kills every torsion
class. This proves the reduction by induction. This is a special
case of [the local reduction argument](annihilator-upper.md).
The resulting graph has at most five leaves in total.

## 6. Finite check

Run the [verifier](../../experiments/verification/check_second_capacity.py)
using standard library Python 3.9+.

~~~sh
python3 experiments/verification/check_second_capacity.py
~~~

The first family includes all $2^{10}$ ordinary graphs on five
vertices and every choice of loops. Smaller graphs are included by
padding with isolated vertices. The second family has the triangle
on $1,2,3$, all eight choices for edges from $0$ to the triangle,
and $t=0,\ldots,5$ leaves at $0$. Test every loop mask, giving
$8\sum_{t=0}^5 2^{4+t}=8064$ cases. Overlap between the families
is harmless.

In each case the program lists ordinary triples and quadruples
of maximum degree two. As in §4 it keeps only triples meeting every
looped vertex, and restricts each signed quadruple boundary to
those rows. A quadruple missing a looped vertex has zero restricted
boundary, so even the omitted columns are accounted for. Cases
without a surviving triple have zero relative group there and
are skipped. The two families give respectively $27216$ and
$4920$ remaining tests.

Treat the columns as integral relations. Whenever a column has
a coefficient $1$ or $-1$, solve for that row generator and
substitute in every other column. The program stores each solution
in its elimination order. Substitution in that same order fully
reduces a column because any solved variable can refer only to
generators solved later or never solved. Columns without an
available unit are revisited after the next pass. The check fails
if a nonzero remainder survives without a unit. All remainders
here vanish, proving freeness in the final cases. The runs took
0.29 s on Python 3.12.14 and 0.42 s on Python 3.9.6, each with
peak resident memory below 16 MiB. $\square$

# Suspended finite complexes inside planar matching complexes

**[PROVED, internal review]** Let $K$ be a finite simplicial complex
with at least one vertex. There is a simple planar bipartite graph
$G$ of maximum degree at most three, an integer $s\ge0$ and a finite
CW complex $W$ such that
$$
 \boxed{\quad M(G)\simeq\Sigma^s |K|\ \vee\ W.\quad}                 \tag{1}
$$
The girth may be taken arbitrarily large. The number of suspensions
may be increased by any nonnegative integer. We use ordinary
matchings, all finite simple graphs, and topological wedges.
For the intermediate graph, the [complete decomposition](pentagon-splitting.md)
also describes the extra summand by independent sets.

In particular **every finite abelian group** occurs as a direct
summand of a single integral homology group of a planar matching
complex. Take a finite simplicial model of a wedge of Moore spaces
in the same degree. This works for powers of two as well as odd
orders. There is also no decomposition into spheres and Moore spaces
in general. For instance take $K$ triangulating $\mathbb{CP}^2$.
The nonzero $\operatorname{Sq}^2$ from the degree-two class to its
square survives suspension and restriction to a wedge summand.
On a wedge of spheres and ordinary cyclic Moore spaces this operation
vanishes, by naturality and the two consecutive cell dimensions.

We first prove a local result requiring only a five-cycle and a
three-term integral cochain. The passage from independence complexes
to arbitrary $K$ is included to specify the planarity and degree
conditions. For sources and scope see [the comparison](../../docs/universality.md).

## 1. A circle with three marked vertices in the graph

Take the graph $F$ on $0,\ldots,7$ whose edges are
$$
\begin{array}{c|ccccc|ccccc}
\text{edge}& a&b&c&d&e&f&g&h&i&j\\ \hline
\text{ends}&01&12&23&34&40&05&16&26&37&47 .
\end{array}
$$
The first five edges bound a pentagon. Add a leaf at 0 and exterior
triangles on 12 and 34. The ports $5,6,7$ all lie on the exterior
face. Each can support one more edge while keeping degree at most
three. Put
$$
 X=M(F),\qquad X_U=M(F-U),\qquad
 B=X_{\{5\}}\cup X_{\{6\}}\cup X_{\{7\}},\qquad E=X_{\{5,6,7\}} .
$$
Thus $B$ consists of matchings that leave at least one port
unoccupied. $E$ is the circle $a,c,e,b,d,a$.
Let $D=CE$ be the closed cone, identified with a round closed disc
whose boundary is $E$.

**Claim.** There are continuous maps
$$
       D\xrightarrow{\ \iota\ } X\xrightarrow{\ \rho\ }D              \tag{2}
$$
fixing $E$ pointwise, with $\rho(B)\subseteq E$. The composite
is homotopic to the identity relative to $E$.

First $X$ is contractible. Delete $a,e$ from the complex. What remains
is a cone on $f$. The links of $a,e$ in $X$ are the trees with edge
lists
$$
       cj,dh,hi,hj \qquad\text{and}\qquad bi,cg,gi,hi ,
$$
respectively. The two vertices do not span an edge. Putting back
their stars attaches cones on contractible subcomplexes. This proves
contractibility, so the identity inclusion of $E$ extends to $\iota$.

On the oriented edges of $B$ take the integral cochain
$$
       \omega=-[b,e]^*-[b,i]^*-[f,i]^* .
$$
The only triangles in $X$ where its coboundary might be nonzero
are $bei,bfi,fgi,fhi$. On the first two the signs cancel. Both
remaining triangles use all three ports and are absent from $B$.
On $a,c,e,b,d,a$ the sum is one. For a direct construction, send
all vertices to the same point of a circle and wind each edge the
specified number of times. Extend over triangles by the cocycle
condition and over any higher cells since higher homotopy groups
of the circle vanish. The restriction to $E$ has degree one.
By homotopy extension for the CW pair $(B,E)$ adjust it to the
identity there. This map $B\to E$ extends into $D$ across the rest
of $X$ by contractibility of the disc. It gives $\rho$.
Straight-line interpolation on $D$ proves the last assertion. In
particular **the same two maps** work simultaneously for every
nonempty subset $U$ of the ports,
$$
       \iota(E)\subseteq X_U,\qquad \rho(X_U)\subseteq E.             \tag{3}
$$

## 2. Replacing the vertices of a graph

Write $I(H)$ for the complex of independent vertex sets of $H$.
Let $H$ have $n\ge2$ vertices, $m$ edges and maximum degree three.
Use a separate $F_v$ in place of each vertex $v$. Assign the incident
edges injectively to its ports. Replace an edge $vw$ by a path of
**three edges** between the two assigned ports with two private new
internal vertices. Call the resulting graph $T(H)$. It has $8n+2m$
vertices, $10n+3m$ edges and maximum degree three. If $H$ is planar,
choose the cyclic port order from an embedding. This keeps $T(H)$
planar. Put $\widehat H$ for $H$ with **three new vertices** on
each edge, so each edge there becomes a path of length four.

**Transfer theorem.** There is a homotopy retraction
$$
       M(T(H))\ \longrightarrow\
       Y=\Big(\mathop{*}_{v\in V(H)} E_v\Big)*I(\widehat H)
         \ \simeq\ \Sigma^{2n+m} I(H).
                                                                    \tag{4}
$$
In fact $Y$ is a wedge summand up to homotopy.

To see the maps, call the path edges in $T(H)$ external. For each
matching $\sigma$ of external edges let $U_v(\sigma)$ be the set of
ports at $v$ that it uses. The matching complex is the union of the
joins
$$
      \Delta(\sigma)*\mathop{*}_v X_{U_v(\sigma)}                    \tag{5}
$$
over these matchings, using the copy at $v$. Keep the empty face as
join unit. Replace the internal factor by $D_v$ when $U_v(\sigma)$
is empty and by $E_v$ otherwise. The cone vertex of $D_v$ is now
available precisely when no external edge uses a port at $v$.
Two external edges conflict precisely when consecutive on their
own path. These are exactly the independent set conditions in
$\widehat H$, where the three internal vertices of each path encode
the three external edges. This proves the description of $Y$.

Apply (2) in each join factor while fixing the external simplex.
On a face dropping some external edges, the internal spaces can
increase. Equations (2) and (3) say that the maps on the smaller
spaces are restrictions of the very same maps. They therefore glue,
including at points where some join weights are zero. The homotopy
relative to $E$ in (2) also glues. This gives a homotopy section of
the map to $Y$. The last equivalence in (4) follows from the
subdivision identity in Section 4.

## 3. Why this gives a wedge

A retraction alone would not justify the assertion about a wedge.
Here $Z=M(T(H))$ is itself a suspension up to homotopy. Fix one
vertex of $E_v$ in each block. Let $A_v$ be the subcomplex where
that internal block is empty or consists only of its fixed vertex.
It is a cone on that vertex because this edge of the pentagon never
meets an external edge. Every nonempty intersection of these
subcomplexes is a cone for the same reason. Their union $A$ is
contractible by the nerve lemma.

In barycentric coordinates let $t_v$ be the total weight of the
internal edges of $F_v$. On $Z\setminus A$ all are positive. Put
$t=\sum_v t_v$. The numbers $t_v/t$ give a point in the open
$(n-1)$-simplex. Rescale all the weights in block $v$ by
$t/(nt_v)$ while leaving the external weights fixed. The result
lies in the slice $L\subset Z\setminus A$ on which all $t_v$ are
equal. This gives a homeomorphism
$$
       Z\setminus A \cong \operatorname{int}\Delta^{n-1}\times L.
$$
The inverse multiplies the equal block weights by $n$ times the
prescribed simplex coordinates. Supports are unchanged in both
directions. Compactifying at one point gives
$Z\simeq Z/A\cong S^{n-1}\wedge L^+$, where $L^+$ is the one-point
compactification. The slice is a closed subset of the locally compact
complement and can equally be compactified by taking the full closed
slice modulo its intersection with $A$. These are finite polyhedra
up to a quotient by a subpolyhedron. This proves the suspension
assertion since $n\ge2$.

The space $Z$ is simply connected. There are at least five disjoint
edges, by taking the matching $cfgj$ in each of two blocks.
The union of the closed stars of five such vertices in $Z$ is
contractible, since their intersections are stars. It contains
the whole 1-skeleton, since two edges can hit at most four of the
five. Also $Y$ is simply connected by the join description.
For a section $j:Y\to Z$ and retraction $r$ up to homotopy, use a
pinch map of $Z$ followed by $r$ on one copy and the map to the
homotopy cofiber of $j$ on the other. This gives
$$
        Z\longrightarrow Y\vee\operatorname{Cof}(j).
$$
Basepoints may be chosen using a common fixed vertex. The pinch
map of the suspension can be transported along a pointed
equivalence. Equivalently one may change basepoint along a path.
On reduced integral homology this map is an isomorphism by the
split cofiber sequence. Both sides are simply connected CW spaces,
so it is a homotopy equivalence. This proves (4) with a wedge.

## 4. Three elementary suspension operations

**Complete bipartite subgraph.** Suppose disjoint vertex sets $P,Q$
of a graph $J$ have all possible edges between the two sets.
Delete just those edges. Add a path $p,r,q$ of three new vertices,
joining $p$ to all of $P$ and $q$ to all of $Q$. The new independence
complex is homotopy equivalent to $\Sigma I(J)$. Indeed the closed
star of $r$ and the union of the closed stars of $p,q$ are
contractible and cover the complex. The latter two stars meet in
the star of the independent pair $p,q$. The intersection of the two
parts of the cover consists of old-vertex independent sets avoiding
$P$ or avoiding $Q$, precisely $I(J)$. The gluing is a homotopy pushout
of subcomplexes, giving the suspension. This is a case of Barmak's
graph suspension over a subgraph.

Taking both sets singletons proves the length-four subdivision
identity for independence complexes. Taking $P=\{v\}$ and $Q$ any
part of the neighbours replaces $v$ by a path of four vertices,
splitting its old neighbours between the ends. This is the Lozin
operation. At a plane vertex of degree at least four, split off two
consecutive edges. The excess $\sum_v(\deg(v)-3)_+$ drops by one,
and the drawing stays planar.

**Matching complexes.** Replacing one edge of $G$ by a path of
length four replaces its vertex in the line graph by the four-vertex
path just described, with the two endpoint groups of neighbours.
Since $M(G)=I(\operatorname{Line}(G))$, it suspends $M(G)$ once.
This does not subdivide the simplices of the matching complex.

**Crossings of a drawing.** For completeness start from the graph
of incomparable nonempty faces of $K$. Its independence complex
is the barycentric subdivision. Draw it with transverse double
crossings only. By the length-four operation isolate every crossing
on a private pair of segments with distinct endpoints. For a crossing
of edges $w_0w_1,z_0z_1$ delete both and insert a centre $v$ with
four independent neighbours $t_{ij}$. Join $t_{ij}$ also to
$w_i,z_j$ for $i,j\in\{0,1\}$. The four quadrants give a plane
replacement. The star of $v$ and the union of the stars of its
neighbours are contractible and cover the new independence complex.
Indeed every intersection among the four stars is itself a star.
The intersection of the two parts consists of old faces omitting
at least one $w_i$ and at least one $z_j$, exactly the old
independence complex. Each crossing thus costs one suspension.
This is the Skwarski theorem in Barmak's form.

We obtain a plane graph of maximum degree at most three by the
consecutive splittings above. If needed, adjoining a disjoint edge
to the independence graph suspends once and ensures $n\ge2$.
Now apply (4). Finally replace each edge of $T(H)$ by a path of
length $6a+4$ for a common $a\ge0$. Each replacement is obtained
by $2a+1$ applications of the matching subdivision identity.
All old vertices may receive the same colour, all new paths have
even length, and every cycle is lengthened by the same factor.
This gives (1). A disjoint three-vertex path adds one suspension
to a matching complex and creates no cycle. $\square$

## Checks and limits

The local calculation is small enough to check by hand. An optional
[standard-library check](../../experiments/verification/check_pentagon.py)
also builds the two complexes in Section 2 on short inputs. Its
integer comparisons are independent of the proof. The proof does
not classify the complement in (1) or imply an unsuspended
realization of every homotopy type. It says nothing by itself about
torsion for the complete graph, or in the homology of a full grid.

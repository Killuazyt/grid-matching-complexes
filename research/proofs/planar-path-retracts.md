# Sphere retracts from three-vertex paths in planar graphs

**[PROVED, internal review]** Let $G$ be a finite simple planar graph on
$3m$ or $3m+1$ vertices, $m\ge1$. Suppose $H\subseteq G$ consists
of $m$ vertex-disjoint paths on three vertices, with one isolated
vertex allowed. The paths need not be induced.

**Theorem.** The inclusion $M(H)\hookrightarrow M(G)$ has a
retraction. In particular the sphere
$$
 M(H)=(S^0)^{*m}\cong S^{m-1}
$$
represents a primitive free summand of integral homology. Its
cycle is the join of the edge differences on the specified paths.
The assertion applies to each such collection of paths separately.
Other classes may have torsion.

The proof constructs a stable retraction by sweeping a planar
drawing. A local operation on two consecutive vertices is governed
by the identity $b(1-b)=1$. We implement this identity integrally
on two copies of the sphere spectrum. We then pass to an actual
retraction by a dimension bound. The last section gives an extension
to cycles and, in particular, a sphere retract for every rectangular
grid with at least two rows and two columns.

## 1. Ordered diagrams and the graph operation

We use the stable $\infty$-category of spectra and categories of
modules over commutative ring spectra. Diagrams, pushouts, fibers
and cofibers are homotopy coherent and derived throughout. In
particular a square of arrows includes a homotopy between the two
composites. All constructions on diagrams may be performed
pointwise in additional indices.

Write $\mathbb S$ for the sphere spectrum. To a graph $J$ associate
$$
 \Gamma(J)=\operatorname{cofib}
 \big(\Sigma^\infty |M(J)|_+\longrightarrow\mathbb S\big),
$$
using the map to a point. Its integral chains give augmented
matching chains in the size grading. With no edges the source is
zero, so $\Gamma(J)=\mathbb S$. For a nonempty realization, choosing
a basepoint identifies $\Gamma(J)$ with the suspension spectrum of
the reduced suspension. This follows by splitting off the point
summand, and is natural for maps preserving the chosen basepoints.

During the sweep an ordered set $I$ of vertices is active.
Use a diagram on the subsets $S\subseteq I$, ordered by inclusion.
At $S$ retain the graph after deleting the active vertices outside
$S$. Form $\Gamma$ at each subset. Equivalently use binary
coordinates, with $0$ meaning absent and $1$ meaning available.
Inserting a new isolated vertex extends the diagram constantly in
that coordinate. Forgetting a vertex means taking the face at $1$.
In particular a forgotten vertex stays in the graph.

For any diagram $X$, define the operation $V_{ij}$ of adding an
edge on two active vertices. It keeps the three faces $00,10,01$
in those coordinates and takes
$$
 (V_{ij}X)_{11}=\operatorname{cofib}(X_{00}\to X_{11}).
 \tag{2}
$$
Formally take the cofiber of the map to $X$ from the diagram with
$X_{00}$ placed on the $11$ face and zero elsewhere. There is a
natural map $X\to V_{ij}X$. On graph diagrams (2) follows by
adjoining the cone on the matchings avoiding both endpoints. It
also follows directly from the pushout of simplicial complexes,
using that $\Gamma$ takes the cone to zero. The convention for the
empty realization gives the same formula for an isolated new
matching vertex.

A nullhomotopy of $X_{00}\to X_{11}$ in the other coordinates
gives a retraction $V_{ij}X\to X$. Indeed the source diagram used
in (2) is extension by zero from an upper set, hence left Kan
extension. Its maps and nullhomotopies into $X$ are computed on
that face.

## 2. An integral coefficient object

Let $T=\mathbb S[\mathbb Z]$ be the commutative group ring spectrum
with generator $t$. Put
$$
 b=-t,\qquad p=1+t+t^2=1-b(1-b),\qquad
 M=\operatorname{cofib}(p:T\to T).
$$
We use $M$ as a $T$-module. Its underlying spectrum is
$\mathbb S\vee\mathbb S$ and
$$
 p_M\simeq0\qquad\text{as a map of }T\text{-modules}.
 \tag{3}
$$

For the first assertion, on any homotopy group multiplication by
$p$ is injective on the Laurent polynomials with coefficients in
$\pi_*\mathbb S$. Its cokernel has the two coefficient positions
$1,t$. This uses the unit leading and constant coefficients of $p$.
Hence the two maps from the sphere given by $1,t$ induce an
isomorphism on all homotopy groups.

To prove (3) note first that $p_M$ restricts to zero on the bottom
$T$ of the cofiber. Thus in the homotopy category it factors as
$M\to\Sigma T\xrightarrow{u}M$. Now
$[\Sigma T,M]_T=\pi_1 M$ has exponent two since
$\pi_1\mathbb S=\mathbb Z/2$, and multiplication by $p$ kills
$\pi_1 M$ by the same Laurent calculation. It follows that
$$
 2p_M=p_M^2=0 .
$$
For the first stable stem see [Hatcher, p. 384](https://pi.math.cornell.edu/~hatcher/AT/AT.pdf#page=393).

Put $r=t-1$, $q=rp=t^3-1$. The $T$-module
$\operatorname{cofib}(q:T\to T)$ is equivalent to
$\mathbb S[C_3]$. Indeed the group quotient gives a map from
$T$ killing $q$, so it extends over the cofiber. On all homotopy
groups this extension identifies the three Laurent positions
$1,t,t^2$ with the three group elements. On $\mathbb S[C_3]$
the map $q$ is null as a $T$-module map, since it is multiplication
by zero in the commutative $T$-algebra $\mathbb S[C_3]$.

There is a factorization of $r_M$ through this cofiber. On the
arrows of multiplication by $p,q,p$ in that order take the squares
with vertical maps $(1,r)$ and $(r,1)$ respectively. For clarity
on coherence, take the first square to use the definition $q=rp$.
Use for the second square precisely the natural homotopy commuting
multiplication by $r$ past $p$. Thus their composite is the scalar
action of $r$ on the arrow $p$, and taking cofibers gives the
claimed factorization. Naturality of the scalar $q$ now gives
$$
 0=q_M r_M=p_M r_M^2=p_M(p_M-3t_M)=-3t_M p_M .
$$
As $t$ is a unit, this proves (3). In particular both $b$ and
$b^{-1}$ act by units $a$ satisfying $a(1-a)=1$ on $M$.

## 3. The square of arrows

Write $H$ for rotation of an arrow in a stable category,
$$
 H(A\xrightarrow{f}B)=(B\xrightarrow{g}C),\qquad
 C=\operatorname{cofib}(f).
$$
There is a natural equivalence $H^3\simeq\Sigma$, by the cofiber
sequence, absorbing a possible sign on the last arrow by an
isomorphism. On diagrams with several coordinates the rotations
in different coordinates commute by interchange of finite colimits.

All tensors in this section are over $T$. For a scalar $a=b$
or $b^{-1}$ define the natural map of arrows $u_a(Y):Y\to HY$
by the square
$$
 F_a(Y)=
 \begin{matrix}
 A&\xrightarrow{f}&B\\
 {\scriptstyle f}\downarrow&&\downarrow{\scriptstyle a g}\\
 B&\xrightarrow{g}&C .
 \end{matrix}
 \tag{4}
$$
The old coordinate is horizontal and the new one vertical.
The square uses the canonical nullhomotopy of $gf$ and its scalar
multiple. We specify it by a universal construction.

In the arrow category of $T$-modules take
$$
 Q=(0\to T),\qquad J=(T\xrightarrow{1}T),\qquad L=(T\to0).
$$
Use the arrow $W=(Q\xrightarrow{j}J)$ with $j$ identity on the
second endpoint. Its cofiber sequence is
$Q\xrightarrow{j}J\xrightarrow{k}L\xrightarrow{\ell}\Sigma Q$.
Take $u_a(W)$ to have components $j,ak$. Its square homotopy
has a contractible space of choices, because the mapping spectrum
from $Q$ to $L$ vanishes.

For $Y=(A\to B)$ define an exact functor on arrows by
$$
 D_Y(U\to V)=(U\otimes B)\ \coprod_{U\otimes A}\ (V\otimes A).
$$
It takes $Q,J,j$ to $A,B,f$, and $D_W$ is naturally the identity.
Apply $D_Y$ to $u_a(W)$ to define (4). This also defines (4)
in further diagram coordinates. The formula uses only tensor
and pushouts, so it is compatible with applying $D_Y$ to
constructions on $W$. For instance $D_Y(u_a(HW))=u_a(HY)$
up to natural equivalence, by distributing $D_Y$ through the
pushout defining $D_{HW}$. The construction commutes with
tensoring everything by a fixed module.

**Square lemma.** For arrows $Y=M\otimes Y'$ the following
hold, also in any further diagram coordinates.

1. Interchanging the two coordinates of $F_a(Y)$ gives
   $F_{a^{-1}}(Y)$ up to equivalence, multiplying the last
   corner by $a^{-1}$.
2. $H u_a(Y)\simeq a\,u_a(HY)$.
3. There is a cofiber sequence
   $Y\xrightarrow{u_a(Y)}HY\xrightarrow{u_a(HY)}H^2Y$.

Here $Y'$ may be any arrow of $T$-modules. It suffices to check
the statements on $M\otimes W$ and apply $D_{Y'}$ to the
resulting equivalences and homotopies. In particular a chosen
nullhomotopy in (3) need only be used on $M$. We never require
multiplication by $p$ to vanish on $T$.

We give the coefficient calculations first on $W$ before tensoring.
The transposition assertion follows from its four edges and the
vanishing of the mapping spectrum from $Q$ to $L$. For the other
assertions a map of arrows $HW\to H^2W$ is determined by its two
components, since the mapping spectrum from $J$ to $\Sigma Q$
vanishes. These vanishings also hold after replacing the copy of
$T$ in every object by $M$.

The components $J\to L$ and $L\to\Sigma Q$ are multiples of $k$
and $\ell$ respectively. Their mapping spectra are both equivalent
to $T$. The first is computed by evaluation at the first endpoint,
and the second by mapping the cofiber sequence of $j$ to $\Sigma Q$.
Thus their degree-zero coefficients can be checked on ordinary
chains, since $\pi_0 T\to\pi_0(H\mathbb Z\wedge T)$ is an isomorphism.
For the passage to chain complexes see [Lurie, Higher Algebra,
Theorem 7.1.2.13](https://www.math.ias.edu/~lurie/papers/HA.pdf#page=1212).

Here is the sign calculation. Model $L$ by
$\operatorname{Cone}(j)=J\oplus sQ$, with $d(sx)=jx-s(dx)$
and $\ell$ projecting onto $sQ$. For the horizontal cofibers of
(4) at $W$, the induced map $L\to\operatorname{Cone}(k)$ is
$ak$ on $J$ and sends
$$
 sx\longmapsto s(jx)+(a-1)s'x ,
$$
where $s'$ indicates the copy of $sQ$ inside $L$ in the target.
Indeed the boundary gives the required $akj$ on the unsuspended
term. The homotopy in the square is unique as above. Projecting
$\operatorname{Cone}(k)$ onto $s'Q$ gives coefficient $a-1$.
Thus $H u_a(W)$ has components $ak,(a-1)\ell$. On tensoring
with $M$ we have $a-1=a^2$ by (3), proving property 2.

For the vertical cofibers instead we get
$L\to\operatorname{Cone}(ak)$, acting by $k$ on $J$ and sending
$sx$ to $s(jx)+(1-a)s'x$. Projection to $s'Q$ is again an
equivalence, since $a$ is a unit. The arrow of these cofibers is
$(1-a)\ell$. Tensor with $M$ and multiply its second object by
$a$. By (3) this gives $M\otimes H^2W$. The cofiber map from
$M\otimes HW$ then has components $k,a\ell$ tensored with $M$.
These determine the map, proving property 3. $\square$

## 4. An ordered model with exact adjacent pairs

Put $E_0(Y)=A$ for an arrow $Y=(A\to B)$, and $E_1(Y)=Y$.
For $h\ge1$ define $E_{h+1}(Y)$ by applying $F_b$ to the last
bit of $E_h(Y)$ and appending the new bit. Take $Y=M\otimes Y'$.
All objects to which the square lemma will be applied retain
this form, since rotations and (4) commute with tensoring by $M$.

Fixing any one bit to zero gives $E_{h-1}(Y)$. Indeed both
zero faces of (4) are the input arrow. Rotating any single bit by
$H$ gives $E_h(HY)$. For the two bits of the last square this
follows from properties 2 and 3, absorbing a unit multiple in
property 2. Operations on an earlier bit commute with (4).
Together these facts prove both assertions by induction and
show that fixing any bit to one gives $E_{h-1}(HY)$. Taking a
fiber in a bit gives $\Sigma^{-1}E_{h-1}(H^2Y)$, by taking the
zero face of $H^2$ in that bit and desuspending.

**Adjacent pair lemma.** Let $K=E_h(Y)$. In any consecutive
pair of bits each of the two routes
$$
 K_{00}\longrightarrow K_{10}\longrightarrow K_{11},
 \qquad
 K_{00}\longrightarrow K_{01}\longrightarrow K_{11}
 \tag{5}
$$
can be equipped with a nullhomotopy making it a cofiber sequence
in **all remaining bits**.

For the final pair this follows from (4), since $a$ is a unit.
For the preceding pair consider the last three bits $x,y,z$,
formed by applying (4) twice to an input arrow $Y_0$, with any
further indices understood. Read the first square with $y$
as the old direction. By property 1 the $x$ arrow between
$y$-arrows is
$$
 v(Y_0):Y_0\longrightarrow H Y_0,\qquad v=u_{b^{-1}} .
$$
Here the $x=1$ face is identified with $HY_0$ by multiplying
its last corner by $b^{-1}$. Apply $F_b$ in $y$ to add $z$,
carrying along that identification. At $y=0$ the $x$ map of
$z$-arrows is still $v(Y_0)$, by the natural old-zero face of
$F_b$. At $x=1$ the $y$ map is $v(HY_0)$ by transposition,
identifying its final $z$-arrow by scaling the last corner.
This leaves the intermediate arrow unchanged. Thus the first
route in (5) is a cofiber sequence by property 3.

For the other route use transposition on both $x$ faces. The
$y$ map at $x=0$ is $v(Y_0)$ and the $x$ map at $y=1$ is
$H v(Y_0)$ by naturality. This last map is a unit multiple of
$v(HY_0)$ by property 2. This proves the second assertion.
All subsequent applications of (4) use different bits and
preserve the cofiber sequences by exactness. $\square$

## 5. Sweeping a planar graph

A planar graph admits a weak bar visibility representation by
[Tamassia and Tollis, Theorem 3, p. 331](https://link.springer.com/content/pdf/10.1007/BF02187705.pdf#page=11)
(*Discrete & Computational Geometry* **1** (1986), 321–341).
Its vertices have disjoint horizontal segments. Each edge is
represented by a vertical segment meeting only its endpoint bars.
Extra visibilities are allowed.

Sweep this drawing from left to right. The active bars are ordered
by height. Insert each vertex at the start of its bar, add each
edge at its vertical segment, then forget vertices at the ends
of their bars. At the same horizontal position do the insertions
first, the edge operations next and the removals last. Thus each
edge is added between consecutive active vertices. No edge of a
forgotten vertex remains to be added.

Put $Y_*=(M\xrightarrow{1}M)$. At a stage with $h$ active
vertices and $s$ forgotten vertices use the target
$$
 K=E_h(H^sY_*).
$$
Use the source $X=\Gamma(\text{current graph})\wedge M$, with
active labels as in §1. Here $\wedge$ is the ordinary smash
product of spectra, and $M$ carries the $T$-action. Construct a
map of diagrams $X\to K$, starting with the identity of $M$.
At an insertion use the zero-face equivalence of §4. Maps out
of a source constant in that bit are determined by its zero face,
by left Kan extension. At a removal take the one face and use the
one-face equivalence. At an edge apply $V_{ij}$ to the map and
follow with the retraction on the target from (2), choosing the
nullhomotopy from one route in (5).

The choice of route will be made using the prescribed paths.
Here is the effect of an edge on a smaller source, which is the
key point of the proof. Call the bits $x,y$ and choose the route
through $10$. Write it as
$$
 A\longrightarrow B\longrightarrow C ,
$$
where $C$ is identified with $\operatorname{cofib}(A\to B)$
using the chosen nullhomotopy. Suppose the smaller source before
this edge, restricted to these bits, is an arrow $U\to V$ in
$x$ and constant in $y$. Its map to $K$ is determined by the map
of $y=0$ faces
$$
 (U\to V)\ \longrightarrow\ (A\to B).
$$
After adjoining the edge and retracting on the target, its map
at $x=1$, as an arrow in $y$, is
$$
 H(U\to V)\ \longrightarrow\ H(A\to B)\simeq (B\to C).
 \tag{6}
$$
Indeed the value of the enlarged source at $11$ is
$\operatorname{cofib}(U\to V)$. The induced map from it to $C$
uses $V\to B\to C$ with the chosen nullhomotopy on $U$. This
is exactly the induced map to $\operatorname{cofib}(A\to B)$
followed by the specified equivalence. This argument takes
place in the remaining diagram coordinates. We can interchange
$x,y$ by choosing the other route of (5).

## 6. Following the chosen paths

At each stage restrict the constructed map to the subgraph
consisting of just the edges of $H$ already encountered.
All vertices already encountered are retained. The map of these
smaller sources to the full sources is natural under all graph
operations. When an edge outside $H$ is added, the map on this
subgraph is unchanged up to homotopy, since the target retraction
undoes the cofiber inclusion.

We extract a single map of $T$-modules from this restricted map
at each stage. On the still active vertices do the following.

* For a path with neither edge encountered, fix its bits at zero.
* For a path with both edges encountered, fix its bits at one.
* If just the first of its two edges has been encountered, fix
  the leaf of that edge at one and the other leaf at zero. Keep
  the center as an arrow. Its second edge is still to come, so
  the center is active. The first leaf may already be forgotten.
* For the possible extra vertex use zero.

These instructions are only for bits already present and still
active. Finally take fibers in all the retained center bits.
The order of these fibers is immaterial. We claim that the map
obtained this way is always an equivalence.

It is initially the identity. An insertion uses the zero face,
as required, and a forgotten path vertex has already seen all
its incident path edges. Thus its prescribed bit is one at removal.
Edges outside the paths have already been treated.

For the first edge of a path take $x$ to be its leaf and $y$ its
center. Before this edge the smaller source is constant in both
bits, since it uses only path edges. Thus $U=V$ with identity
map in (6). The new prescription takes $x=1$ and then the fiber
in $y$. For any arrow $D_0\to D_1$, the fiber of the rotated
arrow is naturally $D_0$. By (6) this gives exactly the previous
map at $00$ up to equivalence. Taking the other fibers preserves
the result.

For the second edge take $x$ to be the center and $y$ the new
leaf. The smaller source before this edge is constant in the
new leaf. The previous prescription used the fiber of the $x$
arrow at $y=0$. The new one takes $x=y=1$. Formula (6) now
takes the map of cofibers, naturally the suspension of the
previous map of fibers. This is again an equivalence after
taking the remaining fibers. The choices of route in these
two steps are made at the moment each edge is added.

It remains to check removal of the extra vertex if present.
The smaller source is constant in that bit. Suppose $u$ paths
are complete and $v$ have seen just one edge. Let $a$ count the
active bits fixed to one. Then $s+a=3u+v$, since the extra
vertex is still active, and the only forgotten path vertices are
among the completed triples and first leaves. After making the
other prescribed evaluations and taking the $v$ fibers, the
target arrow for the extra vertex is equivalent to
$$
 \Sigma^{-v}H^{s+a+2v}Y_*=\Sigma^{-v}H^{3(u+v)}Y_*.
$$
This is an equivalence arrow. Passing from zero to one on that
vertex therefore also preserves the claim. This finishes the
induction.

At the end the composite
$$
 \Gamma(H)\wedge M\ \longrightarrow\
 \Gamma(G)\wedge M\ \longrightarrow\ E_0(H^{|V(G)|}Y_*)
$$
is an equivalence of $T$-modules. Compose with its inverse and
forget the module structure. Since $M\simeq\mathbb S\vee\mathbb S$,
inclusion of the first copy and projection to the first copy give
an **integral stable retraction** of $\Gamma(H)\to\Gamma(G)$.

## 7. Actual retraction

For $m=1$ the two path edges lie in different components by the
split injection on reduced $H_0$. Mapping components to the two
points gives a retraction. For $m=2$ the split injection on
$H_1$ gives an integral cohomology class evaluating to one on
the circle. Represent it by a map to $S^1$.

For $m\ge3$ the matching complex is connected. Indeed any graph
edge meets at most two paths and hence is disjoint from an edge
of a third path. Set $d=m-1$. After choosing a basepoint in the
path sphere and canceling one common suspension we have a stable
map to $S^d$ of degree one there. For $N=|V(G)|$ a CW dimension
bound for $M(G)$ up to homotopy is
$$
 \left\lfloor\frac{N-1}{2}\right\rfloor-1\le 2d-1 .
$$
For odd $N$ use the maximum matching size. For even $N$ remove
each perfect matching simplex by an elementary collapse. Deleting
one edge of a perfect matching leaves precisely two unmatched
vertices, so the resulting face has that perfect matching as
its only strict coface. Distinct perfect matchings have distinct
such faces. This proves the bound, and its inequality follows
from $N\le 3m+1$ and $m\ge3$.

Freudenthal gives surjectivity from actual maps to stable maps
in this dimension range. Therefore we have a map to the path
sphere restricting to degree one. In all cases with $m\ge2$
the restriction is homotopic to the identity. Homotopy extension
along the subcomplex inclusion gives an actual retraction, proving
the theorem. $\square$

The argument makes no general connectivity assertion in the
sphere dimension. If $M(G)$ is $(d-1)$-connected and $d\ge2$,
the sphere also splits as a wedge summand. Indeed combine the
retraction and the map to the cofiber into a map to the product.
Each factor has a CW model with a point as its $(d-1)$-skeleton.
Product cells off the wedge have dimension at least $2d$.
Using the dimension bound, cellular approximation deforms the
map into the wedge. It is a homology isomorphism by the cofiber
sequence, and both spaces are simply connected.

## 8. Cycles and rectangular grids

Suppose a graph contains a spanning subgraph $H$ made up of

* $m$ disjoint three-vertex paths,
* disjoint cycles $C_{3r_i+2}$ with $r_i\ge1$,
* at most one further isolated vertex.

Assume at least one path or cycle. In each cycle choose an edge
$e_i$. It suffices here that the graph $G'$ obtained from $G$
by deleting the endpoints of all $e_i$ is planar. Then
$M(H)$ is again a retract of $M(G)$, and
$$
 M(H)\simeq S^{m+\sum_i (r_i+1)-1}.
 \tag{7}
$$

To see this, recall that $M(P_a)$ is the independence complex of
the path on $a-1$ vertices. For the latter complexes, written
$I_j$, one has $I_j\simeq\Sigma I_{j-3}$ for $j\ge3$, with
the empty simplicial complex convention $I_0=\{\varnothing\}$.
Split according to the presence of the neighbor of an endpoint.
Its deletion leaves the endpoint isolated, so the deletion
complex is a cone and the link gives $I_{j-3}$. In particular
$I_{3r+1}$ is contractible and $I_{3r-1}\simeq S^{r-1}$.

For one chosen edge collapse the subcomplex of matchings
omitting it. The quotient is the suspension of the matching
complex after deleting both endpoints. The same map on $M(H)$
is a homotopy equivalence since deleting just that edge in
the cycle gives the contractible factor $M(P_{3r+2})=I_{3r+1}$.
These quotient maps commute with inclusion. Iterate for all $l$
chosen edges, obtaining a square of inclusions whose vertical
maps are
$$
 M(H)\xrightarrow{\ \simeq\ }\Sigma^l M(H'),\qquad
 M(G)\longrightarrow\Sigma^l M(G'),
$$
where $H'$ has the original three-vertex paths and the paths
$P_{3r_i}$ left by removing the pairs of endpoints. This proves
(7) by the join formula. Divide each $P_{3r_i}$ into consecutive
triples. The theorem gives a retraction of $M(G')$ onto the
corresponding path sphere. Its inclusion into $M(H')$ is a
homotopy equivalence, since it is split on homology and both have
the homotopy type of a sphere of the same dimension. For the
zero-dimensional case this means a bijection on contractible
components. The square therefore gives a homotopy retraction
onto $M(H)$ and homotopy extension makes it a retraction.

**Rectangular corollary.** For $a,b\ge2$ the matching complex of
$P_a\square P_b$ has a retract homotopy equivalent to a sphere of
dimension
$$
 \left\lceil\frac{ab-4}{3}\right\rceil .
$$
If $ab$ is zero or one modulo three, divide a serpentine spanning
path into consecutive triples, leaving at most one vertex.
If $ab$ is two modulo three, interchange directions to have
$a\equiv2$ and $b\equiv1$ modulo three. Use the perimeter
eight-cycle of the upper-left $2\times4$ rectangle. The remaining
$a-2$ rows below and $b-4$ columns to its right in the first
two rows can be covered by three-vertex paths. Apply (7).
This gives an upper bound on connectivity. It does not supply
the complementary vanishing bound for arbitrary widths.

## 9. A common bottom wedge summand for rectangles and cylinders

Let $a,b\ge2$, $N=ab$ and $d=\lceil(N-4)/3\rceil$.
Take the same $H$ as in the rectangular corollary. In the
rectangle, and also after closing **either one** of the two
directions of length at least three, its inclusion exhibits an
actual $S^d$ homotopy wedge summand.

Indeed a cylinder is planar, by concentric cycles joined by
matching radial edges. It contains the original rectangle, so
the same $H$ and the same path or cycle argument give the
retraction, including the case $N\equiv2\bmod 3$. The
[rectangle](rectangle-depth.md) and [periodic depth](periodic-depth.md)
theorems give $(d-1)$-connectivity. For $d\ge2$ the perfect
matching collapse of §7 bounds the homotopy dimension by
$$
 \left\lfloor (N-1)/2\right\rfloor-1
 \le\left\lfloor (3d+3)/2\right\rfloor-1\le 2d-1.
$$
Thus the wedge argument there applies to $M(H)\simeq S^d$.
The small cases are $N=4,6$. At four the matching complex is
two disjoint edges. At six the connected matching complex
collapses to a graph, and a cycle generating a primitive free
factor gives the desired summand. In detail, the two triples
of $H$ give an embedded square. If a perfect matching triangle
contains an edge of this square, choose a free face outside the
square. No triangle has all three edges in that square. Collapse
the triangles keeping the square, extend a tree of the square
to a spanning tree and contract the latter. This exhibits the
chosen summand also in dimension one.

Only planarity and the chosen partition were used for the
retraction. The connectivity used in splitting the wedge is
a separate property of these products. This argument makes no
claim of a common retraction after closing *both* directions.

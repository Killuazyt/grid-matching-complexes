# Two integral sphere retracts for the straight four-row cylinder

**[PROVED, internal review for the retraction, computer-assisted for the rank]** Let $n=3q+1$, $q\ge1$, and write
$X=M(P_4\square C_n)$, $d=4q$. There is a subgraph $J$ consisting
of a six-cycle, $4q-1$ three-vertex paths and one isolated vertex
such that $M(J)\simeq S^d\vee S^d$ is a retract of $X$. With the
[bottom homology computation](four-row-cyclic-bottom.md) this gives
$$
 X\simeq S^d\vee S^d\vee B,\qquad
 \widetilde H_d(B;\mathbb Z)=0 .
 \tag{1}
$$
The retraction itself needs no chain computations. We use the
[integral ordered diagram](planar-path-retracts.md), with its
notation $T,M,b,H,E_h,\Gamma,V_{ij}$. The two bottom spheres
come from the two ways of factoring the diagonal in the square
for the last edge of the six-cycle.

## 1. A square with two contractible intermediate objects

Suppose a pair of final consecutive active bits has target the
square $F_b(Y)$ of [§3](planar-path-retracts.md#3-the-square-of-arrows).
Other earlier bits can be fixed to one. For $Y=(A\to D)$ and
$C=\operatorname{cofib}(A\to D)$ the square is
$$
\begin{matrix}
 A&\xrightarrow{f}&D\\
 {\scriptstyle f}\downarrow&&\downarrow{\scriptstyle b g}\\
 D&\xrightarrow{g}&C .
\end{matrix}
$$
Use the nullhomotopy of the diagonal given by the canonical
cofiber nullhomotopy of $gf$, and its scalar multiple on the
other route. These descriptions are compatible. Indeed on
the universal arrow $W$ the two composites go from $Q$ to $L$
with contractible mapping space. Thus the specified square can
be taken to join the two nullhomotopies. Applying the exact
functor $D_Y$ preserves this description. This choice works in
every earlier diagram coordinate before those bits are fixed.

Let $r$ be the associated retraction after adjoining the edge.
Consider any map of squares $P\wedge M\to F_b(Y)$, with $P$
a square of ordinary spectra. In the two routes indexed by
$i=01,10$ the natural maps of cofibers
$$
 s_i:\operatorname{cofib}(P_{00}\to P_i)
      \longrightarrow \operatorname{cofib}(P_{00}\to P_{11})
                                                            \tag{2}
$$
are defined using the square itself. Map the target of (2),
after smashing with $M$, to $C$ by first adding the edge to
the map of squares and then applying $r$. The two composites
from (2) are the induced maps
$$
 \operatorname{cofib}(P_{00}\to P_i)\wedge M
 \longrightarrow \operatorname{cofib}(A\to D)
 \xrightarrow{\ 1\ \text{or}\ b\ } C                        \tag{3}
$$
in the order $i=01,10$. This follows from the universal property
of the cofiber with the two nullhomotopies above.

Suppose $P_{01},P_{10}$ and $D$ are contractible, and
$P_{00}\wedge M\to A$ is an equivalence. Both sources in (2)
are then naturally $\Sigma P_{00}$. The two maps (3) are an
equivalence and its multiple by $b$. In particular when
$P_{00}\simeq\Sigma^j\mathbb S$, restricting the input $M$ to
its first sphere $1:\mathbb S\to M$ gives two ordinary maps to
$C$ which together are a stable equivalence
$$
 \Sigma^{j+1}(\mathbb S\vee\mathbb S)\xrightarrow{\simeq}C.
$$
Indeed a $T$-linear equivalence preserves the action of
$b=-t$, and $1,b$ form a basis of the two sphere copies of $M$.
Here (2) supplies two maps into one source for a **single**
target retraction.

## 2. Starting with the six-cycle

Write the rows as $a_i,b_i,c_i,d_i$ in column $i$, with indices
cyclic modulo $n$. In the first two rows and first three columns
choose the six-cycle in order
$$
 a_1,\ a_2,\ a_3,\ b_3,\ b_2,\ b_1,\ a_1 .
$$
Among all remaining vertices take disjoint three-vertex paths
using the following partition. Each of $c_1,c_2,c_3$ and
$d_1,d_2,d_3$ gives a horizontal path. In the $4\times(n-3)$
rectangle of the last columns take successive triples on a
serpentine spanning path. One vertex is left over because
$4(n-3)\equiv1\bmod 3$. This gives the stated subgraph $J$.

We describe a sequence of active ordered lists with each new
edge added between consecutive entries, as in
[the sweep construction](planar-path-retracts.md#5-sweeping-a-planar-graph).
The first two entries inserted are $a_1,b_1$. Add their edge.
On the source restricted to the chosen subgraph, the resulting
map to $E_2(Y_*)$, $Y_*=(M\xrightarrow{1}M)$, is an equivalence
of diagrams. At $00,10,01$ it is an equivalence by the initial
identity and the insertions. At $11$ both objects are zero.

Advance from $a_1$ along the four edges
$$
 a_1a_2,\quad a_2a_3,\quad a_3b_3,\quad b_3b_2 .
$$
Each next vertex is inserted between the current one and $b_1$,
with one timing adjustment. Insert $b_2$ immediately after
adding $a_1a_2$, between $a_2,b_1$, and add $a_2b_2$ then.
Keep $b_2$ at the far end of this interval while inserting
$a_3,b_3$. The edge $a_2b_2$ is outside $J$ and its addition
does not change the map on the restricted source. This produces
the order $a_1,a_2,a_3,b_3,b_2,b_1$.

For each advance evaluate the already traversed vertices at one,
the unused vertices other than $b_1$ at zero, and retain the
current vertex and $b_1$ as arrows. The map on this restriction
stays an equivalence. Indeed the restricted source is constant
in the vertex about to be reached. Choose the route through
the old vertex at one and the new vertex at zero. Equation (6)
of [the sweep construction](planar-path-retracts.md#5-sweeping-a-planar-graph)
identifies the new map with the rotation of the old one.
In particular the advance to the previously inserted $b_2$
works because only $J$ is used in the restricted source.

Now add $b_2b_1$, the closing edge. These are the last two bits.
With the four preceding bits evaluated at one, their target is
the square of §1 with $Y\simeq H^4Y_*$, so $A\simeq\Sigma M$
and $D\simeq0$. This is literally the last application of
$F_b$ to the previous arrow, evaluated at those four ones. In
the restricted source before closing, $P_{00}=\Gamma(P_4)$ is
a suspended sphere spectrum and $P_{01},P_{10}=\Gamma(P_5)$
are zero. These facts also follow from the preceding equivalence.
Explicitly $M(P_4)$ is an edge and an isolated point, and
$M(P_5)$ is a tree.

Apply §1. After fixing the completed cycle at one, the two
ordinary maps $s_i:\Sigma^2\mathbb S\to\Gamma(C_6)$ have images
under the constructed $T$-linear map, after smashing with $M$,
which are an equivalence and its multiple by $b$.
The pair $s_{01},s_{10}$ itself is a stable equivalence onto
$\Gamma(C_6)$. Indeed $M(C_6)=I(C_6)$ is two filled triangles
with three edges joining corresponding vertices. Collapsing
each filled triangle gives a graph homotopy equivalent to two
circles. The pair is therefore a map between two wedges of two
sphere spectra in the same degree. Its composite using the
first sphere of $M$ is an equivalence by §1, so its degree
matrix is unimodular.

## 3. Finishing the sweep

The ordered operations can be completed as follows. Forget
$a_2$. For $i=4,\ldots,n$, insert $a_i,b_i$ in this order
between $a_{i-1},b_{i-1}$ and add the two forward row edges
and $a_i b_i$. Forget $a_{i-1}$. The remaining list is
$a_1,a_n,b_n,b_{n-1},\ldots,b_1$. Add $a_1a_n$ and forget
both endpoints. Insert each $c_i$ next to $b_i$, add $b_ic_i$
and forget all interior $b_i$, keeping the list
$b_n,c_n,\ldots,c_1,b_1$. Add the consecutive $c$-row edges
except the closing one. Repeat the insertion and interior
removal for the $d$-row to obtain
$b_n,c_n,d_n,\ldots,d_1,c_1,b_1$. Add all consecutive $d$-row
edges, forget the interior $d_i$, and close the $d,c,b$ rows
in this order, each time forgetting the two endpoints.
All additions are between consecutive active vertices.

Use [the path argument](planar-path-retracts.md#6-following-the-chosen-paths)
on the remaining chosen paths, regarding the cycle as two
completed triples, always setting its remaining bits to one.
There is a precise way to apply that argument to the two maps
above. In the restricted source the completed cycle is a disjoint
component of $J$ and contributes the smash factor $\Gamma(C_6)$.
This follows from the ordinary join for matching complexes of
disjoint unions, or by taking cofibers of the join pushout.
Precompose in that constant factor with each $s_i$. All the
path operations commute with this precomposition. The proof
of the path argument starts here with one equivalence and its
multiple by $b$. Every subsequent change of the evaluated maps
is natural and $T$-linear, preserving this relation. The extra
vertex check is unchanged since the six completed vertices
contribute two triples to the count.

At the end the single map from $\Gamma(G)\wedge M$ to
$\Sigma^{4q+1}M$ thus gives, by restriction to $1:\mathbb S\to M$,
an ordinary stable map whose composite from $\Gamma(J)$ is
an equivalence. Indeed the two incoming maps now use the
suspensions of $s_i$ from all path factors, and the two
resulting coefficients give the basis $1,b$ as in §1.
Here $G=P_4\square C_n$ and $|V(G)|=3(4q+1)+1$.

## 4. From stable to actual

The matching complex $M(J)$ is the join of two circles wedged
together with the $4q-1$ factors $S^0$, hence has the homotopy
type $S^{4q}\vee S^{4q}$. Cancel the common suspension in
$\Gamma$ and invert the stable restriction to $M(J)$.
Since $\dim X\le 2n-1=6q+1\le2d-1$, Freudenthal for the
$(d-1)$-connected target gives an actual map $X\to M(J)$.
Its restriction has the identity degree matrix and is homotopic
to the identity. Homotopy extension gives the actual retraction.

By [the bottom theorem](four-row-cyclic-bottom.md), $X$ is
$(d-1)$-connected and its reduced $H_d$ is free of rank two.
Take the cofiber $B$ of $M(J)\hookrightarrow X$. The retraction
and quotient map together give a homology isomorphism into
the wedge after cellular approximation of the map to the product,
as in [the path theorem, §7](planar-path-retracts.md#7-actual-retraction).
The complement has zero $H_d$, and simple connectivity gives (1).
$\square$
